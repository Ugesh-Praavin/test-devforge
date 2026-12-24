# smoke

A minimal Python smoke-test repository configured for `pytest`.

## Repository Structure

- `pyproject.toml` — configures `pytest` to discover tests in `tests/`.
- `smoke.txt` — marker file containing `ready`.
- `tests/test_smoke.py` — smoke test (`test_smoke_file`) verifying that `smoke.txt` contains non-empty text.

## Running Tests

Run the test suite with `pytest`:

```bash
pytest
```

## Author

Ugesh Praavin
