---
name: design-reference
description: "Analyze design references (screenshots, competitor URLs, Figma exports, design token JSON, or video analysis files) and turn them into a token spec, a design system doc, production React/Tailwind/Framer Motion components mapped to your own design system, or a gap audit of one of your pages. Use when the user says 'analyze this design', 'implement this layout', 'design spec', 'design audit', 'recreate this section', 'match this design', 'build a component from this', 'design system check', 'compare our page to [competitor]', or 'extract design patterns', or shares a screenshot, video analysis, or competitor URL and asks what to take from it. For page copy, see copywriting. For diagrams and infographics as components, see web-graphics."
license: MIT
metadata:
  version: 1.0.0
  category: design
  author: Kushal6070
---

# Design Reference

Bridges "I like this design" and production code: ingest a reference, extract its tokens, map them to your own design system, then analyze, spec, implement, or audit.

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing-context.md` exists (or `.claude/product-marketing-context.md`), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

Sections used:
- **Visual Brand**: brand colours and fonts, as a fallback when the project has no theme file.
- **Website & Content**: site framework and build command.

Inputs:

| Field | Required | Description |
|-------|----------|-------------|
| `mode` | Yes | `analyze` · `spec` · `implement` · `audit` |
| `reference` | Yes | Screenshot, competitor URL, Figma export, token JSON, or a video analysis file |
| `target_section` | No | Section to focus on ("hero", "pricing grid", "CTA banner") |
| `target_page` | No | Your page route for audit mode (`/`, `/pricing`) |
| `output_name` | No | Kebab-case name for generated files |
| `adaptation_notes` | No | What to keep vs. change from the reference |

Ask if `reference` is missing. Infer `mode` when not given:
- Shares a screenshot or video analysis → `analyze`
- Says "build", "create", "recreate" → `implement`
- Says "compare", "check", "how close are we" → `audit`

## Modes

| Mode | Output |
|------|--------|
| **analyze** | Structured analysis file: `marketing/design/<project>/<name>-analysis.txt` |
| **spec** | Design system doc `marketing/design/<project>/DESIGN.md` + optional `tokens.json` |
| **implement** | Component files in the project's existing component directories |
| **audit** | Inline gap report with prioritized code fixes |

Paths under `marketing/design/` are defaults; follow any location the user or context file gives.

## Phase 1: Ingest the Reference

### Video analysis files

The user supplies a scene-by-scene analysis (for example from a video-analysis skill). Expected shape:

```
SCENE N: TITLE (Frames X-Y | Ts - Te)
├── Timestamp table (frame-by-frame descriptions)
├── UI Components Identified
├── Animation Pattern (entrance/exit, timing, easing)
└── OVERALL SUMMARY (narrative arc, UI/UX patterns, animation speed, colours, typography)
```

Extract per scene:
1. **Component inventory**: every named UI element
2. **Animation timeline**: entrance type, duration, easing, stagger per component
3. **Colour tokens**: hex values and their roles
4. **Typography**: families, weights, sizes, style
5. **Layout**: grid, sidebar, hero, sections, breakpoints

### Screenshots and images

View the image and describe:
1. **Layout grid**: columns, rows, alignment, spacing estimates
2. **Component boundaries**: cards, headers, CTAs, navigation, footer
3. **Colour sampling**: estimated hex for backgrounds, text, accents, borders
4. **Typography**: sans/serif/mono, weight, relative sizes
5. **Spacing**: padding, margins, gaps
6. **Interactive elements**: buttons, inputs, toggles, links

### Competitor URLs

Fetch the page HTML (or ask for screenshots if fetching fails). Extract:
1. CSS custom properties and colour values
2. Font-family declarations and font provider links
3. Component structure from semantic HTML
4. Animation libraries in use (Framer Motion, GSAP, CSS animations)
5. Breakpoints from media queries

### Figma exports and token JSON

Map the `color`, `typography`, `spacing`, `borderRadius`, and `shadow` groups to the Phase 2 format.

## Phase 2: Extract Design Tokens

```
EXTRACTED TOKENS
================
COLORS:
  Primary:        #____  (buttons, links, highlights)
  Secondary:      #____  (hover states, gradient endpoints)
  Background:     #____
  Surface:        #____  (cards, alternate sections)
  Text Primary:   #____
  Text Secondary: #____
  Text Muted:     #____
  Border:         #____
  Accent:         #____  (badges, pills, status)
  Error/Warning:  #____  (if present)

TYPOGRAPHY:
  Heading font:    ____ (weights, style)
  Body font:       ____
  Decorative font: ____ (if present)
  H1 / H2 / H3 / Body / Small: __px / weight ___

SPACING:
  Section padding: __px vertical
  Card padding:    __px
  Grid gap:        __px
  Content max-width: __px

BORDER RADIUS:  Cards __px · Buttons __px · Badges __px

ELEVATION:
  Strategy: flat / shadow / glassmorphism / mixed
  Shadow values: ____

