"""Command-line entry point."""

import argparse
import json
from pathlib import Path
import sys

from . import __version__
from .scan import inspect_project


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Summarize a source repository.")
    parser.add_argument("path", nargs="?", default=".", help="Directory to inspect (default: current directory)")
    parser.add_argument("--json", action="store_true", help="Print a JSON report")
    parser.add_argument("--version", action="version", version=__version__)
    args = parser.parse_args(argv)
    try:
        report = inspect_project(Path(args.path))
    except (OSError, ValueError) as error:
        print(f"devkit-lite: {error}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Project: {report['project']}")
        print(f"Files: {report['file_count']}")
        print(f"README: {'yes' if report['has_readme'] else 'no'}")
        print(f"License: {'yes' if report['has_license'] else 'no'}")
        print("File types:")
        for extension, count in report["extensions"].items():
            print(f"  {extension}: {count}")
    return 0
