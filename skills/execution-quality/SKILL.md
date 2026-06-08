---
name: execution-quality
description: Use when Codex is asked to implement, fix, refactor, or verify code end to end with disciplined execution quality. Trigger when the user asks for reliable completion, "do not stop halfway", "run tests", "prove it works", "finish this coding task", "make Codex more reliable", or when a task needs repo inspection, scoped edits, verification evidence, and a final closeout.
---

# Execution Quality

Run coding work as an evidence-backed workflow. The skill prevents incomplete edits, unverified claims, accidental user-change loss, and vague final answers.

## Workflow

1. Identify the requested outcome and concrete completion criteria. If ambiguous, state assumptions and continue unless the missing answer is risky.
2. Inspect the repo before editing: `git status --short`, project files, scripts, package manager, test setup, and existing conventions.
3. Run the detector when verification commands are not obvious:

```bash
python <skill-dir>/scripts/detect_project.py <repo-root>
```

4. Create a short checklist with one active step at a time for substantial work.
5. Preserve user work. Read `references/worktree-safety.md` before touching files in a dirty worktree.
6. For behavior changes or bug fixes, write or identify a failing test/reproduction before implementation when feasible.
7. Edit narrowly and follow local patterns. Do not introduce unrelated refactors.
8. Run the most relevant checks from `references/verification-matrix.md`: tests, typecheck, lint, build, smoke test, app/browser check, or package dry-run.
9. If verification fails, diagnose and fix the root cause. If blocked, report the exact command, failure, and next required input.
10. Before final response, use `references/final-response-checklist.md` to compare work against the original request and report evidence.

## Quality Bar

Do not claim completion only because files were edited. Completion requires one of:

- Verification passed.
- Verification is impossible in the current environment and the blocker is explicitly reported.
- The user requested an artifact that does not need execution, and the artifact has been reviewed for placeholders, contradictions, and missing sections.

## Resource Map

- `references/verification-matrix.md`: project-type command selection.
- `references/final-response-checklist.md`: evidence-based closeout.
- `references/worktree-safety.md`: dirty worktree and destructive-command guardrails.
- `scripts/detect_project.py`: reports ecosystem, frameworks, and likely verification commands.
