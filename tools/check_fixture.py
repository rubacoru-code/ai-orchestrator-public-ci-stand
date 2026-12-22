import argparse
import json
import os
from pathlib import Path
import subprocess
import sys


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run the fixture check in pull request mode by default (EXPECTED=42).",
        epilog=(
            "Use --push for main branch mode (EXPECTED=0,42). "
            "The command returns the fixture check's exit status."
        ),
        allow_abbrev=False,
    )
    parser.add_argument(
        "--push",
        action="store_true",
        help="Run the fixture check in main branch mode (EXPECTED=0,42) instead of pull request mode (EXPECTED=42).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print a single JSON result and suppress output from the fixture check.",
    )
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parents[1]
    env = os.environ.copy()
    env["EXPECTED"] = "0,42" if args.push else "42"
    child_output = subprocess.DEVNULL if args.json else None

    result = subprocess.run(
        [sys.executable, str(repo_root / ".github" / "test_fixture.py")],
        cwd=repo_root,
        env=env,
        stdout=child_output,
        stderr=child_output,
        shell=False,
        check=False,
    )
    if args.json:
        print(json.dumps({
            "mode": "push" if args.push else "pr",
            "passed": result.returncode == 0,
            "exit_code": result.returncode,
        }))
    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
