# Pre-Push Project Checklist

Run through these checks before pushing code or coursework labs to a public repository:

## Security & Secrets
- Confirm `.env` files, API tokens, passwords, and private SSH/TLS keys (`*.pem`, `*.key`) are excluded by `.gitignore` and never committed.
- Verify no internal hostnames, personal credentials, or local machine-specific paths appear in documentation.

## Documentation & Structure
- Confirm `README.md` states the project's purpose, prerequisites, and exact steps to run or verify it.
- Keep scripts in `scripts/`, tests in `tests/`, and supporting guides in `docs/`.
- Check that all internal Markdown links resolve to real files.

## Automated Checks
Run both commands from the repository root:

```bash
python scripts/check_repo.py
python -m unittest discover -s tests -v
```
