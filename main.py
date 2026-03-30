"""Command-line entry point for the research agent project."""

from __future__ import annotations

import argparse
from pathlib import Path

from research_agent.file_utils import load_documents_as_text
from research_agent.workflow import run_workflow


def build_parser() -> argparse.ArgumentParser:
    """Create the command-line argument parser."""
    parser = argparse.ArgumentParser(
        description="Run the modular research agent on a topic using local docs and web search."
    )
    parser.add_argument(
        "-t",
        "--topic",
        required=True,
        help="Research topic or question.",
    )
    parser.add_argument(
        "-d",
        "--docs-dir",
        default="docs",
        help="Folder with local source files (.md, .txt, .pdf). Default: docs",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="research_output",
        help="Output file name without extension. Default: research_output",
    )
    return parser


def main() -> None:
    """Run the CLI application."""
    parser = build_parser()
    args = parser.parse_args()

    docs_dir = Path(args.docs_dir)
    local_context = load_documents_as_text(docs_dir)
    result = run_workflow(topic=args.topic, local_context=local_context)

    output_base = Path(args.output)
    final_path = output_base.with_suffix(".md")
    debug_path = output_base.with_name(f"{output_base.name}_debug").with_suffix(".md")

    final_path.write_text(result["final_answer"], encoding="utf-8")
    debug_lines = [
        "# Debug Output",
        "",
        f"## Topic\n{args.topic}",
        "",
        f"## Research Notes\n{result['research_notes']}",
        "",
        f"## Review Notes\n{result['review_notes']}",
        "",
    ]
    debug_path.write_text("\n".join(debug_lines), encoding="utf-8")

    print(f"Saved final answer to: {final_path}")
    print(f"Saved debug output to: {debug_path}")


if __name__ == "__main__":
    main()
