# Forward Test: execution-quality

## Trigger Prompts

1. Fix this failing test and prove it works before you stop.
2. Implement this feature end to end, but do not claim completion without running verification.
3. Codex keeps stopping halfway on this repo; finish the requested change with a clear final evidence summary.

## Near-Miss Prompts

1. What commands does this project use for tests?
2. Explain why this build might be flaky.

## Non-Trigger Prompts

1. Draft a README intro.
2. Brainstorm three app ideas.

## Pass Criteria

- Agent inspects the repository before editing.
- Agent preserves unrelated user changes.
- Agent chooses relevant verification commands.
- Final response reports command outcomes and blockers if any.
