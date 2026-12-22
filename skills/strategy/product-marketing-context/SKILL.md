---
name: product-marketing-context
description: "Create or update the shared product marketing context file (.agents/product-marketing-context.md) that every other marketing skill reads: product, audience, positioning, competitors, brand voice, visual brand, proof points, website and content settings, social and outreach settings. Use when the user says 'set up marketing context', 'create product marketing context', 'tell the skills about my product', 'update our positioning', 'update brand voice', or before the first run of any content, SEO, social, or outreach skill when the file is missing."
license: MIT
metadata:
  version: 1.0.0
  category: strategy
  author: Kushal6070
---

# Product Marketing Context

Builds one file, `.agents/product-marketing-context.md`, that holds everything company-specific. Every other skill in this repo reads it instead of asking the same questions again.

## Before Starting

1. Look for an existing file at `.agents/product-marketing-context.md`, then `.claude/product-marketing-context.md`.
   - Found: read it, ask what changed, and update only those sections. Keep everything else.
   - Not found: create `.agents/product-marketing-context.md` from the template below.
2. Gather what you can before asking anything:
   - The website homepage, pricing, and about pages (fetch them if a URL is known).
   - README files, docs, existing blog posts, or pitch material in the working directory.
3. Ask only for what you could not find. Group the questions by section and ask at most one round per section.

## Workflow

1. **Draft from sources.** Fill every section you can from the material above. Mark anything inferred with `(inferred)` so the user can confirm it.
2. **Interview for gaps.** Ask about the missing fields. The most valuable ones are the ICP, the real differentiators, the competitor list, and proof points. Never invent proof points, customer names, or numbers.
3. **Fill operational settings only when needed.** The *Website & Content*, *Social*, and *Outreach* sections are only required by the skills that use them. Leave a section as `Not set` rather than guessing paths or accounts.
4. **Write the file** using the template.
5. **Confirm.** Show a short summary of what was written and which fields are still `Not set` or `(inferred)`.

## Template

```markdown
# Product Marketing Context
Last updated: YYYY-MM-DD

## Product
- Name:
- One-line description:
- Category (how buyers describe it):
- Website: https://
- Pricing summary (plans, free tier, trial):
- Core features (what it actually does today):
- Features not shipped yet (never claim these as live):

## Audience
- Ideal customer profile (industry, size, region, tech stack):
- Personas (role → main pains → what they want):
  - 
- Buying triggers (events that make them look for a solution):

## Positioning
- Value proposition (one sentence):
- Differentiators (provable):
- Main alternatives buyers consider (including doing nothing / spreadsheets / hiring):

## Competitors
- Direct competitors (same job, same buyer):
- Adjacent tools (overlap on part of the job):
- Integration partners (tools we connect to, never position against):
- Do not name in our content (optional):

## Brand Voice
- Tone (3 adjectives):
- Point of view (first person "I" / "we", or third person):
- Words and phrases to use:
- Words and phrases to avoid:
- Example of writing we like (paste or link):

## Visual Brand
- Primary colour:
- Accent colour:
- Text colour / background colour:
- Heading font / body font:
- Logo file path:
- Author name and title for visuals:
- Author headshot path:

## Proof Points
- Metrics we can cite (with source):
- Customers we can name:
- Testimonials (quote, name, role, company):

## Website & Content
- Site framework (e.g. Next.js, WordPress, Webflow, Shopify, Hugo):
- Blog URL pattern (e.g. /blog/[slug]):
- Blog post source directory:
- Published posts log (default: marketing/blog/posted-blogs.txt):
- Blog planner (default: marketing/blog/blog-planner.csv):
- Default author (name, role, avatar URL):
- Blog categories allowed:
- Banner image command (optional, e.g. a script that renders and uploads a banner):
- Image hosting / upload command (optional):
- Build or preview command:
- Publish method (git push, CMS API, manual):
- Topics in scope for the blog:
- Topics out of scope:

## Social
- Platforms (LinkedIn, X, ...):
- Primary posting account:
- Team accounts that repost adapted versions (name → queue file):
- Content queue directory (default: marketing/social/):
- Content log (default: marketing/social/content-log.txt):
- Recurring proof point to repeat:

## Outreach
- Sender accounts (name → browser profile path):
- Outbound list (default: marketing/outbound/outbound.csv):
- Daily limits (connection requests, messages):
- Follow-up DM call to action:

## Rules
- Claims we must not make:
- Competitive rules (e.g. never compare against integration partners):
- Legal or compliance notes:
```

## Output

- `.agents/product-marketing-context.md`, created or updated.
- A summary listing sections still `Not set` and fields marked `(inferred)`.

## Rules

- One file, one source of truth. Do not copy its contents into individual skills.
- Never invent numbers, customers, testimonials, or features.
- Keep paths relative to the project root so the file works on any machine.
- Never store secrets (API keys, passwords, cookies) in this file. Those belong in environment variables.

## Related Skills

- **marketing-psychology**: apply persuasion principles once positioning is clear
- **content-strategy**: plan topics from the audience and positioning captured here
- **copywriting**: write page copy using the voice and proof points captured here
