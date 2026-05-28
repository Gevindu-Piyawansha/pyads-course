"""Top-level command line interface for pyads workflows."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from cif_file_analyzer import main as analyze_main
from cif_file_finder import main as cif_finder_main
from pyads.extractor import main as extractor_main
from pyads.ocr import process_pdfs
from runner import main as runner_main


def _absolute_path(value: str) -> str:
    return str(Path(value).resolve())


def build_parser() -> argparse.ArgumentParser:
    """Build parser for the top-level pyads command."""
    parser = argparse.ArgumentParser(
        prog="pyads",
        description="Adsorption PDF OCR, extraction, CIF download and CIF analysis workflows.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    run_parser = subparsers.add_parser("run", help="Run full pipeline (same as runner.py).")
    run_parser.set_defaults(handler=lambda _args, extra: _invoke_main(runner_main, "runner.py", extra), allow_unknown=True)

    ocr_parser = subparsers.add_parser("ocr", help="Run only OCR step.")
    ocr_parser.add_argument("--pdf-dir", help="PDF directory override.")
    ocr_parser.add_argument("--text-dir", help="Output text directory override.")
    ocr_parser.set_defaults(handler=lambda args, _extra: _handle_ocr(args), allow_unknown=False)

    extract_parser = subparsers.add_parser("extract", help="Run only extraction step.")
    extract_parser.set_defaults(
        handler=lambda _args, extra: _invoke_main(extractor_main, "extractor.py", extra),
        allow_unknown=True,
    )

    cif_download_parser = subparsers.add_parser("cif-download", help="Run only CIF download step.")
    cif_download_parser.set_defaults(
        handler=lambda _args, extra: _invoke_main(cif_finder_main, "cif_file_finder.py", extra),
        allow_unknown=True,
    )

    cif_analyze_parser = subparsers.add_parser("cif-analyze", help="Run only CIF analysis step.")
    cif_analyze_parser.set_defaults(
        handler=lambda _args, extra: _invoke_main(analyze_main, "cif_file_analyzer.py", extra),
        allow_unknown=True,
    )

    return parser


def _handle_ocr(args: argparse.Namespace) -> None:
    kwargs = {}
    if args.pdf_dir:
        kwargs["pdf_dir"] = _absolute_path(args.pdf_dir)
    if args.text_dir:
        kwargs["text_dir"] = _absolute_path(args.text_dir)
    usage = process_pdfs(**kwargs)
    if usage:
        print(
            "Mistral OCR usage: "
            f"{usage.get('pages_processed', 0)} pages processed, "
            f"{usage.get('doc_size_bytes', 0)} document bytes uploaded."
        )


def _invoke_main(main_func, argv0: str, forward_args: list[str] | None = None) -> None:
    original_argv = sys.argv
    sys.argv = [argv0, *(forward_args or [])]
    try:
        main_func()
    finally:
        sys.argv = original_argv


def main() -> None:
    """CLI entrypoint."""
    parser = build_parser()
    args, extras = parser.parse_known_args()
    if extras and not getattr(args, "allow_unknown", False):
        parser.error(f"unrecognized arguments: {' '.join(extras)}")
    args.handler(args, extras)
