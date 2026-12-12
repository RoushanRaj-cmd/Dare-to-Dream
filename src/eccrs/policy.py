"""Crisis-mode domain access control policy for regulated emergency networks."""

from enum import Enum
from typing import Iterable, Set


class AccessDecision(str, Enum):
    GRANTED = "GRANTED"
    DENIED = "DENIED"
    REVIEW = "REVIEW"


DEFAULT_ALLOWED = frozenset({"govt-alerts.in", "disaster-relief.org", "emergency.gov"})
DEFAULT_RESTRICTED = frozenset({"fake-news.com", "socialmedia.com", "banned-forum.net"})


class CrisisAccessPolicy:
    """Enforces allowlist/denylist domain routing during blackout emergencies."""

    def __init__(
        self,
        allowed: Iterable[str] = DEFAULT_ALLOWED,
        restricted: Iterable[str] = DEFAULT_RESTRICTED,
    ) -> None:
        self.allowed: Set[str] = {d.strip().lower() for d in allowed}
        self.restricted: Set[str] = {d.strip().lower() for d in restricted}

    def check(self, domain: str) -> AccessDecision:
        normalized = domain.strip().lower()
        if normalized in self.restricted:
            return AccessDecision.DENIED
        if normalized in self.allowed:
            return AccessDecision.GRANTED
        return AccessDecision.REVIEW
