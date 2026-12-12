"""Unit tests for ECCRS mesh routing, signal handoff, alert verification, QoS, and access policy."""

from eccrs.cli import run_all_simulations
from eccrs.mesh import MeshNode, MeshRouter, select_strongest_node
from eccrs.policy import AccessDecision, CrisisAccessPolicy
from eccrs.qos import compute_qos_shares
from eccrs.verifier import AlertVerifier


def test_mesh_router_balances_and_tracks_drops():
    router = MeshRouter(
        [
            MeshNode("Node_A", capacity=5, current_users=4),
            MeshNode("Node_B", capacity=5, current_users=3),
        ]
    )
    result = router.simulate_burst(new_connections=5)
    assert result["Node_A"] == 1
    assert result["Node_B"] == 2
    assert result["Dropped"] == 2


def test_strongest_signal_selection():
    node, dbm = select_strongest_node({"Node_A": -60, "Node_B": -75, "Node_C": -85})
    assert node == "Node_A"
    assert dbm == -60.0


def test_alert_verifier_distinguishes_real_and_fake():
    verifier = AlertVerifier().fit()
    preds = verifier.predict(
        [
            "Flood warning issued, immediate rescue needed!",
            "Aliens and zombies attacking downtown!",
        ]
    )
    assert preds == ["REAL", "FAKE"]


def test_qos_shares_sum_to_100():
    shares = compute_qos_shares()
    assert abs(sum(shares.values()) - 100.0) < 0.05
    assert shares["Emergency Video"] > shares["Public Internet"]


def test_access_policy_decisions():
    policy = CrisisAccessPolicy()
    assert policy.check("govt-alerts.in") is AccessDecision.GRANTED
    assert policy.check("fake-news.com") is AccessDecision.DENIED
    assert policy.check("example.org") is AccessDecision.REVIEW


def test_cli_end_to_end_simulation():
    report = run_all_simulations(new_connections=20)
    assert report["strongest_signal_handoff"]["node"] == "Node_A"
    assert report["alert_verification"]["label"] == "REAL"
