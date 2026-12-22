---
name: social-creatives
description: "Generate on-brand visuals for social posts and lead magnets as SVG, exported to JPEG: flow diagrams, journey maps, playbook infographics, and multi-slide carousels. Use when the user says 'create a visual', 'generate an image for this post', 'make a carousel', 'design a flow diagram', 'build an infographic', 'create a playbook visual', 'journey map', 'lead magnet image', or shares a playbook, framework, or list of steps and asks to visualise it. For the caption, see social-content. For diagrams embedded in a website as React components, see web-graphics."
license: MIT
metadata:
  version: 1.0.0
  category: social
  author: Kushal6070
---

# Social Creatives

Turns a framework, workflow, or playbook into a clean, flat, on-brand image. Every visual is built as SVG, then exported to JPEG.

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing-context.md` exists (or `.claude/product-marketing-context.md`), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

Sections used:
- **Visual Brand**: primary and accent colours, fonts, logo path, author name and title, headshot path.
- **Social**: content queue directory (visuals go in its `media/` folder).

If Visual Brand is missing, use the neutral defaults in Step 2 and tell the user which fields to fill for next time.

Inputs to confirm:
- The content to visualise (use the user's wording verbatim for labels)
- Title text (required for every visual; propose one if not given)
- Canvas: square by default; portrait for flows and playbooks with 4+ stages; landscape only on request
- Carousel only: the carousel name, used for the output folder

## Planning

Before writing any SVG, think it through and briefly show the plan.

1. **Understand the content**
   - What is it about? The topic, framework, or data being visualised.
   - Who is it for? The persona from the context file.
   - What should it make them do? Save, share, comment, click.
   - What format fits? Let the content's structure pick the layout (Step 0), not the other way round.

2. **Break it down**
   - **Title**: bold, punchy headline
   - **Sections / stages / steps**: each discrete unit that needs a visual element
   - **Hierarchy**: primary (large) vs supporting (small)
   - **Key numbers**: metrics or timeframes that deserve emphasis
   - **Labels**: rewrite passive or vague labels into action verbs
   - **Slide count** (carousels): one idea per slide; count the ideas

Output the breakdown as a few bullets, then proceed. Ask for approval only if something is ambiguous.

## Step 0: Pick the Visual Type

| Type | Trigger phrases |
|---|---|
| **Flow diagram** | "playbook flow", "pipeline flow", "process diagram", "how X works" |
| **Journey map** | "customer journey", "step-by-step path", "zigzag", "growth strategy path" |
| **Playbook infographic** | "playbook", "0 to $1M", "go-to-market", "channel breakdown" |
| **Carousel** | "carousel", "slides", "multi-slide", "swipe post" |

If unclear, ask. Layout specs for each type are in [references/visual-types.md](references/visual-types.md).

## Step 1: Load Brand Assets

Look for the logo and headshot paths from the context file. If found, embed both as base64 so the SVG is self-contained:

```python
import base64, pathlib

def b64(path: str) -> str:
    return base64.b64encode(pathlib.Path(path).read_bytes()).decode()

logo_b64 = b64(LOGO_PATH)          # from Visual Brand → Logo file path
headshot_b64 = b64(HEADSHOT_PATH)  # from Visual Brand → Author headshot path
```

No logo or headshot? Leave the footer slot empty or show the author name as text only. Never draw a fake logo.

## Step 2: Brand Tokens

Take colours and fonts from the context file. Use these defaults for anything not set:

```
Canvas:
  Square:    1080 × 1080 px  (default)
  Portrait:  1080 × 1350 px  (flows and playbooks with 4+ stages)
  Landscape: 1920 × 1080 px  (only when requested)

Colours:
  Background:   #FFFFFF          (white, never busy or photo backgrounds)
  Text:         #0D0D0D          (headings, primary text)
  Body text:    #444444          (never lighter)
  Subtitle:     #333333
  Labels:       #888888          (metadata, captions)
  Card border:  #DEDEDE          (light stroke)
  Dividers:     #E8E8E8
  Connectors:   Visual Brand accent, else #F5A623   (arrows, flow lines)
  Brand accent: Visual Brand primary, else #2563EB  (use sparingly: product badges,
                one highlighted KPI, one emphasised word; never large fills)
  Accent tint:  primary at ~10% opacity, or #F2F2F2  (subtle callouts only)

