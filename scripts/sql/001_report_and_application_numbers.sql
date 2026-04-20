-- Optional migration: public reference numbers for citizen-facing APIs.
-- Run against the PostgreSQL instance used by reports API (same as DATABASE_URL).

ALTER TABLE reports
  ADD COLUMN IF NOT EXISTS report_number VARCHAR(32);

CREATE UNIQUE INDEX IF NOT EXISTS reports_report_number_key
  ON reports (report_number)
  WHERE report_number IS NOT NULL;

-- Supabase / PostgreSQL: applications table (used by /api/apply via Supabase client)
-- Run in Supabase SQL Editor if applications lives there.

ALTER TABLE applications
  ADD COLUMN IF NOT EXISTS application_number VARCHAR(32);

CREATE UNIQUE INDEX IF NOT EXISTS applications_application_number_key
  ON applications (application_number)
  WHERE application_number IS NOT NULL;
