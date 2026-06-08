# Worktree Safety

Use this whenever the repo may contain user changes.

## Before Editing

- Run `git status --short` when the directory is a git repository.
- Inspect files before patching if they are already modified.
- Treat unknown changes as user-owned.

## During Editing

- Do not run destructive commands such as `git reset --hard`, broad `git checkout --`, or recursive deletes unless explicitly requested.
- Do not reformat unrelated files.
- Keep edits scoped to files required by the task.
- If a tool rewrites a file unexpectedly, inspect the diff before continuing.

## If User Changes Conflict

- Work with the existing changes when possible.
- Ask only if the conflict makes the task impossible or would require discarding user work.
- Report any unresolved conflict plainly.
