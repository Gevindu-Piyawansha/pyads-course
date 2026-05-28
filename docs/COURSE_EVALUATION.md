# Course Evaluation Mapping

This document maps the project to the requested evaluation criteria.

## 1) Code structure quality

- Pipeline orchestration is centralized in `runner.py`.
- Core concerns are split by responsibility (`ocr`, `extractor`, `cif finder`, `cif analyzer`).
- Shared parsing and utilities are in `pyads/parser.py` and `pyads/utils.py`.

## 2) Input requirement clarity

- `.env.example` lists required/optional variables.
- `README.md` contains setup and input paths.
- CLI `--help` is available for every stage.

## 3) Output clarity and interpretability

- JSON + XLSX structured extraction outputs.
- Token/usage accounting in `usage_summary.json`.
- CIF download and analysis CSV reports include status and match reasons.

## 4) Simplicity for external users

- Full run: `python runner.py` or `python -m pyads run`.
- Stage-specific commands available from one CLI namespace.
- Dry-run options available for safe inspection before API/network calls.

## 5) Documentation sufficiency

- `README.md` now includes architecture, setup, usage, outputs, QA checks.
- `examples/FUNCTIONAL_EXAMPLES.md` provides runnable examples.
- This file provides grading-oriented traceability.

## 6) Functional examples

- Multiple documented examples with expected artifacts are included in
  `examples/FUNCTIONAL_EXAMPLES.md`.

## 7) Unit test quality

- Unit tests cover orchestration, CIF matching heuristics, parser helpers,
  config parsing behavior, utility helpers, and extractor-core schema
  normalization with a mocked Mistral client.
- Tests are offline and do not require network APIs.

## 8) Pylint/pycodestyle/pydocstyle usage

- Configured in `pyproject.toml`:
  - `[tool.pylint.*]`
  - `[tool.pycodestyle]`
  - `[tool.pydocstyle]`
- `quality_check.py` runs tests + style/lint/doc checks.

## 9) Commercialization readiness plan

1. Freeze schema versions + backward compatibility policy.
2. Add golden benchmark dataset with precision/recall metrics.
3. Add API service layer with authentication, quotas, and billing events.
4. Add persistent job tracking, resumability, and audit logging.
5. Add human-review workflow for low-confidence extraction rows.

## 10) Complexity score

The project implements a multi-stage hybrid pipeline (LLM + retrieval + crystallography analysis),
with nontrivial normalization, validation, and reporting. With the added CLI, QA gates, and tests,
this can be defended as high complexity for a course deliverable.
