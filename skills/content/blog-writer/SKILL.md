---
name: blog-writer
description: "Write SEO-optimized blog posts across six content types: product listicles ('7 best project management tools'), X vs Y comparisons ('Notion vs Coda'), tool reviews ('Asana review'), tutorials for your own product, tutorials for third-party tools ('how to build a roadmap in Trello'), and general guides ('how to write a project kickoff email'). Covers SERP research, writing, screenshot capture and reuse, diagrams, on-page SEO, schema markup, AI-search structure, and image validation. Use when the user says 'write a blog post', 'publish a blog', 'blog about X', 'write a listicle', 'compare X vs Y', 'review [tool]', 'write a tutorial', or 'run blog-writer'. For planning keywords, see blog-planner. For running many posts end to end, see blog-manager."
license: MIT
metadata:
  version: 1.0.0
  category: content
  author: Kushal6070
---

# Blog Writer

Multi-format blog engine. Takes a target keyword, content type, and overview, and produces a fully SEO-optimized, audited, image-validated post ready to publish.

Six content types. One workflow. Every post ships with SERP research baked in, copy written for humans, and structure built for AI citation.

---

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing-context.md` exists (or `.claude/product-marketing-context.md`), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

This skill uses these sections of the context file:

| Section | Used for |
|---------|----------|
| Product (name, website, core features, features not shipped) | Positioning rules, internal links, product tutorials. Never claim an unshipped feature. |
| Competitors | How to treat each tool mentioned (Step 3.5 of blog-planner) |
| Brand Voice | Tone, words to avoid |
| Proof Points | Statistics and customer examples (only real ones) |
| Website & Content | Post directory, URL pattern, published posts log, default author, banner command, image upload command, build command, allowed categories |

### Input

| Field | Required | Description |
|-------|----------|-------------|
| `target-keyword` | Yes | Primary SEO keyword to rank for |
| `type` | Yes | `product-listicle` · `x-vs-y` · `tool-review` · `product-tutorial` · `competitor-tutorial` · `general` |
| `title` | Yes | Working title (refined after SERP research) |
| `overview` | Yes | Angle, tools to cover, positioning hints for your product ("list it first", "subtle alternative", or nothing) |
| `date` | Yes | Publish date (`YYYY-MM-DD`). Must be the day the post is actually published, never a future date. |
| `slug` | No | Defaults to a slug derived from the keyword |

Stop and report if a required field is missing.

---

## Workflow — Every Post, Every Type

### Phase 1: Research

Before writing a word:

1. **Search** the target keyword.
2. **Fetch** the top 2-3 ranking posts.
3. For each, note:

| Signal | What to capture |
|--------|----------------|
| Title format | Year? "Best X"? Tool count? |
| Structure | Headings, sections, comparison tables, TL;DR presence |
| Tone | Conversational vs authoritative, sentence length, use of "you" |
| Word count | Short (<1k), medium (1-2k), long (2k+) |
| Tools mentioned | Full list across all posts |
| Gaps | Topics, angles, or tools not covered that you can own |
| Tags | Visible tags, URL breadcrumbs, meta keywords |

4. **Decide your angle.** Differentiate from what ranks:
   - Top posts say "10 alternatives" → write "7 alternatives worth trying"
   - Everything is generic → lead with a specific audience or use case
   - Include the current year only for time-sensitive topics (comparisons, pricing, "best of" lists). For evergreen guides ("What is X?", "How to Y") the year adds nothing.

5. **Read the published posts log** (default `marketing/blog/posted-blogs.txt`). Pick 4+ existing posts to link internally. Note their slugs and titles.

### Phase 2: Write

Follow the content-type structure in [Content Types](#content-types).

**Mandatory sections in every post:**
- **TL;DR**: scannable summary near the top
- **Overview**: what the post covers and who it is for
- **FAQs**: 4-6 questions with direct, concise answers
- **Conclusion**: final verdict or summary with a CTA

**Keyword placement:**
- Target keyword in: slug, H1, at least one H2, meta description, first paragraph
- 2-3 natural mentions in the body
- Secondary variations (synonyms, related phrases) everywhere else

**Links:**
- **Internal ≥ 4**: existing posts from the published log, the pricing page, feature pages, templates. Spread across sections.
- **External ≥ 3**: authoritative sources (review sites, analyst reports, industry studies, official tool homepages). Use `rel="nofollow noopener"` on tool and competitor links, `rel="noopener"` on research links.
- In tool sections, link the tool name to its official homepage in the first sentence, with the exact brand name as anchor text.

**Writing style:**
- Short sentences. One idea per sentence.
- **Max 2 sentences per paragraph.** Blank line after every 2 sentences. No 3+ sentence blocks.
- Opinionated. Say which tool is best and why.
- Specific over vague. "$49/mo" beats "affordable". "3x faster" beats "much faster".
- Scannable. Every section works on its own for a reader who scrolls straight to it.
- No filler. Cut "robust", "seamless", "comprehensive", "leverage", "utilize", and the context file's *words to avoid*.
- Fair to competitors. One-sided posts lose reader trust and AI citations.
- Never invent statistics, test results, or customer quotes. Every figure needs a source.

### Phase 3: Optimize

1. Run **copywriting** on the full draft: readability, cut filler, sharpen CTAs.
2. Check every image against [Image Validation](#image-validation).
3. Run these audits in order and fix everything before moving on:

| Order | Skill | What it checks |
|-------|-------|----------------|
| 1 | **seo-audit** | Title 55-65 chars, description 150-155 chars, heading hierarchy, keyword use, link counts |
| 2 | **seo-images** | Alt text on every image, file size and format, no broken URLs |
| 3 | **seo-schema** | JSON-LD present and valid (Article, BreadcrumbList, FAQPage, plus type-specific schema) |
| 4 | **ai-seo** | Citability, direct-answer passages, extractable structure, freshness signals |

**Gate:** do not publish until all four pass clean.

### Phase 4: Banner Image

If the context file sets a *Banner image command*, run it with the post title, a category label, and the slug. A common mapping is `product-listicle` → "Compare", everything else → "Guide".

- The slug passed to the command must match the post's slug exactly.
- Use the returned URL in: `og:image`, `twitter:image`, the post registry entry, the `Article` JSON-LD, and the post template's banner field.
- **Gate:** confirm the banner URL returns HTTP 200 before continuing.

If no banner command is set, skip this phase and say so in your report. Do not invent an image URL.

---

## Content Types

### 1. Product Listicle

> "7 Best Project Management Tools for Small Teams" · "5 Trello Alternatives Worth Trying"

**Target:** 3-7 tools (match the title) · 2,000-3,500 words

**Your product's positioning** (read the `overview` field):
- Overview says to include it → list it **first**
- Overview says "subtle alternative" → list it **last**
- Overview says nothing → leave it out

**Every other tool's entry is about that tool only.** Never mention or compare against your product inside another tool's description, pros, cons, best-for, or pricing ("unlike [Product]…" is banned). Your product may appear in its own entry, one TL;DR bullet, the comparison table, "How to Choose", the verdict, at most one FAQ, and at most once in the intro.

Never list a tool from the context file's *Do not name in our content* list.

**Outline:**
```
TL;DR — one-line verdict per tool
Why [Category] Matters / Why People Search for This
Tool 1 (H2) — screenshot → overview → pros → cons → best for → pricing
Tool 2 (H2) — ...
Comparison Table (all tools side by side)
How to Choose the Right Tool (3-5 decision bullets)
FAQs (4-6)
Final Verdict + CTA
```

**Per-tool section template:**
```markdown
## [n]. [Tool Name]