ANIMATIONS:
  Entrance: fade / slide / scale / none
  Direction: up / down / left / right
  Duration: __s   Easing: ease-out / spring / linear
  Stagger: __s    Scroll-triggered: yes / no
```

## Phase 3: Map to Your Design System

Read the target project's real tokens before mapping anything. Look in:
- Theme and global styles: `globals.css`, `tailwind.config.*`, CSS `@theme` blocks, CSS variables, theme files
- Font loading: layout files, font imports
- Existing components: buttons, cards, section wrappers, headers, container widths
- Animation utilities: shared variants or motion presets
- An existing design doc (`DESIGN.md`) if the project has one

Build a short summary of the project's system (palette with roles, fonts, type scale, container widths, section spacing, radius, elevation strategy, animation presets). Fall back to the context file's Visual Brand for anything the code doesn't define.

Then map each reference token to its closest project equivalent, or flag it `new/custom`. Default to the project's existing values; only introduce a new token when the user asks for it.

## Phase 4: Produce the Output

### `analyze`

Write `<name>-analysis.txt`:

```
================================================================================
[PROJECT NAME] ANALYSIS
================================================================================
Source: [reference description]

================================================================================
SCENE N: [TITLE] (Frames X-Y | Ts - Te)      ← SECTION N for static references
================================================================================
Timestamp   Frame   Description
---------   -----   -----------
...

UI Components Identified:
- [component]: [description with properties]

Animation Pattern:
- [entrance/exit, timing, easing]

================================================================================
OVERALL SUMMARY
================================================================================
KEY UI/UX PATTERNS:
COLOR PALETTE:
TYPOGRAPHY:
```

For static references use SECTION and omit timestamps and frames.

### `spec`

Write `DESIGN.md`:

```markdown
# Design System

## Overview
[Visual identity, layout philosophy, interactive elements, tone]

## Colors
- **[Role]**: `#XXXXXX` — [usage]

## Typography
- **[Font]** ([weights]): [role and style]

## Elevation
[Shadow and depth strategy]

## Components
- **[Component]**: [what it is, where it appears, key properties]

## Do's and Don'ts
### Do's
### Don'ts

## Token Mapping (Reference → Project)
| Reference Token | Value | Project Equivalent | Notes |
|-----------------|-------|--------------------|-------|
```

Optionally emit `tokens.json` with the same groups.

### `implement`

Match the project's conventions; read two or three existing components first. Defaults for a React + Tailwind + Framer Motion stack:

- `"use client"` when the component uses hooks, motion, or browser APIs (Next.js App Router)
- Explicit TypeScript interfaces for all props; never `any`
- Named exports (default export only for page files)
- `forwardRef` for leaf components wrapping HTML elements
- A class-merge helper (e.g. `cn()`) for conditional classes, if the project has one
- Mobile-first responsive classes: base → `sm:` → `md:` → `lg:` → `xl:`
- `dark:` variants if the project supports dark mode
- No inline styles except dynamic values (gradients, transforms)
- Reuse the project's shared animation variants and UI primitives instead of redefining them
- If the project wraps the app in `LazyMotion`, use the `m` component instead of `motion`

Place files where similar components already live. Templates are in [references/component-templates.md](references/component-templates.md).

After generating, run the project's build or type-check command and fix errors before reporting success.

### `audit`

Inline report, not a file:

```
## Design Audit: [Reference] vs [Your Page]

### Token Comparison
| Dimension | Reference | Ours | Rating |
|-----------|-----------|------|--------|
| Primary color | #0066FF (blue) | [ours] | ✅ Match / ⚠️ Close / ❌ Gap |
| Heading font | Poppins 700 | [ours] | ... |
| Card elevation | box-shadow 8px | border 1px | ... |

### Component Mapping
| Reference Component | Our Equivalent | Status |
|---------------------|----------------|--------|
| Hero with video bg | [file] | ⚠️ Needs adaptation |

### Recommended Changes (prioritized)
1. **[HIGH]** [change]
   // Current ... // Recommended ...
2. **[MEDIUM]** ...
3. **[LOW]** ...

### Score: X/10
```

## Quality Checklist

- [ ] Every colour maps to the project palette; no arbitrary hex values introduced
- [ ] Only the project's fonts are used
- [ ] `"use client"` present where required
- [ ] Shared animation variants and UI primitives reused, not reinvented
- [ ] No `any` types; props interfaces explicit
- [ ] Mobile-first responsive classes
- [ ] Dark mode variants (if the project supports dark mode)
- [ ] Standard container and section spacing from the project
- [ ] Elevation matches the project's strategy (flat vs shadow)
- [ ] Images use the framework's optimized image component with proper `sizes`
- [ ] Scroll-triggered animations use `viewport={{ once: true }}`
- [ ] Build or type-check passes after `implement`

## Related Skills

- **web-graphics**: diagrams, flowcharts, and infographics as components
- **copywriting**: write the copy for the section once the structure exists
- **seo-audit**: check SEO on new or changed pages
- **social-creatives**: static visuals for social posts rather than website components
