import { NextRequest, NextResponse } from 'next/server';
import { getSupabaseClient } from '@/storage/database/supabase-client';
import {
  ApplyCreateSchema,
  buildSupportingDocumentsPayload,
  generateApplicationNumber,
  jsonValidationError,
  parseOwedAmount,
} from '@/lib/api-contracts';

export async function POST(request: NextRequest) {
  try {
    const raw = await request.json();
    const parsed = ApplyCreateSchema.safeParse(raw);
    if (!parsed.success) {
      return jsonValidationError(parsed.error);
    }
    const input = parsed.data;

    const application_number = generateApplicationNumber();
    const owedStr = parseOwedAmount(input);
    const owedNumeric =
      owedStr !== null && owedStr !== '' && !Number.isNaN(parseFloat(owedStr))
        ? parseFloat(owedStr)
        : null;
    const supporting_documents = buildSupportingDocumentsPayload(input);

    const baseRow = {
      applicant_name: input.applicant_name,
      applicant_phone: input.applicant_phone,
      applicant_id_card: input.applicant_id_card,
      application_type: input.application_type,
      case_brief: input.case_brief,
      owed_amount: owedNumeric,
      supporting_documents,
      status: 'pending' as const,
    };

    const client = getSupabaseClient();

    let { data, error } = await client
      .from('applications')
      .insert({ ...baseRow, application_number })
      .select()
      .single();

    if (
      error &&
      (error.message?.includes('application_number') ||
        error.message?.includes('schema') ||
        (error as { code?: string }).code === 'PGRST204')
    ) {
      const meta = { ...JSON.parse(supporting_documents), application_number };
      const retry = await client
        .from('applications')
        .insert({
          ...baseRow,
          supporting_documents: JSON.stringify(meta),
        })
        .select()
        .single();
      data = retry.data;
      error = retry.error;
    }

    if (error && error.message?.includes('supporting_documents')) {
      const { supporting_documents: _omitDocs, ...minimal } = baseRow;
      void _omitDocs;
      const retry2 = await client.from('applications').insert(minimal).select().single();
      data = retry2.data;
      error = retry2.error;
    }

    if (error) {
      console.error('创建申请失败:', error);
      return NextResponse.json(
        { success: false, error: '提交申请失败，请稍后重试', code: 'APPLY_INSERT_FAILED' },
        { status: 500 },
      );
    }

    const resolvedNumber =
      (data as { application_number?: string }).application_number ?? application_number;

    return NextResponse.json({
      success: true,
      data: {
        id: data.id,
        application_number: resolvedNumber,
        applicant_name: data.applicant_name,
        applicant_phone: data.applicant_phone,
        application_type: data.application_type,
        status: data.status,
        created_at: data.created_at,
      },
      message: '申请提交成功',
    });
  } catch (error) {
    console.error('处理申请失败:', error);
    return NextResponse.json(
      { success: false, error: '服务器错误，请稍后重试', code: 'APPLY_SERVER_ERROR' },
      { status: 500 },
    );
  }
}

export async function GET(request: NextRequest) {
  try {
    const searchParams = request.nextUrl.searchParams;
    const phone = searchParams.get('phone');
    const applicationNumber = searchParams.get('application_number');

    if (!phone && !applicationNumber) {
      return NextResponse.json(
        { success: false, error: '请提供手机号或申请编号', code: 'APPLY_QUERY_MISSING' },
        { status: 400 },
      );
    }

    const client = getSupabaseClient();

    let query = client.from('applications').select('*').order('created_at', { ascending: false });

    if (phone) {
      query = query.eq('applicant_phone', phone);
    }
    if (applicationNumber) {
      query = query.eq('application_number', applicationNumber);
    }

    const { data, error } = await query;

    if (error) {
      console.error('查询申请失败:', error);
      return NextResponse.json(
        { success: false, error: '查询失败，请稍后重试', code: 'APPLY_QUERY_FAILED' },
        { status: 500 },
      );
    }

    return NextResponse.json({
      success: true,
      data: data || [],
    });
  } catch (error) {
    console.error('处理查询失败:', error);
    return NextResponse.json(
      { success: false, error: '服务器错误', code: 'APPLY_QUERY_SERVER_ERROR' },
      { status: 500 },
    );
  }
}