![Tool Name feature-or-page — context for this post](image_url)
*[Tool Name] — [one line on what it does]*

[Direct-answer summary sentence. 2-3 short paragraphs of overview.]

### Pros
- [Specific, verifiable advantage]
- [Specific advantage]

### Cons
- [Specific, honest limitation]
- [Specific limitation]

**Best for:** [one-line use case]
**Pricing:** [starting price or free tier]
```

**Screenshots:** follow the [Screenshot Flow](#screenshot-flow) for each tool.

---

### 2. X vs Y Comparison

> "Notion vs Coda" · "Asana vs Monday vs ClickUp"

**Target:** 1,500-2,500 words

**Your product's positioning (overrides any overview hint):**
- Compare only the products in the keyword. Your product is never a contender, a table row, a TL;DR bullet, or an FAQ, unless the keyword itself names it.
- End with exactly one subtle closing note (≤ 35 words) that your product can complement whichever tool the reader picks. One factual clause, no prices, no superlatives. Only claim integrations the context file lists.
- Write a real, decisive verdict: 2-3 paragraphs on who should pick A, who should pick B, and why.

**Outline:**
```
TL;DR — quick verdict (who wins each dimension)
Overview of Both/All Tools
Tool A Deep Dive (H2) — screenshot → overview → pros → cons
Tool B Deep Dive (H2) — screenshot → overview → pros → cons
Head-to-Head Comparison Table
Key Differences Breakdown (3-5 dimensions)
Which One Should You Pick? (decision framework)
FAQs (4-6)
Final Verdict + one subtle closing note
```

**Screenshots:** follow the [Screenshot Flow](#screenshot-flow) for each tool.

---

### 3. Tool Review

> "Asana Review: Pricing, Features, and Who It Fits"

**Target:** 2,000-3,000 words

**The review is about the tool, in depth.** Research the vendor's homepage, pricing, product, docs, and integrations pages, plus review sites. Cover how it works, features, pricing math, quality and coverage, integrations, support, user sentiment, and who it fits. Label vendor claims as claims. Never invent test results.

**Your product's positioning (overrides any overview hint):** it appears exactly once, as a subtle closing note (≤ 45 words): `If [specific limitation from this review] is a dealbreaker, [Product] is one alternative worth a look: [one factual clause].` Never in the title, meta, hook, intro, TL;DR, sections, tables, pros/cons, or FAQs. No prices, no superlatives, no CTA buttons.

**Slug:** include the current year.

**Outline:**
```
TL;DR — quick verdict
What Is [Tool]?
How [Tool] Works
[Tool] Key Features
[Tool] Pricing: Plans and What You Actually Pay (table + pricing screenshot)
Quality / Coverage, Integrations, Support, What Users Say
Who Should Use [Tool] — and Who Shouldn't
[Tool] Alternatives (real competitors only — never your own product here)
[Tool] Pros and Cons
FAQs (4-6)
Final Verdict + one subtle closing note
```

Add a rating (e.g. 4.2/5) only if you can justify it in the verdict.

**Screenshots:** at least 2 from the tool's website: homepage or dashboard, and pricing page. Follow the [Screenshot Flow](#screenshot-flow).

---

### 4. Product Tutorial

> "How to Set Up Recurring Tasks in [Product]" · "[Product] Automations: Step by Step"

**Target:** 1,500-2,500 words

Only document features listed as live under *Core features*. If the overview asks for an unshipped feature, stop and ask.

**Outline:**
```
TL;DR — what you'll learn + what you'll build
What Is [Feature/Workflow]?
Why [Feature/Workflow] Matters
Prerequisites / What You Need
Step-by-Step Process
  Step 1 (H3) — screenshot or video + explanation
  Step 2 (H3) — ...
