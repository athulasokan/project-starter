"""Repository hygiene, secret-pattern, and Markdown link checker."""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from dataclasses import dataclass

REQUIRED_FILES = ("README.md", ".gitignore", ".editorconfig", "LICENSE")
SKIP_DIRS = {".git", "__pycache__", ".venv", "venv", "node_modules", ".pytest_cache"}
SENSITIVE_EXACT = {".env"}
SENSITIVE_SUFFIXES = (".pem", ".key", ".p12", ".pfx")
SENSITIVE_PREFIXES = ("id_rsa", "id_ed25519", "id_ecdsa", "id_dsa")
MARKDOWN_EXTENSIONS = {".md", ".markdown"}
TEXT_EXTENSIONS = {
    ".md",
    ".markdown",
    ".txt",
    ".py",
    ".yml",
    ".yaml",
    ".json",
    ".toml",
    ".gitignore",
    ".editorconfig",
}

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HTML_REF_RE = re.compile(r"""(?:src|href)=["']([^"']+)["']""")
FENCED_CODE_RE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")


@dataclass
class CheckResult:
    issues: list[str]
    files_scanned: int
    links_checked: int

    @property
    def ok(self) -> bool:
        return not self.issues


def iter_repo_files(root: pathlib.Path) -> list[pathlib.Path]:
    files: list[pathlib.Path] = []
    for path in sorted(root.rglob("*")):
        rel_parts = path.relative_to(root).parts
        if any(part in SKIP_DIRS for part in rel_parts):
            continue
        if path.is_file():
            files.append(path)
    return files


def is_sensitive_filename(path: pathlib.Path) -> bool:
    name = path.name.lower()
    if name in SENSITIVE_EXACT:
        return True
    if name.startswith(".env.") and name != ".env.example":
        return True
    if any(name.endswith(sfx) for sfx in SENSITIVE_SUFFIXES):
        return True
    if any(name.startswith(pfx) for pfx in SENSITIVE_PREFIXES):
        return True
    return False


def find_conflict_markers(text: str) -> list[int]:
    lines_with_markers: list[int] = []
    for idx, line in enumerate(text.splitlines(), start=1):
        if line.startswith(("<<<<<<< ", ">>>>>>> ")) or line.rstrip() == "=======":
            lines_with_markers.append(idx)
    return lines_with_markers


def extract_relative_targets(markdown_text: str) -> list[str]:
    stripped = FENCED_CODE_RE.sub("", markdown_text)
    stripped = INLINE_CODE_RE.sub("", stripped)
    targets: list[str] = []
    for raw in LINK_RE.findall(stripped) + HTML_REF_RE.findall(stripped):
        if raw.startswith(("http://", "https://", "mailto:", "#")):
            continue
        targets.append(raw)
    return targets


def check_repository(root: pathlib.Path) -> CheckResult:
    root = root.resolve()
    issues: list[str] = []
    links_checked = 0

    for rel_name in REQUIRED_FILES:
        target = root / rel_name
        if not target.is_file():
            issues.append(f"Missing required file: {rel_name}")
        elif target.stat().st_size == 0:
            issues.append(f"Required file is empty: {rel_name}")

    repo_files = iter_repo_files(root)
    for file_path in repo_files:
        rel_path = file_path.relative_to(root).as_posix()

        if is_sensitive_filename(file_path):
            issues.append(f"Potential secret or private key file tracked: {rel_path}")

        if file_path.suffix.lower() in TEXT_EXTENSIONS or file_path.name in REQUIRED_FILES:
            try:
                content = file_path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                issues.append(f"File is not valid UTF-8 text: {rel_path}")
                continue

            for line_no in find_conflict_markers(content):
                issues.append(f"Merge conflict marker found in {rel_path}:{line_no}")

            if file_path.suffix.lower() == ".json":
                try:
                    json.loads(content)
                except json.JSONDecodeError as exc:
                    issues.append(f"Invalid JSON in {rel_path}: {exc}")

            if file_path.suffix.lower() in MARKDOWN_EXTENSIONS:
                for raw_target in extract_relative_targets(content):
                    clean_target = raw_target.split("#", 1)[0].strip()
                    if not clean_target:
                        continue
                    links_checked += 1
                    if clean_target.startswith("/"):
                        resolved = (root / clean_target.lstrip("/")).resolve()
                    else:
                        resolved = (file_path.parent / clean_target).resolve()
                    if not resolved.exists():
                        issues.append(f"Broken relative link in {rel_path}: {raw_target}")

    return CheckResult(issues=issues, files_scanned=len(repo_files), links_checked=links_checked)


def main(argv: list[str] | None = None) -> int:
    default_root = pathlib.Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(
        description="Verify repository structure, file hygiene, and Markdown links."
    )
    parser.add_argument(
        "--root",
        type=pathlib.Path,
        default=default_root,
        help="Path to the repository root (defaults to parent of scripts/).",
    )
    args = parser.parse_args(argv)

    result = check_repository(args.root)
    if result.ok:
        print(
            f"PASS: Checked {result.files_scanned} files and {result.links_checked} relative links with 0 issues."
        )
        return 0

    print(f"FAIL: Found {len(result.issues)} issue(s):")
    for item in result.issues:
        print(f"  - {item}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
