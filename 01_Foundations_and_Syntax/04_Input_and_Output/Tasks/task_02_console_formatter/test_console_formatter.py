"""Automated test runner for Task 2: Console Formatter & Legacy String Styles."""

import ast
import subprocess
import sys
from pathlib import Path


def run_test():
    """Validate print(sep/end), f-string, .format(), and % formatting in console_formatter.py."""
    target_file = sys.argv[1] if len(sys.argv) > 1 else "console_formatter.py"
    target_path = Path(__file__).parent / target_file

    print(f"Running automated test for {target_file}...\n")

    if not target_path.exists():
        print(f"❌ Error: Could not find '{target_file}'. Make sure you are in the correct directory.")
        sys.exit(1)

    try:
        source_code = target_path.read_text(encoding="utf-8")
        tree = ast.parse(source_code)
    except SyntaxError as e:
        print(f"❌ Syntax Error Detected:\n   Line {e.lineno}: {e.msg}")
        sys.exit(1)

    if not ast.get_docstring(tree):
        print("❌ Docstring Missing: Keep the module docstring at the top of the file.")
        sys.exit(1)

    print_kwargs = {
        kw.arg
        for node in ast.walk(tree)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "print"
        for kw in node.keywords
        if kw.arg is not None
    }
    has_fstring = any(isinstance(node, ast.JoinedStr) for node in ast.walk(tree))
    has_dot_format = any(
        isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "format"
        for node in ast.walk(tree)
    )
    has_percent_format = any(
        isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod)
        for node in ast.walk(tree)
    )

    missing_features = []
    if "sep" not in print_kwargs:
        missing_features.append("print(..., sep=...)")
    if "end" not in print_kwargs:
        missing_features.append("print(..., end=...)")
    if not has_fstring:
        missing_features.append("f-string")
    if not has_dot_format:
        missing_features.append(".format()")
    if not has_percent_format:
        missing_features.append("% formatting")

    if missing_features:
        print(f"❌ Test Failed: Missing required formatting features: {', '.join(missing_features)}")
        print("   Hint: Complete Points 2–6 using sep, end, f-strings, .format(), and % formatting.")
        sys.exit(1)

    process = subprocess.run(
        [sys.executable, str(target_path)],
        text=True,
        capture_output=True,
        check=False,
    )

    if process.returncode != 0:
        print("❌ Error: Script execution failed:")
        print(process.stderr)
        sys.exit(1)

    output = process.stdout.strip()
    expected_lines = [
        "13-12-2026",
        "Connecting to server... Done!",
        "[F-String] Server AWS-US-East is Online.",
        "[.format] Target: AWS-US-East. Verifying AWS-US-East -> Online.",
        "[Percent] File backup.csv downloaded (14.50 MB).",
    ]

    for line in expected_lines:
        if line not in output:
            print(f"❌ Test Failed: Expected line not found in output:\n   Expected: {line}\n   Actual:\n{output}")
            sys.exit(1)

    print("✅ All tests passed successfully!")
    print(f"Output received:\n{output}")


if __name__ == "__main__":
    run_test()
