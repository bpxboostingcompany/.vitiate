from __future__ import annotations

from .master_agent import AuditLogger, MasterAgent
from .models import Agent
from .registry import AgentRegistry
from .task_queue import TaskQueue


def default_registry() -> AgentRegistry:
    registry = AgentRegistry()
    for name, role in (
        ("architecture", "Architecture Agent"),
        ("coding", "Coding Agent"),
        ("qa", "QA and Testing Agent"),
        ("cs2", "CS2 Integration Agent"),
        ("infrastructure", "Infrastructure Agent"),
        ("ml", "ML Training Agent"),
        ("data", "Data Analysis Agent"),
        ("security", "Security Agent"),
        ("performance", "Performance Evaluation Agent"),
    ):
        registry.register(Agent(name=name, role=role))
    return registry


def build_master(audit_path: str = "data/audit.jsonl") -> MasterAgent:
    return MasterAgent(default_registry(), TaskQueue(), AuditLogger(audit_path))
