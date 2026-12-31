"""Migrations leave the database in the state the constitution requires."""

import os

import pytest
from sqlalchemy import text

from hcm.core.db import make_engine

pytestmark = pytest.mark.integration
URL = os.environ.get("DATABASE_URL")


@pytest.fixture(scope="module")
def engine():  # type: ignore[no-untyped-def]
    if not URL:
        pytest.skip("DATABASE_URL not set")
    e = make_engine(URL)
    yield e
    e.dispose()


def test_app_role_is_least_privilege(engine) -> None:  # type: ignore[no-untyped-def]
    with engine.connect() as c:
        row = c.execute(
            text(
                "SELECT rolsuper, rolbypassrls, rolcreatedb, rolcreaterole "
                "FROM pg_roles WHERE rolname = 'hcm_app'"
            )
        ).one()
    assert tuple(row) == (False, False, False, False)


def test_app_role_cannot_create_in_core(engine) -> None:  # type: ignore[no-untyped-def]
    with engine.connect() as c:
        allowed = c.execute(text("SELECT has_schema_privilege('hcm_app', 'core', 'CREATE')")).scalar_one()
    assert allowed is False
