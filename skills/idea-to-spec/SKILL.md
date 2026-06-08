---
name: idea-to-spec
description: Use when Codex needs to turn a rough product, feature, automation, tool, documentation, or repository idea into an implementation-ready specification before coding. Trigger for prompts like "turn this idea into a spec", "write requirements and acceptance criteria", "break this vague request into Codex tasks", "define scope before implementation", or "make this idea ready for agents to build".
---

# Idea To Spec

Transform vague ideas into implementation-grade specs that Codex agents can execute. The output must reduce ambiguity, define measurable acceptance criteria, and split work into verifiable tasks.

## Workflow

1. Inspect available context first: current repo files, existing docs, the user's raw idea, and any constraints already stated.
2. Decide whether one clarification question is necessary. If the user asks not to stop or details are recoverable from context, continue with explicit assumptions instead of blocking.
3. Define the problem, target users, goals, non-goals, constraints, and success criteria before proposing implementation.
4. Write the spec using `references/spec-template.md`. If creating a file, start from `assets/spec.md.template`.
5. Make acceptance criteria measurable. Use `references/acceptance-criteria-patterns.md` when criteria sound like "works well", "better", "easy", or "polished".
6. Split implementation into Codex-friendly tasks using `references/codex-task-breakdown.md`: each task needs inputs, outputs, dependencies, and verification.
7. Surface risks, assumptions, missing assets, external dependencies, and decisions that would change scope.
8. If a spec file is created, run:

```bash
python <skill-dir>/scripts/spec_lint.py <path-to-spec.md>
```

Fix all lint failures before handing off the spec.

## Output Contract

Produce a spec with these sections:

- Problem
- Goals
- Non-Goals
- Requirements
- Acceptance Criteria
- Risks
- Implementation Tasks
- Verification

For small tasks, keep each section concise. For larger projects, split into multiple specs rather than creating one broad document that mixes unrelated systems.

## Resource Map

- `references/spec-template.md`: canonical spec structure.
- `references/question-bank.md`: targeted clarification questions by project type.
- `references/acceptance-criteria-patterns.md`: strong and weak criteria examples.
- `references/codex-task-breakdown.md`: task splitting rules for agent execution.
- `assets/spec.md.template`: copyable Markdown skeleton.
- `scripts/spec_lint.py`: deterministic lint for missing sections, placeholders, and vague criteria.
