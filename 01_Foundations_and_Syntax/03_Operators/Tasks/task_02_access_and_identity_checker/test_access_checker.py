"""Automated test runner for Task 2: Security Access & Identity Checker."""

import ast
import subprocess
import sys
from pathlib import Path


def run_test():
    """Validate comparison, logical, identity, and membership operators in access_checker.py."""
    target_file = sys.argv[1] if len(sys.argv) > 1 else "access_checker.py"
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

    cmp_ops = {type(op) for node in ast.walk(tree) if isinstance(node, ast.Compare) for op in node.ops}
    bool_ops = {type(node.op) for node in ast.walk(tree) if isinstance(node, ast.BoolOp)}
    unary_ops = {type(node.op) for node in ast.walk(tree) if isinstance(node, ast.UnaryOp)}

    required_cmp = {
        ast.GtE: ">=",
        ast.Gt: ">",
        ast.LtE: "<=",
        ast.NotEq: "!=",
        ast.Eq: "==",
        ast.Is: "is",
        ast.IsNot: "is not",
        ast.In: "in",
        ast.NotIn: "not in",
    }
    missing = [sym for op_cls, sym in required_cmp.items() if op_cls not in cmp_ops]
    if ast.And not in bool_ops:
        missing.append("and")
    if ast.Or not in bool_ops:
        missing.append("or")
    if ast.Not not in unary_ops:
        missing.append("not")

    if missing:
        print(f"❌ Test Failed: Missing required operators: {', '.join(missing)}")
        print("   Hint: Complete Points 2–5 using comparison, logical, identity, and membership operators.")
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
        "Overheating: False | Above Min: True | Temp Safe: True",
        "Full Access: False | Partial Access: True | Account Disabled: True",
        "Same Log Values (==): True | Alias Same Object (is): True | Backup Different Object (is not): True",
        "Current User Allowed (in): True | Guest Blocked (not in): True",
    ]

    for line in expected_lines:
        if line not in output:
            print(f"❌ Test Failed: Expected line not found in output:\n   Expected: {line}\n   Actual:\n{output}")
            sys.exit(1)

    print("✅ All tests passed successfully!")
    print(f"Output received:\n{output}")


if __name__ == "__main__":
    run_test()
