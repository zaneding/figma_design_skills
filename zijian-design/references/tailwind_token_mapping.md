# Figma Variable → Tailwind Theme Mapping

Naming conventions used by `scripts/tokens_to_tailwind.py` and the template config. Reference this when a Figma variable does not convert cleanly.

## Category routing

The script routes a variable into a Tailwind theme bucket by inspecting (in order): the variable's `type` field (if present), the variable value's format, and the path segments.

| Figma path prefix / keyword | Tailwind bucket | CSS var prefix |
|-----------------------------|------------------|----------------|
| `color/*`, `colors/*`, `brand/*`, `surface/*`, `text/*`, `bg/*`, `fg/*`, `border/*` | `colors` | `--color-…` |
| `spacing/*`, `space/*`, `gap/*`, `padding/*`, `margin/*`, `size/*` | `spacing` | `--spacing-…` |
| `radius/*`, `rounded/*` | `borderRadius` | `--radius-…` |
| `shadow/*`, `elevation/*` | `boxShadow` | `--shadow-…` |
| `blur/*` | `blur` | `--blur-…` |
| `font-family/*`, `typeface/*` | `fontFamily` | (no CSS var) |
| `font-size/*`, `text-size/*` | `fontSize` | `--font-size-…` |

The leading category segment is **stripped** from the key path so `color/surface/glass/strong` becomes `colors.surface.glass.strong`, not `colors.color.surface.glass.strong`.

## Color tokens use CSS vars, not raw hex

The script emits Tailwind entries like `colors.surface.glass.strong: "var(--color-surface-glass-strong)"` and a matching `--color-surface-glass-strong: rgba(…)` in `:root`. This indirection buys:

- Light/dark theming by redefining CSS vars under `.dark` or a media query.
- Opacity modifiers still work in Tailwind v3.3+ (`bg-surface-glass-strong/80`) because the CSS var resolves at runtime.
- Downstream overrides without editing the Tailwind config.

## Naming rules to preserve

When merging the emitted Tailwind block into an existing config, keep these invariants:

1. **Kebab-case nothing in Tailwind keys.** Tailwind keys become class suffixes; prefer single-word or dot-separated camelCase. `brand.500` ✅, `brand-500` ⚠ (quoted key required).
2. **Numeric shade keys are strings.** `"50"`, `"500"`, `"900"` — always quoted in TS to avoid numeric-coercion bugs.
3. **Nested groups mirror the Figma path.** `surface/glass/strong` → `colors.surface.glass.strong`. Do not flatten; nesting gives Tailwind's IntelliSense the best grouping.
4. **CSS var names are fully flat.** `--color-surface-glass-strong`, not `--color-surface__glass__strong`.

## Handling unmapped variables

The script emits `// TODO: map <name> = <value>` lines at the bottom for anything it can't classify. Common causes and how to resolve:

| Unmapped cause | Fix |
|----------------|-----|
| Custom category like `motion/duration/medium` | Add a manual entry under `transitionDuration` in `tailwind.config.ts` |
| Variable with complex composite value (e.g. layered shadow JSON) | Flatten manually into a Tailwind `boxShadow` string |
| Variable using Figma-specific reference like `{color.brand.500}` | Resolve the reference in Figma (alias → primitive) and re-run extraction |
| Locale-specific font stack | Add to `fontFamily` with a named key: `{ display: ['SF Pro'], cjk: ['PingFang SC'] }` |

## Light/dark mode

If Figma has two modes (light/dark) on the same variable set, `get_variable_defs` returns both. Today the script merges them into a single value stream — when you see both a light and dark shade, manually split them into `:root { --color-…: light-value; }` and `.dark { --color-…: dark-value; }` blocks in `globals.css`. This is a known v1 limitation.