Tips and Best Practices
FAQs (4-6)
Conclusion + CTA
```

**Images:** use the screenshots or videos provided in the overview. Add a workflow diagram (see **web-graphics**) when it helps explain the process. Upload with the context file's image upload command if set.

---

### 5. Competitor Tutorial

> "How to Build a Product Roadmap in Trello (and a Faster Way)"

**Target:** 1,500-2,500 words

**Your product's positioning:** cover the third-party tool's approach fairly and completely first. Then, only if your product has a live feature for the same job, show how it handles it and link to the relevant feature page. If it does not, frame your product as complementary or leave it out.

**Freshness:** include the current year in the title and slug.

**Outline:**
```
TL;DR — what you'll learn + the alternative
Overview of [Tool]
How to [Do X] with [Tool]
  Step 1 (H3) ...
  Step 2 (H3) ...
Limitations of This Approach
An Alternative: How [Product] Handles [X]   (only if a live feature exists)
Pros and Cons Summary
FAQs (4-6)
Conclusion + CTA
```

**Images:** at least 1. A side-by-side workflow diagram (their workflow vs yours) works well; see **web-graphics**.

---

### 6. General Blog

> "How to Write a Project Kickoff Email" · "What Does an Operations Manager Actually Do?"

**Target:** 1,500-3,000 words

**Title:** must read like something a human would click: a clear promise of what the reader learns or can do. Do not bolt keywords and years together. Answer "why would someone read this?" in under 65 characters.

- Good: "How to Write a Project Kickoff Email People Actually Read"
- Bad: "Project Kickoff Email Templates: Complete Guide [Year]"
- Good: "What Does an Operations Manager Actually Do?"
- Bad: "Operations Manager Role Explained — Guide to Operations Management"

**Outline:**
```
TL;DR — key takeaways
Overview — what this covers, who it's for, what problem it solves
[Core content — structure depends on topic:]
  - How-to → numbered steps detailed enough to follow without other resources
  - Explainer → definition → implications → "what this means for you"
  - Templates/frameworks → give the template, then when and why to use each
  - Best practices → the practice, the reasoning, a concrete example
  Each H2 stands alone for a reader who scrolls straight to it
