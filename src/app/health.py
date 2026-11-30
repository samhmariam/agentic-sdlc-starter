"""Sample module so CI has real code to lint, type-check and test. Delete when you add your own."""

from dataclasses import dataclass


@dataclass(frozen=True)
class HealthStatus:
    service: str
    healthy: bool


def check_health(service: str) -> HealthStatus:
    if not service.strip():
        raise ValueError("service name must not be blank")
    return HealthStatus(service=service.strip(), healthy=True)
