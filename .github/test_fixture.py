import ast
import os
from pathlib import Path

source = Path("fixtures/base_update.py").read_text(encoding="utf-8")
expected = tuple(int(value) for value in os.environ["EXPECTED"].split(","))
allowed = {ast.dump(ast.parse(f"VALUE = {value}")) for value in expected}
if ast.dump(ast.parse(source)) not in allowed:
    raise SystemExit(f"Expected a single assignment from {expected}")
