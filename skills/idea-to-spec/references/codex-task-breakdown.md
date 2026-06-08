# Codex Task Breakdown

Split implementation so each task can be assigned, reviewed, and verified independently.

## Good Task Shape

Each task should include:

- Purpose: why the task exists.
- Scope: files or modules likely touched.
- Inputs: decisions, assets, APIs, or previous tasks required.
- Output: concrete artifact or behavior.
- Verification: command, test, screenshot, or manual check.

## Splitting Rules

- Separate design, data model, API, UI, documentation, and release work when they can be verified independently.
- Keep task boundaries aligned to ownership and files where possible.
- Avoid tasks named "misc cleanup", "final polish", or "finish feature".
- Put shared contracts before consumers.
- Put tests near the behavior they prove.

## Dependency Language

Use explicit dependencies:

- "Depends on Task 1 schema."
- "Can run in parallel with Task 3."
- "Must wait for API contract approval."

## Verification Examples

- Run `npm test -- user-flow.test.ts`.
- Run `python -m unittest tests.test_skill_scripts`.
- Open the local app and verify the primary screen at 375px and 1440px.
- Confirm generated Markdown contains no TODO markers.
