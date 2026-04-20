import { z } from 'zod';

const formBlock = z
  .object({
    plaintiffName: z.string().optional(),
    plaintiffIdCard: z.string().optional(),
    plaintiffPhone: z.string().optional(),
    plaintiffAddress: z.string().optional(),
    defendantName: z.string().optional(),
    defendantIdCard: z.string().optional(),
    defendantPhone: z.string().optional(),
    defendantAddress: z.string().optional(),
    caseType: z.string().optional(),
    unpaidAmount: z.string().optional(),
    unpaidMonths: z.string().optional(),
    workStartDate: z.string().optional(),
    unpaidStartDate: z.string().optional(),
    facts: z.string().optional(),
    claims: z.string().optional(),
    evidence: z.string().optional(),
  })
  .partial();

/** POST /api/document/generate — 与前端文书页对齐的请求体（宽松 + 兼容旧字段） */
export const DocumentGenerateBodySchema = z
  .object({
    type: z.string().optional(),
    data: formBlock.optional(),
    name: z.string().optional(),
    phone: z.string().optional(),
    companyName: z.string().optional(),
    owedAmount: z.string().optional(),
    workPeriod: z.string().optional(),
    hasContract: z.string().optional(),
    hasEvidence: z.string().optional(),
    description: z.string().optional(),
    documentType: z.enum(['civil_complaint', 'support_prosecution', 'labor_dispute']).optional(),
  })
  .passthrough();

export type DocumentGenerateBody = z.infer<typeof DocumentGenerateBodySchema>;
