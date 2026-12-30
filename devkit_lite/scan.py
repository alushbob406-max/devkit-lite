"""Collect lightweight repository metadata without reading file contents."""

from collections import Counter
from pathlib import Path
import os

EXCLUDED = frozenset({".git", ".venv", "venv", "node_modules", "__pycache__", "dist", "build", ".pytest_cache"})


def inspect_project(root: Path) -> dict:
    """Count file extensions and look for common top-level project files."""
    root = root.resolve()
    if not root.is_dir():
        raise ValueError(f"Not a directory: {root}")
    extensions = Counter()
    total = 0

    def handle_error(error: OSError) -> None:
        raise error

    for directory, dirs, files in os.walk(root, followlinks=False, onerror=handle_error):
        base = Path(directory)
        dirs[:] = sorted(d for d in dirs if d not in EXCLUDED and not (base / d).is_symlink())
        for name in sorted(files):
            path = base / name
            if path.is_symlink() or not path.is_file():
                continue
            total += 1
            extensions[path.suffix.lower() or "(no extension)"] += 1

    names = {p.name.lower() for p in root.iterdir() if p.is_file() and not p.is_symlink()}
    return {
        "project": root.name,
        "file_count": total,
        "extensions": dict(sorted(extensions.items(), key=lambda item: (-item[1], item[0]))),
        "has_readme": any(n == "readme" or n.startswith("readme.") for n in names),
        "has_license": any(n == "license" or n.startswith("license.") or n == "copying" for n in names),
    }
