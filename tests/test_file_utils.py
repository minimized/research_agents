"""Basic tests for file loading helpers."""

from pathlib import Path

from research_agent.file_utils import load_documents_as_text


def test_load_documents_as_text_reads_markdown(tmp_path: Path) -> None:
    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()
    (docs_dir / "note.md").write_text("hello world", encoding="utf-8")

    result = load_documents_as_text(docs_dir)
    assert "hello world" in result
    assert "note.md" in result
