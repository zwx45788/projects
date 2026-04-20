import { NextResponse } from 'next/server';
import type { ZodError } from 'zod';

export function jsonValidationError(error: ZodError) {
  const flat = error.flatten();
  return NextResponse.json(
    {
      success: false,
      error: '请求参数不符合要求',
      code: 'VALIDATION_ERROR',
      fieldErrors: flat.fieldErrors,
      formErrors: flat.formErrors,
    },
    { status: 400 },
  );
}
