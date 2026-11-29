# Quality

- Keep validation functions pure where practical and keep I/O at parser/report boundaries.
- Sort findings deterministically before reporting or displaying them.
- Reject unsupported formats and unknown rule types with clear `ValueError` messages.
- Do not catch and hide unexpected exceptions in the CLI: convert known user/configuration errors into a clear message and exit code 2.
- Add a regression test whenever fixing a rule or report defect.
- Keep the implementation focused; defer plugins, dashboards, and remote transports unless required.
