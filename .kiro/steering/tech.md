# Technology

- Python 3.11 or newer.
- Packaging: setuptools via `pyproject.toml`; use pip or a virtual environment.
- YAML parsing: PyYAML.
- Tests: pytest.
- Optional lint/format: Ruff.
- Use type hints on public functions, dataclasses for domain data, and no untyped CLI/business-layer state.
- Prefer standard-library modules unless a third-party dependency materially simplifies the feature.
