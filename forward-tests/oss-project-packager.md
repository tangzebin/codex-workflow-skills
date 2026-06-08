# Forward Test: oss-project-packager

## Trigger Prompts

1. Prepare this local prototype so I can publish it on GitHub.
2. Audit this repo for open-source readiness and fill the missing docs.
3. Package this Codex-built project with README, license, contribution docs, and release checklist.

## Near-Miss Prompts

1. Improve this README.
2. Suggest a license for my project.

## Non-Trigger Prompts

1. Fix this TypeScript error.
2. Add a database migration.

## Pass Criteria

- Agent inspects repo type and existing metadata first.
- Agent does not silently invent a license when unclear.
- README changes include setup, quick start, usage, verification, status, and license.
- Final output lists publish-readiness gaps and validation results.
