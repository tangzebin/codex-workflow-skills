# Question Bank

Ask at most one question at a time. Prefer assumptions when the user wants momentum.

## Universal

- Who is the primary user?
- What outcome proves this worked?
- What should be explicitly out of scope?
- What existing behavior must not change?
- What deadline, platform, or dependency constrains the work?

## Frontend

- Which workflow is the first screen optimized for?
- Does the user need mobile, desktop, or both?
- What existing design system or component library should be followed?
- What visual state proves the feature is working?

## Backend or API

- What contract should clients depend on?
- What errors must be stable and user-visible?
- What data must be persisted, and where?
- What compatibility or migration risk exists?

## CLI or Developer Tool

- What command should a user run first?
- What should stdout, stderr, and exit codes communicate?
- What files may the tool read or write?
- What should dry-run mode show?

## Documentation or OSS

- Who is reading the document: new users, maintainers, or contributors?
- What is the smallest successful example?
- What assumptions should the README not hide?

## AI or Codex Workflow

- What task should trigger this workflow?
- What should not trigger it?
- What evidence should the agent provide before claiming completion?
