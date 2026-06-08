# Repository Guidance

This repository contains Codex skills. Keep edits scoped and preserve trigger quality.

## Commands

Run before finalizing changes:

```bash
python -m unittest tests.test_skill_scripts
python scripts/validate_all.py
```

## Skill Rules

- Keep `SKILL.md` concise and workflow-oriented.
- Put long examples in `references/`.
- Add scripts only when deterministic behavior matters.
- Add or update tests for Python scripts.
- Make `description` clear enough for implicit invocation.
- Keep `agents/openai.yaml` default prompts in the form `Use $skill-name ...`.
