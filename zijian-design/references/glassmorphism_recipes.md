# Glassmorphism Recipes (Apple-style)

Reference for the Zijian_design aesthetic: frosted glass surfaces, soft gradients, layered borders, restrained blur — the Apple / visionOS / Arc feel. Load this file before writing any glass UI.

## Core principles

1. **Surface = blur + translucent fill + hairline border + soft shadow.** Missing any one of these breaks the effect; adding more is usually worse.
2. **Light-on-glass, not color-on-glass.** Glass works because what's behind it is visible. If there's nothing interesting behind, glass looks muddy — use a solid surface instead.
3. **Restraint over drama.** Apple-style glass is subtle (blur 20–40px, fill opacity 0.5–0.75). Heavy blur + vivid color = Windows Vista Aero, not Apple.
4. **Light-mode and dark-mode are different designs.** Light glass is whitish (`bg-white/60`); dark glass is dark (`bg-neutral-900/60`) with higher contrast borders. Do not just invert.
5. **Accessibility is non-negotiable.** Always ship a `prefers-reduced-transparency` fallback.

## The 4-layer glass recipe

Every glass surface has four layers stacked in order:

```
┌───────────────────────────────────────────────────┐
│  4. content (text, icons) — must pass WCAG AA     │
├───────────────────────────────────────────────────┤
│  3. hairline inner highlight (1px white 12% top)  │
├───────────────────────────────────────────────────┤
│  2. translucent fill (bg-white/60 or dark equiv.) │
├───────────────────────────────────────────────────┤
│  1. backdrop-blur(20–40px) + saturate(1.5)        │
└───────────────────────────────────────────────────┘
+ soft drop shadow underneath (0 8px 32px rgba(0,0,0,0.12))
```

### CSS reference

```css
.glass {
  background-color: rgb(255 255 255 / 0.60);
  backdrop-filter: blur(20px) saturate(1.5);
  -webkit-backdrop-filter: blur(20px) saturate(1.5);
  border: 1px solid rgb(255 255 255 / 0.18);
  box-shadow:
    0 8px 32px rgb(0 0 0 / 0.12),
    inset 0 1px 0 rgb(255 255 255 / 0.35);
  border-radius: 1rem;
}

.dark .glass {
  background-color: rgb(23 23 23 / 0.60);
  border-color: rgb(255 255 255 / 0.08);
  box-shadow:
    0 8px 32px rgb(0 0 0 / 0.40),
    inset 0 1px 0 rgb(255 255 255 / 0.08);
}

@media (prefers-reduced-transparency: reduce) {
  .glass {
    background-color: rgb(255 255 255);
    backdrop-filter: none;
    -webkit-backdrop-filter: none;
  }
  .dark .glass { background-color: rgb(23 23 23); }
}
```

### Tailwind reference (without utility class)

```tsx
<div className="
  rounded-2xl
  bg-white/60 dark:bg-neutral-900/60
  backdrop-blur-xl backdrop-saturate-150
  border border-white/20 dark:border-white/10
  shadow-[0_8px_32px_rgba(0,0,0,0.12)]
  supports-[not_(backdrop-filter:blur(0))]:bg-white
  motion-reduce:transition-none
">
  …
</div>
```

## Variants

| Variant | When | Fill | Blur |
|---------|------|------|------|
| `.glass` | Default cards, panels, dropdowns | `white/60` light / `neutral-900/60` dark | `20px` |
| `.glass-strong` | Nav bars, modals (need more legibility over busy content) | `white/80` / `neutral-900/80` | `32px` |
| `.glass-soft` | Hover states, subtle overlays | `white/40` / `neutral-900/40` | `12px` |
| `.glass-glow` | CTAs, accent surfaces (adds a colored inner glow) | `brand/30` + inner shadow | `24px` |

## Gradient mesh backgrounds

Apple-style glass looks best over a vibrant but blurred gradient mesh. Recipe for page backgrounds:

```tsx
<div className="fixed inset-0 -z-10 overflow-hidden">
  <div className="absolute -top-40 -left-20 h-[40rem] w-[40rem] rounded-full bg-brand-400/40 blur-3xl" />
  <div className="absolute top-1/3 right-0 h-[30rem] w-[30rem] rounded-full bg-violet-400/30 blur-3xl" />
  <div className="absolute bottom-0 left-1/3 h-[25rem] w-[25rem] rounded-full bg-sky-400/30 blur-3xl" />
</div>
```

Keep saturation moderate (Tailwind `/30`–`/40`); heavy saturation fights with text on glass.

## Accessibility rules (non-negotiable)

- **Contrast:** text on glass must pass WCAG AA. Rule of thumb: if `backdrop-blur` + fill opacity can't guarantee 4.5:1, add a semi-opaque plate behind the text (`bg-white/80`) or bump to `.glass-strong`.
- **Reduced transparency:** always include `@media (prefers-reduced-transparency: reduce)` falling back to a solid surface. macOS, iOS, Windows all expose this preference.
- **Reduced motion:** if glass surfaces animate (e.g. a sliding panel), wrap transitions in `@media (prefers-reduced-motion: no-preference)`.
- **Focus rings:** glass swallows default focus rings. Use `focus-visible:ring-2 focus-visible:ring-brand-500 focus-visible:ring-offset-2 focus-visible:ring-offset-transparent`.

## Anti-patterns

- ❌ `backdrop-blur-3xl` everywhere. 40+ px blur on every surface = visual soup.
- ❌ Glass inside glass. Nested glass surfaces compound blur and destroy legibility. One glass layer per stack.
- ❌ Opaque `bg-black/95` and calling it glass. At >0.9 opacity, backdrop-filter is invisible; it's just a dark surface.
- ❌ Glass on solid white/black backgrounds. Glass needs visible content behind it to earn its complexity.
- ❌ Forgetting `-webkit-backdrop-filter`. Safari still requires the prefix.
