# Project & Lab Workspace Template

A clean, lightweight GitHub template repository that I maintain for B.Tech Computer Science coursework and upcoming Network Engineering and Cybersecurity projects.

## Purpose & Objectives

Starting new coursework repositories or lab folders with consistent structure helps prevent broken links, accidental secret leaks, and messy commit histories. This repository provides:

- **Baseline project configuration** (`.gitignore`, `.editorconfig`, MIT `LICENSE`) suitable for cross-platform development on Windows and Linux.
- **Standardized collaboration templates** for Pull Requests and Issues under `.github/`.
- **A working repository hygiene checker** (`scripts/check_repo.py`) with automated `unittest` coverage (`tests/test_check_repo.py`) that runs both locally and in GitHub Actions CI.
- **Portable documentation** covering a standard branch-and-PR Git workflow and a pre-push security checklist.

## Repository Structure

```text
.
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   ├── config.yml
│   │   └── feature_request.md
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/
│       └── ci.yml
├── docs/
│   ├── git-workflow.md
│   └── project-checklist.md
├── scripts/
│   └── check_repo.py
├── tests/
│   ├── __init__.py
│   └── test_check_repo.py
├── .editorconfig
├── .gitignore
├── LICENSE
└── README.md
```

## Functional Verification Tool (`scripts/check_repo.py`)

Rather than serving as an empty documentation template, this repository includes a dependency-free Python 3.13 verification script that checks:

1. Required baseline files (`README.md`, `.gitignore`, `.editorconfig`, `LICENSE`) exist and are non-empty.
2. No sensitive files (`.env`, `*.pem`, `*.key`, `id_ed25519*`, `id_rsa*`) are accidentally tracked in the repository.
3. No unresolved Git merge conflict markers remain in text files.
4. Any `.json` files parse cleanly.
5. Relative Markdown links and image paths resolve to real files in the repository.

### Running Locally

Requires **Python 3.10+** (tested with **Python 3.13**; no external packages required):

```bash
python scripts/check_repo.py
python -m unittest discover -s tests -v
```

Example output on a clean repository:

```text
PASS: Checked 14 files and 3 relative links with 0 issues.
```

## Documentation

- [Git Workflow Guide](docs/git-workflow.md) — Branching, verifying, committing, and opening Pull Requests with standard Git commands.
- [Pre-Push Project Checklist](docs/project-checklist.md) — Quick security and documentation review before pushing to GitHub.

## Technologies Used

- **Python 3.13** (standard library only — `pathlib`, `re`, `json`, `argparse`, `unittest`)
- **Git & GitHub Actions** (automated verification on pushes and pull requests to `main`)
- **EditorConfig** (consistent UTF-8 encoding, line endings, and indentation across editors)

## Author

**Athul Krishna Asokan**  
B.Tech Computer Science and Engineering · Adi Shankara Institute of Engineering and Technology (KTU)  
GitHub: [github.com/athulasokan](https://github.com/athulasokan) · LinkedIn: [linkedin.com/in/athul-krishna-asokan-5b4107376](https://www.linkedin.com/in/athul-krishna-asokan-5b4107376)

Licensed under the [MIT License](LICENSE).
