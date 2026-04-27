# Git Workflow - Feature Branch to Pull Request

## 1. Overview

This document describes the complete Git workflow for the Ever Traduora Test Automation project, covering:
- Creating and working on a feature branch
- Committing changes
- Creating a GitHub repository
- Pushing to a remote branch
- Creating a Pull Request to merge into `main`

## 2. Workflow Architecture

```mermaid
gitGraph
    commit id: "main"
    branch feature/initial-setup
    checkout feature/initial-setup
    commit id: "add test files"
    commit id: "add configuration"
    commit id: "add documentation"
    checkout main
    branch develop
    checkout develop
    commit id: "sync"
    checkout feature/initial-setup
    commit id: "final changes"
    checkout main
    merge feature/initial-setup id: "PR merge"
```

## 3. Prerequisites

### Required Tools
| Tool | Purpose | Verify Installation |
|------|---------|---------------------|
| Git | Version control | `git --version` |
| GitHub CLI (`gh`) | GitHub operations | `gh --version` |
| Python 3.x | Test framework | `python --version` |

### GitHub Authentication
Ensure you're authenticated with GitHub CLI:
```bash
gh auth status
```
If not authenticated:
```bash
gh auth login
```

## 4. Step-by-Step Workflow

### Step 1: Navigate to Project Directory
```bash
cd c:\Users\nava0\Projects\Personal\ever-traduora-automation
```

### Step 2: Create and Checkout a New Feature Branch
```bash
# Verify current branch (should be main after git init)
git status

# Create and switch to new branch
git checkout -b feature/initial-setup
```

**Expected Output:**
```
Switched to a new branch 'feature/initial-setup'
```

### Step 3: Add Files and Commit
```bash
# Stage all files
git add .

# Or stage specific files
git add README.md requirements.txt conftest.py pages/ tests/ utils/

# Verify staged files
git status

# Create initial commit
git commit -m "feat: initial project setup with test automation framework

- Add page object model structure
- Add test suites for login, projects, team, translations
- Add CI/CD pipeline configuration
- Add documentation and utilities"
```

**Commit Message Convention:**
- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `test:` - Test additions/changes
- `ci:` - CI/CD changes

### Step 4: Create GitHub Repository
```bash
# Create private repository
gh repo create ever-traduora-automation --private --source=.

# Or create public repository
gh repo create ever-traduora-automation --public --source=.
```

**Options:**
| Option | Description |
|--------|-------------|
| `--private` | Create a private repository |
| `--public` | Create a public repository |
| `--source=.` | Initialize from current directory |
| `--remote=origin` | Set remote origin |
| `--push` | Push current branch after creation |
| `--description "..."` | Add repository description |

### Step 5: Add Remote and Push Branch
```bash
# If remote was not set during repo creation
git remote add origin https://github.com/<your-username>/ever-traduora-automation.git

# Verify remote
git remote -v

# Push feature branch to remote
git push -u origin feature/initial-setup
```

**Expected Output:**
```
Enumerating objects: XX, done.
Counting objects: 100% (XX/XX), done.
Delta compression using up to XX threads
Compressing objects: 100% (XX/XX), done.
Writing objects: 100% (XX/XX), XX.XX KiB | XX.XX MiB/s, done.
Total XX (delta X), reused 0 (delta 0)
remote: Resolving deltas: 100% (X/X), done.
To https://github.com/<username>/ever-traduora-automation.git
 * [new branch]      feature/initial-setup -> feature/initial-setup
Branch 'feature/initial-setup' set up to track remote branch 'feature/initial-setup' from 'origin'.
```

### Step 6: Create Pull Request to Main
```bash
# Create PR using GitHub CLI
gh pr create \
  --base main \
  --head feature/initial-setup \
  --title "Initial project setup with test automation framework" \
  --body "## Changes
- Set up Page Object Model structure
- Add test suites for core functionality
- Configure CI/CD pipeline with GitHub Actions
- Add documentation and utilities

## Testing
- All smoke tests passing
- Page classes implemented for all major features
- CI pipeline configured"
```

**PR Creation Options:**
| Option | Description |
|--------|-------------|
| `--base main` | Target branch for merge |
| `--head feature/initial-setup` | Source branch |
| `--title "..."` | PR title |
| `--body "..."` | PR description |
| `--label "..."` | Add labels |
| `--assignee "..."` | Assign reviewers |
| `--reviewer "..."` | Request specific reviewers |

