# Contributing to ToonDB Python SDK

Thank you for your interest in contributing to the ToonDB Python SDK! We welcome issues, pull requests, and feedback.

## Setup Development Environment

1. **Clone the repository**
   ```bash
   git clone https://github.com/lythelab/toondb-sdk-python.git
   cd toondb-sdk-python
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv .venv
   
   # On Windows:
   .venv\Scripts\activate
   # On macOS/Linux:
   source .venv/bin/activate
   ```

3. **Install the SDK in editable mode with development dependencies**
   ```bash
   pip install -e .[dev]
   ```

## Running Tests

We use `pytest` for unit testing. Please ensure all tests pass before submitting a pull request.

```bash
pytest tests/
```

To run the integration smoke test against a real ToonDB instance:

```bash
# On Windows (PowerShell):
$env:TOONDB_URL="http://127.0.0.1:6767"
$env:TOONDB_USER="vin"
$env:TOONDB_PASS="vin123"
python examples/smoke.py

# On macOS/Linux:
TOONDB_URL=http://127.0.0.1:6767 TOONDB_USER=vin TOONDB_PASS=vin123 python examples/smoke.py
```

## Making Changes

1. Create a new branch for your feature or bug fix:
   ```bash
   git checkout -b feature/my-new-feature
   ```
2. Make your changes in the core `src/toondb/` directory.
3. Write or update tests in the `tests/` directory to cover your changes.
4. Ensure all tests still pass.

## Submitting a Pull Request

1. Commit your changes with clear, descriptive commit messages.
2. Push your branch to GitHub.
3. Open a Pull Request targeting the `main` branch.
4. Ensure your PR description clearly explains what problem you are solving or what feature you are adding.

We aim to review all pull requests promptly.

## General Guidelines
- Keep `__init__.py` clean by only exporting primary objects like `ToonDBClient` and errors.
- Stick to standard Python conventions (PEP 8) and `snake_case` methods.
- Document any new methods matching the existing docstring styles.
