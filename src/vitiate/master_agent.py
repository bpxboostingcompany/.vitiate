from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .models import TaskStatus, utc_now
from .registry import AgentRegistry
from .task_queue import TaskQueue


class AuditLogger:
    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def append(self, event: str, **details: Any) -> None:
        record = {"timestamp": utc_now(), "event": event, **details}
        with self.path.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(record, sort_keys=True) + "\n")


class MasterAgent:
    def __init__(
        self,
        registry: AgentRegistry,
        queue: TaskQueue,
        audit: AuditLogger,
    ) -> None:
        self.registry = registry
        self.queue = queue
        self.audit = audit

    def submit_task(self, task) -> str:
        self.registry.get(task.assigned_agent)
        task_id = self.queue.submit(task)
        self.audit.append("task_submitted", task_id=task_id, agent=task.assigned_agent)
        return task_id

    def approve(self, task_id: str, qa_agent: str) -> None:
        self.registry.get(qa_agent)
        if qa_agent.lower() not in {"qa", "qa and testing agent", "qa-and-testing"}:
            raise PermissionError("the Master Agent may not use its own agent identity for QA")
        task = self.queue.get(task_id)
        if task.status != TaskStatus.PENDING_QA:
            raise ValueError("task must have pending QA test results")
        if not task.test_results.get("passed", False):
            task.status = TaskStatus.REJECTED
            self.audit.append("task_rejected", task_id=task_id, qa_agent=qa_agent)
            return
        task.status = TaskStatus.APPROVED
        self.audit.append("task_approved", task_id=task_id, qa_agent=qa_agent)
