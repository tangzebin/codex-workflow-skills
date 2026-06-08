# Skill Patterns

## Strong Description

Names the action, task context, and trigger phrases:

> Use when Codex needs to rotate, split, merge, or extract pages from PDF files, especially for prompts mentioning PDF editing, page ranges, or document cleanup.

## Weak Description

Too generic:

> Helps with PDFs.

## Resource Selection

- Use `scripts/` for deterministic repeated operations, fragile file edits, or checks that should not be reimplemented from scratch.
- Use `references/` for detailed guidance loaded only in relevant cases.
- Use `assets/` for templates, boilerplate, images, or files copied into user output.

## Progressive Disclosure

Keep SKILL.md focused on:

- What to do first.
- Decision points.
- Which resource to load when.
- Validation and final output requirements.

Move examples, schemas, long tables, and variant-specific details into references.

## Red Flags

- Frontmatter says "use for anything related to X".
- Body explains the domain but not the workflow.
- References exist but SKILL.md never tells Codex when to read them.
- Scripts are included but no command examples exist.
- Validation only says "check quality".
