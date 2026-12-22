---
name: blog-planner
description: "Turn raw keywords into scheduled, deduplicated rows in a blog planner CSV: check topical fit, classify each keyword into one of six blog-writer content types (product-listicle, x-vs-y, tool-review, product-tutorial, competitor-tutorial, general), skip keywords already published or planned, generate titles, slugs, and overviews, and schedule 3-7 posts per day with randomized daily volume. Also cleans up the planner by removing duplicates against published posts. Use when the user says 'plan blogs', 'add keywords to planner', 'schedule blog posts', 'plan keywords', 'keyword planning', 'clean up planner', 'remove duplicates', 'dedup planner', or 'check for duplicates'. For topic strategy, see content-strategy. To write the posts, see blog-writer. To run the whole pipeline, see blog-manager."
license: MIT
metadata:
  version: 1.0.0
  category: content
  author: Kushal6070
---

# Blog Planner

Turns raw keywords into scheduled, deduplicated rows in the blog planner CSV. Run **blog-manager** afterwards to assign, quality-check, and publish the planned posts.

**Two modes:**
- **Planning mode** (default): add new keywords via Steps 0-7.
- **Cleanup mode**: when asked to "clean up", "remove duplicates", "dedup", or "check for duplicates", run the [Cleanup Procedure](#cleanup-procedure) instead.

---

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing-context.md` exists (or `.claude/product-marketing-context.md`), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

This skill uses these sections of the context file:

| Section | Field | Used for |
|---------|-------|----------|
| Product | Name, Core features | Product-tutorial classification and positioning in overviews |
| Competitors | Direct competitors, Adjacent tools, Integration partners, Do not name | Step 3.5 tool classification and exclusions |
| Website & Content | Topics in scope / out of scope | Step 1 relevance gate |
| Website & Content | Blog planner, Published posts log | File paths (defaults below) |

**Inputs:** a list of keywords. Optionally a start date, a content type override per keyword, or a fixed daily volume.

### File paths

| File | Default path | Purpose |
|------|--------------|---------|
| Blog planner | `marketing/blog/blog-planner.csv` | Task queue. Columns: `target-keyword,content-type,date,title,slug,overview,status`. This skill appends rows. |
| Published posts log | `marketing/blog/posted-blogs.txt` | Registry of published posts, read for deduplication. Format: `slug \| title \| YYYY-MM-DD` |

Use the paths from the context file when set. If the planner does not exist, create it with the header row above.

---

## Step 0 — Content Strategy Evaluation

Before planning any keywords, evaluate the batch with **content-strategy** principles:

1. **Read the product marketing context** (audience, positioning, topics in scope).
2. **Assess each keyword** against the content pillars, buyer stages, and search potential (searchable vs shareable, topic cluster fit, content-market fit).
3. **Prioritize keywords** that fill gaps in existing coverage, target high-intent buyer stages, or strengthen existing topic clusters.
4. **Flag low-priority keywords** (weak content-market fit, off-positioning) and report them to the user before proceeding.

This step shapes titles, overviews, and type assignments with strategic intent rather than pattern-matching alone.

---

## Step 1 — Keyword Relevance Gate

**Only plan keywords that fit the blog's topics.** Use the *Topics in scope* field from the context file. If it is `Not set`, derive the scope from the product category, audience, and positioning, and show the user the scope you inferred.

**Reject keywords** outside the scope (unrelated industries, consumer topics on a B2B blog, anything listed under *Topics out of scope*). Report every rejected keyword with a brief reason.

The user may override rejections. Always defer to explicit instructions.

---

## Step 2 — Classify Content Type

For each keyword that passes the gate, assign one of the six **blog-writer** content types:

| Keyword pattern | Content type |
|-----------------|--------------|
| Contains "best", "top", "alternatives", or a tool count ("7 tools", "5 platforms") | `product-listicle` |
| Contains "vs", "versus", "compare", "comparison" | `x-vs-y` |
| Contains "review", "[tool] review", or "pricing" for a single tool | `tool-review` |
| Describes a feature or workflow of your product ("how to use [Product]", "[Product] automations") | `product-tutorial` |
| Describes using a third-party tool ("how to build a roadmap in Trello", "Asana automation rules") | `competitor-tutorial` |
| Everything else (how-to guides, explainers, templates, strategies) | `general` |

The user may override the inferred type. Always defer to explicit instructions.

---

## Step 3 — Deduplicate

Read both files and skip any keyword already covered:

1. **Published posts log**: if the core keyword phrase appears in an existing slug (hyphenated) or title, it is a duplicate. Use a fuzzy match, not only exact strings.
2. **Blog planner**: if the keyword matches an existing `target-keyword` value, it is a duplicate.

Report every skipped duplicate to the user.

---

## Step 3.5 — Competitor & Feature Overlap Check

Before writing overviews, classify every tool or product named in each keyword.

### 3.5a — Detect tool mentions

Extract any tool or product name from the keyword (e.g. "Trello", "Asana", "Notion", "Jira").

### 3.5b — Classify the tool

Use the *Competitors* section of the context file. If a tool is not listed, classify it from what it does compared with your product's *Core features*.

| Category | Definition |
|----------|-----------|
| **Direct competitor** | Same job, same buyer. Core function overlaps with your product's core features. |
| **Adjacent tool** | Overlaps on part of the job. Your product may integrate with it and also cover some of the same ground. |
| **Integration partner** | Tools your product connects to but does not replace. Never position against these. |
| **Unrelated** | Outside your product's domain. No feature overlap. |

### 3.5c — Map feature overlap

For direct competitors and adjacent tools, map the competitor's core capability to the specific feature of your product that competes, using only features listed as live under *Core features*:

| Competitor capability | Your product's equivalent feature |
|-----------------------|-----------------------------------|
| [capability] | [feature from Core features] |

Never claim a feature listed under *Features not shipped yet*. If your product has no equivalent, say so and do not invent one.

### 3.5d — Excluded tools

If the context file has a *Do not name in our content* list, those tools must not appear in `product-listicle` overviews, titles, or lineups:

- Do not write their names into the `overview` column. No "unlike X", no "cheaper than Y", no passing reference.
- Do not list them as entries in the roundup.
- If the keyword itself targets one of them ("X alternatives"), keep the keyword. The tool may be named as the subject being replaced, but it must not appear in the overview or as a listed tool. Build the overview around your product's competing features instead.
- Prefer smaller, lower-profile alternatives over category giants in the lineup. They are easier to outrank and leave your product as a strong name in the post.

If the list is empty or `Not set`, there is no restriction. Other content types (`x-vs-y`, `tool-review`, `competitor-tutorial`) may name any tool the keyword requires.

### 3.5e — Listicle count (3-7)

Every `product-listicle` compares **between 3 and 7 tools**.

- Keyword names a count inside 3-7 ("top 5 X"): keep it.
- Keyword names a count above 7 ("top 15 X"): rewrite the title and overview down to 7. Keep the original `target-keyword` unchanged.
- Keyword names a count below 3: raise it to 3.
- No count: pick a number in 3-7 that the lineup can support after exclusions, and state it in the title.
- The count in the title, the overview, and the final post must all match.

### 3.5f — Pass classification to Step 4

Attach the classification (category + overlapping features) to each keyword so the overview reflects it. For listicles, also attach the exclusion list from 3.5d.

---

## Step 4 — Generate Title, Slug, and Overview

| Field | Rules |
|-------|-------|
| **title** | 55-65 characters. Include the current year only for time-sensitive types (listicles, comparisons, reviews). Follow the title patterns of existing posts in the published log. Must read as a headline a human would click, not a keyword string. |
| **slug** | Lowercase, hyphenated, derived from the keyword. No year unless it is a `tool-review`. |
| **overview** | 1-2 sentences, specific and benefit-driven. Shaped by the Step 3.5 classification (rules below). |

### Overview rules by tool classification

| Classification | Overview approach |
|----------------|-------------------|
| **Direct competitor** | Position your product as the stronger alternative. Name the specific competing features from 3.5c. |
| **Adjacent tool** | Acknowledge the tool's strength, then show how your product covers or complements the overlapping part. |
| **Integration partner** | Neutral and educational. Show how your product works *with* the tool. Never position against it. |
| **Unrelated tool** | Purely educational. No forced product positioning. |
| **No tool mentioned** | Standard overview. Mention your product only where it fits the topic naturally. |

**`tool-review` and `x-vs-y` rows override the table above.** Their overview describes what to evaluate about the tool(s): pricing, features, data quality, integrations, who it fits. It never frames the post around your product. Your product gets one subtle closing line only (review: "subtle alternative at the end"; x-vs-y: "subtle note that [Product] can complement either choice"). **blog-writer** enforces this even if an overview says otherwise.

---

## Step 5 — Schedule Dates (3-7 per day, randomized)

1. Read the planner to find the last scheduled date.
2. **Check that date's count.** If it holds fewer than 7 rows, it may be topped up to a randomized target. If it holds 7, start on the next day. If the planner is empty, start from the user's start date or tomorrow.
3. **Draw a fresh random daily quota between 3 and 7 for every date.** Never reuse a fixed number across days. The sequence must look human, not generated.
4. Fill that day's quota, then roll to the next date and draw a new quota.
5. Schedule 7 days per week (no weekend skipping) unless the user says otherwise.

If the user asks for a fixed daily volume, use it instead.

### Randomization rules

- Quota per day is an integer in **3-7 inclusive**.
- **No three consecutive days share the same quota.** If a draw repeats twice in a row, re-draw.
- Vary the shape. Mix highs and lows (e.g. `5, 3, 7, 4, 6, 3, 5`). Do not walk monotonically up or down.
- No repeating cycles (`4, 6, 4, 6, ...`).
- Over 7+ days, quotas span at least 3 distinct values.
- If keywords run out mid-day, leave the last day short. Never pad with filler keywords.

Use an actual random draw, not hand-picked numbers:

```bash
python3 -c "import random; print([random.randint(3,7) for _ in range(10)])"
```

Re-draw if the output breaks the rules above.

---

## Step 6 — Write to the Planner

Append rows with this exact column order:

```
target-keyword,content-type,date,title,slug,overview,status
```

Leave `status` empty for new rows (empty = not started). Write with a CSV library so commas and quotes inside overviews are escaped correctly.

## Step 6.5 — Sort by Date (mandatory after every write)

Immediately after writing, re-order the planner ascending by date with the bundled script:

```bash
python <this-skill-dir>/scripts/sort_by_date.py marketing/blog/blog-planner.csv
```

Run it from the project root, with `<this-skill-dir>` replaced by the folder this SKILL.md lives in. Pass the planner path from the context file if it differs from the default. It preserves the header, keeps quoting minimal, and reports the row count and date range. Also run it after manual edits and after Cleanup mode.

---

## Step 7 — Report

```
Keyword Planning Summary
========================
Keywords planned: N
Rejected (off-topic): N
  - [keyword] — [reason]
Duplicates skipped: N
  - [keyword] — [matches slug/title]
Date range: YYYY-MM-DD to YYYY-MM-DD
Daily quotas: [5, 3, 7, ...]
```

---

## Cleanup Procedure

Run this instead of planning mode when asked to clean up or check for duplicates.

### C1 — Load both files

Read every planner row and every published-log entry. Parse published entries into sets of slugs and titles.

### C2 — Match duplicates

For each planner row, check whether the `target-keyword` is already covered:

1. **Exact slug match**: convert the keyword to slug form and compare against published slugs.
2. **Normalized match**: strip special characters, lowercase, compare against normalized slugs.
3. **Fuzzy substring match**: if the keyword (over 5 characters) appears inside any published slug or title, it is a duplicate. Also check the reverse (published slug inside the keyword) when lengths are within 10 characters.
4. **Internal duplicates**: flag rows where the same normalized keyword appears more than once in the planner itself.

### C3 — Report duplicates

```
Planner Cleanup Report
======================
Total planner rows: N
Duplicates found: N
  - [keyword] — [reason, e.g. "matches published slug: some-slug"]
Clean rows remaining: N
```

### C4 — Confirm and replace

Ask the user for confirmation before modifying the file. On approval:

1. Write the cleaned CSV (header + non-duplicate rows) over the original.
2. Run the sort script.
3. Report the final row count.

**Never remove rows silently.** Always show the full duplicate list and get confirmation first.

---

## Rules

- Run the content-strategy evaluation (Step 0) before planning.
- Reject off-topic keywords using the context file's topic scope.
- `content-type` must be one of: `product-listicle`, `x-vs-y`, `tool-review`, `product-tutorial`, `competitor-tutorial`, `general`.
- Respect the *Do not name in our content* list in listicles (Step 3.5d).
- Listicles compare 3-7 tools (Step 3.5e).
- Always classify tool mentions before writing overviews. Never position against integration partners or unrelated tools. Only claim overlap where your product has a live, competing feature.
- Always deduplicate against the published log AND the planner.
- Planning mode only appends rows; it never edits or removes existing rows.
- Cleanup mode removes rows only after showing the list and getting confirmation.
- Sort the planner by date after every write.
- Published log format is exactly `slug | title | YYYY-MM-DD` with spaces around the pipes.
- The user may override rejections, types, or volume. Always defer to explicit instructions.

---

## Related Skills

- **content-strategy**: evaluates keywords against pillars, buyer stages, and content-market fit (Step 0)
- **blog-manager**: assigns, quality-checks, and publishes the planned rows
- **blog-writer**: writes each post; the `content-type` column selects its format
- **programmatic-seo**: for templated pages at scale instead of individual posts
