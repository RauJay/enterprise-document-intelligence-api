import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class ImportSideEffectsTests(unittest.TestCase):
    def test_imports_do_not_run_application(self):
        repo_root = Path(__file__).resolve().parents[1]

        with tempfile.TemporaryDirectory() as temp_dir:
            temp_path = Path(temp_dir)
            documents = temp_path / "documents"
            documents.mkdir()
            (documents / "probe.txt").write_text(
                "requester: Test\n",
                encoding="utf-8",
            )

            env = os.environ.copy()
            env["PYTHONPATH"] = os.pathsep.join(
                part
                for part in (str(repo_root), env.get("PYTHONPATH", ""))
                if part
            )

            result = subprocess.run(
                [
                    sys.executable,
                    "-c",
                    "import document_parser; import main",
                ],
                cwd=temp_path,
                env=env,
                capture_output=True,
                text=True,
                check=True,
            )

            self.assertEqual(result.stdout, "")
            self.assertEqual(result.stderr, "")
            self.assertFalse((temp_path / "warnings.log").exists())


if __name__ == "__main__":
    unittest.main()