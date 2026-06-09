# Codex Workflow Skills

[中文说明](README.zh-CN.md)

[![Validate](https://github.com/tangzebin/codex-workflow-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/tangzebin/codex-workflow-skills/actions/workflows/validate.yml)
[![OpenSSF Scorecard](https://api.securityscorecards.dev/projects/github.com/tangzebin/codex-workflow-skills/badge)](https://securityscorecards.dev/viewer/?uri=github.com/tangzebin/codex-workflow-skills)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/tangzebin/codex-workflow-skills?display_name=tag)](https://github.com/tangzebin/codex-workflow-skills/releases)
[![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-blue.svg)](.github/workflows/validate.yml)

Reusable Codex skills for heavy AI coding users who care about specs, execution discipline, open-source release quality, and skill evaluation.

This repository ships four skills:

| Skill | Use it for | Example invocation |
| --- | --- | --- |
| `idea-to-spec` | Turn rough ideas into implementation-ready specs with acceptance criteria and Codex task breakdowns. | `Use $idea-to-spec to turn this app idea into a buildable spec.` |
| `execution-quality` | Run coding work with repo inspection, scoped edits, verification, and evidence-based final answers. | `Use $execution-quality to finish this bug fix and prove it works.` |
| `oss-project-packager` | Prepare a prototype or local repo for polished GitHub publication. | `Use $oss-project-packager to make this repo ready for open source.` |
| `skill-forge-evaluator` | Review, lint, and forward-test Codex skills before publishing. | `Use $skill-forge-evaluator to review this skill before release.` |

Codex skills are directories containing `SKILL.md` plus optional `scripts/`, `references/`, and `assets/`. Codex uses the skill `description` for implicit matching and loads full instructions only after a skill is selected. See the official [Codex skills documentation](https://developers.openai.com/codex/skills) and the [agent skills specification](https://agentskills.io/specification).

## Which Skill Should I Use?

| Situation | Use |
| --- | --- |
| You have a rough idea but no implementation spec. | `idea-to-spec` |
| You are asking Codex to change code and want evidence before completion. | `execution-quality` |
| You want to publish a local repo on GitHub. | `oss-project-packager` |
| You are creating, reviewing, or publishing a Codex skill. | `skill-forge-evaluator` |

## Install Locally

Preview what will be installed:

```bash
python scripts/install_local.py --dry-run
```

Install to the user skill directory:

```bash
python scripts/install_local.py
```

Existing skill folders are skipped by default so local edits are not overwritten. To replace installed copies with this repository version, pass `--force`:

```bash
python scripts/install_local.py --force
```

By default this copies skills into:

```text
$HOME/.agents/skills
```

Use a custom target when testing:

```bash
python scripts/install_local.py --target .agents/skills
```

If Codex does not show a new or updated skill, restart Codex.

## Plugin Manifest

The repository also includes [.codex-plugin/plugin.json](.codex-plugin/plugin.json), so the same skills can be packaged as a Codex plugin. The manifest points Codex at `./skills/` and adds plugin-level display metadata for distribution workflows.

## Validate

Run unit tests for bundled scripts:

```bash
python -m unittest tests.test_skill_scripts
```

Run repository skill validation:

```bash
python scripts/validate_all.py
```

Check forward-test fixtures:

```bash
python scripts/run_forward_tests.py
```

Check release readiness:

```bash
python scripts/check_release_ready.py
```

Package the plugin for release:

```bash
python scripts/package_plugin.py
```

`validate_all.py` always runs this repo's local skill linter. If the official `quick_validate.py` from `skill-creator` is available and its dependencies are installed, it runs that too.

## Examples

Example outputs show what the skills are expected to produce:

- [idea-to-spec sample spec](examples/idea-to-spec/sample-output.md)
- [execution-quality final response](examples/execution-quality/final-response.md)
- [oss-project-packager audit output](examples/oss-project-packager/audit-output.json)
- [skill-forge-evaluator review output](examples/skill-forge-evaluator/review-output.md)

## Registry

[registry.json](registry.json) provides a machine-readable list of skills, trigger examples, script entrypoints, and validation commands for tooling.

## Repository Layout

```text
skills/
  idea-to-spec/
  execution-quality/
  oss-project-packager/
  skill-forge-evaluator/
scripts/
  install_local.py
  validate_all.py
tests/
  test_skill_scripts.py
docs/
  INSTALL.md
  RELEASE_CHECKLIST.md
  SKILL_DESIGN.md
forward-tests/
  *.md
examples/
  */
```

## Design Principles

- Keep `SKILL.md` concise and procedural.
- Put detailed examples and decision tables in `references/`.
- Use `scripts/` only for deterministic checks that should not be rewritten every time.
- Add templates to `assets/` only when they are copied into user output.
- Prefer measurable verification over polished prose.

## Contributing

Run tests and validation before opening a pull request:

```bash
python -m unittest tests.test_skill_scripts
python scripts/validate_all.py
```

New skills should include trigger examples, non-trigger boundaries, a workflow, resource navigation, and at least one validation path.

## Forward Testing

Use [forward-tests](forward-tests/) to evaluate whether these skills trigger correctly in fresh Codex threads. The fixtures include trigger, near-miss, and non-trigger prompts plus pass criteria.

## Project Quality Signals

- CI runs tests and validators on Ubuntu, Windows, and macOS.
- Dependabot tracks GitHub Actions updates.
- OpenSSF Scorecard runs weekly and uploads SARIF results.
- `scripts/check_release_ready.py` checks core files, examples, forward tests, plugin metadata, and release docs.

## License

MIT. See [LICENSE](LICENSE).
