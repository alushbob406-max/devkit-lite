import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from devkit_lite.cli import main
from devkit_lite.scan import inspect_project


class ScanTests(unittest.TestCase):
    def test_counts_and_exclusions(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text("hello", encoding="utf-8")
            (root / "LICENSE").write_text("license", encoding="utf-8")
            (root / "app.py").write_text("pass", encoding="utf-8")
            (root / "node_modules").mkdir()
            (root / "node_modules" / "ignored.js").write_text("", encoding="utf-8")
            report = inspect_project(root)
            self.assertEqual(report["file_count"], 3)
            self.assertEqual(report["extensions"][".py"], 1)
            self.assertTrue(report["has_readme"])
            self.assertTrue(report["has_license"])

    def test_json_output(self):
        with tempfile.TemporaryDirectory() as directory:
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                self.assertEqual(main([directory, "--json"]), 0)
            self.assertEqual(json.loads(output.getvalue())["file_count"], 0)

    def test_missing_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(main([str(Path(directory) / "missing")]), 1)


if __name__ == "__main__":
    unittest.main()
