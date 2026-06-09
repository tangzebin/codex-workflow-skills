# Skill Design Notes

This repository targets heavy Codex users who want reusable workflow quality, not prompt snippets.

## Skill Boundaries

`idea-to-spec` stops before implementation unless the user explicitly asks to continue. Its value is measurable scope, acceptance criteria, and Codex-ready task breakdown.

`execution-quality` is for implementation discipline. It does not replace language-specific expertise; it forces repo inspection, user-change preservation, verification selection, and evidence-based closeout.

`oss-project-packager` prepares a repo for GitHub publication. It avoids silently choosing licenses or fabricating release history.

`skill-forge-evaluator` reviews Codex skills after or during creation. It complements `skill-creator` by focusing on trigger quality, resource fit, validation, and forward-test design.

## Resource Policy

- References hold detailed guidance that should be loaded conditionally.
- Scripts perform deterministic checks or detection.
- Assets are templates copied into user output.

## Validation Policy

Every Python script should have unit tests in `tests/test_skill_scripts.py`.

Every skill should pass:

```bash
python scripts/validate_all.py
```

Skill content should avoid placeholders, vague instructions, and missing resource navigation.

## Forward Testing

Fixtures live in `forward-tests/`. They are not expected answers; they are user-style prompts and pass/fail criteria for fresh-thread evaluation.

Run the static fixture check:

```bash
python scripts/run_forward_tests.py
```

Forward-test fixtures should be updated when a skill description changes meaningfully.
