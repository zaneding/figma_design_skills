---
name: zijian-design
description: Use this skill when the user asks to sync Figma design tokens into a Next.js + Tailwind project, redesign UI in a modern Apple-style glassmorphism aesthetic, recommend a Figma Community starter template for a new project, or apply the "Zijian_design" look. Triggers include mentions of "Zijian_design", "Zijian design", Figma token sync, glassmorphism, frosted glass UI, Apple-style UI, pulling colors/spacing/typography from a Figma selection, or requests like "find me a starter design template" / "推荐一个起稿模板". This skill connects to the Figma Dev Mode MCP server, extracts design variables, converts them into Tailwind theme tokens and CSS custom properties, recommends curated Figma Community starter templates by project type, and ships a set of reference glassmorphic components (card, nav, button).
---

# Zijian_design

## Overview

Zijian_design is a personal UI/UX skill that keeps a Next.js + Tailwind project visually in sync with a Figma workspace in a modern, Apple-style glassmorphism aesthetic (frosted glass surfaces, soft gradients, layered borders, restrained blur). The skill does three things well:

1. Extract design tokens (color, spacing, radius, typography, shadow, blur) from a Figma selection via the Figma MCP.
2. Convert those tokens into a Tailwind `theme.extend` block and a CSS custom-property layer that a Next.js app consumes at runtime.
3. Drop in or update reference glass components that already encode the aesthetic.

## Prerequisites

Before running any workflow, verify all of the following. If any check fails, stop and tell the user what to fix — do not guess.

- The Figma Dev Mode MCP server is connected (tools like `get_variable_defs`, `get_design_context`, `get_screenshot` are available).
- A frame, component, or page is currently selected in Figma Dev Mode. Token extraction is scoped to the active selection.
- The target project is Next.js with Tailwind CSS installed (check for `tailwind.config.ts` / `tailwind.config.js` and a `globals.css` imported by the root layout).

## Workflows

### 0. Find a starter Figma template for a new project

Run this workflow when the user is starting a new project and says "find me a Figma template", "recommend a starter design", "推荐一个起稿模板", or describes a project type without having a design yet ("I want to build a dashboard for X").

1. Read `references/design_template_library.md` into context.
2. Ask the user two clarifying questions (no more): **project type** (dashboard / landing / mobile / dev tool / e-commerce / other) and **platform** (web / iOS / mixed).
3. Recommend exactly **two** templates from the curated shortlist — one primary, one fallback. Do not list more. For each, include the Figma Community search term, why it fits, what to keep, and what to strip (per the "Common trap: template drift" notes in the reference).
4. Once the user picks one, instruct them to duplicate it into their own Figma workspace and open the main frame in Dev Mode.
5. Run the **Sync tokens** workflow (below) against that duplicated frame.
6. Run the **Audit** workflow after an initial page is built, to flag template-drift issues (too many fonts, hard shadows, inconsistent radii) and replace with project tokens.

If no template on the shortlist fits, follow the "What to do when no template fits" fallback in `references/design_template_library.md` — use Untitled UI as a neutral base overlaid with Zijian_design tokens.

### 1. Sync tokens from Figma into the project

Run this workflow when the user says "sync Figma tokens", "pull tokens from Figma", "update design tokens", or similar.

1. Confirm a Figma selection exists. Call `get_metadata` on the active selection to get a short layer overview — this verifies connectivity and scope.
2. Call `get_variable_defs` on the active selection to pull design variables. Save the raw JSON output to a temp file (e.g. `/tmp/figma_vars.json`) so the script can read it.
3. Run the conversion script:
   ```bash
   python3 ~/.claude/skills/zijian-design/scripts/tokens_to_tailwind.py /tmp/figma_vars.json
   ```
   The script prints two blocks to stdout: a Tailwind `theme.extend` object and a CSS `:root { --... }` block. Unmapped variables appear with a `// TODO: map` comment rather than being dropped.
