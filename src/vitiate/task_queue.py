from __future__ import annotations

from collections import deque

from .models import Task, TaskStatus


class TaskQueue:
    def __init__(self) -> None:
        self._tasks: dict[str, Task] = {}
        self._queued: deque[str] = deque()

    def submit(self, task: Task) -> str:
        self._tasks[task.task_id] = task
        self._queued.append(task.task_id)
        return task.task_id

    def next_task(self) -> Task:
        while self._queued:
            task_id = self._queued.popleft()
            task = self._tasks[task_id]
            if all(self._tasks[d].status == TaskStatus.APPROVED for d in task.dependencies):
                task.status = TaskStatus.ASSIGNED
                return task
        raise StopIteration

    def get(self, task_id: str) -> Task:
        return self._tasks[task_id]

    def record_test_result(self, task_id: str, qa_agent: str, result: dict) -> None:
        if qa_agent.lower() not in {"qa", "qa and testing agent", "qa-and-testing"}:
            raise PermissionError("only the independent QA agent may approve test results")
        task = self.get(task_id)
        task.test_results = dict(result)
        task.status = TaskStatus.PENDING_QA
