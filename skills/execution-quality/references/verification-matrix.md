# Verification Matrix

Choose the smallest verification set that proves the changed behavior.

## Node or Web

- Install sanity: package manager lockfile matches command choice.
- Unit tests: `npm test`, `pnpm test`, `yarn test`, or targeted test command.
- Typecheck: `npm run typecheck` when available.
- Lint: `npm run lint` when available.
- Build: `npm run build` for app or package changes.
- Frontend visual check: open the local app and inspect changed screens when feasible.

## Python

- Unit tests: `python -m unittest` or `python -m pytest`.
- Formatting/linting: use repo-configured tools only.
- Package check: `python -m build` when packaging metadata changes.

## Rust

- Tests: `cargo test`.
- Lint: `cargo clippy` when configured or reasonable.
- Build: `cargo build`.

## Go

- Tests: `go test ./...`.
- Static checks: `go vet ./...`.

## Documentation or Skills

- Run available validators.
- Search for `TODO`, `TBD`, placeholder names, broken relative links, and stale examples.
- For Codex skills, run the skill-creator quick validator and any skill-local lint scripts.

## Verification Selection Rules

- Prefer targeted checks while iterating.
- Run broader checks before final response when shared behavior changed.
- Do not hide failed checks; report them with exact command and failure summary.
