"""Database access with tenant scoping.

Every request that touches tenant-owned data runs inside `tenant_session`, which sets the
`app.tenant_id` setting for the transaction. Row-level security policies read it, so a query
cannot see another tenant's rows even if a WHERE clause is forgotten (constitution rule 7).

Policies must read the setting as NULLIF(current_setting('app.tenant_id', true), '')::uuid.
A pooled connection keeps the setting as an empty string after a transaction ends, so without
NULLIF the cast raises an error instead of failing closed with zero rows.
"""

from collections.abc import Iterator
from contextlib import contextmanager
from uuid import UUID

from sqlalchemy import Engine, create_engine, text
from sqlalchemy.orm import Session


def make_engine(url: str) -> Engine:
    return create_engine(url, pool_pre_ping=True)


@contextmanager
def tenant_session(engine: Engine, tenant_id: UUID) -> Iterator[Session]:
    """Open a transaction scoped to one tenant. The setting is local to the transaction."""
    with Session(engine) as session, session.begin():
        session.execute(text("SELECT set_config('app.tenant_id', :tid, true)"), {"tid": str(tenant_id)})
        yield session


def check_database(engine: Engine) -> bool:
    with engine.connect() as conn:
        result: int = conn.execute(text("SELECT 1")).scalar_one()
        return result == 1
