# Windows run_commands — Universal Best Practices

**Applies to:** ALL uses of the `run_commands` tool on Windows (win32).
**Trigger:** Before executing ANY `run_commands` call on Windows, follow these rules.

---

## The Problem

On Windows, `run_commands` passes commands through PowerShell. Complex escaping causes parsing errors:

```
Missing type name after '['.
```

This happens because PowerShell interprets `[` as a type literal, and nested quotes/backslashes get mangled during shell interpretation.

---

## Golden Rules (ALWAYS follow these)

### 1. Use forward slashes for ALL paths
Windows accepts both `/` and `\`. Forward slashes avoid escape issues entirely.

```
GOOD:  C:/Users/nava0/Projects/Personal/ever-traduora-automation
BAD:   C:\\Users\\nava0\\Projects\\Personal\\ever-traduora-automation
BAD:   C:\Users\nava0\Projects\Personal\ever-traduora-automation
```

### 2. Use executables from PATH, not full paths with spaces
Avoid `"C:\Program Files\nodejs\node.exe"` — the spaces require extra quoting layers that break.

```
GOOD:  node script.js
BAD:   "C:\Program Files\nodejs\node.exe" "C:\path\to\script.js"
```

If the executable isn't in PATH, add it to PATH first or use a short path.

### 3. Keep quoting minimal and flat
Only quote arguments that contain spaces. Never nest escaped quotes.

```
GOOD:  --prompt "Task with spaces" --path C:/some/path
BAD:   --prompt \"Task with spaces\" --path \"C:\\some\\path\"
BAD:   "--prompt \"Task with spaces\""
```

### 4. Never use `\"` or `\\` in the command string
These escape sequences break when passed through PowerShell via the tool.

```
GOOD:  node C:/path/to/cli.js task create --prompt Hello
BAD:   node \"C:\\path\\to\\cli.js\" task create --prompt \"Hello\"
```

### 5. Pass commands as plain strings in the array
The tool handles the array wrapping. Don't add extra JSON-style escaping.

```
GOOD:  ["node C:/path/to/script.js arg1 arg2"]
BAD:   ["\"node\" \"C:\\path\\to\\script.js\" \"arg1\" \"arg2\""]
```

---

## Quick Reference Table

| Scenario | GOOD | BAD |
|----------|------|-----|
| Node script | `node C:/path/to/script.js` | `"C:\Program Files\nodejs\node.exe" "C:\path\to\script.js"` |
| Path with spaces | `--path "C:/Users/Name/My Project"` | `--path C:\\Users\\Name\\My\ Project` |
| Simple argument | `--prompt TaskName` | `--prompt \"TaskName\"` |
| Multiple args | `cmd arg1 arg2 --flag value` | `\"cmd\" \"arg1\" \"arg2\" \"--flag\" \"value\"` |
| Git command | `git status` | `"C:\Program Files\Git\cmd\git.exe" status` |
| Python script | `python C:/path/to/script.py` | `"C:\Python39\python.exe" "C:\path\to\script.py"` |
| npm command | `npm run build` | `"C:\Program Files\nodejs\npm.cmd" run build` |
| PowerShell cmd | `Get-ChildItem -Path C:/some/path` | `Get-ChildItem -Path C:\some\path` |

---

## Checklist Before Every run_commands Call

- [ ] Are all paths using forward slashes (`/`)?
- [ ] Am I using PATH-resolved executables instead of full paths with spaces?
- [ ] Are quotes only around arguments with spaces?
- [ ] Is there zero `\"` or `\\` in the command?
- [ ] Is the command a simple, flat string?

If any answer is NO, rewrite the command before executing.

---

## Common Patterns

### Running a Node CLI tool
```
node C:/Users/nava0/AppData/Roaming/npm/node_modules/tool/dist/cli.js arg1 --flag value
```

### Running a script in the project
```
node C:/Users/nava0/Projects/Personal/my-project/scripts/build.js
```

### Running npm/yarn
```
npm run test
yarn build
```

### Running git
```
git status
git log --oneline -5
```

### Running PowerShell commands
```
Get-ChildItem -Path C:/some/path -Recurse
Test-Path C:/some/file.txt
```

### Running Python
```
python C:/path/to/script.py --arg value
```

---

## When Things Go Wrong

If a command fails with `Missing type name after '['` or similar PowerShell parsing errors:
1. Stop and rewrite the command using the rules above
2. Replace all `\` with `/`
3. Remove all `\"` escaping
4. Use PATH-resolved executables
5. Retry with the cleaned command
