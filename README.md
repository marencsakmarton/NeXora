# NeXora – Network Monitoring and Diagnostics System

> Status: **Planning phase** – the project plan, documentation and folder structure are complete. Code development starts in Week 1 (see `docs/13_START_GUIDE.md`).

NeXora is a Python-based network monitoring and diagnostics application for small home or office networks. It discovers devices on an explicitly configured, authorized local network, measures reachability and network performance, detects anomalies, logs events, stores results in SQLite, and shows everything in a web dashboard.

The application is designed to be modular, testable and easy to extend. It is a portfolio project for junior IT / network engineer positions.

## Planned features

| Feature | Description |
|---|---|
| Device discovery | Find hosts in a configured subnet, collect IP, MAC and hostname. |
| Reachability checks | Ping-based online/offline checks with RTT and packet loss. |
| Port checks | Limited TCP port checks on selected, authorized devices only. |
| DNS diagnostics | Resolve domains, measure response time, detect DNS errors. |
| Continuous monitoring | Periodic measurements stored over time for statistics. |
| Topology view | Show known and assumed links between devices. |
| Alerts | Offline devices, high latency, unknown devices, DNS errors. |
| Web dashboard | Responsive dashboard with devices, stats, alerts and topology. |
| Reports | Daily/weekly reports with CSV and PDF export. |

## Planned architecture (high level)

```mermaid
flowchart LR
    CFG[config/config.yaml] --> MON[Monitor service]
    MON --> DISC[Discovery]
    MON --> DIAG[Diagnostics]
    MON --> DB[(SQLite)]
    DIAG --> DB
    DISC --> DB
    DB --> API[FastAPI REST API]
    API --> WEB[Web dashboard]
    DB --> REP[Report generator]
    REP --> OUT[CSV / PDF reports]
    ALERT[Alert engine] --> DB
    MON --> ALERT
```

## Technology stack

- **Python 3.12+** – main language
- **SQLite** (standard library `sqlite3`) – storage
- **FastAPI + Uvicorn** – REST API and web backend
- **HTML / CSS / JavaScript** (vanilla, no framework) – dashboard
- **Pytest** – automated tests
- **PyYAML** – configuration
- **dnspython** – DNS diagnostics
- **reportlab + matplotlib** – PDF reports and charts
- **Git + GitHub** – version control

Detailed reasoning for every choice: `docs/00_FEASIBILITY_AND_TECH_STACK.md`.

## Repository structure

```text
NeXora/
├── README.md              # English portfolio README (this file)
├── LICENSE                # License (to be added before publishing)
├── .gitignore             # Keeps secrets, DB, logs and reports out of Git
├── docs/                  # Project documentation (Hungarian)
├── src/nexora/            # Python source code (package)
│   ├── discovery/         # Device discovery (IP, ARP, ICMP, hostname)
│   ├── diagnostics/       # Ping, latency, DNS, port checks
│   ├── monitoring/        # Periodic checks, scheduler, data collection
│   ├── alerts/            # Thresholds, rules, alert generation
│   ├── storage/           # SQLite access layer, schema, migrations
│   ├── topology/          # Topology model and link inference
│   ├── reports/           # Daily/weekly reports, CSV/PDF export
│   └── web/               # FastAPI app, REST API, static files, templates
├── tests/                 # Pytest unit and integration tests
├── config/                # config.example.yaml (real config is gitignored)
├── scripts/               # Helper shell/Python scripts
├── reports/               # Generated reports (gitignored)
├── logs/                  # Log files (gitignored)
└── data/                  # SQLite database (gitignored)
```

## Installation (planned, from Week 1)

```bash
git clone https://github.com/<your-username>/NeXora.git
cd NeXora
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp config/config.example.yaml config/config.yaml
```

Usage examples and screenshots will be added as the project reaches each milestone.

## Documentation

All planning documents are in the `docs/` folder (Hungarian). Start here:

- `docs/13_START_GUIDE.md` – how to start, first week, first session
- `docs/00_FEASIBILITY_AND_TECH_STACK.md` – feasibility and technology decisions
- `docs/01_PROJECT_CHARTER.md` – charter, scope, success criteria
- `docs/02_ROADMAP.md` – detailed 8-week roadmap
- `docs/03_TASKS.md` – task list with status tracking
- `docs/04_REQUIREMENTS.md` – functional, non-functional and security requirements
- `docs/05_ARCHITECTURE.md` – system architecture and modules
- `docs/06_DATABASE.md` – database design
- `docs/07_TEST_PLAN.md` – test strategy and test cases
- `docs/08_DEVELOPMENT_GUIDE.md` – Arch Linux dev environment setup
- `docs/09_CHANGELOG.md` – version history
- `docs/10_PROGRESS.md` – current project status
- `docs/11_NETWORK_TESTING.md` – safe test lab and test scenarios
- `docs/12_USER_MANUAL.md` – user manual
- `docs/14_GITHUB_GUIDE.md` – step-by-step Git and GitHub tutorial

## Safety and legal note

NeXora scans and sends network traffic only to networks that the user owns or has explicit permission to test. Target ranges must be configured explicitly. There is no automatic, unlimited scanning.

## License

To be added before publishing the repository (planned: MIT).
