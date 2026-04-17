# Figma Community Starter Template Library

Curated Figma Community links that fit the Zijian_design aesthetic (Apple-style glassmorphism, restrained modern UI). Use this as a recommendation shortlist when the user starts a new project and says *"find me a starter design"* / *"推荐一个起稿模板"*.

## How to use this reference

1. Ask the user two questions:
   - **Project type** (dashboard, SaaS landing, mobile app, e-commerce, portfolio, tool UI, etc.)
   - **Platform** (web, iOS, mixed)
2. Match their answer against the Selection Matrix below.
3. Recommend the **top 2** templates (never more — more options paralyzes).
4. For each recommendation, tell the user:
   - Template name + Figma Community URL
   - Why it matches their project type
   - What to keep, what to strip (most templates bring design debt that fights the Zijian_design aesthetic)
5. Once the user picks one, walk them through:
   - Duplicate it into their own Figma workspace
   - Open the main frame in Dev Mode
   - Run the **"Sync tokens from Figma"** workflow (see `SKILL.md`)
   - Run a component audit — replace any solid surfaces with `.glass` where the aesthetic calls for it

## Selection matrix

| Project type | Recommended start | Fallback |
|--------------|-------------------|----------|
| SaaS dashboard / admin panel | Untitled UI (free tier), Tailwind UI Kit | Linear-inspired kits |
| Marketing / landing page | Landify, Glassmorphism Landing kits | Apple product page clones |
| iOS / mobile app | iOS 17 UI Kit (Community), visionOS UI Kit | Figma iOS Design Library |
| Developer tool UI | Linear clone, Raycast kit | Minimal dashboard kits |
| E-commerce | Shopify Polaris remix, Apple Store clone | minimal product kits |
| Data viz / analytics | Untitled UI charts, Vercel Analytics clone | generic dashboard kits |

## Curated template shortlist

> **Note to future Claude:** These are starting points, not endorsements. Always open the Figma Community page and verify the template is still published before recommending. URL rot is real.

### Dashboard & SaaS admin

- **Untitled UI (Free)** — figma.com/community → search "Untitled UI". Comprehensive component library, neutral palette that takes glass styling well. Keep the tokens & grid, strip the overly boxy cards in favor of glass.
- **Linear Clone** — search "Linear". Tight typography, great baseline for monochrome + accent brand color. Already minimal — add glass to floating panels only.

### Landing pages

- **Glassmorphism Landing Page Kit** — search "glassmorphism landing". Variable quality; pick the one with the most layered gradient mesh backgrounds. Usually ships with over-the-top blur; dial it back to 20–32px.
- **Apple.com-style Product Page** — search "apple product page". Restraint done right. Import the hero pattern; drop the hard shadows.

### Mobile / iOS

- **iOS 17 UI Kit (Community)** — search "iOS 17". Native SF Pro, matches Zijian_design typography exactly. Keep the tab bar blur recipes; they map 1:1 to `.glass-strong`.
- **visionOS UI Kit** — search "visionOS". Apple's official glass language. Best reference for the *"how much blur is too much"* judgment call.

### Developer tools

- **Raycast UI Kit** — search "Raycast". Command palette patterns, excellent keyboard-first UX. Keep the list/detail layouts.
- **Vercel Dashboard Kit** — search "Vercel". Clean grid + monospace code blocks. Reference for status indicators on glass.

### E-commerce & content

- **Apple Store Clone** — search "apple store". Product card composition is gold. Import card + navigation patterns; skip checkout (varies too much by stack).
- **Mobbin-style Browse UI** — search "Mobbin clone". Dense-but-calm list UIs; good grid baseline.

## Common trap: template drift

Most Community templates ship with:
- ❌ **Too many fonts** (2–4 display fonts + 2 body fonts). Keep one display + one body. Zijian_design default: SF Pro Display + Inter.
- ❌ **Saturated brand colors** (neon purple, electric cyan). Reduce saturation 20–30% to sit well under glass.
- ❌ **Drop shadows that clash with glass.** Remove hard black shadows; replace with the `--shadow-glass` token (0 8px 32px rgb(0 0 0 / 0.12)).
- ❌ **Inconsistent radii** (4px on buttons, 12px on cards, 24px on modals). Snap everything to the project's `--radius-lg` / `--radius-xl` / `--radius-2xl` scale.
- ❌ **Too-small tap targets on mobile templates.** Enforce 44×44px minimum before handing off.

The first task after picking a template is always **token normalization**, not building pages.

## What to do when no template fits

If no Community template matches:
1. Pull the **Untitled UI free tier** as a neutral base (it has almost no opinion).
2. Overlay the Zijian_design token set (from `assets/tailwind.config.template.ts` + `assets/globals.css.template`).
3. Use `assets/components/GlassCard.tsx`, `GlassNav.tsx`, `GlassButton.tsx` as the starting component set.
4. Build 3–5 key screens in Figma first, then pull tokens via the sync workflow.

This is the honest fallback — don't force a bad-fit template just because it's on the shortlist.
