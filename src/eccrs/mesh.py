"""Decentralized mesh load balancing and signal-strength handoff simulations."""

from dataclasses import dataclass
from typing import Dict, List, Mapping


@dataclass
class MeshNode:
    """Represents a single portable mesh / Cell-on-Wheels relay node."""

    node_id: str
    capacity: int
    current_users: int = 0
    signal_dbm: float = -70.0

    @property
    def available_slots(self) -> int:
        return max(0, self.capacity - self.current_users)


class MeshRouter:
    """Assigns incoming crisis-zone connections across available mesh nodes."""

    def __init__(self, nodes: List[MeshNode]) -> None:
        if not nodes:
            raise ValueError("MeshRouter requires at least one node.")
        self.nodes = nodes

    def assign_user(self, strategy: str = "least_loaded") -> str | None:
        """Assign one connection to a node with spare capacity; return None if saturated."""
        candidates = [n for n in self.nodes if n.available_slots > 0]
        if not candidates:
            return None

        if strategy == "least_loaded":
            chosen = max(candidates, key=lambda n: (n.available_slots, n.signal_dbm))
        elif strategy == "first_fit":
            chosen = candidates[0]
        else:
            raise ValueError(f"Unknown strategy: {strategy}")

        chosen.current_users += 1
        return chosen.node_id

    def simulate_burst(
        self, new_connections: int, strategy: str = "least_loaded"
    ) -> Dict[str, int]:
        """Simulate a burst of incoming users and tally per-node assignments and drops."""
        counts: Dict[str, int] = {n.node_id: 0 for n in self.nodes}
        counts["Dropped"] = 0

        for _ in range(new_connections):
            assigned = self.assign_user(strategy=strategy)
            if assigned is None:
                counts["Dropped"] += 1
            else:
                counts[assigned] += 1
        return counts


def select_strongest_node(signal_map_dbm: Mapping[str, float]) -> tuple[str, float]:
    """Select the mesh node with the strongest signal (highest dBm value)."""
    if not signal_map_dbm:
        raise ValueError("signal_map_dbm must not be empty.")
    best_node = max(signal_map_dbm, key=lambda k: signal_map_dbm[k])
    return best_node, float(signal_map_dbm[best_node])
