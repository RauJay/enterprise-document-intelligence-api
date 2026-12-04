import tempfile
from pathlib import Path
import unittest

from document_parser import read_document_file, get_contents_for_files
from errors import DocumentReadError


class DocumentFileTest(unittest.TestCase):
    def test_missing_file_raises_document_read_error(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            missing_file = Path(tmp_dir) / "missing.txt"

            self.assertRaises(DocumentReadError, read_document_file, missing_file)

    def test_skips_file_with_invalid_utf8(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            directory = Path(temp_dir)

            (directory / "good.txt").write_text("Hello", encoding="utf-8")
            (directory / "bad.txt").write_bytes(b"\xff")

            result = get_contents_for_files(directory)

        self.assertEqual(result, {"good.txt": "Hello"})

    def test_checks_empty_file_runs(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            empty_file = Path(tmp_dir) / "access.txt"
            empty_file.write_text("", encoding="utf-8")

            result = get_contents_for_files(Path(tmp_dir))
            self.assertEqual(result, {"access.txt":""})