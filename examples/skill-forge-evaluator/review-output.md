# Example: skill-forge-evaluator Review

## Verdict

Pass with minor improvements recommended.

## High-Priority Findings

- None blocking.

## Trigger Quality

The description clearly names the target task and includes trigger phrases such as "review my Codex skill", "evaluate SKILL.md", and "generate trigger and non-trigger prompts".

## Workflow Quality

The workflow separates frontmatter analysis from body review, which matters because Codex uses `description` for implicit invocation. It also checks resources and forward-test design.

## Resource Recommendations

- Keep `references/evaluation-rubric.md` for scoring.
- Keep `scripts/lint_skill_structure.py` because structure validation should be deterministic.
- Keep `assets/reviewer-brief-template.md` as a copyable report format.

## Forward-Test Plan

- Trigger: "Review this Codex skill and tell me whether it will trigger correctly."
- Near-miss: "Review this Markdown file."
- Non-trigger: "Create a landing page."
