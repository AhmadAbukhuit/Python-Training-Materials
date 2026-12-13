"""Automated test runner for Task 1: Warehouse Packing & Stock Calculator."""

import ast
import subprocess
import sys
from pathlib import Path


def run_test():
    """Validate operator usage in AST and execution output for warehouse_calculator.py."""
    target_file = sys.argv[1] if len(sys.argv) > 1 else "warehouse_calculator.py"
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

    bin_ops = {type(node.op) for node in ast.walk(tree) if isinstance(node, ast.BinOp)}
    aug_ops = {type(node.op) for node in ast.walk(tree) if isinstance(node, ast.AugAssign)}

    required_bin_ops = {
        ast.FloorDiv: "//",
        ast.Mod: "%",
        ast.Div: "/",
        ast.Mult: "*",
        ast.Pow: "**",
        ast.Add: "+",
        ast.Sub: "-",
    }
    missing_bin = [sym for op_cls, sym in required_bin_ops.items() if op_cls not in bin_ops]
    if missing_bin:
        print(f"❌ Test Failed: Missing required arithmetic operators: {', '.join(missing_bin)}")
        print("   Hint: Complete Points 2–3 using +, -, *, /, //, %, and **.")
        sys.exit(1)

    required_aug_ops = {
        ast.Add: "+=",
        ast.Sub: "-=",
        ast.Mult: "*=",
        ast.FloorDiv: "//=",
        ast.Mod: "%=",
    }
    missing_aug = [sym for op_cls, sym in required_aug_ops.items() if op_cls not in aug_ops]
    if missing_aug:
        print(f"❌ Test Failed: Missing required assignment operators: {', '.join(missing_aug)}")
        print("   Hint: Complete Point 4 using +=, -=, *=, //=, and %=.")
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
        "Full Boxes: 4 | Leftover Items: 5 | Exact Boxes: 4.83",
        "Total Weight: 72.5 kg | Storage Slots: 8",
        "Net Items After Delivery: 36",
        "Final Stock Counter: 3",
    ]

    for line in expected_lines:
        if line not in output:
            print(f"❌ Test Failed: Expected line not found in output:\n   Expected: {line}\n   Actual:\n{output}")
            sys.exit(1)

    print("✅ All tests passed successfully!")
    print(f"Output received:\n{output}")


if __name__ == "__main__":
    run_test()
