"""Workflow assembly and execution helpers."""

from __future__ import annotations

from research_agent.nodes import proof_reader_node, researcher_node, writer_node
from research_agent.state import AgentState


def run_workflow(topic: str, local_context: str) -> AgentState:
    """Run the three-step workflow.

    This version intentionally keeps the runtime simple.
    It mirrors a LangGraph-style pipeline but can run even without LangGraph.
    You can later replace this with a compiled StateGraph if needed.
    """
    state: AgentState = {
        "topic": topic,
        "local_context": local_context,
        "research_notes": "",
        "review_notes": "",
        "final_answer": "",
    }
    state = researcher_node(state)
    state = proof_reader_node(state)
    state = writer_node(state)
    return state
