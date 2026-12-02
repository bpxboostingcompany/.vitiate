# VITIATE

VITIATE is a modular, authorized platform for studying, developing and evaluating CS2 AI behavior in controlled private test environments.

> VITIATE does not inject into CS2 processes, bypass anti-cheat, access hidden game state, automate unauthorized progression or replace account controls. Integrations must use supported interfaces and telemetry sources.

## Status

This repository currently provides the tested foundation for:

- structured task and agent registries;
- a Master Agent with isolated QA approval;
- a safe client lifecycle state machine;
- Windows-first resource monitoring with an injectable fallback;
- JSON audit logging;
- a documented PostgreSQL and Docker infrastructure layout;
- a native .NET Windows integration project stub.

## Quick start

Requirements:

- Python 3.11+
- Optional Windows 10/11 host
- Docker, only for optional supporting infrastructure

```bash
python -m venv .venv
.venv\\Scripts\\activate
python -m pip install -e ".[dev]"
pytest
python -m vitiate.cli status
```

## Repository layout

- `src/vitiate/` — Python orchestration and domain logic
- `tests/` — unit and integration tests
- `windows/Vitiate.Windows/` — native .NET integration
- `infra/postgres/` — database schema
- `docs/` — architecture and operating documentation
- `docker-compose.yml` — optional supporting infrastructure

See [ARCHITECTURE.md](docs/ARCHITECTURE.md), [ROADMAP.md](docs/ROADMAP.md), [DEVELOPMENT.md](docs/DEVELOPMENT.md), [SECURITY.md](docs/SECURITY.md), and [TESTING.md](docs/TESTING.md).
