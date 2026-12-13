"""Automated test runner for Task 1: Interactive Store Receipt Generator."""

import ast
import subprocess
import sys
from pathlib import Path


def run_test():
    """Validate input/casting/f-string usage and simulated output for interactive_receipt.py."""
    target_file = sys.argv[1] if len(sys.argv) > 1 else "interactive_receipt.py"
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
    required_functions = {"input", "float", "int", "print"}
    missing = sorted(required_functions - called_functions)
    if missing:
        print(f"❌ Test Failed: Missing required function calls: {', '.join(missing)}")
        print("   Hint: Complete Points 1–3 using input(), float(), int(), and print().")
        sys.exit(1)

    has_fstring = any(isinstance(node, ast.JoinedStr) for node in ast.walk(tree))
    if not has_fstring:
        print("❌ Test Failed: Use f-strings (f\"...\") to format the receipt output.")
        sys.exit(1)

    simulated_input = "Alice\nWireless Mouse\n25.5\n3\n"
    process = subprocess.run(
        [sys.executable, str(target_path)],
        input=simulated_input,
        text=True,
        capture_output=True,
        check=False,
    )

    if process.returncode != 0:
        print("❌ Error: Script execution failed:")
        print(process.stderr)
        sys.exit(1)

    output = process.stdout
    expected_lines = [
        "=== RECEIPT FOR ALICE ===",
        "Item: Wireless Mouse (x3)",
        "Unit Price: $25.50",
        "Subtotal: $76.50",
        "Tax (8%): $6.12",
        "Total Due: $82.62",
    ]

    for line in expected_lines:
        if line not in output:
            print(f"❌ Test Failed: Expected line not found in output:\n   Expected: {line}\n   Actual:\n{output}")
            sys.exit(1)

    print("✅ All tests passed successfully!")
    print(f"Output received:\n{output.strip()}")


if __name__ == "__main__":
    run_test()
