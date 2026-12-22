---
name: web-graphics
description: "Build visual diagrams, flowcharts, infographics, comparison graphics, timelines, architecture maps, and simple SVG charts as responsive React/TypeScript components with Tailwind CSS for blog posts and landing pages. Use when the user says 'create a diagram for this post', 'make a flowchart', 'workflow diagram', 'infographic component', 'visualize this process', 'comparison graphic', 'before/after diagram', 'tech stack visual', or 'hero illustration'. For static social images (JPEG), see social-creatives. For recreating a reference design, see design-reference."
license: MIT
metadata:
  version: 1.0.0
  category: design
  author: Kushal6070
---

# Web Graphics

Generates diagrams and infographics as self-contained React components that live in the page, render crisply at every size, and support dark mode. No image files, no charting libraries.

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing-context.md` exists (or `.claude/product-marketing-context.md`), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

Sections used:
- **Visual Brand**: brand colour, as a fallback when the project has no theme tokens.
- **Website & Content**: site framework, blog post source directory, build command.

Then read the project itself:
- Theme tokens (`tailwind.config.*`, `globals.css`, CSS variables) for the colour palette
- Two or three existing components for import paths and conventions (class-merge helper, UI primitives, icon library)

Ask (or infer) for the brief:
- **Concept** to visualise
- **Placement**: blog post, landing page, specific section
- **Style**: diagram, flowchart, infographic, comparison, timeline, architecture map
- **Data**: the exact steps, items, or numbers to include (use the user's wording; never invent data)

## Step 1: Choose the Format

| Need | Format | Implementation |
|------|--------|----------------|
| Process / workflow | Flowchart | Nodes + arrows (SVG or CSS) |
| Comparison | Side-by-side cards or table | Grid with icons |
| Architecture | System diagram | Boxes + connectors |
| Data | Bar or donut chart | Hand-built SVG |
| Timeline | Horizontal or vertical timeline | Stepped layout |
| Feature list | Icon grid | Cards with icons + labels |
| Before / after | Split view | Two-panel comparison |

## Step 2: Build the Component

**Stack** (adapt to the project): React + TypeScript, Tailwind CSS, optional Framer Motion, inline SVG for shapes and connectors.

**Component rules:**
- Named export, explicit props interface, no `any`
- Use the project's class-merge helper (e.g. `cn()`) for conditional classes
- Colours from the project's theme tokens; no arbitrary hex values
- Mobile-first responsive; flowcharts stack vertically on small screens
- Self-contained: data passed as props or defined in the file, no fetching
- Semantic HTML (`<figure>`, `<figcaption>`, `<ol>` for ordered steps)
- `role="img"` + `aria-label` on SVG graphics; `aria-hidden` on purely decorative shapes
- `dark:` variants if the project supports dark mode
- `"use client"` only if the component uses motion or hooks (Next.js App Router)

**Colour roles** (map to theme tokens):
- Primary: the brand colour, for the highlighted node, winner card, or key path
- Secondary: up to three supporting accents, for categories
- Neutral: slate/grey scale for backgrounds, borders, and text
- Status: green success, amber warning, red error

**Tailwind gotcha:** never build class names from string templates (`bg-${color}-50`). Tailwind only ships classes it can see in full in the source. Use a lookup map, as in the patterns below.

## Step 3: Animate Only When It Helps

Use motion to **aid comprehension**, not to decorate.

Good:
- Staggered entrance of flowchart steps (shows sequence)
- Connector lines drawing in (shows direction of flow)
- Cards fading in on scroll (reduces overload)

Avoid:
- Bouncing icons
- Hover effects on static diagrams
- Parallax on informational graphics

```tsx
const container = {
  hidden: { opacity: 0 },
  show: { opacity: 1, transition: { staggerChildren: 0.1 } },
};

const item = {
  hidden: { opacity: 0, y: 20 },
  show: { opacity: 1, y: 0 },
};
```

Use `viewport={{ once: true }}` so animations don't replay, and respect `prefers-reduced-motion` (Framer Motion's `useReducedMotion`).

## Step 4: Place the File

Follow the project's structure. Sensible defaults:
- **Graphic for one blog post**: next to the post's source file, e.g. `app/blog/my-post/workflow-diagram.tsx`
- **Reusable graphic**: `components/graphics/`
- **Page-specific**: the page's own component directory

Then run the project's build or type-check command and fix errors.

## Common Patterns

**Flowchart node (lookup map, not dynamic class names):**
```tsx
import { type ReactNode } from "react";
import { cn } from "@/lib/utils";

