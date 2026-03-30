"""Factories for optional LLM and web search tools."""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Optional

from dotenv import load_dotenv

from research_agent.config import (
    DEFAULT_GEMINI_MODEL,
    DEFAULT_MAX_WEB_RESULTS,
    DEFAULT_TEMPERATURE,
)

load_dotenv()


@dataclass
class AvailableTools:
    """Container for optional external tools."""

    llm: object | None
    web_search: object | None


def build_tools() -> AvailableTools:
    """Create optional LLM and web search tool instances.

    The function degrades gracefully if dependencies or API keys are missing.
    """
    llm = _build_llm()
    web_search = _build_web_search()
    return AvailableTools(llm=llm, web_search=web_search)


def _build_llm() -> Optional[object]:
    google_api_key = os.getenv("GOOGLE_API_KEY")
    if not google_api_key:
        return None

    try:
        from langchain_google_genai import ChatGoogleGenerativeAI
    except ImportError:
        return None

    return ChatGoogleGenerativeAI(
        model=DEFAULT_GEMINI_MODEL,
        temperature=DEFAULT_TEMPERATURE,
        google_api_key=google_api_key,
    )


def _build_web_search() -> Optional[object]:
    tavily_api_key = os.getenv("TAVILY_API_KEY")
    if not tavily_api_key:
        return None

    try:
        from langchain_community.tools.tavily_search import TavilySearchResults
    except ImportError:
        return None

    return TavilySearchResults(max_results=DEFAULT_MAX_WEB_RESULTS, tavily_api_key=tavily_api_key)
