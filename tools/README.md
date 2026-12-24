# Fixture check

Run these commands from the repository root. By default, `check_fixture.py` runs the fixture check in pull request (PR) mode with `EXPECTED=42`:

```sh
python tools/check_fixture.py
```

For a push to `main`, use push mode with `EXPECTED=0,42`:

```sh
python tools/check_fixture.py --push
```

## Machine-readable output

Add `--json` to either mode:

```sh
python tools/check_fixture.py --json
python tools/check_fixture.py --push --json
```

With `--json`, the helper suppresses the fixture check's standard output and standard error and prints one JSON object. For example, a successful default run prints:

```json
{"mode": "pr", "passed": true, "exit_code": 0}
```

- `mode` (string): `"pr"` by default or `"push"` with `--push`.
- `passed` (boolean): `true` if the fixture check returned `0`; otherwise `false`.
- `exit_code` (integer): the fixture check's return code.

With or without `--json`, the helper exits with the fixture check's status: zero means success; nonzero means the check did not pass.