type NodeTone = "primary" | "neutral" | "success";

const toneClasses: Record<NodeTone, { box: string; icon: string }> = {
  primary: {
    box: "bg-blue-50 border-blue-200 dark:bg-blue-950 dark:border-blue-800",
    icon: "text-blue-600 dark:text-blue-400",
  },
  neutral: {
    box: "bg-slate-50 border-slate-200 dark:bg-slate-900 dark:border-slate-700",
    icon: "text-slate-600 dark:text-slate-300",
  },
  success: {
    box: "bg-emerald-50 border-emerald-200 dark:bg-emerald-950 dark:border-emerald-800",
    icon: "text-emerald-600 dark:text-emerald-400",
  },
};

interface FlowNodeProps {
  label: string;
  icon: ReactNode;
  tone?: NodeTone;
}

export function FlowNode({ label, icon, tone = "neutral" }: FlowNodeProps) {
  const t = toneClasses[tone];
  return (
    <div className={cn("flex items-center gap-3 rounded-xl border px-4 py-3", t.box)}>
      <div className={cn("text-lg", t.icon)} aria-hidden="true">{icon}</div>
      <span className="text-sm font-medium text-slate-700 dark:text-slate-200">{label}</span>
    </div>
  );
}
```

Swap the colour scales for the project's theme tokens.

**SVG connector arrow:**
```tsx
interface ConnectorProps {
  direction?: "down" | "right";
}

export function Connector({ direction = "down" }: ConnectorProps) {
  return direction === "down" ? (
    <svg width="24" height="32" viewBox="0 0 24 32" className="text-slate-300 dark:text-slate-600" aria-hidden="true">
      <line x1="12" y1="0" x2="12" y2="24" stroke="currentColor" strokeWidth="2" />
      <polygon points="6,24 18,24 12,32" fill="currentColor" />
    </svg>
  ) : (
    <svg width="32" height="24" viewBox="0 0 32 24" className="text-slate-300 dark:text-slate-600" aria-hidden="true">
      <line x1="0" y1="12" x2="24" y2="12" stroke="currentColor" strokeWidth="2" />
      <polygon points="24,6 24,18 32,12" fill="currentColor" />
    </svg>
  );
}
```

**Comparison card:**
```tsx
import { cn } from "@/lib/utils";

interface CompareCardProps {
  title: string;
  items: string[];
  highlight?: boolean;
}

export function CompareCard({ title, items, highlight = false }: CompareCardProps) {
  return (
    <div
      className={cn(
        "rounded-2xl border p-6",
        highlight
          ? "border-blue-500 bg-blue-50 ring-2 ring-blue-500/20 dark:bg-blue-950"
          : "border-slate-200 bg-white dark:border-slate-700 dark:bg-slate-900",
      )}
    >
      <h3 className="mb-4 text-lg font-semibold">{title}</h3>
      <ul className="space-y-2">
        {items.map((item) => (
          <li key={item} className="flex items-start gap-2 text-sm text-slate-600 dark:text-slate-300">
            <span className="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full bg-blue-500" aria-hidden="true" />
            {item}
          </li>
        ))}
      </ul>
    </div>
  );
}
```

## Quality Checklist

- [ ] Renders correctly at 375px, 768px, and 1280px
- [ ] Works in light and dark mode (if the project supports both)
- [ ] Text readable: ≥ 14px, sufficient contrast
- [ ] Self-contained; no new dependencies
- [ ] Colours come from the project's theme; no dynamic Tailwind class strings
- [ ] Animations serve comprehension (or are absent) and respect reduced motion
- [ ] Accessible: `role="img"` + `aria-label` on graphics, decorative shapes hidden
- [ ] Follows the project's import patterns and file placement
- [ ] No hardcoded pixel widths on containers; uses max-width + responsive classes
- [ ] Build or type-check passes

## Related Skills

- **blog-writer**: the post the diagram goes into
- **design-reference**: match an external design before building the graphic
- **social-creatives**: the same diagram as a static JPEG for social posts
- **seo-images**: alt text and image SEO for any raster images alongside the graphic