FAQs (4-6) — real questions from People Also Ask / SERP research, not filler
Conclusion + CTA
```

**Images:** optional. Use them when a diagram genuinely helps. No forced screenshots.

---

## Screenshot Flow

Applies to types 1, 2, and 3, and to any post that needs tool website screenshots.

### Step 1 — Check for reuse

Search the published posts log for the tool name. If an existing post covers it, open that post's source and reuse its image URL. **Reuse it, don't retake it.**

### Step 2 — Capture new (only if Step 1 found nothing)

1. Open a browser automation CLI (e.g. `playwright-cli`) in **headed** mode.
2. Go to the tool's homepage (or pricing page for reviews).
3. Capture the screenshot. Dismiss cookie banners and popups first.
4. Upload it with the context file's *Image hosting / upload command*. If none is set, save it in the post's asset folder and reference it with a path the site can serve.
5. Use the resulting URL in the post.

### Alt text formula

```
[Tool Name] [page or feature shown] — [post context]
```

Good:
- `Trello board with roadmap columns — Trello alternatives for small teams`
- `Asana pricing page — Asana review`
- `Notion database view — Notion vs Coda comparison`

Bad (reject): `"screenshot"`, `"dashboard"`, `"image"`, `"tool homepage"`, `"hero image"`

---

## Image Validation

Before publishing, check every image in the post:

| Check | Pass criteria |
|-------|---------------|
| `src` | Real, final URL. Not a placeholder, not a local machine path, not broken. |
| `alt` | Descriptive and non-generic; follows the alt text formula |
| Reachable | Returns HTTP 200, not 404 or a redirect loop |

If an image fails: re-capture it, or remove it and adjust the surrounding copy. No broken images ship.

---

## Post Template

Most sites render posts through a shared template or layout component. Before writing, open one recent post and identify what the template already renders, typically:

- Banner image
- Author byline, publish date, read time, "last updated"
- Table of contents
- Key takeaway / TL;DR callout
- FAQ accordion
- Sidebar and bottom CTA

**Do not duplicate anything the template renders.** The post body holds only the article: prose, headings, lists, tables, images, and callouts. Pass everything else through the template's fields.

Typical post fields:

| Field | Description |
|-------|-------------|
| `title` | H1 title |
| `image` / `imageAlt` | Banner URL and alt text |
| `publishedAt` / `modifiedAt` | `YYYY-MM-DD`; "last updated" shows when they differ |
| `readTime` | e.g. "9 min read" |
| `toc` | Headings for the table of contents |
| `faqs` | `{ question, answer }` pairs |
| `keyTakeaway` | Summary callout |
| `cta` | Sidebar and bottom CTA text |
| `jsonLd` | JSON-LD objects |
| `author` | Defaults to the context file's *Default author* |

**CTA hook examples by type:**
- Listicle / comparison: "Still comparing tools? Try [Product] free."
- Tool review: "Looking for a [Tool] alternative?"
- Tutorial: "Automate this in 5 minutes"
- General: "Get started free"

---

## SEO — Meta & Headings

### Meta tags

| Tag | Rule |
|-----|------|
| `title` | Contains the primary keyword naturally. Year only for time-sensitive topics. 55-65 characters; count before writing. A helpful, clickable headline, not a keyword string. If the site appends " \| Brand" automatically, do not add it again. |
| `description` | 150-155 characters. Primary keyword + one concrete differentiator. Count before writing. |
| `canonical` | The post URL from the context file's URL pattern (e.g. `/blog/[slug]`) |
| `keywords` | 4 comma-separated keyword variations (if the site uses them) |
| `og:image` | Absolute `https://` banner URL |
| `twitter:card` | `summary_large_image` |

