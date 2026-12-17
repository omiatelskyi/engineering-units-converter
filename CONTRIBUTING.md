# Contributing

Thank you for contributing. This project keeps a small, strict routine so
every change stays verifiable.

## Add a unit
1. Add the factor to the correct table in `units.py` (base unit per category).
2. Temperature is the only affine category — add it in `_temperature` instead.
3. Add a test in `test_units.py` against a published reference value.
4. Run `python -m unittest discover -v` — all tests must pass.

## Add a category
1. Create the factor table, register it in `convert`.
2. Document the base unit in README.md.
3. Tests for at least three pairs, including a round-trip test.

## Review checklist
- No new dependencies (standard library only)
- Reference value cited in the test comment
- README updated when the public API changes
