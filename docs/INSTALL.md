# Installation

## Local User Install

Install all skills into the Codex user skill directory:

```bash
python scripts/install_local.py
```

Existing skill folders are skipped by default. The JSON output reports `installed`, `skipped`, and `overwritten` lists.

The default target is:

```text
$HOME/.agents/skills
```

On Windows, this usually resolves to:

```text
C:\Users\<you>\.agents\skills
```

## Repo-Scoped Install

To test the skills only inside one repository, install them into that repository:

```bash
python scripts/install_local.py --target .agents/skills
```

Codex scans `.agents/skills` from the current working directory up to the repository root.

## Dry Run

Preview without copying:

```bash
python scripts/install_local.py --dry-run
```

## List Installed Skills

```bash
python scripts/install_local.py --list
```

The output shows repository skills available to install and matching skills already present in the target directory.

## Backup and Restore

Back up installed skills before experimenting:

```bash
python scripts/install_local.py --backup
```

Restore from a backup path:

```bash
python scripts/install_local.py --restore <backup-path>
```

## Uninstall

Preview uninstalling skills managed by this repository:

```bash
python scripts/install_local.py --uninstall
```

Actually remove them:

```bash
python scripts/install_local.py --uninstall --force
```

## Update

Run the install command again. Existing skill folders at the target are skipped unless `--force` is used:

```bash
python scripts/install_local.py --force
```

If Codex does not pick up changes automatically, restart Codex.

## Plugin Packaging

This repository includes `.codex-plugin/plugin.json` for Codex plugin packaging. The manifest uses:

```json
"skills": "./skills/"
```

Use the direct skill install flow while developing locally. Use the plugin manifest when distributing the collection as an installable Codex plugin or marketplace entry.

## Validate Installation Artifacts

Before publishing or packaging, run:

```bash
python scripts/validate_all.py
python scripts/run_forward_tests.py
python scripts/check_release_ready.py
python scripts/package_plugin.py
```
