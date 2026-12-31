# Git Workflow Guide

This repository follows a simple branch-and-pull-request workflow so changes on `main` stay clean, reviewed, and verified by CI.

## Standard Workflow

1. Create a new branch from an up-to-date `main` branch:

   ```bash
   git switch main
   git pull origin main
   git switch -c feat/short-description
   ```

2. Make your edits, review local status, and run the repository checks before committing:

   ```bash
   git status
   python scripts/check_repo.py
   python -m unittest discover -s tests -v
   ```

3. Stage and commit changes with a clear, concise commit message:

   ```bash
   git add -A
   git commit -m "docs: explain workflow steps clearly"
   ```

4. Push the branch and open a Pull Request on GitHub:

   ```bash
   git push -u origin feat/short-description
   ```

   If you use the GitHub CLI (`gh`), you can open the PR directly from the terminal:

   ```bash
   gh pr create --base main --head feat/short-description --fill
   ```

5. Merge after CI passes, then clean up your local branch:

   ```bash
   git switch main
   git pull origin main
   git branch -d feat/short-description
   ```
