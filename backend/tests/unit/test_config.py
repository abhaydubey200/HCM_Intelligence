from hcm.core.config import Settings


def test_url_from_parts_is_escaped_and_requires_tls() -> None:
    s = Settings(db_host="db.internal", db_user="app", db_password="p@ss/word", database_url=None)
    url = s.effective_database_url
    assert url == "postgresql+psycopg://app:p%40ss%2Fword@db.internal:5432/hcm?sslmode=require"


def test_explicit_url_wins() -> None:
    s = Settings(database_url="postgresql+psycopg://a:b@h/d", db_host="x", db_user="u", db_password="p")
    assert s.effective_database_url == "postgresql+psycopg://a:b@h/d"


def test_no_database() -> None:
    assert Settings(database_url=None, db_host=None).effective_database_url is None