Typography:
  font-family: Visual Brand font, else "'Helvetica Neue', Helvetica, Arial, sans-serif"
  Main headline: ≥ 52px, weight 800
  Card / section titles: ≥ 20px, weight 700
  Body: ≥ 16px, weight 400–500
  Dark text on white always; no grey-on-grey

Spacing:
  ≥ 60px margin from every canvas edge
  ≥ 24px card padding
  14–20px gap between tool icons
  40–50px between major sections
  Card corners rx="12" to rx="14"

Style:
  Flat. No drop shadows, no gradients, no decorative effects.
  Section labels: ALL CAPS, 11px, letter-spacing 1.5, #BBBBBB
  Tool icons: 44×44px coloured rounded squares (rx=10), white label text
```

**Footer** (when assets exist):
- Logo bottom-left: embed as `<image>` with the logo's real aspect ratio (measure it; never stretch). Use `preserveAspectRatio="xMinYMid meet"`, about 140px wide.
- Author bottom-right: circular headshot (clipPath circle, r=22–24) + bold name (17px, #0D0D0D) + title line (13px, weight 500, #333333). No pill or box around it.

```svg
<clipPath id="av"><circle cx="CX" cy="CY" r="23"/></clipPath>
<image href="data:image/png;base64,HEADSHOT_B64"
       x="X" y="Y" width="46" height="46"
       clip-path="url(#av)" preserveAspectRatio="xMidYMid slice"/>
<text x="X+34" y="CY-8" dominant-baseline="central"
      font-family="FONT" font-size="17" font-weight="700" fill="#0D0D0D">AUTHOR_NAME</text>
<text x="X+34" y="CY+13" dominant-baseline="central"
      font-family="FONT" font-size="13" font-weight="500" fill="#333333">AUTHOR_TITLE</text>
```

## Step 3: Build the Layout

Follow the spec for the chosen type in [references/visual-types.md](references/visual-types.md). Add tool icons wherever a tool is mentioned, using the helper in [references/svg-helpers.md](references/svg-helpers.md).

## Step 4: Generate the SVG

- `viewBox` matches the canvas dimensions exactly
- Bold text: `font-weight="700"` or `"800"`
- Never use `filter` (shadows) or `linearGradient`
- Vertical text centring: `dominant-baseline="central"`
- Background rect `#FFFFFF` (carousels may use a light texture, see the carousel spec)
- Build with a short Python script that assembles strings; keep helpers in one place

## Step 5: Export to JPEG

Use the Playwright exporter in [references/svg-helpers.md](references/svg-helpers.md) first (works on every OS). Fall back to cairosvg or Inkscape if Playwright is not installed.

```bash
pip install Pillow playwright && python -m playwright install chromium
```

## Step 6: Save

Default root: `marketing/social/media/` (or the context file's content queue directory + `media/`).

```
marketing/social/media/
├── <descriptive-kebab-name>.jpg          ← single visuals
└── <carousel-name>/
    ├── slide-01.jpg
    ├── slide-02.jpg
    └── slide-03.jpg
```

Create directories if they don't exist. Delete intermediate SVG files after export unless the user wants them.

## Quality Checklist

- [ ] Canvas matches the requested size
- [ ] ≥ 60px margin on every edge; nothing touches the boundary
- [ ] Logo embedded bottom-left at its true aspect ratio (if a logo exists)
- [ ] Author: circular headshot + name + title, no box (if a headshot exists)
- [ ] No gradients, shadows, or decorative effects
- [ ] White background (carousels: light texture allowed)
- [ ] Connectors use the connector colour, not the brand accent
- [ ] Tool icons present wherever tools are mentioned
- [ ] Card padding ≥ 24px; icon gap 14–20px
- [ ] Text sizes at or above the minimums; no grey-on-grey
- [ ] Brand accent used sparingly
- [ ] Labels use the user's wording; nothing invented
- [ ] JPEG saved to the media folder
- [ ] Carousel: one idea per slide, none split across two

## Rules

- Use provided content verbatim as labels. Don't paraphrase or invent steps, numbers, or tools.
- No real brand logos unless the user provides the files; use the lettered icon squares instead.
- Ask for the carousel name before generating so the folder is named correctly.

## Related Skills

- **social-content**: write the caption and queue the post this visual belongs to
- **lead-magnets**: plan the gated asset a visual promotes
- **web-graphics**: the same diagrams as responsive React components for a website or blog
- **design-reference**: extract a visual system from a reference design before building
