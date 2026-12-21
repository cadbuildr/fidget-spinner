"""Lightweight smoke tests for fidget-spinner."""

from __future__ import annotations

import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_template_metadata_exists() -> None:
    assert (ROOT / "pyproject.toml").is_file()
    assert (ROOT / ".cadbuildr" / "template.yaml").is_file()
    assert (ROOT / "preview.png").is_file()


def test_python_sources_parse() -> None:
    py_files = sorted((ROOT / "fidget").rglob("*.py")) + sorted((ROOT / "views").rglob("*.py"))
    assert py_files, "expected Python modules under fidget/ and views/"
    for path in py_files:
        ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
