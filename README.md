# Dare-to-Dream — ECCRS (Emergency Crisis Communication & Response System)

[![CI](https://github.com/RoushanRaj-cmd/Dare-to-Dream/actions/workflows/ci.yml/badge.svg)](https://github.com/RoushanRaj-cmd/Dare-to-Dream/actions/workflows/ci.yml)
[![DRDO Dare to Dream 5.0](https://img.shields.io/badge/DRDO_Dare_to_Dream_5.0-All_India_Rank_2-1D4ED8)](https://github.com/RoushanRaj-cmd/Dare-to-Dream)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Architecture specification, network/AI verification simulations, SQL telemetry schema, and Grafana dashboard for **ECCRS** — a multi-layered emergency communication and alert-verification framework awarded **All India Rank 2** in the **DRDO Dare to Dream 5.0 Innovation Contest**.

## Problem

Conventional telecom and ISP infrastructure fails first during natural disasters, conflicts, and network blackouts — leaving rescue agencies and citizens unable to coordinate while rumors spread unverified. ECCRS models a self-contained fallback stack combining portable mesh nodes, Cell-on-Wheels (CoW) / 5G microcells, microwave relays, and Indian VSAT uplinks with automated misinformation filtering and strict QoS prioritization.

## System Architecture

```mermaid
flowchart TB
    subgraph Field["Field & Citizen Layer"]
        DEV["Citizen & Responder Devices"]
        MESH["Portable Mesh & 5G Microcells\n(dBm Signal Handoff + Load Balancing)"]
    end

    subgraph Backhaul["Resilient Backhaul"]
        MW["Microwave Relays & Cell-on-Wheels"]
        VSAT["Domestic VSAT Satellite Uplink"]
    end

    subgraph Control["Verification, QoS & Command"]
        AI["AI Alert Verification\n(Text / Media Authenticity Filter)"]
        QOS["Priority QoS Engine\nVideo 42% · Audio 32% · Alerts 16% · Public 10%"]
        POL["Crisis Domain Access Policy\n(Allowlist / Denylist)"]
        GRAF["SQL Telemetry & Grafana Command Dashboard"]
    end

    DEV --> MESH --> MW --> VSAT --> AI
    AI --> QOS --> POL --> GRAF
```

## Project Structure

```text
.
├── src/eccrs/
│   ├── mesh.py              # Mesh load-balancing router & dBm signal handoff
│   ├── verifier.py          # Alert authenticity classifier (real vs. misinformation)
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
├── docs/architecture/       # System architecture & PlantUML diagrams
├── tests/                   # Unit & end-to-end simulation tests
├── Dockerfile
└── docker-compose.yml
```

## Quickstart

### Run Simulations Locally

```bash
pip install -e .
eccrs-sim --connections 30
```

### Run via Docker & Launch Grafana

```bash
# Execute simulation report
docker compose run --rm eccrs-sim --connections 30

# Start Grafana (http://localhost:3000) and import monitoring/grafana/grafana_dashboard.json
docker compose up grafana
```

## Testing & Linting

```bash
ruff check src tests
pytest -v
```
