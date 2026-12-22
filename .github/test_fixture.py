import ast
import os
from pathlib import Path

source = Path("fixtures/counter.py").read_text(encoding="utf-8")
expected = int(os.environ["EXPECTED"])
if ast.dump(ast.parse(source)) != ast.dump(ast.parse(f"VALUE = {expected}")):
    raise SystemExit(f"Expected a single assignment VALUE = {expected}")
