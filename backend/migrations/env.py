"""Alembic environment. Migrations run as the schema owner role, never as the application role."""

import os

from alembic import context
from sqlalchemy import create_engine, pool

from hcm.core.config import get_settings

url = os.environ.get("DATABASE_URL") or get_settings().effective_database_url
if not url:
    raise RuntimeError("Set DATABASE_URL or HCM_DB_* settings to run migrations")


def run_offline() -> None:
    context.configure(url=url, literal_binds=True, target_metadata=None)
    with context.begin_transaction():
        context.run_migrations()


def run_online() -> None:
    engine = create_engine(url, poolclass=pool.NullPool)
    with engine.connect() as connection:
        context.configure(connection=connection, target_metadata=None, transaction_per_migration=True)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_offline()
else:
    run_online()
