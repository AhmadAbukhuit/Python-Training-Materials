"""Automated test runner for Task 2: Sensor Log Slicer & Dashboard Formatter."""

import ast
import subprocess
import sys
from pathlib import Path


def run_test():
    """Validate AST usage and dashboard output for string_dashboard.py."""
    target_file = sys.argv[1] if len(sys.argv) > 1 else "string_dashboard.py"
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
    required_methods = {"strip", "upper", "replace", "split", "title", "join", "center", "ljust", "rjust"}
    missing_methods = sorted(required_methods - called_methods)
    if missing_methods:
        print(
            "❌ Test Failed: Missing required string methods: "
            f"{', '.join(missing_methods)}"
        )
        print("   Hint: Complete Points 2–6 using the specified string methods.")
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
        "TELEMETRY DASHBOARD".center(36, "="),
        "Component".ljust(20) + "Status".rjust(16),
        "-" * 36,
        "Solar Inverter 01".ljust(20) + "ONLINE".rjust(16),
        "Zone: B | Year: 2026 | Rev: 6202",
        "Summary: inv 2026 zone b | solar inverter 01 | online",
        "=" * 36,
    ]

    for line in expected_lines:
        if line not in output:
            print(f"❌ Test Failed: Expected line not found in output:\n   Expected: {line}\n   Actual:\n{output}")
            sys.exit(1)

    print("✅ All tests passed successfully!")
    print(f"Output received:\n{output}")


if __name__ == "__main__":
    run_test()
