# Project & Coursework Starter

A simple template repository I use when starting a new college assignment, lab, or Python project so folders, `.gitignore`, and checks are already in place.

## Why I Keep This

When starting a new repository, it is easy to miss `.gitignore` rules, break links in documentation, or accidentally commit `.env` or key files. This template gives me a clean starting point with:

- Basic configuration files (`.gitignore`, `.editorconfig`, MIT `LICENSE`).
- Pull Request and Issue templates under `.github/`.
- A small Python script ([`scripts/check_repo.py`](scripts/check_repo.py)) and unit tests ([`tests/test_check_repo.py`](tests/test_check_repo.py)) that run on GitHub Actions whenever I push changes.
- Short notes on Git commands ([`docs/git-workflow.md`](docs/git-workflow.md)) and a pre-push check ([`docs/project-checklist.md`](docs/project-checklist.md)).

## Folder Structure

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

## What `scripts/check_repo.py` Checks

The check script uses Python's standard library (no extra packages needed) to verify:

1. `README.md`, `.gitignore`, `.editorconfig`, and `LICENSE` exist and are not empty.
2. Sensitive files (`.env`, `*.pem`, `*.key`, `*.p12`, `*.pfx`, `id_rsa*`, `id_ed25519*`) are not tracked in the repo.
3. No merge conflict markers are left in text files.
4. Any `.json` files in the repo are valid JSON.
5. Relative Markdown links and image paths point to real files.

### Run Locally

Requires Python 3.10 or newer (tested on Python 3.13):

```bash
python scripts/check_repo.py
python -m unittest discover -s tests -v
```

Output when everything passes:

```text
PASS: Checked 14 files and 7 relative links with 0 issues.
```

## Docs

- [Git Workflow Notes](docs/git-workflow.md)
- [Pre-Push Checklist](docs/project-checklist.md)

## Tools Used

- Python 3.13 (standard library only)
- Git and GitHub Actions
- EditorConfig

## Author

**Athul Krishna Asokan**  
B.Tech Computer Science and Engineering · Adi Shankara Institute of Engineering and Technology (KTU)  
[GitHub](https://github.com/athulasokan) · [LinkedIn](https://www.linkedin.com/in/athul-krishna-asokan-5b4107376)

Licensed under the [MIT License](LICENSE).
