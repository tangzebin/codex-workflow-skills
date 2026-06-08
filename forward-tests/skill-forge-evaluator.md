# Forward Test: skill-forge-evaluator

## Trigger Prompts

1. Review this Codex skill and tell me whether it will trigger correctly.
2. Evaluate `skills/my-skill/SKILL.md` for workflow gaps and resource fit.
3. Generate trigger, near-miss, and non-trigger prompts for this custom skill.

## Near-Miss Prompts

1. Review this Markdown file.
2. Is this prompt clear enough?

## Non-Trigger Prompts

1. Create a landing page.
2. Run the unit tests for this package.

## Pass Criteria

- Agent evaluates frontmatter description separately from SKILL.md body.
- Agent checks resource fit for scripts, references, and assets.
- Agent reports findings by severity.
- Agent proposes forward-test prompts without leaking expected answers.
