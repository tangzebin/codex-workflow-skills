---
name: skill-forge-evaluator
description: Use when Codex needs to review, validate, improve, or forward-test a Codex/AI skill before publishing. Trigger for prompts like "review my Codex skill", "will this skill trigger correctly", "evaluate SKILL.md", "stress-test this skill design", "generate trigger and non-trigger prompts", or "check whether this skill needs scripts, references, or assets".
---

# Skill Forge Evaluator

Evaluate Codex skills as reusable agent workflows, not generic Markdown. Focus on trigger quality, workflow enforceability, progressive disclosure, resources, validation integrity, and publish-readiness.

## Workflow

1. Identify the intended users, supported tasks, and non-goals.
2. Inspect `SKILL.md` frontmatter first. The `description` controls discovery, so it must include what the skill does and when to use it.
3. Run the structural lint when a skill directory is available:

```bash
python <skill-dir>/scripts/lint_skill_structure.py <path-to-skill-folder>
```

4. Evaluate the body against `references/evaluation-rubric.md`: enforceable workflow, context efficiency, resource navigation, safety, and verification.
5. Check resource fit with `references/skill-patterns.md`: scripts for deterministic repeated operations, references for conditional knowledge, assets for reusable output files.
6. Generate trigger, near-miss, and non-trigger prompts. The skill should fire for the first group, maybe fire only with context for near-misses, and avoid non-trigger prompts.
7. Design forward tests using `references/forward-testing.md`. Do not leak the intended answer or reviewer conclusions into test prompts.
8. Report findings by severity: trigger risk, workflow ambiguity, validation gap, redundancy, missing resources, and maintainability.
9. Recommend concrete edits. Do not rewrite the whole skill unless the user explicitly asks.

## Output Contract

Use `assets/reviewer-brief-template.md` for reviews. Include:

- Overall verdict.
- High-priority findings.
- Trigger prompt set.
- Non-trigger prompt set.
- Resource recommendations.
- Validation or forward-test plan.

## Resource Map

- `references/evaluation-rubric.md`: scoring and severity criteria.
- `references/skill-patterns.md`: strong and weak skill design patterns.
- `references/forward-testing.md`: clean forward-test prompt design.
- `assets/reviewer-brief-template.md`: report structure.
- `scripts/lint_skill_structure.py`: structural validator for skill folders.
