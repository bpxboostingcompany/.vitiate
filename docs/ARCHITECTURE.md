# Architecture

## Boundaries

- **Python** owns orchestration, agents, data pipelines, training and policy evaluation.
- **C#/.NET** owns native Windows process inspection and system integration where those APIs are unavailable or unsafe in Python.
- **PostgreSQL** is the durable relational registry.
- **Parquet** is the append-oriented telemetry layer.
- **Redis** is an optional queue/cache service, not a source of truth.
- **Docker** and Proxmox are optional infrastructure backends.

## Core flow

1. Master Agent submits a scoped task.
2. The registry validates the assigned specialist agent.
3. The queue applies dependency rules.
4. The specialist produces a deliverable and test evidence.
5. An independent QA identity reviews evidence.
6. The Master Agent promotes only passing work.

## Safety model

- No memory injection or undocumented process manipulation.
- No hidden enemy-state collection.
- No client launches before hardware admission checks.
- No account credential storage in application logs or prompts.
- CS2 integration adapters remain explicit and require validation against the actual installed client.
