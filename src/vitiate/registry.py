from __future__ import annotations

from collections.abc import Iterable

from .models import Agent


class AgentRegistry:
    def __init__(self, agents: Iterable[Agent] | None = None) -> None:
        self._agents = {agent.name: agent for agent in (agents or ())}

    def register(self, agent: Agent) -> None:
        if not agent.name.strip():
            raise ValueError("agent name must not be empty")
        self._agents[agent.name] = agent

    def get(self, name: str) -> Agent:
        try:
            return self._agents[name]
        except KeyError as exc:
            raise KeyError(f"unknown agent: {name}") from exc

    def names(self) -> tuple[str, ...]:
        return tuple(sorted(self._agents))
