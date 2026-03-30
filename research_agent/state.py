"""State objects used across the workflow."""

from __future__ import annotations

from typing import TypedDict


class AgentState(TypedDict):
    """Shared data passed between workflow steps."""

    topic: str
    local_context: str
    research_notes: str
    review_notes: str
    final_answer: str
