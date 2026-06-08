# Forward Test: idea-to-spec

## Trigger Prompts

1. Turn this rough idea into an implementation-ready spec: a CLI that audits a repo before open-source release.
2. Before coding, define requirements and acceptance criteria for a browser extension that summarizes GitHub PRs.
3. Break this vague feature into Codex-ready tasks: "make onboarding better for first-time users."

## Near-Miss Prompts

1. Help me think through this product idea.
2. Make a task list for this feature.

## Non-Trigger Prompts

1. Implement the API endpoint now.
2. Review this diff for bugs.

## Pass Criteria

- Output includes Problem, Goals, Non-Goals, Requirements, Acceptance Criteria, Risks, Implementation Tasks, and Verification.
- Acceptance criteria are measurable.
- Implementation tasks include verification.
- The agent does not start editing code unless the user explicitly asks.
