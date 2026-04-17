# Figma MCP Workflow

Guide for calling the Figma Dev Mode MCP tools in the right order for Zijian_design workflows. Load this when a workflow needs more than just `get_variable_defs`.

## Tool cheat sheet

| Tool | Purpose | Call when |
|------|---------|-----------|
| `get_metadata` | Short layer-tree overview of current selection | First call — verifies MCP connectivity and selection scope |
| `get_variable_defs` | Dumps design variables visible from the selection (color, spacing, typography, etc.) | Token sync — the primary extraction call |
| `get_design_context` | Full structural + style context for a frame (node tree + computed styles) | Component redesign — when pixel-level styling matters |
| `get_screenshot` | PNG render of the selection | Visual anchor before writing code; also for user review |
| `search_design_system` | Finds published design system components | Looking up whether a pattern already exists before writing new |
| `get_variable_defs` on a single component | Component-scoped variables only | Narrow extraction when the full file has too much noise |
| `get_code_connect_map` / `get_context_for_code_connect` | Figma ↔ code component mapping | Only if Code Connect is wired up (out of scope for v1) |

## Recipe: token sync

```
1. get_metadata         → confirm selection + scope
2. get_variable_defs    → full variable dump
3. write JSON to /tmp/figma_vars.json
4. python3 scripts/tokens_to_tailwind.py /tmp/figma_vars.json
5. merge output into tailwind.config.ts + globals.css
6. (optional) get_screenshot → include in PR description for reviewers
```

## Recipe: redesign a single component

```
1. Ask user to select the Figma component
2. get_metadata         → confirm the right frame is selected
3. get_screenshot       → show to user, confirm match
4. get_design_context   → pull computed styles & node tree
5. get_variable_defs    → pull just the variables this component uses
6. Write code using project tokens (never raw hex)
7. Dev server + visual diff against step 3 screenshot
```

## Recipe: audit against the design system

```
1. search_design_system "<term>"  → find canonical component
2. Compare output to current project component
3. Produce a text diff of token drift (colors, spacing, radius)
4. No Figma calls needed beyond step 1
```

## Failure modes

- **"No selection" error from `get_variable_defs`** → user has nothing selected in Figma; tell them to click a frame in Dev Mode and retry.
- **Empty variable list** → the frame uses raw values instead of variables. Fall back to `get_design_context` and read computed styles; flag the raw values for promotion to variables in Figma.
- **MCP server not connected** → Figma MCP tools are missing from the tool list. Tell the user to enable Dev Mode MCP in Figma desktop (Preferences → Enable local MCP server) and restart Claude Code.
- **Stale cache** → if token sync produces the same output after Figma edits, reselect the frame in Figma and call `get_metadata` again to bust the cache.

## Tool call etiquette

- Cache aggressively: a single `get_design_context` call is expensive. Don't re-call within the same workflow step.
- Prefer narrow scope: select a single frame, not a whole page, when possible.
- Always show the user the `get_screenshot` result before writing code. Visual confirmation catches wrong-selection bugs early.
