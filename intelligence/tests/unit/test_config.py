from hcm_intelligence.core.config import Settings


def test_defaults() -> None:
    s = Settings()
    assert s.environment == "local"
    assert s.log_level == "INFO"


def test_env_prefix(monkeypatch) -> None:  # type: ignore[no-untyped-def]
    monkeypatch.setenv("HCM_AI_ENVIRONMENT", "staging")
    assert Settings().environment == "staging"
