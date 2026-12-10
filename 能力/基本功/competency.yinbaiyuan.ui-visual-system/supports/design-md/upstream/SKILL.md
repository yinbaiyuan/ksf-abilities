---
name: design-md
description: Use when creating, implementing, reviewing, or revising a website, application UI, frontend, visual design system, design tokens, brand styling, or a project DESIGN.md; also use when a repository already contains DESIGN.md or the user mentions Google Labs DESIGN.md.
---

# Google DESIGN.md

## Overview

Use Google's DESIGN.md format as the project-level source of truth for visual identity. Give every project its own decisions; this skill supplies a format, not a fixed aesthetic.

## Quick Reference

| Situation | Action |
|---|---|
| `DESIGN.md` exists | Read it before visual work and follow it. |
| New app, site, major screen, or design system | Create or update root-level `DESIGN.md` before implementation. |
| Narrow UI fix | Read an existing file; create none unless reusable design decisions change. |
| UI audit | Report concrete drift between the implementation and `DESIGN.md`. |
| Explicit DESIGN.md request | Author or revise it, then lint it. |

## Workflow

1. Inspect the brief, audience, code, components, styles, fonts, imagery, and brand assets.
2. When authoring or auditing, read [references/spec.md](references/spec.md). Read [references/philosophy.md](references/philosophy.md) when rationale is vague. Use [references/example.md](references/example.md) only for structure.
3. Write exactly `DESIGN.md`, normally at the repository root.
4. Put normative tokens in opening YAML frontmatter: `version: alpha`, `name`, and relevant `colors`, `typography`, `rounded`, `spacing`, and `components`.
5. Put prose in canonical order: Overview, Colors, Typography, Layout, Elevation & Depth, Shapes, Components, Do's and Don'ts.
6. State a specific visual reference, audience, density, hierarchy, and exclusions. Avoid relying on generic adjectives such as "modern, clean, premium."
7. Map implementation values to tokens while preserving established project conventions.
8. Validate every authoring change:
   ```bash
   designmd lint DESIGN.md
   ```
   Fallback: `npx -y @google/design.md@0.3.0 lint DESIGN.md`. Resolve errors and deliberately review warnings.
9. For revisions, use `designmd diff DESIGN-before.md DESIGN.md`. Export Tailwind or DTCG tokens only when the project needs them.
10. Verify the rendered UI. Lint validates the document, not implementation fidelity.

## Contract

- YAML frontmatter starts on line 1 between exact `---` lines.
- Tokens are normative; prose explains purpose and judgment.
- References use `{path.to.token}`.
- Keep product requirements, API behavior, and engineering policy outside this visual-identity file.
- Project DESIGN.md overrides the bundled example and general stylistic preferences.

## Common Mistakes

| Mistake | Correction |
|---|---|
| `DESIGN_CONTEXT.md` or another name | Use exactly `DESIGN.md`. |
| Token YAML inside Markdown code blocks | Move it to opening frontmatter. |
| Invented metadata without standard groups | Follow the official schema. |
| Sample colors copied into another product | Derive decisions from that product. |
| Generic style adjectives only | Name a concrete visual world and constraints. |
| Giant UX or requirements manual | Keep visual identity and reusable design rules. |
| Clean lint treated as visual proof | Inspect rendering and token use. |

## Source

References track Google Labs DESIGN.md alpha at commit `ea4a3240d4c0d06778b9e39efeb553851be27c17` and CLI 0.3.0. Use this bundled version unless the user requests an upgrade.
