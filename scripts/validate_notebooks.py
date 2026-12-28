#!/usr/bin/env python3
"""Validate notebook structure, execution hygiene, syntax, and credential safety."""
from __future__ import annotations

import ast
import re
import sys
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parents[1]
ARCHIVED = {
    "Ms_Strange_Sentinel_Spell_Checkpoint1 (1).ipynb",
    "ms-strange-openai-to-z-challenge.ipynb",
    "ms_strange_geospatial_anomaly_quest (1).ipynb",
}
LEGACY_PATTERNS = (
    re.compile(r"openai\.ChatCompletion"),
    re.compile(r"openai\.api_key"),
    re.compile(r"YOUR_OPENAI_API_KEY"),
)
HARDCODED_SECRET = re.compile(
    r"""(?i)(?:api[_-]?key|client[_-]?secret|password|access[_-]?token|private[_-]?key)\s*[:=]\s*['"][^'"]{12,}['"]"""
)
BEARER_TOKEN = re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._~+/=-]{20,}")
SHELL_CELL_MAGICS = ("%%bash", "%%sh", "%%script", "%%html", "%%javascript", "%%perl", "%%ruby")


def python_source(source: str) -> str | None:
    lines = source.splitlines()
    if lines and lines[0].lstrip().startswith(SHELL_CELL_MAGICS):
        return None
    return "\n".join(
        line for line in lines
        if not line.lstrip().startswith(("!", "%", "%%"))
    )


def main() -> int:
    failures: list[str] = []
    notebooks = sorted(p for p in ROOT.rglob("*.ipynb") if not p.is_symlink())
    if not notebooks:
        failures.append("No notebooks found.")
    for path in notebooks:
        relative = path.relative_to(ROOT).as_posix()
        try:
            notebook = nbformat.read(path, as_version=4)
            nbformat.validate(notebook)
        except Exception as exc:
            failures.append(f"{relative}: invalid notebook: {type(exc).__name__}: {exc}")
            continue

        code_cells = [cell for cell in notebook.cells if cell.cell_type == "code"]
        if path.name in ARCHIVED:
            first_code = next((cell for cell in notebook.cells if cell.cell_type == "code"), None)
            if first_code is None or "ARCHIVED NOTEBOOK" not in first_code.source:
                failures.append(f"{relative}: archived notebook is missing its fail-closed guard.")

        for index, cell in enumerate(notebook.cells):
            source = cell.source if isinstance(cell.source, str) else "".join(cell.source)
            if HARDCODED_SECRET.search(source) or BEARER_TOKEN.search(source):
                failures.append(f"{relative} cell {index}: possible embedded credential; use managed secrets.")
            for pattern in LEGACY_PATTERNS:
                if pattern.search(source):
                    failures.append(f"{relative} cell {index}: legacy OpenAI API/key pattern remains.")
            if cell.cell_type != "code":
                continue
            if cell.execution_count is not None or cell.outputs:
                failures.append(f"{relative} code cell {index}: stale outputs/execution count must be cleared.")
            parsed = python_source(source)
            if parsed is not None and parsed.strip():
                try:
                    ast.parse(parsed, filename=f"{relative}:cell-{index}")
                except SyntaxError as exc:
                    failures.append(f"{relative} code cell {index}: Python syntax error at line {exc.lineno}: {exc.msg}")
    if failures:
        print("\n".join(failures), file=sys.stderr)
        return 1
    print(f"Validated {len(notebooks)} notebook files: JSON/schema, archive guards, outputs, secrets, and parseable Python cells.")
    print("Execution, external data provenance, CRS truth, model quality, licensing, and scientific validity: NOT EVALUATED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
