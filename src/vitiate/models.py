from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any
from uuid import uuid4


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


class LifecycleState(str, Enum):
    STOPPED = "STOPPED"
    STARTING = "STARTING"
    READY = "READY"
    RUNNING = "RUNNING"
    PAUSING = "PAUSING"
    PAUSED = "PAUSED"
    RESUMING = "RESUMING"
    STOPPING = "STOPPING"
    ERROR = "ERROR"
    RECOVERING = "RECOVERING"


class TaskStatus(str, Enum):
    QUEUED = "QUEUED"
    ASSIGNED = "ASSIGNED"
    RUNNING = "RUNNING"
    PENDING_QA = "PENDING_QA"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"


@dataclass(frozen=True)
class Agent:
    name: str
    role: str


@dataclass
class Task:
    objective: str
    scope: str
    assigned_agent: str
    dependencies: tuple[str, ...] = ()
    deliverables: tuple[str, ...] = ()
    validation_criteria: tuple[str, ...] = ()
    task_id: str = field(default_factory=lambda: str(uuid4()))
    status: TaskStatus = TaskStatus.QUEUED
    test_results: dict[str, Any] = field(default_factory=dict)


@dataclass
class ResourceSnapshot:
    timestamp: str
    total_ram_bytes: int
    available_ram_bytes: int
    cpu_percent: float
    disk_total_bytes: int
    disk_free_bytes: int
    gpu_percent: float | None = None
    vram_used_bytes: int | None = None

    @property
    def memory_pressure(self) -> float:
        if not self.total_ram_bytes:
            return 1.0
        return 1.0 - self.available_ram_bytes / self.total_ram_bytes
