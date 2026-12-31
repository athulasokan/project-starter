"""Unit tests for scripts.check_repo."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import check_repo  # noqa: E402


def create_valid_baseline(root: pathlib.Path) -> None:
    (root / "README.md").write_text("# Sample\n\nSee [Guide](docs/guide.md).\n", encoding="utf-8")
    (root / ".gitignore").write_text(".env\n", encoding="utf-8")
    (root / ".editorconfig").write_text("root = true\n", encoding="utf-8")
    (root / "LICENSE").write_text("MIT\n", encoding="utf-8")
    (root / "docs").mkdir(parents=True, exist_ok=True)
    (root / "docs" / "guide.md").write_text("# Guide\n", encoding="utf-8")


class CheckRepoTests(unittest.TestCase):
    def test_valid_repository_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            create_valid_baseline(root)
            result = check_repo.check_repository(root)
            self.assertTrue(result.ok, msg=f"Unexpected issues: {result.issues}")
            self.assertEqual(result.links_checked, 1)

    def test_missing_required_file_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            create_valid_baseline(root)
            (root / "LICENSE").unlink()
            result = check_repo.check_repository(root)
            self.assertFalse(result.ok)
            self.assertIn("Missing required file: LICENSE", result.issues)

    def test_broken_markdown_link_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            create_valid_baseline(root)
            (root / "README.md").write_text("# Sample\n\n[Missing](docs/nope.md)\n", encoding="utf-8")
            result = check_repo.check_repository(root)
            self.assertFalse(result.ok)
            self.assertTrue(any("Broken relative link in README.md: docs/nope.md" in i for i in result.issues))

    def test_conflict_marker_detected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            create_valid_baseline(root)
            marker = "<" * 7 + " HEAD\n"
            (root / "notes.md").write_text(f"{marker}abc\n", encoding="utf-8")
            result = check_repo.check_repository(root)
            self.assertFalse(result.ok)
            self.assertTrue(any("Merge conflict marker found in notes.md:1" in i for i in result.issues))

    def test_sensitive_files_flagged_but_example_allowed(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            create_valid_baseline(root)
            (root / ".env.example").write_text("SAMPLE=1\n", encoding="utf-8")
            (root / ".env").write_text("SECRET=123\n", encoding="utf-8")
            (root / "private.key").write_text("KEY\n", encoding="utf-8")
            result = check_repo.check_repository(root)
            self.assertFalse(result.ok)
            self.assertIn("Potential secret or private key file tracked: .env", result.issues)
            self.assertIn("Potential secret or private key file tracked: private.key", result.issues)
            self.assertFalse(any(".env.example" in i for i in result.issues))

    def test_invalid_json_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            create_valid_baseline(root)
            (root / "broken.json").write_text("{bad json", encoding="utf-8")
            result = check_repo.check_repository(root)
            self.assertFalse(result.ok)
            self.assertTrue(any("Invalid JSON in broken.json" in i for i in result.issues))


if __name__ == "__main__":
    unittest.main()
