# One-Click-Resume-Polisher

A small, solo-style CLI and library to quickly "polish" resumes using deterministic, rule-based transforms. It normalizes sections, upgrades weak verbs, trims fluff, and can tailor phrasing toward a target role (e.g., frontend, backend, data, product).

This repo is structured to mimic a real weekend/evening personal project with incremental commits.

## CLI

Usage (not executed here):

```
polish-resume <input> --role <role> [--format md|txt] --out <output>
```

Supported roles (initial): `frontend`, `backend`, `data`, `product`.

## Structure

- `src/` core library and CLI entry
- `profiles/` role keyword/phrasing profiles
- `examples/` sample inputs/outputs
- `tests/` test stubs (not executed)

## Notes

- Pure Python, no external deps for v0
- Deterministic transforms; no network or AI calls
- Intended as a foundation for later AI-assisted polishing

## License

TBD for now.

