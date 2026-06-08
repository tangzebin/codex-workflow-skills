# Acceptance Criteria Patterns

Strong criteria are observable, falsifiable, and tied to user value.

## Strong Patterns

- Given `<state>`, when `<action>` occurs, then `<observable result>` happens.
- The command exits with code `<code>` and prints `<message>` when `<condition>` is true.
- The UI displays `<state>` within `<constraint>` after `<interaction>`.
- The generated file includes `<section>` and contains no `<placeholder>`.
- The workflow runs `<verification command>` successfully.

## Weak Phrases

Rewrite criteria that rely on these phrases without evidence:

- works well
- better
- easy
- simple
- user-friendly
- polished
- robust
- fast

## Rewrite Examples

Weak:

- The README is polished.

Strong:

- The README includes purpose, installation, quick start, configuration, tests, and license sections with no TODO placeholders.

Weak:

- The feature is easy to use.

Strong:

- A first-time user can complete the primary action from the initial screen without opening a settings page.
