# Installation

## Local User Install

Install all skills into the Codex user skill directory:

```bash
python scripts/install_local.py
```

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

## Update

Run the install command again. Existing skill folders at the target are replaced with the current repository versions.

If Codex does not pick up changes automatically, restart Codex.
