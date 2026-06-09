# Release Checklist

Use this before publishing to GitHub.

## Repository

- [ ] `README.md` explains purpose, skills, install, validation, and license.
- [ ] `README.zh-CN.md` explains purpose, install, validation, examples, and quality signals for Chinese readers.
- [ ] `LICENSE` exists and matches README.
- [ ] `.gitignore` excludes generated files only.
- [ ] Ignored/generated files such as `__pycache__/` are removed before creating archives.
- [ ] Tests pass.
- [ ] `scripts/validate_all.py` passes.
- [ ] `scripts/run_forward_tests.py` passes.
- [ ] `scripts/check_release_ready.py` passes.
- [ ] `scripts/package_plugin.py` creates a zip and `.sha256`.
- [ ] GitHub Actions validation is enabled.
- [ ] `.codex-plugin/plugin.json` metadata is current.
- [ ] `registry.json` matches the shipped skills.
- [ ] Dependabot is configured for GitHub Actions.
- [ ] OpenSSF Scorecard workflow is enabled.

## Skills

- [ ] Each skill has `SKILL.md` with `name` and scoped `description`.
- [ ] Each `agents/openai.yaml` default prompt mentions `$skill-name`.
- [ ] References are linked from `SKILL.md`.
- [ ] Scripts use only necessary dependencies.
- [ ] Assets are templates or files meant to be copied into output.
- [ ] Forward-test fixtures still match trigger descriptions.

## Publishing

- [ ] Create a GitHub repository.
- [ ] Push `main`.
- [ ] Add topics such as `codex`, `agent-skills`, `ai-workflows`, `developer-tools`.
- [ ] Create an initial release tag after validation.
- [ ] Include install and validation commands in release notes.
- [ ] Include links to `examples/` and `forward-tests/` in release notes.
- [ ] Upload the plugin zip and `.sha256` checksum.
