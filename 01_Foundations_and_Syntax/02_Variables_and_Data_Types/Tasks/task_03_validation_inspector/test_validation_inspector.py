"""Automated test runner for Task 3: The String Validation Inspector."""

import ast
import subprocess
import sys
from pathlib import Path


def run_test():
    """Validate AST usage and report output for validation_inspector.py."""
    target_file = sys.argv[1] if len(sys.argv) > 1 else "validation_inspector.py"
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

    called_methods = {
        node.func.attr
        for node in ast.walk(tree)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
    }
    required_methods = {
        "isalpha",
        "isupper",
        "isalnum",
        "isdecimal",
        "isspace",
        "isidentifier",
        "islower",
        "istitle",
        "isascii",
    }
    missing_methods = sorted(required_methods - called_methods)
    if missing_methods:
        print(
            "❌ Test Failed: Missing required validation method calls: "
            f"{', '.join(missing_methods)}"
        )
        print("   Hint: Complete Points 2–4 using Python's string validation methods.")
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
        "Country 'JORDAN' -> Alpha: True | Upper: True",
        "Serial 'INV2026B' -> Alphanumeric: True",
        "Port '8080' -> Decimal: True | Negative '-15' -> Decimal: False",
        "Blank Line -> Space Only: True",
        "Identifier 'sensor_temp_1' -> Valid ID: True | Lower: True",
        "Header 'Solar Plant Overview' -> Title Case: True",
        "Word 'café' -> ASCII: False",
    ]

    for line in expected_lines:
        if line not in output:
            print(f"❌ Test Failed: Expected line not found in output:\n   Expected: {line}\n   Actual:\n{output}")
            sys.exit(1)

    print("✅ All tests passed successfully!")
    print(f"Output received:\n{output}")


if __name__ == "__main__":
    run_test()
