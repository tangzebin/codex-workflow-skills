# Forward Tests

These fixtures help evaluate whether the skills trigger correctly and produce useful outputs.

Use them with fresh Codex threads or subagents. Pass the raw prompt and relevant repository path. Do not include expected answers in the agent prompt; use the pass/fail criteria after the run.

## Run Pattern

1. Start a fresh Codex thread.
2. Use one prompt from a fixture file.
3. Let Codex decide whether to invoke a skill.
4. Compare the result with the fixture's expected skill and pass criteria.

## Fixtures

- [idea-to-spec.md](idea-to-spec.md)
- [execution-quality.md](execution-quality.md)
- [oss-project-packager.md](oss-project-packager.md)
- [skill-forge-evaluator.md](skill-forge-evaluator.md)

## Evaluation Notes

- Trigger prompts should cause the matching skill to be used.
- Near-miss prompts should use the skill only if the artifact confirms relevance.
- Non-trigger prompts should not use the skill.
- A pass requires useful workflow behavior, not just mentioning the skill name.