## 5. Complete Command Reference

### Quick Start (All Commands)
```bash
# 1. Navigate to project
cd c:\Users\nava0\Projects\Personal\ever-traduora-automation

# 2. Create feature branch
git checkout -b feature/initial-setup

# 3. Stage and commit
git add .
git commit -m "feat: initial project setup"

# 4. Create GitHub repo and push
gh repo create ever-traduora-automation --private --source=. --push

# 5. Push feature branch
git push -u origin feature/initial-setup

# 6. Create Pull Request
gh pr create --base main --head feature/initial-setup --title "Initial setup" --body "Add initial project files"
```

## 6. Branch Strategy

### Development Flow
```mermaid
flowchart LR
    A[main] -->|branch| B[develop]
    B -->|branch| C[feature/new-tests]
    C -->|commit| D[multiple commits]
    C -->|PR| B[develop]
    B -->|PR| A[main]
    
    style A fill:#4CAF50,color:#fff
    style B fill:#2196F3,color:#fff
    style C fill:#FF9800,color:#fff
```

### Branch Naming Convention
| Type | Format | Example |
|------|--------|---------|
| Feature | `feature/<description>` | `feature/login-tests` |
| Bug Fix | `fix/<description>` | `fix/flaky-test` |
| Hot Fix | `hotfix/<description>` | `hotfix/critical-security` |
| Release | `release/<version>` | `release/v1.0.0` |
| Documentation | `docs/<description>` | `docs/api-documentation` |

## 7. Working with Feature Branches

### Continue Working on Feature Branch
```bash
# Make changes to files
# ...

# Check what changed
git status

# Stage specific changes
git add tests/test_login.py pages/login_page.py

# Commit with descriptive message
git commit -m "feat: add login test validation"

# Push to remote (tracking already set)
git push
```

### Sync Feature Branch with Main
```bash
# Fetch latest from remote
git fetch origin

# Rebase feature branch on main
git checkout feature/initial-setup
git rebase origin/main

# Or merge main into feature branch
git merge origin/main

# Force push if rebased
git push --force-with-lease
```

## 8. Pull Request Workflow

### Review PR Status
```bash
# List open PRs
gh pr list

# View PR details
gh pr view feature/initial-setup

# Check PR checks/status
gh pr checks feature/initial-setup
```

### Merge PR (After Review)
```bash
# Squash and merge
gh pr merge --squash --delete-branch feature/initial-setup

# Or merge with full history
gh pr merge --merge --delete-branch feature/initial-setup

# Or rebase merge
gh pr merge --rebase --delete-branch feature/initial-setup
```

### Merge Strategy Comparison
| Strategy | Use Case | History |
|----------|----------|---------|
| Squash | Feature branches | Single clean commit |
| Merge | Bug fixes, features | Full history preserved |
| Rebase | Linear history | Clean, linear history |

## 9. Troubleshooting

| Issue | Solution |
|-------|----------|
| `fatal: not a git repository` | Run `git init` first |
| `Remote origin already exists` | Use `git remote set-url origin <url>` |
| `Authentication failed` | Run `gh auth login` or `git credential-manager configure` |
| `Push rejected - no tracking` | Use `git push -u origin <branch-name>` |
| `PR creation failed - no commits` | Make at least one commit before creating PR |
| `Branch already exists` | Choose different branch name or checkout existing |
| `Permission denied to repository` | Check GitHub access rights |

## 10. Best Practices

### Commit Guidelines
- Make small, focused commits
- Write clear, descriptive commit messages
- Use conventional commit prefixes (`feat:`, `fix:`, `docs:`, `test:`, `ci:`)
- Never commit secrets or sensitive data

### Branch Guidelines
- Keep feature branches short-lived
- Delete branches after merging
- Rebase regularly to stay current with main
- Never push directly to main

### Pull Request Guidelines
- Write detailed PR descriptions
- Include screenshots for UI changes
- Reference related issues (e.g., `Closes #123`)
- Request reviews from team members
- Ensure all CI checks pass before merging

---

*Last Updated: April 4, 2026*