# IT Pro Starter Template

A clean, ready-to-use repository template built for professional Git & GitHub workflows.

## What's Included
- **`.editorconfig`** — Consistent encoding, line endings, and indentation across editors
- **`.gitignore`** — Clean defaults for Windows, VS Code, Python, and Node.js
- **`.github/PULL_REQUEST_TEMPLATE.md`** — Structured Pull Request checklist
- **`.github/ISSUE_TEMPLATE/`** — Bug report and feature request templates
- **`.github/workflows/ci.yml`** — Automated repository hygiene checks on every push and Pull Request
- **`LICENSE`** — MIT License

## Daily Pro Git Workflow

1. **Create a feature branch** from `main`:
   ```powershell
   git switch -c feat/my-feature
   ```
2. **Stage and commit** (SSH-signed automatically):
   ```powershell
   git st
   git add -A
   git commit -m "feat: describe your change"
   ```
3. **Push and open a Pull Request**:
   ```powershell
   git push -u origin feat/my-feature
   gh pr create --fill
   ```
4. **Check CI & merge** on GitHub (or via `gh pr merge --squash --delete-branch`), then sync local `main`:
   ```powershell
   git switch main
   git pull
   ```

## Local Workstation Paths (`D:\Dev`)
- **Projects:** `D:\github`
- **Tools:** `D:\Dev\Tools` (`Git`, `GitHubCLI`, `VSCode`, `PowerShell`, `uv`, `rg`, `jq`)
- **Shared Git Config:** `D:\Dev\Config\git\gitconfig.pro`
