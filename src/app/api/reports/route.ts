import { NextRequest, NextResponse } from 'next/server';
import type { PoolClient } from 'pg';
import { pool } from '@/storage/database/pg-pool';
import {
  ReportCreateSchema,
  augmentReportDescription,
  evidenceForStorage,
  generateReportNumber,
  jsonValidationError,
} from '@/lib/api-contracts';

let reportsHasReportNumberColumn: boolean | null = null;

async function tableHasReportNumber(client: PoolClient): Promise<boolean> {
  if (reportsHasReportNumberColumn !== null) return reportsHasReportNumberColumn;
  const r = await client.query<{ exists: boolean }>(
    `SELECT EXISTS (
      SELECT 1 FROM information_schema.columns
      WHERE table_schema = 'public' AND table_name = 'reports' AND column_name = 'report_number'
    ) AS exists`,
  );
  reportsHasReportNumberColumn = Boolean(r.rows[0]?.exists);
  return reportsHasReportNumberColumn;
}

// 创建线索 (公开API)
export async function POST(request: NextRequest) {
  try {
    const body = await request.json();
    const parsed = ReportCreateSchema.safeParse(body);
    if (!parsed.success) {
      return jsonValidationError(parsed.error);
    }
    const row = parsed.data;

    const reportNumber = generateReportNumber();
    const description = augmentReportDescription(row.description, row);
    const evidence = evidenceForStorage(row);

    const owedAmountNum =
      typeof row.owed_amount === 'number'
        ? row.owed_amount
        : parseFloat(String(row.owed_amount ?? '0').replace(/,/g, '')) || 0;
    const owedMonthsNum =
      typeof row.owed_months === 'number'
        ? row.owed_months
        : parseInt(String(row.owed_months ?? '1'), 10) || 1;
    const workerCountNum =
      typeof row.worker_count === 'number'
        ? row.worker_count
        : parseInt(String(row.worker_count ?? '1'), 10) || 1;

    const client = await pool.connect();
    try {
      const hasReportNumber = await tableHasReportNumber(client);

      const baseValues = [
        row.name,
        row.phone,
        row.id_card || null,
        row.company_name,
        row.company_address || null,
        owedAmountNum,
        owedMonthsNum,
        workerCountNum,
        description || null,
        evidence,
        'pending',
        '自主填报',
      ];

      let result;
      if (hasReportNumber) {
        result = await client.query(
          `INSERT INTO reports (
            name, phone, id_card, company_name, company_address,
            owed_amount, owed_months, worker_count, description, evidence,
            status, source, report_number
          ) VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9, $10, $11, $12, $13)
          RETURNING id, name, phone, company_name, owed_amount, status, created_at, report_number`,
          [...baseValues, reportNumber],
        );
      } else {
        result = await client.query(
          `INSERT INTO reports (
            name, phone, id_card, company_name, company_address,
            owed_amount, owed_months, worker_count, description, evidence,
            status, source
          ) VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9, $10, $11, $12)
          RETURNING id, name, phone, company_name, owed_amount, status, created_at`,
          baseValues,
        );
      }

      const report = result.rows[0] as {
        id: number;
        name: string;
        phone: string;
        company_name: string;
        owed_amount: unknown;
        status: string;
        created_at: Date;
        report_number?: string;
      };

      return NextResponse.json({
        success: true,
        data: {
          id: report.id,
          reportNumber: report.report_number ?? reportNumber,
          name: report.name,
          phone: report.phone,
          companyName: report.company_name,
          owedAmount: report.owed_amount,
          status: report.status,
          createdAt: report.created_at,
        },
        message: '线索提交成功',
      });
    } finally {
      client.release();
    }
  } catch (error) {
    console.error('提交线索失败:', error);
    return NextResponse.json(
      { success: false, error: '提交失败，请稍后重试', code: 'REPORT_INSERT_FAILED' },
      { status: 500 },
    );
  }
}

// 获取线索列表 (公开查询接口)
export async function GET(request: NextRequest) {
  try {
    const searchParams = request.nextUrl.searchParams;
    const phone = searchParams.get('phone');
    const reportNumber = searchParams.get('reportNumber');

    if (!phone && !reportNumber) {
      return NextResponse.json(
        { success: false, error: '请提供手机号或线索编号', code: 'REPORT_QUERY_MISSING' },
        { status: 400 },
      );
    }

    const client = await pool.connect();
    try {
      const hasReportNumber = await tableHasReportNumber(client);

      let query = `
        SELECT id, name, company_name, owed_amount, status, created_at, updated_at
        FROM reports
        WHERE 1=1
      `;
      if (hasReportNumber) {
        query = `
          SELECT id, name, company_name, owed_amount, status, created_at, updated_at, report_number
          FROM reports
          WHERE 1=1
        `;
      }

      const params: string[] = [];
      let paramIndex = 1;

      if (phone) {
        query += ` AND phone = $${paramIndex}`;
        params.push(phone);
        paramIndex++;
      }

      if (reportNumber) {
        if (hasReportNumber) {
          query += ` AND report_number = $${paramIndex}`;
          params.push(reportNumber);
          paramIndex++;
        } else {
          return NextResponse.json({
            success: false,
            error:
              '当前库未启用 report_number 列，请使用手机号查询，或执行 scripts/sql/001_report_and_application_numbers.sql',
            code: 'REPORT_NUMBER_QUERY_UNAVAILABLE',
          }, { status: 400 });
        }
      }

      query += ' ORDER BY created_at DESC';

      const result = await client.query(query, params);

      const reports = result.rows.map((r) => ({
        ...r,
        name: r.name ? `${String(r.name)[0]}**` : null,
      }));

      return NextResponse.json({
        success: true,
        data: reports,
      });
    } finally {
      client.release();
    }
  } catch (error) {
    console.error('查询线索失败:', error);
    return NextResponse.json(
      { success: false, error: '查询失败', code: 'REPORT_QUERY_FAILED' },
      { status: 500 },
    );
  }
}
