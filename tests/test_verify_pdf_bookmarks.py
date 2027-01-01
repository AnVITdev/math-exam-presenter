"""Regression tests for PDF verifier input errors."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "verify_pdf_bookmarks.py"


class VerifierInputTests(unittest.TestCase):
    def run_verifier(self, path):
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(path)],
            capture_output=True,
            text=True,
            timeout=10,
        )

    def test_directory_reports_actionable_error(self):
        with tempfile.TemporaryDirectory() as directory:
            result = self.run_verifier(directory)
        self.assertEqual(result.returncode, 1)
        self.assertIn("Expected a PDF file", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_missing_path_keeps_existing_error(self):
        with tempfile.TemporaryDirectory() as directory:
            result = self.run_verifier(Path(directory) / "missing.pdf")
        self.assertEqual(result.returncode, 1)
        self.assertIn("PDF file not found", result.stderr)

    def test_regular_file_reaches_page_validation(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "empty.pdf"
            path.touch()
            result = self.run_verifier(path)
        self.assertEqual(result.returncode, 1)
        self.assertIn("PDF has 0 pages", result.stderr)


if __name__ == "__main__":
    unittest.main()
