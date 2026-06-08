---
name: oss-project-packager
description: Use when Codex needs to prepare a local prototype, library, app, tool, skill collection, or repository for polished GitHub open-source publication. Trigger for prompts like "package this repo for GitHub", "prepare this project for open source", "make this repo look professional", "create README/license/examples/release checklist", or "turn this prototype into a publish-ready OSS project".
---

# OSS Project Packager

Prepare repositories for credible GitHub release. Focus on discoverability, first-run success, metadata, community files, and publish-readiness verification.

## Workflow

1. Inspect the repo first: files, entry points, package metadata, tests, build commands, current docs, license status, and `git status --short`.
2. Run the audit script:

```bash
python <skill-dir>/scripts/audit_repo.py <repo-root>
```

3. Identify the repo type: app, library, CLI, Codex skill collection, template, docs project, or example.
4. Decide documentation scope from `references/readme-checklist.md`. Do not create marketing copy that hides setup or limitations.
5. Handle licensing carefully. Use `references/license-selection.md`; do not invent a license or copyright holder when unclear.
6. Update or create core files: `README.md`, `.gitignore`, contribution guidance, security policy, changelog, issue templates, and PR template as appropriate.
7. Check ecosystem metadata with `references/package-metadata.md`: repository URL, license field, keywords, package include rules, entry points, and test/build commands.
8. Add examples or screenshots only when they help a user verify real behavior.
9. Run available validation: tests, build, lint, package dry-run, docs link checks, and skill validators when relevant.
10. Final output must list changed files, validation results, publish-readiness gaps, and recommended next release command.

## Resource Map

- `references/readme-checklist.md`: README requirements by project type.
- `references/license-selection.md`: license decision guardrails.
- `references/package-metadata.md`: npm, Python, Rust, Go, and generic metadata checks.
- `references/github-community-files.md`: community file guidance.
- `assets/templates/`: copyable templates for README, contributing, security, changelog, issues, and PRs.
- `scripts/audit_repo.py`: deterministic missing-file and metadata audit.
