# Visual Type Layouts

Layout specs for each visual type. Colour names (connector, brand accent, accent tint) refer to the tokens in SKILL.md Step 2.

## Flow Diagram

Use **1080×1350 portrait** for flows with 4+ stages.

```
[Title line 1: 54px, weight 800]
[Title line 2: 46px, weight 700]
[thin divider line]

[Input row: 3 cards, 300px wide, joined by a connector bracket]
       bracket → single arrow down
[Stage 2: process card, 700px wide + tool icon row]
       ↓ arrow
[Stage 3: process card + tool icon row]
       ↓ arrow
[Stage 4: process card + tool icon row]
       diverging bracket
[Output row: 3 tier cards, 300px wide, each with icons]

[logo bottom-left]                    [headshot + name bottom-right]
```

Rules:
- Title top-left
- Section labels inside cards: 11px ALL CAPS, #BBBBBB, letter-spacing 1.5
- Card titles: 19–20px, weight 700, #0D0D0D
- Connectors: connector colour, 2.5px stroke; horizontal brackets + vertical arrows
- Arrows: draw a line, then a filled triangle polygon (no SVG markers needed)
- Process cards: 700px wide, rx="14", #FFFFFF fill, #DEDEDE stroke 1.5px
- Input and output cards: 300px wide, same style
- Tool icons inside every process card where tools apply
- 24px card padding; 14px gap between icons

## Journey Map

```
[Title: top-right, large bold, key phrase in brand accent]

Step 1 (left)  ──spine──  Step 2 (right)  ──spine──  Step 3 (left) ...
  [icon + label]             [icon + label]              [icon + label]
```

Rules:
- Layout zigzags left to right; steps alternate sides of one flowing spine
- Spine: a single curved `<path>` (cubic béziers) through dot nodes, not arrows; stroke brand accent or #0D0D0D, no fill
- Each step: bold numbered pill (1, 2, 3…) + 1–2 tool icons + a short verb label (Find / Enrich / Score / Route)
- Steps feel like moments in a journey, not process boxes
- The last step trails off with no closing box, signalling a handoff
- Generous vertical spacing; the zigzag needs room

SVG approach:
- Spine: `<path>` with cubic bézier curves
- Step dots: `<circle>` nodes on the spine
- Numbered pills: `<rect>` + centred `<text>`
- Tool icons: icon helper at a consistent size

## Playbook Infographic

```
[Title: top-left, large bold]
[Subtitle + metadata line: timeframe · approach · credibility tag]

[BENCHMARKS divider]
[One horizontal row: 4–6 KPI pills with target metrics]

[CHANNELS divider]
[2×2 card grid: number + title + urgency tag + italic summary + 4–5 bullet tactics]

[ROUTING / SEQUENCING divider (optional)]
[Two-column rows: condition → outcome, accent on the key outcome]

[ACTION PLAN divider]
[3 columns: Month 1 / 2 / 3, bold header + 4–5 bullet actions, tinted column backgrounds]
```

Rules:
- Title example: "How to grow from $0 to $1.5M ARR · 9 months · multi-channel"
- Section dividers: ALL-CAPS label with a full-width rule below
- KPI pills: the single most important metric in brand accent fill; the rest neutral
- Channel cards: urgency tags like "START HERE" in the brand accent
- Dense but scannable: hierarchy through font weight and dividers only, no decorative filler
- Month columns: accent tint fill to separate them

SVG approach:
- Section headers: all-caps `<text>` + `<line>` rule
- KPI pills: `<rect rx="20">` + centred `<text>`
- Channel cards: `<rect rx="8">` with internal `<text>` blocks
- Month columns: `<rect>` with tint fill + nested content

## Carousel

Each slide is its own SVG → JPEG, saved as `slide-01.jpg`, `slide-02.jpg`, … in `media/<carousel-name>/`.

**Cover slide:**
- Large editorial title: mixed font weights, brand accent on the key word only
- Horizontal row of tool icons centred below the title; the hero tool slightly larger
- Author tag bottom-left

**Inner slides (one idea per slide):**
- Never split one concept across two slides
- Tool grid slides: 2×2 or 2×3 pill-shaped cards, icon + tool name each; one card may span full width to mark the most important tool
- Author tag top-centre
- Pagination arrows on the left and right edges: minimal, circular

**Typography hierarchy:**
- Light weight: category label
- Ultra-bold: main term
- Brand accent: the emphasis word only

**Background:**
- Off-white with a light grid, crosshatch, or plus-sign dot texture at low opacity; never dark
- Texture: `<pattern>` with repeating `<line>` or `<circle>` elements at low opacity

**Pill cards:** `<rect rx="30">` for a strong pill shape.
