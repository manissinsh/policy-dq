# Structure

- Package code is under `src/policy_dq`.
- `parsers` reads external formats, `rules` loads policies, `validators` evaluates rules, and `reporters` renders reports.
- CLI code calls the public API; business rules must not live in CLI functions.
- Unit tests mirror core modules in `tests/unit`; integration tests belong in `tests/integration`.
- Names use snake_case for modules/functions and PascalCase for classes.
- Every user-visible behavior should have a focused test and sample or example.
