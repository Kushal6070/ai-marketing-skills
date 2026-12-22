# Component Templates

Starting points for `implement` mode on a React + Tailwind + Framer Motion stack. Replace class names, container widths, colours, and imports with the project's own. If the project already has a section wrapper, section header, button, or card component, use it instead.

## Standard Section

```tsx
"use client";

import { motion } from "framer-motion";
import { cn } from "@/lib/utils";

const fadeInUp = {
  hidden: { opacity: 0, y: 24 },
  visible: { opacity: 1, y: 0 },
};

interface SectionNameProps {
  className?: string;
}

export function SectionName({ className }: SectionNameProps) {
  return (
    <section className={cn("relative py-12 sm:py-16 md:py-20", className)}>
      <div className="mx-auto max-w-6xl px-4 md:px-8">
        <motion.div
          variants={fadeInUp}
          initial="hidden"
          whileInView="visible"
          transition={{ duration: 0.5, ease: "easeOut" }}
          viewport={{ once: true }}
        >
          {/* content */}
        </motion.div>
      </div>
    </section>
  );
}
```

## Staggered Grid

```tsx
"use client";

import { motion } from "framer-motion";
import { cn } from "@/lib/utils";

const containerVariants = {
  hidden: { opacity: 0 },
  visible: { opacity: 1, transition: { staggerChildren: 0.1 } },
};

const itemVariants = {
  hidden: { opacity: 0, y: 12 },
  visible: { opacity: 1, y: 0, transition: { duration: 0.4 } },
};

interface GridItem {
  id: string;
  title: string;
  description: string;
}

interface StaggeredGridProps {
  items: GridItem[];
  className?: string;
}

export function StaggeredGrid({ items, className }: StaggeredGridProps) {
  return (
    <motion.div
      className={cn("grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3", className)}
      variants={containerVariants}
      initial="hidden"
      whileInView="visible"
      viewport={{ once: true, margin: "-50px" }}
    >
      {items.map((item) => (
        <motion.div key={item.id} variants={itemVariants}>
          {/* card content */}
        </motion.div>
      ))}
    </motion.div>
  );
}
```

## Feature Card with Icon

```tsx
import { cn } from "@/lib/utils";
import { type LucideIcon } from "lucide-react";

interface FeatureCardProps {
  title: string;
  description: string;
  icon: LucideIcon;
  className?: string;
}

export function FeatureCard({ title, description, icon: Icon, className }: FeatureCardProps) {
  return (
    <div
      className={cn(
        "flex h-full flex-col items-start gap-4 rounded-xl border border-slate-200 bg-white p-6 transition hover:shadow-md dark:border-slate-800 dark:bg-slate-950",
        className,
      )}
    >
      <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-lg bg-primary/10">
        <Icon className="h-5 w-5 text-primary" />
      </div>
      <div className="flex flex-col gap-1">
        <p className="text-base font-medium text-slate-900 sm:text-lg dark:text-white">{title}</p>
        <p className="text-sm text-slate-600 dark:text-slate-300">{description}</p>
      </div>
    </div>
  );
}
```

`bg-primary` / `text-primary` assume the project exposes its brand colour as a `primary` theme token; swap for the project's own token name.

## CTA Button Group

```tsx
<div className="flex flex-col items-center gap-3 sm:flex-row sm:gap-4">
  <Button className="w-full sm:w-auto">Get started</Button>
  <Button variant="outline" className="w-full sm:w-auto">
    Book a demo
  </Button>
</div>
```

Use the project's `Button` component and its existing size and variant names.

## Background Decorations

```tsx
{/* Grid overlay */}
<div
  className="pointer-events-none absolute inset-0"
  style={{
    backgroundImage: `
      linear-gradient(to right, rgba(100, 116, 139, 0.15) 1px, transparent 1px),
      linear-gradient(to bottom, rgba(100, 116, 139, 0.15) 1px, transparent 1px)
    `,
    backgroundSize: "48px 48px",
  }}
/>

{/* Radial glow in the brand colour (replace the rgb values) */}
<div
  className="pointer-events-none absolute inset-0"
  style={{ background: "radial-gradient(ellipse 50% 50% at 50% 30%, rgba(37, 99, 235, 0.08), transparent 70%)" }}
/>

{/* Top fade */}
<div
  className="pointer-events-none absolute inset-x-0 top-0 z-10 h-36"
  style={{ background: "linear-gradient(to bottom, rgba(255,255,255,1) 0%, transparent 100%)" }}
/>
```

## Animation Mapping

Map reference motion to the project's shared variants when they exist. Generic Framer Motion equivalents:

| Reference pattern | Implementation |
|---|---|
| Fade in on scroll | `{ hidden: { opacity: 0 }, visible: { opacity: 1 } }` + `whileInView="visible"` + `viewport={{ once: true }}` |
| Slide up on scroll | Add `y: 24 → 0` to the fade variants |
| Slide from left / right | `x: -24 → 0` or `x: 24 → 0` |
| Scale entrance | `scale: 0.95 → 1` with opacity |
| Staggered children | Parent `transition: { staggerChildren: 0.1 }`; children carry the item variants |
| Spring bounce | `transition={{ type: "spring", stiffness: 260, damping: 20 }}` |
| SVG dashed line flow | `<animate attributeName="stroke-dashoffset" from="0" to="-8" dur="1s" repeatCount="indefinite" />` |
| Counter animation | `useMotionValue` + `useTransform` (or `animate()`) |
| Below-the-fold heavy section | The project's lazy-load wrapper, or `next/dynamic` / `React.lazy` |

Typical timings: duration 0.4–0.6s, delay 0.1s, stagger 0.1s, `easeOut`.