4. Merge the emitted Tailwind block into the project's `tailwind.config.ts` (under `theme.extend`). Do not overwrite existing extensions — merge key-by-key. If `tailwind.config.ts` does not yet follow the Zijian_design structure, copy `~/.claude/skills/zijian-design/assets/tailwind.config.template.ts` as a starting point.
5. Merge the emitted CSS vars into the project's `globals.css` (inside an `@layer base { :root { ... } }` block). Light/dark variants go under `:root` and `.dark` or `@media (prefers-color-scheme: dark)` respectively.
6. If the project has no glass utilities yet, append the `.glass*` utility classes from `~/.claude/skills/zijian-design/assets/globals.css.template`.
7. Read `references/tailwind_token_mapping.md` if any Figma variable name does not map cleanly to a Tailwind theme key.

### 2. Redesign a component in Zijian_design style

Run this workflow when the user asks to "redesign this component in Zijian_design", "apply glassmorphism", or "make this look like Apple".

1. Read `references/glassmorphism_recipes.md` into context — it contains the blur, border, shadow, and gradient recipes, plus a11y constraints.
2. If a matching Figma frame exists, call `get_screenshot` on the target frame to anchor the redesign visually. Show the screenshot to the user before writing code.
3. Rewrite the target component using:
   - Tokens already defined in the project's Tailwind config (never hard-coded hex values).
   - The `.glass`, `.glass-strong`, `.glass-border`, `.glass-glow` utility classes (from `assets/globals.css.template`) or equivalent Tailwind `backdrop-blur-*` + `bg-white/10` combos.
   - A `@media (prefers-reduced-transparency: reduce)` fallback to a solid surface. This is non-negotiable for a11y.
4. If the user wants a ready-made component instead of a redesign, copy the relevant file from `~/.claude/skills/zijian-design/assets/components/` into their project (`GlassCard.tsx`, `GlassNav.tsx`, `GlassButton.tsx`) and adapt class names to match their token names.

### 3. Audit current UI against design tokens

Run this workflow when the user asks to "audit the UI", "find inconsistencies", or "check where we drifted from Figma".

1. Grep the project for hard-coded color literals: `#[0-9a-fA-F]{3,8}`, `rgb(`, `rgba(`, `hsl(`.
2. Grep for hard-coded spacing in inline styles: `padding:\s*\d+px`, `margin:\s*\d+px`, `gap:\s*\d+px`.
3. For each hit, suggest the closest matching token from the project's Tailwind config (e.g. replace `#0A84FF` with `bg-brand-500` if that token exists).
4. Flag components that use solid opaque surfaces where a glass surface would fit the aesthetic (large cards, modals, nav bars, floating panels).
5. Produce a report grouped by file. Do not auto-edit unless the user explicitly requests it.

## Verification

Every time a workflow lands changes in the user's project, verify end-to-end before reporting done:

- Run `npm run dev` (or the project's dev command) and confirm it starts without Tailwind or TypeScript errors.
- Load the affected page in a browser. Compare visually against the Figma screenshot from step 2 of the relevant workflow.
- Toggle `prefers-reduced-transparency` in browser devtools (Rendering pane) and confirm glass surfaces fall back to solid.
- Toggle light and dark mode and confirm glass contrast remains readable (WCAG AA for text on glass).

If a visual check cannot be performed (no running dev server, no browser access), say so explicitly — do not claim the redesign is complete.

## Resources

- `scripts/tokens_to_tailwind.py` — converts `get_variable_defs` JSON output into a Tailwind `theme.extend` block and CSS custom properties. Invoke via `python3 scripts/tokens_to_tailwind.py <path-to-vars.json>`.
- `references/design_template_library.md` — curated Figma Community starter templates organized by project type; load when the user is bootstrapping a new project without an existing design.
- `references/figma_workflow.md` — ordered recipes for calling Figma MCP tools (which tool, when, what to pass).
- `references/glassmorphism_recipes.md` — blur values, border/shadow layering, gradient meshes, light/dark parity, a11y caveats. Read this before writing any glass UI.
- `references/tailwind_token_mapping.md` — naming rules that map Figma variable paths (`color/surface/glass/strong`) to Tailwind theme keys.
- `assets/tailwind.config.template.ts` — starter Tailwind config with token slots and a custom glass utility plugin.
- `assets/globals.css.template` — CSS-var layer plus `.glass*` utility classes, light/dark variants, reduced-transparency fallback.
- `assets/components/GlassCard.tsx`, `assets/components/GlassNav.tsx`, `assets/components/GlassButton.tsx` — reference glass components for Next.js app router.
