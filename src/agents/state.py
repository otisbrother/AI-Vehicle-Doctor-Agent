"""Shared state contract for the future diagnostic agent graph."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class AgentState:
    """Minimal state shape documented during repository setup."""

    session_id: str
    user_input: str
    vehicle_data: dict[str, Any] = field(default_factory=dict)
    retrieved_documents: list[str] = field(default_factory=list)
    missing_information: list[str] = field(default_factory=list)
    cause_hypotheses: list[str] = field(default_factory=list)
    risk_level: str | None = None
    recommended_action: str | None = None
    booking_required: bool = False
    response: str | None = None
