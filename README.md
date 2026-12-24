# Public CI sandbox

This repository contains only synthetic data for testing the protected pull request workflow.

## Run the CI check locally

From the repository root, run the command for the event you want to reproduce:

```sh
# Push to main: accept VALUE = 0 or VALUE = 42
EXPECTED=0,42 python3 .github/test_fixture.py

# Pull request targeting main: accept only VALUE = 42
EXPECTED=42 python3 .github/test_fixture.py
```

The check parses `fixtures/counter.py` without executing it. A successful run prints nothing and exits with status 0: the file parses as a single assignment of an allowed integer to `VALUE`. The current fixture is `VALUE = 42`, which satisfies both checks.
