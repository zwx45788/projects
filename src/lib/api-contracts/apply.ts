import { z } from 'zod';

const phoneCn = z.string().regex(/^1[3-9]\d{9}$/, '请输入正确的手机号');
const idCard18 = z.string().length(18, '身份证号须为18位');

/** POST /api/apply — 公开申请（支持起诉等）请求体 */
export const ApplyCreateSchema = z.object({
  applicant_name: z.string().min(2, '姓名至少2个字符'),
  applicant_phone: phoneCn,
  applicant_id_card: idCard18,
  applicant_address: z.string().min(5, '请填写详细地址'),
  application_type: z.string().min(1, '请选择申请类型'),
  case_brief: z.string().min(10, '请详细描述案件情况'),
  /** 与库字段 owed_amount 对齐：接受 owed_amount 或 unpaid_amount（前端历史字段） */
  owed_amount: z.union([z.string(), z.number()]).optional().nullable(),
  unpaid_amount: z.union([z.string(), z.number()]).optional().nullable(),
  defendant_name: z.string().min(2, '请输入用人单位名称'),
  defendant_address: z.string().min(5, '请输入用人单位地址'),
  defendant_contact: z.string().optional().nullable(),
  case_type: z.string().min(1, '请选择案件类型'),
  unpaid_months: z.union([z.string(), z.number()]),
  evidence_list: z.string().optional().nullable(),
});

export type ApplyCreateInput = z.infer<typeof ApplyCreateSchema>;

export function parseOwedAmount(input: ApplyCreateInput): string | null {
  const raw = input.owed_amount ?? input.unpaid_amount;
  if (raw === undefined || raw === null || raw === '') return null;
  const n = typeof raw === 'number' ? raw : parseFloat(String(raw).replace(/,/g, ''));
  if (Number.isNaN(n)) return null;
  return String(n);
}

export function buildSupportingDocumentsPayload(input: ApplyCreateInput): string {
  const payload = {
    applicant_address: input.applicant_address ?? null,
    defendant_name: input.defendant_name ?? null,
    defendant_address: input.defendant_address ?? null,
    defendant_contact: input.defendant_contact ?? null,
    case_type: input.case_type ?? null,
    unpaid_months:
      input.unpaid_months === undefined || input.unpaid_months === null || input.unpaid_months === ''
        ? null
        : String(input.unpaid_months),
    evidence_list: input.evidence_list ?? null,
  };
  return JSON.stringify(payload);
}

export function generateApplicationNumber(): string {
  const d = new Date();
  const y = d.getFullYear();
  const m = String(d.getMonth() + 1).padStart(2, '0');
  const day = String(d.getDate()).padStart(2, '0');
  const rand = Math.floor(Math.random() * 900000 + 100000);
  return `SQ${y}${m}${day}${rand}`;
}
