#!/usr/bin/env python3
"""Validate notebook structure and reject archived unsafe API patterns."""
from __future__ import annotations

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
    re.compile(r"openai\\.ChatCompletion"),
    re.compile(r"openai\\.api_key"),
    re.compile(r"YOUR_OPENAI_API_KEY"),
)
HARDCODED_SECRET = re.compile(
    r"""(?i)(?:api[_-]?key|client[_-]?secret|password)\\s*=\\s*['"][^'"]{12,}['"]"""
)

def main() -> int:
    failures: list[str] = []
    notebooks = sorted(ROOT.rglob("*.ipynb"))
    if not notebooks:
        failures.append("No notebooks found.")
    for path in notebooks:
        try:
            notebook = nbformat.read(path, as_version=4)
            nbformat.validate(notebook)
        except Exception as exc:
            failures.append(f"{path.relative_to(ROOT)}: invalid notebook: {exc}")
            continue

        code_cells = [cell for cell in notebook.cells if cell.cell_type == "code"]
        if path.name in ARCHIVED:
            first_code = next((cell for cell in notebook.cells if cell.cell_type == "code"), None)
            if first_code is None or "ARCHIVED NOTEBOOK" not in first_code.source:
                failures.append(f"{path.relative_to(ROOT)}: archived notebook is missing its fail-closed guard.")

        for index, cell in enumerate(code_cells):
            source = cell.source
            if cell.execution_count is not None or cell.outputs:
                failures.append(f"{path.relative_to(ROOT)} cell {index}: stale outputs/execution count must be cleared.")
            for pattern in LEGACY_PATTERNS:
                if pattern.search(source):
                    failures.append(f"{path.relative_to(ROOT)} cell {index}: legacy OpenAI API/key pattern remains.")
            if HARDCODED_SECRET.search(source):
                failures.append(f"{path.relative_to(ROOT)} cell {index}: possible hardcoded secret.")
    if failures:
        print("\\n".join(failures), file=sys.stderr)
        return 1
    print(f"Validated {len(notebooks)} notebook files; no stale outputs or legacy key patterns.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
