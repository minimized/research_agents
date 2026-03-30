"""Workflow node functions for research, review, and writing."""

from __future__ import annotations

from textwrap import shorten

from research_agent.config import DEFAULT_FINAL_LANGUAGE, DEFAULT_SEARCH_QUERY_LIMIT
from research_agent.llm_tools import build_tools
from research_agent.state import AgentState


def researcher_node(state: AgentState) -> AgentState:
    """Gather notes from local context and optional web search."""
    tools = build_tools()
    topic = state["topic"]
    local_context = state["local_context"]

    web_notes = _run_web_search(tools.web_search, topic)

    if tools.llm is None:
        research_notes = (
            f"Topic: {topic}\n\n"
            f"Local context summary:\n{shorten(local_context, width=3000, placeholder='...')}\n\n"
            f"Web notes:\n{web_notes}\n\n"
            "LLM was not available, so this is a fallback research summary."
        )
    else:
        prompt = f"""
You are a research analyst.

Task:
Create structured research notes for the topic below.
Use the local context when useful.
Use the web notes when available.
Do not write the final polished answer yet.

Topic:
{topic}

Local context:
{local_context}

Web notes:
{web_notes}
""".strip()
        research_notes = tools.llm.invoke(prompt).content

    state["research_notes"] = research_notes
    return state


def proof_reader_node(state: AgentState) -> AgentState:
    """Review the research notes and list gaps or corrections."""
    tools = build_tools()

    if tools.llm is None:
        review_notes = (
            "Fallback review: verify claims, dates, and sources manually. "
            "Check whether the answer is balanced and directly addresses the topic."
        )
    else:
        prompt = f"""
You are a critical proof-reader.
Review the research notes below.
Identify weak points, possible inaccuracies, missing angles, or places that need clarification.
Return concise review notes.

Research notes:
{state['research_notes']}
""".strip()
        review_notes = tools.llm.invoke(prompt).content

    state["review_notes"] = review_notes
    return state


def writer_node(state: AgentState) -> AgentState:
    """Write the final answer in the configured language."""
    tools = build_tools()

    if tools.llm is None:
        final_answer = (
            f"# Research Result\n\n"
            f"## Topic\n{state['topic']}\n\n"
            f"## Research Notes\n{state['research_notes']}\n\n"
            f"## Review Notes\n{state['review_notes']}\n"
        )
    else:
        prompt = f"""
You are a final report writer.
Write a clear, structured answer in {DEFAULT_FINAL_LANGUAGE}.
Use the research notes and review notes below.
Keep it readable and practical.

Topic:
{state['topic']}

Research notes:
{state['research_notes']}

Review notes:
{state['review_notes']}
""".strip()
        final_answer = tools.llm.invoke(prompt).content

    state["final_answer"] = final_answer
    return state


def _run_web_search(web_search: object | None, topic: str) -> str:
    """Run a short web search query when the tool is available."""
    if web_search is None:
        return "[Web search unavailable: missing API key or dependency.]"

    query = topic[:DEFAULT_SEARCH_QUERY_LIMIT]
    try:
        result = web_search.invoke(query)
        return str(result)
    except Exception as exc:  # pragma: no cover
        return f"[Web search failed: {exc}]"