### Heading hierarchy

- **H1**: post title (primary keyword or a close natural variant; don't contort it)
- **H2**: major sections (tool names, "Pricing", "FAQs")
- **H3**: subsections (pros, cons, individual steps)
- No skipped levels. One H1.

---

## Schema Markup

Every post gets three JSON-LD blocks: `Article` (publisher = your product from the context file), `BreadcrumbList` (Home → Blog → post), and `FAQPage` (every post has FAQs). Add type-specific schema on top:

| Type | Additional schema |
|------|-------------------|
| Product listicle | `ItemList` with position / name / url per tool |
| X vs Y | `ItemList` with position / name / url per tool |
| Tool review | `Review` with `itemReviewed` (`SoftwareApplication`), `author`, `reviewBody` |

Copy the templates from [references/schema-templates.md](references/schema-templates.md).

---

## AI Search Structure

Write for humans first, but structure for machine extraction:

- **Direct-answer lead:** start each major section with one sentence that works on its own. Pattern: `"[Tool] is a [category] platform best suited for [audience], offering [differentiator] at [price]."`
- **Pros and cons as bullets,** never prose.
- **Comparison tables as HTML tables,** never images.
- **TL;DR answers the query on its own.**
- **Freshness:** set `modifiedAt`, reference recent pricing or product changes, use the current year in titles of time-sensitive posts.
- **Authority:** 3+ specific statistics with sources. A named author with a credential line. Data from official sources (pricing pages, review-site profiles).

---

## File Setup

### Post location

Use the *Blog post source directory* and *Blog URL pattern* from the context file. Match the structure of an existing post exactly (file names, front matter or exports, image folders). If no posts exist yet, ask the user where posts live.

### Metadata

Set the page metadata the way existing posts do. **Example only (Next.js App Router):**

```tsx
export const metadata: Metadata = {
  title: "[Title]",
  description: "[150-155 chars]",
  alternates: { canonical: "/blog/[slug]" },
  openGraph: {
    title: "[Title]",
    description: "[same description]",
    images: [{ url: "[banner URL]", width: 1200, height: 675, alt: "[descriptive alt]" }],
  },
  twitter: {
    card: "summary_large_image",
    title: "[Title]",
    description: "[same description]",
    images: ["[banner URL]"],
  },
};
```

For WordPress, Webflow, Shopify, or a static generator, set the same fields through the SEO plugin, CMS fields, or front matter.

### Post registry

If the site lists posts from a registry (a posts index file, CMS collection, content folder, or sitemap config), add an entry with the fields existing entries use, typically:

```
slug, title, description, date, category, tags, image
```

Check the slug is unique in the registry before adding it.

### Tags

1. Collect tags used by 2+ of the top 3 SERP results.
2. Always include: category, tool name slugs, primary keyword slug, and the year for time-sensitive posts.
3. Use only categories allowed by the context file.

### Build check

If the context file sets a *Build or preview command*, run it after writing and fix any errors the post introduced.

---

## Output

- The post source file(s) in the post directory
- A registry entry, if the site uses one
- Banner and screenshot URLs, all verified with HTTP 200
- A short report: slug, title, word count, internal/external link counts, audits passed, anything skipped (e.g. no banner command)

Do not commit, push, or publish unless the user (or **blog-manager**) asks you to.

---

## Related Skills

- **blog-planner**: produces the keyword, type, title, and overview this skill consumes
- **blog-manager**: runs many blog-writer jobs in parallel and gates publishing
- **copywriting**: readability pass after the first draft
- **seo-audit**: on-page validation (Phase 3)
- **seo-images**: alt text and image checks (Phase 3)
- **seo-schema**: JSON-LD validation (Phase 3)
- **schema-markup**: when a post needs schema types beyond the ones above
- **ai-seo**: AI citation optimization (Phase 3)
- **web-graphics**: diagrams and comparison visuals for tutorials and guides
