"""Run tests and style checks in one command."""

from __future__ import annotations

import argparse
import importlib.util
import subprocess
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent


def run_command(command: list[str]) -> int:
    """Run a command and stream output."""
    print(f"$ {' '.join(command)}")
    completed = subprocess.run(command, cwd=PROJECT_ROOT, check=False)
    return int(completed.returncode)


def run_lint_checks(strict_tools: bool) -> int:
    """Run optional lint checks when tools are available."""
    checks = [
        ("pylint", [sys.executable, "-m", "pylint", "pyads", "runner.py", "cif_file_finder.py", "cif_file_analyzer.py"]),
        ("pycodestyle", [sys.executable, "-m", "pycodestyle", "pyads", "tests", "runner.py", "cif_file_finder.py", "cif_file_analyzer.py"]),
        ("pydocstyle", [sys.executable, "-m", "pydocstyle", "pyads"]),
    ]

    failed = 0
    for module_name, command in checks:
        if importlib.util.find_spec(module_name) is None:
            print(f"Skipping {module_name}: tool not found.")
            if strict_tools:
                failed += 1
            continue

        return_code = run_command(command)
        if return_code != 0:
            failed += 1
    return failed


def main() -> int:
    """Entrypoint."""
    parser = argparse.ArgumentParser(description="Run tests + lint checks.")
    parser.add_argument(
        "--strict-tools",
        action="store_true",
        help="Fail when lint tools are missing.",
    )
    args = parser.parse_args()

    failed = 0
    failed += 1 if run_command([sys.executable, "test.py"]) != 0 else 0
    failed += run_lint_checks(strict_tools=args.strict_tools)

    if failed:
        print(f"Quality checks completed with {failed} failing stage(s).")
        return 1

    print("All quality checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
