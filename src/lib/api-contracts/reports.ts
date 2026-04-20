import { z } from 'zod';

const phoneCn = z.string().regex(/^1[3-9]\d{9}$/, '请输入正确的手机号');

/** POST /api/reports — 线索填报请求体（蛇形为主，兼容驼峰） */
export const ReportCreateSchema = z
  .object({
    name: z.string().min(2),
    phone: phoneCn,
    id_card: z.string().optional().nullable(),
    idCard: z.string().optional().nullable(),
    address: z.string().min(5).optional().nullable(),
    company_name: z.string().min(2).optional(),
    companyName: z.string().min(2).optional(),
    company_address: z.string().min(5).optional().nullable(),
    companyAddress: z.string().min(5).optional().nullable(),
    employer_contact: z.string().optional().nullable(),
    employerContact: z.string().optional().nullable(),
    work_type: z.string().optional().nullable(),
    workType: z.string().optional().nullable(),
    work_start_date: z.string().optional().nullable(),
    workStartDate: z.string().optional().nullable(),
    work_end_date: z.string().optional().nullable(),
    workEndDate: z.string().optional().nullable(),
    salary_type: z.string().optional().nullable(),
    salaryType: z.string().optional().nullable(),
    salary_amount: z.union([z.string(), z.number()]).optional().nullable(),
    salaryAmount: z.union([z.string(), z.number()]).optional().nullable(),
    owed_amount: z.union([z.string(), z.number()]).optional().nullable(),
    owedAmount: z.union([z.string(), z.number()]).optional().nullable(),
    owed_months: z.union([z.string(), z.number()]).optional().nullable(),
    owedMonths: z.union([z.string(), z.number()]).optional().nullable(),
    salary_months: z.union([z.string(), z.number()]).optional().nullable(),
    salaryMonths: z.union([z.string(), z.number()]).optional().nullable(),
    total_amount: z.union([z.string(), z.number()]).optional().nullable(),
    totalAmount: z.union([z.string(), z.number()]).optional().nullable(),
    salary_period: z.string().optional().nullable(),
    salaryPeriod: z.string().optional().nullable(),
    description: z.string().min(10),
    evidence: z.string().optional().nullable(),
    has_evidence: z.boolean().optional().nullable(),
    hasEvidence: z.boolean().optional().nullable(),
    worker_count: z.union([z.string(), z.number()]).optional().nullable(),
    workerCount: z.union([z.string(), z.number()]).optional().nullable(),
  })
  .refine(
    (raw) =>
      (raw.company_name && raw.company_name.length >= 2) ||
      (raw.companyName && raw.companyName.length >= 2),
    { message: '请输入用人单位名称', path: ['company_name'] },
  )
  .refine(
    (raw) =>
      (raw.company_address && raw.company_address.length >= 5) ||
      (raw.companyAddress && raw.companyAddress.length >= 5),
    { message: '请输入用人单位地址', path: ['company_address'] },
  )
  .refine(
    (raw) => {
      const v = raw.id_card ?? raw.idCard;
      return !v || String(v).length === 18;
    },
    { message: '请输入正确的身份证号', path: ['id_card'] },
  )
  .transform((raw) => {
    const id_card = raw.id_card ?? raw.idCard ?? null;
    const company_name = raw.company_name || raw.companyName || '';
    const company_address = raw.company_address ?? raw.companyAddress ?? null;
    const employer_contact = raw.employer_contact ?? raw.employerContact ?? null;
    const work_type = raw.work_type ?? raw.workType ?? null;
    const work_start_date = raw.work_start_date ?? raw.workStartDate ?? null;
    const work_end_date = raw.work_end_date ?? raw.workEndDate ?? null;
    const salary_type = raw.salary_type ?? raw.salaryType ?? null;
    const salary_amount = raw.salary_amount ?? raw.salaryAmount ?? null;
    const owed_amount = raw.owed_amount ?? raw.owedAmount ?? raw.total_amount ?? raw.totalAmount ?? 0;
    const owed_months =
      raw.owed_months ?? raw.owedMonths ?? raw.salary_months ?? raw.salaryMonths ?? 1;
    const salary_period = raw.salary_period ?? raw.salaryPeriod ?? null;
    const hasEvidence = raw.has_evidence ?? raw.hasEvidence ?? false;
    const worker_count = raw.worker_count ?? raw.workerCount ?? 1;
    return {
      name: raw.name,
      phone: raw.phone,
      id_card,
      address: raw.address ?? null,
      company_name,
      company_address,
      employer_contact,
      work_type,
      work_start_date,
      work_end_date,
      salary_type,
      salary_amount,
      owed_amount,
      owed_months,
      salary_period,
      description: raw.description,
      evidence: raw.evidence,
      hasEvidence: Boolean(hasEvidence),
      worker_count,
    };
  });

export type ReportCreateNormalized = z.output<typeof ReportCreateSchema>;

export function augmentReportDescription(base: string, extra: ReportCreateNormalized): string {
  const lines: string[] = [];
  if (extra.address) lines.push(`现居住地址：${extra.address}`);
  if (extra.employer_contact) lines.push(`单位联系电话：${extra.employer_contact}`);
  if (extra.work_type) lines.push(`工种类型：${extra.work_type}`);
  if (extra.work_start_date) lines.push(`入职时间：${extra.work_start_date}`);
  if (extra.work_end_date) lines.push(`离职时间：${extra.work_end_date}`);
  if (extra.salary_type) lines.push(`薪资类型：${extra.salary_type}`);
  if (extra.salary_amount !== null && extra.salary_amount !== undefined && extra.salary_amount !== '')
    lines.push(`约定薪资：${extra.salary_amount}`);
  if (extra.salary_period) lines.push(`欠薪时间段：${extra.salary_period}`);
  if (lines.length === 0) return base;
  return `${base}\n\n——填报人补充结构化信息——\n${lines.join('\n')}`;
}

export function evidenceForStorage(extra: ReportCreateNormalized): string | null {
  if (!extra.hasEvidence) return null;
  if (extra.evidence && extra.evidence.trim()) return extra.evidence.trim();
  return '有证据（详见附件或后续补充）';
}

export function generateReportNumber(): string {
  const now = new Date();
  const dateStr = now.toISOString().slice(0, 10).replace(/-/g, '');
  const randomNum = Math.floor(Math.random() * 10000)
    .toString()
    .padStart(4, '0');
  return `XC${dateStr}${randomNum}`;
}
