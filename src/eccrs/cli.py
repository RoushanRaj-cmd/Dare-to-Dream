"""Command-line entry point running all ECCRS subsystem simulations."""

import argparse
import json

from eccrs.mesh import MeshNode, MeshRouter, select_strongest_node
from eccrs.policy import CrisisAccessPolicy
from eccrs.qos import compute_qos_shares
from eccrs.verifier import AlertVerifier


def run_all_simulations(new_connections: int = 30) -> dict:
    """Execute mesh load balancing, signal handoff, alert verification, QoS, and policy checks."""
    router = MeshRouter(
        [
            MeshNode("Node_A", capacity=50, current_users=35, signal_dbm=-60.0),
            MeshNode("Node_B", capacity=50, current_users=25, signal_dbm=-75.0),
            MeshNode("Node_C", capacity=50, current_users=15, signal_dbm=-85.0),
        ]
    )
    burst = router.simulate_burst(new_connections=new_connections)
    best_node, best_dbm = select_strongest_node({"Node_A": -60, "Node_B": -75, "Node_C": -85})

    verifier = AlertVerifier().fit()
    sample_alert = "Heavy rains causing floods in district, immediate rescue needed!"
    classification = verifier.predict([sample_alert])[0]

    policy = CrisisAccessPolicy()
    policy_checks = {
        domain: policy.check(domain).value
        for domain in ("govt-alerts.in", "fake-news.com", "unknown-portal.org")
    }

    return {
        "mesh_burst_assignments": burst,
        "strongest_signal_handoff": {"node": best_node, "signal_dbm": best_dbm},
        "alert_verification": {"alert": sample_alert, "label": classification},
        "qos_bandwidth_percent": compute_qos_shares(),
        "access_policy_checks": policy_checks,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run ECCRS crisis network simulations.")
    parser.add_argument("--connections", type=int, default=30, help="Simulated burst size.")
    args = parser.parse_args(argv)
    report = run_all_simulations(new_connections=args.connections)
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
