"""Baseline: least-privilege application role and the core schema.

The application connects as hcm_app: it owns no tables, cannot bypass RLS and cannot create
objects. Migrations run as the owner role. Login for hcm_app (password or IAM authentication)
is granted per environment by the runbook, not here.

Revision ID: 0001
Revises:
Create Date: 2026-12-31
"""

from alembic import op

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute(
        """
        DO $$
        BEGIN
          IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'hcm_app') THEN
            CREATE ROLE hcm_app NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
          END IF;
        END
        $$;
        """
    )
    op.execute("REVOKE CREATE ON SCHEMA public FROM PUBLIC")
    op.execute("CREATE SCHEMA IF NOT EXISTS core")
    op.execute("GRANT USAGE ON SCHEMA core TO hcm_app")
    op.execute(
        "ALTER DEFAULT PRIVILEGES IN SCHEMA core GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO hcm_app"
    )
    op.execute("ALTER DEFAULT PRIVILEGES IN SCHEMA core GRANT USAGE, SELECT ON SEQUENCES TO hcm_app")


def downgrade() -> None:
    op.execute("ALTER DEFAULT PRIVILEGES IN SCHEMA core REVOKE USAGE, SELECT ON SEQUENCES FROM hcm_app")
    op.execute(
        "ALTER DEFAULT PRIVILEGES IN SCHEMA core REVOKE SELECT, INSERT, UPDATE, DELETE ON TABLES FROM hcm_app"
    )
    op.execute("REVOKE USAGE ON SCHEMA core FROM hcm_app")
    op.execute("DROP SCHEMA IF EXISTS core")
    op.execute("DROP ROLE IF EXISTS hcm_app")
