import subprocess
import sys
from pathlib import Path

def run(name):
    result = subprocess.run([sys.executable, "-B", str(Path(__file__).with_name(name))],
                            capture_output=True, text=True, timeout=8)
    if result.returncode:
        sys.exit(result.stderr)
    return result.stdout.strip()

import ast
tree = ast.parse(Path(__file__).with_name("exercise.py").read_text(encoding="utf-8"))
if any(isinstance(node, ast.Constant) and node.value is Ellipsis for node in ast.walk(tree)):
    sys.exit("Replace the three dots in exercise.py first.")
actual = run("exercise.py")
target = run("solution.py")
if actual != target:
    print("Expected:", target, "Received:", actual, sep="\n")
    sys.exit("Try again. Check the order, spelling and type of your result.")
print("PASS • Now try a different input.")
