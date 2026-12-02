from vitiate.models import LifecycleState, Task, TaskStatus
from vitiate.registry import AgentRegistry
from vitiate.task_queue import TaskQueue


def test_task_queue_dependencies() -> None:
    registry = AgentRegistry()
    queue = TaskQueue()
    base = Task("base", "foundation", "coding")
    dependent = Task("dependent", "foundation", "coding", dependencies=(base.task_id,))
    base_id = queue.submit(base)
    assert queue.next_task().task_id == base_id

    dependent_id = queue.submit(dependent)
    base.status = TaskStatus.APPROVED
    try:
        assert queue.next_task().task_id == dependent_id
    except StopIteration:
        raise AssertionError("approved dependency was not released")


def test_lifecycle_transitions() -> None:
    from vitiate.client_manager import ClientManager

    manager = ClientManager()
    manager.register("cs2-001")
    manager.transition("cs2-001", LifecycleState.STARTING)
    manager.transition("cs2-001", LifecycleState.READY)
    manager.transition("cs2-001", LifecycleState.RUNNING)
    assert manager.status("cs2-001") == LifecycleState.RUNNING


def test_resource_admission_is_conservative() -> None:
    from vitiate.models import ResourceSnapshot, utc_now
    from vitiate.resource_monitor import ResourceScheduler

    class Provider:
        def snapshot(self):
            return ResourceSnapshot(utc_now(), 16 * 1024**3, 1 * 1024**3, 95.0, 500 * 1024**3, 10 * 1024**3)

    allowed, reason = ResourceScheduler(Provider()).can_admit(8 * 1024**3)
    assert not allowed
    assert "CPU" in reason or "RAM" in reason
