# Example: idea-to-spec Output

## Problem

Developers often start Codex implementation from a vague idea, which leads to partial work, unclear scope, and weak verification. The project needs a CLI that audits a repository before open-source release.

## Goals

- Detect missing open-source readiness files.
- Report package metadata gaps.
- Provide clear next actions before publishing.

## Non-Goals

- Do not publish to GitHub.
- Do not choose a license automatically.
- Do not rewrite application source code.

## Requirements

- The CLI must inspect README, license, contribution, security, changelog, and issue template files.
- The CLI must detect npm package metadata gaps for description, license, repository, and keywords.
- The CLI must emit JSON for automation.

## Acceptance Criteria

- Given a repo with `README.md` but no `LICENSE`, the report lists `LICENSE` under missing files.
- Given a `package.json` without `repository`, the report lists `repository` under metadata gaps.
- Given all required files and metadata, the report sets `publish_ready` to true.

## Risks

- License selection is legal intent and must remain user-owned.
- Ecosystem-specific package rules can grow; keep deep checks in references or focused scripts.

## Implementation Tasks

- Add audit script for file and metadata checks; verify with unit tests.
- Add README guidance for interpreting report fields; verify by running the script on this repo.

## Verification

- Run `python -m unittest tests.test_skill_scripts`.
- Run `python skills/oss-project-packager/scripts/audit_repo.py .`.
