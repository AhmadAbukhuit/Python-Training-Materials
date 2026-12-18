# Code Quality with Ruff (Linting & Formatting)

Writing Python code that runs is only step one. In professional teams, code must also be **clean, consistent, bug-free, and easy to read**. Doing this manually on every file is slow and error-prone—so Python developers rely on two automated tools:

* **Linter:** Scans your code for potential bugs, unused imports, undefined variables, bad practices, and PEP 8 violations.
* **Formatter:** Automatically rewrites spacing, indentation, line wrapping, and quotes so every file in a project looks uniform.

## What is Ruff?

**Ruff** is an extremely fast, all-in-one Python linter and code formatter written in Rust (built by Astral).

Historically, Python developers had to install and configure 4 or 5 separate tools (`flake8`, `black`, `isort`, `pyupgrade`, `pylint`) that could conflict with each other and run slowly on large codebases. **Ruff replaces all of them with a single binary** that runs 10–100x faster—often checking an entire project in milliseconds.

| Traditional Tool | Purpose | Replaced by Ruff? |
| ---------------- | ------- | ----------------- |
| **Flake8** | Linting & PEP 8 checks | Yes (`ruff check`) |
| **isort** | Sorting `import` statements | Yes (`ruff check --select I --fix`) |
| **Black** | Automatic code formatting | Yes (`ruff format`) |
| **pyupgrade** | Modernizing older Python syntax | Yes (`ruff check --select UP --fix`) |

---

## Installing Ruff

Always install Ruff inside your activated project virtual environment (`venv`):

```bash
pip install ruff
```

Verify the installation:

```bash
ruff --version
```

---

## 1. Linting Your Code (`ruff check`)

To scan your entire project (or a single file) for errors and style issues:

```bash
# Check every Python file in the current directory and subdirectories
ruff check .

# Check a single file
ruff check src/main.py
```

### Example: Catching Issues Before They Become Bugs

Suppose you write a messy file called `example.py`:

```python
import os
import json
import sys

def greet(name):
    unused_value = 42
    if name == None:
        return "Hello, Guest!"
    return f"Hello, {name}!"
```

Running `ruff check example.py` immediately highlights the problems:

```text
F401 [*] `os` imported but unused
F401 [*] `json` imported but unused
F401 [*] `sys` imported but unused
F841 Local variable `unused_value` is assigned to but never used
E711 Comparison to `None` should be `cond is None`
```

Notice the `[*]` marker—that means Ruff can **automatically fix** the issue for you!

### Auto-Fixing Issues (`--fix`)

```bash
# Automatically fix all safe linting issues
ruff check --fix .

# Watch files and re-run automatically whenever you save
ruff check --watch .
```

After fixing the issues, `example.py` becomes clean and Pythonic:

```python
def greet(name):
    if name is None:
        return "Hello, Guest!"
    return f"Hello, {name}!"
```

---

## 2. Formatting Your Code (`ruff format`)

Ruff includes a drop-in, Black-compatible code formatter that ensures consistent spacing, line lengths, and indentation across your entire team.

```bash
# Format all Python files in place
ruff format .

# Format a single file
ruff format src/main.py

# Check if files are formatted without modifying them (ideal for CI/CD)
ruff format --check .
```

### Example: Before vs. After `ruff format`

**Before:**

```python
def calculate_total(price,tax_rate=0.08,discount=0):
    items=['keyboard','mouse','monitor']
    total=price*(1+tax_rate)-discount
    return total,items
```

**After running `ruff format`:**

```python
def calculate_total(price, tax_rate=0.08, discount=0):
    items = ["keyboard", "mouse", "monitor"]
    total = price * (1 + tax_rate) - discount
    return total, items
```

---

## 3. Configuring Ruff (`ruff.toml` or `pyproject.toml`)

Every project can customize which rules Ruff enforces by adding a `ruff.toml` file (or a `[tool.ruff]` section in `pyproject.toml`) in the project root.

### Example `ruff.toml`

```toml
# Maximum characters allowed per line
line-length = 88

# Target Python version for syntax modernization rules
target-version = "py312"

# Folders Ruff should skip
exclude = ["venv", ".venv", "__pycache__"]

[lint]
# Rule families to enable
select = [
    "E",   # pycodestyle errors (PEP 8 spacing, indentation)
    "F",   # Pyflakes (unused imports, undefined variables, bugs)
    "I",   # isort (keep imports neatly sorted)
    "B",   # flake8-bugbear (common Python pitfalls)
    "UP",  # pyupgrade (modern Python syntax)
]

# Rules to ignore if needed
ignore = []
```

### Popular Rule Families Reference

| Code | Rule Set | What It Checks |
| ---- | -------- | -------------- |
| **`E` / `W`** | `pycodestyle` | PEP 8 formatting errors and warnings |
| **`F`** | `Pyflakes` | Undefined names, unused imports/variables, syntax bugs |
| **`I`** | `isort` | Alphabetical and grouped `import` ordering |
| **`B`** | `flake8-bugbear` | Likely runtime bugs and design pitfalls |
| **`UP`** | `pyupgrade` | Upgrades outdated syntax (e.g., `Optional[int]` -> `int \| None`) |
| **`SIM`** | `flake8-simplify` | Simplifies redundant conditions and nested `if` statements |

---

## 4. Suppressing a Single Warning (`# noqa`)

Occasionally, a line intentionally triggers a linter rule (for example, re-exporting an import in an `__init__.py` file). You can silence a specific rule on that line using `# noqa: <RULE_CODE>`:

```python
from .models import User  # noqa: F401
```

> **Best Practice:** Always specify the exact rule code (like `# noqa: F401`) instead of a bare `# noqa`, so Ruff continues catching other real bugs on that line.

---

## 5. Editor Integration & Daily Workflow

### VS Code Integration

1. Open the Extensions panel in VS Code and install **Ruff** (by *Astral Software*).
2. Enable format-on-save in your VS Code `settings.json` so Ruff formats and organizes imports automatically every time you press `Ctrl+S`:

```json
{
    "[python]": {
        "editor.defaultFormatter": "charliermarsh.ruff",
        "editor.formatOnSave": true,
        "editor.codeActionsOnSave": {
            "source.fixAll.ruff": "explicit",
            "source.organizeImports.ruff": "explicit"
        }
    }
}
```

### Recommended Pre-Commit Routine

Before committing or submitting your code, run these two commands in your terminal:

```bash
ruff check --fix .
ruff format .
```

---

## Quick Command Cheat Sheet

| Command | Description |
| ------- | ----------- |
| `pip install ruff` | Install Ruff inside your virtual environment |
| `ruff check .` | Lint all Python files in the current project |
| `ruff check --fix .` | Lint and auto-fix safe issues |
| `ruff format .` | Format all Python files in place |
| `ruff format --check .` | Verify formatting without modifying files |
| `ruff rule F401` | Explain what a specific rule code means in the terminal |
