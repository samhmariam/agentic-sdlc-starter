import pytest

from app.health import HealthStatus, check_health


def test_reports_named_service_as_healthy() -> None:
    assert check_health("api") == HealthStatus(service="api", healthy=True)


def test_trims_whitespace_from_service_name() -> None:
    assert check_health("  api  ").service == "api"


def test_rejects_blank_service_name() -> None:
    with pytest.raises(ValueError, match="must not be blank"):
        check_health("   ")
