# figma_design_skills

**Zijian_design** — a personal Claude Code skill that bridges Figma and a Next.js + Tailwind codebase with a modern Apple-style glassmorphism aesthetic. It connects to the Figma Dev Mode MCP server, extracts design tokens, converts them into Tailwind theme + CSS custom properties, recommends curated Figma Community starter templates when you're bootstrapping, and ships reference glass components.

[中文说明见下方 →](#中文说明)

---

## What it does

Three core workflows + one bootstrap workflow:

| Workflow | Trigger phrase | What happens |
|----------|---------------|--------------|
| **Find a starter template** | *"recommend a Figma template"*, *"推荐一个起稿模板"* | Asks 2 questions (project type + platform), recommends 2 curated Figma Community templates with keep/strip guidance |
| **Sync tokens from Figma** | *"sync Figma tokens"*, *"pull tokens from Figma"* | Calls `get_variable_defs` → converts to `tailwind.config.ts` theme extension + `globals.css` custom properties |
| **Redesign a component** | *"redesign this in Zijian_design style"*, *"apply glassmorphism"* | Reads the glass recipes, pulls a Figma screenshot for visual anchoring, rewrites using project tokens + `.glass*` utilities, includes `prefers-reduced-transparency` fallback |
| **Audit UI** | *"audit the UI"*, *"find design drift"* | Greps for hard-coded hex/px, suggests token replacements, flags opaque surfaces where glass would fit |

## Aesthetic

Apple-style glassmorphism (think iOS 17, visionOS, Arc) — **not** Windows Vista Aero:

- Backdrop blur 20–32px with `saturate(1.5–1.8)`
- Translucent fills at 60–80% opacity, never above 90%
- Hairline inner highlight + layered shadow
- SF Pro Display / Inter typography defaults
- Always ships a `prefers-reduced-transparency` solid-surface fallback (WCAG AA contrast mandatory)

See [`zijian-design/references/glassmorphism_recipes.md`](zijian-design/references/glassmorphism_recipes.md) for the 4-layer recipe and anti-patterns.

## Installation

### Option A — Claude Code (CLI)

```bash
# Clone into your personal skills directory
cd ~/.claude/skills
git clone https://github.com/zaneding/figma_design_skills.git
mv figma_design_skills/zijian-design ./zijian-design
```

Restart Claude Code. The skill auto-triggers on phrases matching its description.

### Option B — Claude.ai web

1. Download [`zijian-design.zip`](https://github.com/zaneding/figma_design_skills/releases) from the latest release (or build it yourself: see [Building a release](#building-a-release))
2. claude.ai → Settings → Capabilities → Skills → **Upload Skill** → select the zip

⚠ Web-only Claude does **not** have the Figma Dev Mode MCP connection. Token-sync and screenshot workflows will not work there; component templates and glass recipes will.

### Option C — Claude Desktop

Drop the `zijian-design/` folder into `~/Library/Application Support/Claude/skills/` (macOS) or the equivalent on Windows/Linux.

## Prerequisites

1. **Figma Desktop** with Dev Mode MCP enabled: `Preferences → Enable local MCP server`
2. A **frame / component selected** in Figma Dev Mode when invoking token-sync workflows
3. Target project is **Next.js + Tailwind** (other frameworks supported with manual adaptation of the template files)
4. Python 3.8+ (for the conversion script — uses stdlib only, no dependencies)

## Usage

Once installed, just talk to Claude Code:

```
> 帮我推荐一个起稿模板，我想做一个记账 app
> sync my Figma tokens using Zijian_design
> 把 components/Pricing.tsx 改成 Zijian_design 毛玻璃风格
> audit the UI in app/ for hard-coded colors
```

The skill handles the rest. For manual script usage:

```bash
# Dump Figma variables to JSON first (copy from MCP tool output)
python3 ~/.claude/skills/zijian-design/scripts/tokens_to_tailwind.py /tmp/figma_vars.json
```

Outputs a Tailwind `theme.extend` block + a `:root { --... }` CSS block on stdout.

## Project structure

```
figma_design_skills/
├── README.md                              ← you are here
├── LICENSE
└── zijian-design/
    ├── SKILL.md                           Metadata, triggers, workflows
    ├── scripts/
    │   └── tokens_to_tailwind.py          Figma JSON → Tailwind + CSS vars
    ├── references/
    │   ├── design_template_library.md     Curated Figma Community starter shortlist
    │   ├── figma_workflow.md              Which MCP tool to call, in which order
    │   ├── glassmorphism_recipes.md       Apple-style 4-layer glass recipes + a11y
    │   └── tailwind_token_mapping.md      Figma path → Tailwind theme key rules
    └── assets/
        ├── tailwind.config.template.ts    Starter config + custom glass Tailwind plugin
        ├── globals.css.template           Token CSS vars + .glass* utilities
        └── components/
            ├── GlassCard.tsx
            ├── GlassNav.tsx
            └── GlassButton.tsx
```

## Building a release

```bash
# Validate + package into a distributable zip
python3 ~/.claude/skills/skill-creator/scripts/package_skill.py ./zijian-design ./dist
```

Produces `dist/zijian-design.zip`.

## Scope & limitations (honest version)

**This skill does well:**
- Taking an existing Figma design → matching Next.js/Tailwind code
- Enforcing a consistent glassmorphic aesthetic across a project
- Normalizing tokens so hand-written components never drift from the design system

**This skill does NOT do (yet):**
- Search the live Figma Community catalog in real time (the template library is a curated static list — verify URLs before recommending)
- Generate complete pages from a prompt (use a general design tool for that first, then sync here)
- Support non-Tailwind CSS frameworks out of the box (templates assume Tailwind v3+)
- Handle Figma Code Connect mapping (future v3)

---

## 中文说明

**Zijian_design** 是一个给 Claude Code 用的个人技能：把 Figma 设计稿和 Next.js + Tailwind 项目打通，统一在一套现代 Apple 毛玻璃审美里。

### 它能做什么

| 场景 | 怎么触发 |
|------|---------|
| **新项目找起稿模板** | "推荐一个起稿模板，我想做 XX" |
| **把 Figma token 同步到项目** | "sync 一下 Figma tokens" |
| **重做某个组件成毛玻璃风** | "把 XX 组件改成 Zijian_design 风格" |
| **审计项目里硬编码的颜色/间距** | "审计下 UI，找出硬编码的颜色" |

### 怎么装

```bash
cd ~/.claude/skills
git clone https://github.com/zaneding/figma_design_skills.git
mv figma_design_skills/zijian-design ./zijian-design
```

重启 Claude Code 就能用了。

### 前提

- Figma 桌面版打开 Dev Mode MCP（偏好设置里勾上）
- 用 token 同步时在 Figma 里选中一个 frame
- 目标项目用 Next.js + Tailwind
- 装了 Python 3（转换脚本只用标准库，不需要额外依赖）

### 设计理念

Apple 风格毛玻璃（iOS 17 / visionOS / Arc 那种），**不是** Windows Vista 那种重度花哨。模糊控制在 20–32px，填充透明度 60–80%，永远带无障碍回退（`prefers-reduced-transparency` 下退化为纯色表面）。

### 目前做不到

- ❌ 实时搜索 Figma Community（模板库是手动维护的精选清单，推荐前记得验证链接还有效）
- ❌ 从一句话生成完整页面（先用设计工具出稿，再来 sync）
- ❌ 非 Tailwind 项目开箱即用（模板假设 Tailwind v3+）

---

## License

See [LICENSE](LICENSE).
