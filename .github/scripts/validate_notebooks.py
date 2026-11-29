#!/usr/bin/env python3
"""Validate Jupyter notebook structure and GitHub Actions YAML files.

This check is deliberately non-executing: it does not run data processing,
model fitting, hyperparameter search, or cross-validation.
"""

from __future__ import annotations

import sys
from pathlib import Path

import nbformat
import yaml

ROOT = Path(__file__).resolve().parents[2]
IGNORED_PARTS = {
    ".git",
    ".venv",
    "venv",
    "env",
    "node_modules",
    ".ipynb_checkpoints",
    "executed_notebooks",
}


def iter_notebooks(root: Path):
    for path in sorted(root.rglob("*.ipynb")):
        relative_parts = set(path.relative_to(root).parts)
        if relative_parts & IGNORED_PARTS:
            continue
        yield path


def validate_notebooks(root: Path) -> list[str]:
    errors: list[str] = []
    notebooks = list(iter_notebooks(root))

    if not notebooks:
        errors.append("No .ipynb files were found in the repository.")
        return errors

    for path in notebooks:
        relative = path.relative_to(root)
        try:
            notebook = nbformat.read(path, as_version=4)
            nbformat.validate(notebook)
            if not notebook.cells:
                raise ValueError("notebook contains no cells")

            for index, cell in enumerate(notebook.cells, start=1):
                if cell.cell_type not in {"markdown", "code", "raw"}:
                    raise ValueError(
                        f"cell {index} has unsupported type {cell.cell_type!r}"
                    )
                if not isinstance(cell.source, str):
                    raise ValueError(f"cell {index} source is not text")

            print(f"[OK] {relative} ({len(notebook.cells)} cells)")
        except Exception as exc:  # report all invalid notebooks in one run
            errors.append(f"{relative}: {type(exc).__name__}: {exc}")

    print(f"Validated {len(notebooks)} notebook(s).")
    return errors


def validate_workflows(root: Path) -> list[str]:
    errors: list[str] = []
    workflow_dir = root / ".github" / "workflows"

    if not workflow_dir.exists():
        return [".github/workflows directory is missing."]

    workflow_files = sorted(
        path for path in workflow_dir.iterdir()
        if path.is_file() and path.suffix.lower() in {".yml", ".yaml"}
    )

    for path in workflow_files:
        try:
            parsed = yaml.safe_load(path.read_text(encoding="utf-8"))
            if not isinstance(parsed, dict) or not parsed:
                raise ValueError("workflow must be a non-empty YAML mapping")
            if "jobs" not in parsed:
                raise ValueError("workflow is missing the 'jobs' mapping")
            print(f"[OK] {path.relative_to(root)}")
        except Exception as exc:
            errors.append(
                f"{path.relative_to(root)}: {type(exc).__name__}: {exc}"
            )

    if not workflow_files:
        errors.append("No workflow .yml/.yaml files were found.")

    print(f"Validated {len(workflow_files)} workflow file(s).")
    return errors


def main() -> int:
    notebook_errors = validate_notebooks(ROOT)
    workflow_errors = validate_workflows(ROOT)
    errors = notebook_errors + workflow_errors

    if errors:
        print("\nValidation failed:", file=sys.stderr)
        for error in errors:
            print(f" - {error}", file=sys.stderr)
        return 1

    print("\nAll notebook and workflow structure checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
