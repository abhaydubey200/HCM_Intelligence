"""Reference tenant-isolation test (constitution rule 7).

Creates a tenant-owned table with forced RLS, writes rows for two tenants through
`tenant_session`, and proves that each tenant sees only its own rows, including when the
query has no WHERE clause. Every new tenant-owned table gets a test in this shape.
"""

import os
import uuid

import pytest
from sqlalchemy import text

from hcm.core.db import make_engine, tenant_session

pytestmark = pytest.mark.integration

ADMIN_URL = os.environ.get("DATABASE_URL")


@pytest.fixture(scope="module")
def app_engine():  # type: ignore[no-untyped-def]
    if not ADMIN_URL:
        pytest.skip("DATABASE_URL not set")
    admin = make_engine(ADMIN_URL)
    role = f"app_{uuid.uuid4().hex[:8]}"
    pwd = uuid.uuid4().hex
    with admin.begin() as c:
        c.execute(text(f"CREATE ROLE {role} LOGIN PASSWORD '{pwd}' NOSUPERUSER NOBYPASSRLS"))
        c.execute(
            text(
                "CREATE TABLE IF NOT EXISTS iso_probe "
                "(id serial PRIMARY KEY, tenant_id uuid NOT NULL, v text)"
            )
        )
        c.execute(text("ALTER TABLE iso_probe ENABLE ROW LEVEL SECURITY"))
        c.execute(text("ALTER TABLE iso_probe FORCE ROW LEVEL SECURITY"))
        c.execute(text("DROP POLICY IF EXISTS iso_probe_tenant ON iso_probe"))
        c.execute(
            text(
                "CREATE POLICY iso_probe_tenant ON iso_probe "
                "USING (tenant_id = NULLIF(current_setting('app.tenant_id', true), '')::uuid) "
                "WITH CHECK (tenant_id = NULLIF(current_setting('app.tenant_id', true), '')::uuid)"
            )
        )
        c.execute(text(f"GRANT SELECT, INSERT ON iso_probe TO {role}"))
        c.execute(text(f"GRANT USAGE ON SEQUENCE iso_probe_id_seq TO {role}"))
    url = admin.url.set(username=role, password=pwd)
    engine = make_engine(url.render_as_string(hide_password=False))
    yield engine
    engine.dispose()
    with admin.begin() as c:
        c.execute(text("DROP TABLE iso_probe"))
        c.execute(text(f"DROP ROLE {role}"))
    admin.dispose()


def test_each_tenant_sees_only_its_rows(app_engine) -> None:  # type: ignore[no-untyped-def]
    a, b = uuid.uuid4(), uuid.uuid4()
    for t in (a, b):
        with tenant_session(app_engine, t) as s:
            s.execute(text("INSERT INTO iso_probe (tenant_id, v) VALUES (:t, 'x')"), {"t": str(t)})
    for t in (a, b):
        with tenant_session(app_engine, t) as s:
            rows = s.execute(text("SELECT tenant_id FROM iso_probe")).scalars().all()
            assert rows and all(str(r) == str(t) for r in rows)


def test_cannot_write_into_another_tenant(app_engine) -> None:  # type: ignore[no-untyped-def]
    a, b = uuid.uuid4(), uuid.uuid4()
    with pytest.raises(Exception, match="row-level security"), tenant_session(app_engine, a) as s:
        s.execute(text("INSERT INTO iso_probe (tenant_id, v) VALUES (:t, 'x')"), {"t": str(b)})


def test_no_tenant_set_sees_nothing(app_engine) -> None:  # type: ignore[no-untyped-def]
    with app_engine.connect() as c:
        assert c.execute(text("SELECT count(*) FROM iso_probe")).scalar_one() == 0
