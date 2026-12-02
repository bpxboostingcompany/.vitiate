from __future__ import annotations

from dataclasses import dataclass

from .models import LifecycleState, utc_now


@dataclass(frozen=True)
class LifecycleEvent:
    instance_id: str
    state: LifecycleState
    timestamp: str
    detail: str = ""


class ClientManager:
    """A safe lifecycle controller. It has no CS2 launch or control assumptions."""

    ALLOWED_TRANSITIONS = {
        LifecycleState.STOPPED: {LifecycleState.STARTING},
        LifecycleState.STARTING: {LifecycleState.READY, LifecycleState.ERROR},
        LifecycleState.READY: {LifecycleState.RUNNING, LifecycleState.STOPPING},
        LifecycleState.RUNNING: {LifecycleState.PAUSING, LifecycleState.STOPPING, LifecycleState.ERROR},
        LifecycleState.PAUSING: {LifecycleState.PAUSED, LifecycleState.ERROR},
        LifecycleState.PAUSED: {LifecycleState.RESUMING, LifecycleState.STOPPING},
        LifecycleState.RESUMING: {LifecycleState.RUNNING, LifecycleState.ERROR},
        LifecycleState.STOPPING: {LifecycleState.STOPPED, LifecycleState.ERROR},
        LifecycleState.ERROR: {LifecycleState.RECOVERING, LifecycleState.STOPPING},
        LifecycleState.RECOVERING: {LifecycleState.STARTING, LifecycleState.STOPPED, LifecycleState.ERROR},
    }

    def __init__(self) -> None:
        self.states: dict[str, LifecycleState] = {}
        self.events: list[LifecycleEvent] = []

    def register(self, instance_id: str) -> None:
        if instance_id in self.states:
            raise ValueError("instance already registered")
        self.states[instance_id] = LifecycleState.STOPPED

    def transition(self, instance_id: str, state: LifecycleState, detail: str = "") -> None:
        if instance_id not in self.states:
            raise KeyError(instance_id)
        old = self.states[instance_id]
        if state not in self.ALLOWED_TRANSITIONS[old]:
            raise ValueError(f"invalid transition: {old.value} -> {state.value}")
        self.states[instance_id] = state
        self.events.append(LifecycleEvent(instance_id, state, utc_now(), detail))

    def status(self, instance_id: str) -> LifecycleState:
        return self.states[instance_id]
