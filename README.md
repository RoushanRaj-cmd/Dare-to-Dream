# Dare-to-Dream — ECCRS (Emergency Crisis Communication & Response System)

[![CI](https://github.com/RoushanRaj-cmd/Dare-to-Dream/actions/workflows/ci.yml/badge.svg)](https://github.com/RoushanRaj-cmd/Dare-to-Dream/actions/workflows/ci.yml)
[![DRDO Dare to Dream 5.0](https://img.shields.io/badge/DRDO_Dare_to_Dream_5.0-All_India_Rank_2-1D4ED8)](https://github.com/RoushanRaj-cmd/Dare-to-Dream)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

System architecture, runnable Python network/AI verification simulations, SQL telemetry schema, and Grafana command dashboard for **ECCRS** — a resilient multi-layered crisis communication framework awarded **All India Rank 2** in the **DRDO Dare to Dream 5.0 Innovation Contest**.

---

## Problem Statement

Conventional cellular networks and commercial ISPs depend on centralized fiber backhaul and grid power, making them the first systems to fail during natural disasters, conflicts, or intentional blackouts. Simultaneously, unverified rumors overload scarce emergency channels and misdirect rescue resources.

ECCRS addresses both failure modes simultaneously:
1. **Resilient Multi-Hop Connectivity:** Combines portable mesh nodes, 5G microcells, Cell-on-Wheels (CoW), point-to-point microwave links, and domestic VSAT uplinks.
2. **Verified & Prioritized Traffic:** Filters misinformation before broadcast, enforces strict QoS bandwidth tiers for emergency video/audio/alerts, and restricts non-essential domains during crisis blackouts.

---

## System Architecture

```mermaid
---
config:
  flowchart:
    htmlLabels: false
    padding: 18
---
flowchart TB
    DEV["1. Field Devices\nCitizens & Responders"] --> MESH["2. Portable Mesh &\n5G Microcells"]
    MESH -->|"Handoff & Balancing"| BACKHAUL["3. Resilient Backhaul\nMicrowave / CoW / VSAT"]
    BACKHAUL --> AI["4. AI Alert Verifier\nReal vs. Hoax Filter"]
    AI --> QOS["5. Priority QoS\nVideo 42% / Audio 32%"]
    QOS --> POL["6. Access Policy\nAllowlist / Denylist"]
    POL --> GRAF["7. SQL Telemetry &\nGrafana Dashboard"]
```

---

## Subsystem Details (`src/eccrs/`)

| Module | Class / Functions | Simulation Logic |
|---|---|---|
| `src/eccrs/mesh.py` | `MeshNode`, `MeshRouter`, `select_strongest_node` | Models portable relay capacity limits, balances burst user connections (`least_loaded` with signal tie-breaker or `first_fit`), tracks dropped connections under saturation, and selects optimal relay nodes by highest received signal strength (dBm). |
| `src/eccrs/verifier.py` | `AlertVerifier` | Trains a `CountVectorizer` + `MultinomialNB` pipeline distinguishing genuine emergency alerts (`REAL`) from fabricated panic/hoax messages (`FAKE`). |
| `src/eccrs/qos.py` | `compute_qos_shares` | Partitions scarce emergency link capacity across 4 strict priority tiers: Emergency Video (`42.11%`), Emergency Audio (`31.58%`), Emergency Text Alerts (`15.79%`), and Public Internet (`10.53%`). |
| `src/eccrs/policy.py` | `CrisisAccessPolicy`, `AccessDecision` | Enforces crisis-mode domain routing returning `GRANTED` for official disaster-relief domains, `DENIED` for known disinformation/restricted domains, and `REVIEW` for unclassified hosts. |
| `src/eccrs/cli.py` | `run_all_simulations`, `main` | Runs every subsystem end-to-end and outputs a structured JSON telemetry summary. |

---

## Project Structure

```text
.
├── src/eccrs/
│   ├── mesh.py              # Mesh load-balancing router & dBm signal handoff
│   ├── verifier.py          # Alert authenticity classifier
│   ├── qos.py               # Emergency bandwidth priority partitioning
│   ├── policy.py            # Crisis-mode domain access control policy
│   └── cli.py               # Runnable end-to-end simulation CLI (`eccrs-sim`)
├── notebooks/
│   └── simulations.ipynb    # Original exploratory simulation notebook
├── monitoring/
│   ├── grafana/             # Importable Grafana dashboard JSON
│   └── datasets/            # Alert, device-connection, and network-usage datasets
├── sql/
│   └── dashboard.sql        # Relational telemetry schema & queries
├── docs/architecture/       # System diagrams & PlantUML source files
├── tests/                   # Unit & end-to-end simulation tests
├── Dockerfile
└── docker-compose.yml
```

## Quickstart

### Local

```bash
pip install -e .
eccrs-sim --connections 30
```

### Docker & Grafana Command Dashboard

```bash
# Run the simulation CLI inside Docker
docker compose run --rm eccrs-sim --connections 30

# Start Grafana at http://localhost:3000 and import monitoring/grafana/grafana_dashboard.json
docker compose up grafana
```

## Testing & Linting

```bash
ruff check src tests
pytest -v
```
