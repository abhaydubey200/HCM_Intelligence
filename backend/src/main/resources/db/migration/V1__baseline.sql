-- Baseline: least-privilege application role and the core schema.
-- The application connects as hcm_app: it owns no tables, cannot bypass RLS and cannot create objects.
-- Migrations run as the schema owner. The login for hcm_app is set by the migrate task
-- (AppRoleCredentials) from a dedicated secret, never in a migration.
DO $$
BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'hcm_app') THEN
    CREATE ROLE hcm_app NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
  END IF;
END
$$;

REVOKE CREATE ON SCHEMA public FROM PUBLIC;
CREATE SCHEMA IF NOT EXISTS core;
GRANT USAGE ON SCHEMA core TO hcm_app;
ALTER DEFAULT PRIVILEGES IN SCHEMA core GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO hcm_app;
ALTER DEFAULT PRIVILEGES IN SCHEMA core GRANT USAGE, SELECT ON SEQUENCES TO hcm_app;
