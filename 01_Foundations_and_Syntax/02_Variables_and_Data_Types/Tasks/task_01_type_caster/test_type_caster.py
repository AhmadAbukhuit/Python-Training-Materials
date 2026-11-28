"""Automated test runner for Task 1: Telemetry Type Caster & Memory Inspector."""

import ast
import subprocess
import sys
from pathlib import Path


def run_test():
    """Validate AST usage and execution output for type_caster.py."""
    target_file = sys.argv[1] if len(sys.argv) > 1 else "type_caster.py"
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

    called_functions = {
        node.func.id
        for node in ast.walk(tree)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
    }
    required_functions = {"id", "type", "float", "int", "str"}
    missing_functions = sorted(required_functions - called_functions)
    if missing_functions:
        print(
            "❌ Test Failed: Missing required built-in function calls: "
            f"{', '.join(missing_functions)}"
        )
        print("   Hint: Complete Points 2–5 using id(), float(), int(), str(), and type().")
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
        "Panel: SOLAR_09 | Alias: SOLAR_09 | Same Memory ID: True",
        "Voltage: 240.75 | Type: <class 'float'>",
        "Packets: 1024 | Type: <class 'int'>",
        "Packets String: 1024 | Type: <class 'str'>",
        "Online: True | Type: <class 'bool'>",
    ]

    for line in expected_lines:
        if line not in output:
            print(f"❌ Test Failed: Expected line not found in output:\n   Expected: {line}\n   Actual:\n{output}")
            sys.exit(1)

    print("✅ All tests passed successfully!")
    print(f"Output received:\n{output}")


if __name__ == "__main__":
    run_test()
