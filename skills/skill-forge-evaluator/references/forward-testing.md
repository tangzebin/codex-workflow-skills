# Forward Testing

Forward tests should show whether a skill helps a fresh agent solve realistic tasks.

## Test Prompt Rules

- Use user-style prompts.
- Pass raw artifacts or paths, not reviewer conclusions.
- Do not include the expected answer unless the task is to compare against a known fixture.
- Include enough context for the task to be possible.
- Keep each test focused on one skill boundary.

## Prompt Set

Create:

- Trigger prompts: should invoke the skill.
- Near-miss prompts: may invoke only if the artifact confirms relevance.
- Non-trigger prompts: should not invoke the skill.

## Failure Criteria

A skill fails forward testing when:

- The agent does not use the skill for clear trigger prompts.
- The agent uses the skill for broad unrelated prompts.
- The agent misses required resources.
- The output cannot be verified.
- Success depends on information leaked by the tester.

## Review After Test

Inspect:

- What the agent loaded.
- What steps it followed.
- Whether it validated output.
- Whether changes matched the skill's stated purpose.
