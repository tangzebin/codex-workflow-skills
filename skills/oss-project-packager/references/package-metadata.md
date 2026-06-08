# Package Metadata

Check only the ecosystems present in the repo.

## npm

Fields to inspect:

- `name`
- `version`
- `description`
- `license`
- `repository`
- `keywords`
- `bin`, `main`, `module`, or `exports`
- `files` when publishing a package
- `scripts.test`, `scripts.build`, `scripts.lint`

Validation examples:

- `npm pack --dry-run`
- `pnpm pack --dry-run`
- `npm publish --dry-run` when safe and authenticated behavior is understood

## Python

Files and fields:

- `pyproject.toml`
- project name and version
- description
- readme
- license
- classifiers
- project URLs

Validation examples:

- `python -m build`
- `python -m twine check dist/*`

## Rust

Fields:

- `Cargo.toml` package name, version, description, license, repository, readme, keywords, categories.

Validation:

- `cargo package --allow-dirty`

## Go

Fields:

- module path
- README install/import examples
- tagged release plan

Validation:

- `go test ./...`
