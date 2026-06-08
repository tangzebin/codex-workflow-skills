# Contributing

Thanks for improving these Codex workflow skills.

## Development

Run the full local verification set before submitting changes:

```bash
python -m unittest tests.test_skill_scripts
python scripts/validate_all.py
```

## Skill Changes

- Keep `SKILL.md` concise and workflow-oriented.
- Put detailed examples in `references/`.
- Add tests for new Python scripts.
- Keep trigger descriptions specific enough for implicit invocation.
- Update `agents/openai.yaml` when skill names or user-facing summaries change.

## Pull Requests

Include:

- Summary of changed skills or scripts.
- Verification commands and results.
- Trigger impact when `description` changes.
- Screenshots only when UI assets are added.
