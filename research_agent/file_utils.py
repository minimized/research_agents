"""Utilities for loading local files into plain text context."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

from research_agent.config import DEFAULT_LOCAL_CONTEXT_LIMIT


SUPPORTED_EXTENSIONS = {".md", ".txt", ".pdf"}


def _read_pdf(path: Path) -> str:
    """Read text from a PDF file.

    Returns a short placeholder when PDF support is unavailable.
    """
    try:
        from pypdf import PdfReader
    except ImportError:
        return f"[PDF reader not installed. Could not parse: {path.name}]"

    try:
        reader = PdfReader(str(path))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    except Exception as exc:  # pragma: no cover
        return f"[Failed to parse PDF {path.name}: {exc}]"


def _read_text_file(path: Path) -> str:
    """Read a UTF-8 text file with fallback handling."""
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(encoding="latin-1")


def _iter_supported_files(folder: Path) -> Iterable[Path]:
    """Yield supported files from a folder recursively."""
    for path in sorted(folder.rglob("*")):
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS:
            yield path


def load_documents_as_text(folder: Path, limit: int = DEFAULT_LOCAL_CONTEXT_LIMIT) -> str:
    """Load supported documents from a folder and combine them into one text block."""
    if not folder.exists():
        return f"[Docs folder not found: {folder}]"

    chunks: list[str] = []
    for path in _iter_supported_files(folder):
        if path.suffix.lower() == ".pdf":
            content = _read_pdf(path)
        else:
            content = _read_text_file(path)
        chunks.append(f"\n\n# Source: {path.name}\n{content}")

    combined = "".join(chunks).strip()
    if not combined:
        return "[No supported local documents were found.]"
    return combined[:limit]
