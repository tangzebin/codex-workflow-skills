# License Selection

Licensing is a user-owned decision. Do not silently choose one when the user has not indicated intent.

## Safe Workflow

1. Check existing `LICENSE`, package metadata, and README license references.
2. If a license exists, keep fields consistent with it.
3. If no license exists and the user did not choose one, ask for the license unless the user explicitly forbids questions.
4. If questions are forbidden, document the gap instead of fabricating legal intent.

## Common Options

- MIT: permissive, simple attribution requirement.
- Apache-2.0: permissive with explicit patent grant.
- BSD-2-Clause or BSD-3-Clause: permissive alternatives.
- GPL-3.0: copyleft; derivative works must follow GPL terms.
- AGPL-3.0: network-service-oriented copyleft.

## Metadata Consistency

Keep these aligned:

- `LICENSE` file.
- README License section.
- `package.json` `license`.
- `pyproject.toml` license metadata.
- Any release notes or marketplace metadata.
