"""Quality-of-Service bandwidth partitioning for crisis communication tiers."""

from typing import Dict, Mapping

DEFAULT_BANDWIDTH_MBPS: Dict[str, float] = {
    "Emergency Video": 40.0,
    "Emergency Audio": 30.0,
    "Emergency Text Alerts": 15.0,
    "Public Internet": 10.0,
}


def compute_qos_shares(
    allocation_mbps: Mapping[str, float] = DEFAULT_BANDWIDTH_MBPS,
) -> Dict[str, float]:
    """Convert raw Mbps allocations into percentage shares summing to 100%."""
    total = sum(allocation_mbps.values())
    if total <= 0:
        raise ValueError("Total bandwidth allocation must be positive.")
    return {tier: round((bw / total) * 100.0, 2) for tier, bw in allocation_mbps.items()}
