---
name: blog-manager
description: "Run the blog pipeline end to end: read unassigned rows from the blog planner CSV, spawn parallel blog-writer agents (max 4 at a time), run six quality checks on every new post (template use, keyword placement, images, build, post registry integrity, banners), update the planner and published log, and publish only after a full pre-publish gate passes. Use when the user says 'run blog manager', 'assign blogs', 'publish planned blogs', 'quality check blogs', 'execute blog plan', or 'run blog pipeline'. For adding keywords to the planner, see blog-planner. For writing a single post, see blog-writer."
license: MIT
metadata:
  version: 1.0.0
  category: content
  author: Kushal6070
---

# Blog Manager

Reads planned rows from the blog planner, spawns **blog-writer** agents, runs quality checks, updates tracking files, and publishes once everything passes.

---

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing-context.md` exists (or `.claude/product-marketing-context.md`), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

This skill uses the *Website & Content* section: blog planner path, published posts log, post source directory, URL pattern, allowed categories, banner command, build command, and publish method. If the post directory or publish method is `Not set`, ask before starting.

### File paths

| File | Default path | Purpose |
|------|--------------|---------|
| Blog planner | `marketing/blog/blog-planner.csv` | Task queue. Columns: `target-keyword,content-type,date,title,slug,overview,status`. Rows are removed after publishing. |
| Published posts log | `marketing/blog/posted-blogs.txt` | Registry of published posts. Appended after publishing. Format: `slug \| title \| YYYY-MM-DD` |
| Post directory | from context file | Where post source files live |
| Post registry | from context file or inferred from existing posts | The index, collection, or config the site uses to list posts and build the sitemap (if any) |

---

## Workflow

### Step 1 — Read the planner

Load all rows whose `status` is empty. These are unassigned tasks. If there are none, report and stop.

Print the queue:

```
Task Queue (N tasks):
[1] "Title" — type: product-listicle — date: YYYY-MM-DD
[2] "Title" — type: general — date: YYYY-MM-DD
...
```

By default, process rows dated today or earlier. Ask before publishing rows with future dates.

### Step 2 — Pre-flight

Before spawning any writer:

1. **Dedupe again.** Check each keyword and slug against the post directory and the published log. Planner rows can go stale. Skip and report any that already exist.
2. **Write a run brief** that every writer prompt includes:
   - Do not commit, push, or run the build. The manager does that.
   - Never invent statistics, prices, or test results. Every figure needs a source.
   - Use only the categories allowed by the context file.
   - Use the post template the site already uses (name the file of one good existing post as the reference).
   - The publish date is the actual publish date, not a future date.

Writers spawned without a brief tend to commit early, run competing builds, invent categories, and make up figures.

### Step 3 — Spawn blog-writer agents (max 4 in parallel)

Launch one agent per row. **Never run more than 4 at once.** Pass every row field plus the run brief:

```
Run the blog-writer skill with these inputs:
target-keyword: [value]
type: [content-type value]
date: [value]
title: [value]
slug: [value]
overview: [value]

[run brief]
```

The `content-type` column maps directly to blog-writer's `type`: `product-listicle`, `x-vs-y`, `tool-review`, `product-tutorial`, `competitor-tutorial`, `general`. Do not override it.

When an agent finishes, start the next unstarted row. Continue until every row is assigned and done.

### Step 4 — Quality checks (after each batch)

After each batch of up to 4 agents, run these checks on every new post.

**Check 1: Post template**
Every post must use the same template or layout component as existing posts, with its required fields set (title, banner image, publish date, table of contents or equivalent). A post with a custom or inline layout gets rewritten onto the template, using an existing post as the reference.

**Check 1b: No duplicated template content**
The body must not repeat what the template renders:
- No hand-written "Last updated" line
- No standalone date or read-time line
- No banner image before the first H2 if the template renders the banner

Search each post for these and remove them.

**Check 2: Keyword presence**
The target keyword (or a close natural variant) appears in:
- the slug
- at least one H2
- the meta description
- the first paragraph

Fix missing placements by editing naturally.

**Check 3: Image validation**
- Every image `src` is an absolute `https://` URL (or a path the site serves, if images are local)
- Every remote image URL returns HTTP 200
- Every image has descriptive alt text (not "screenshot" or "image")

Replace broken images with working URLs, or remove them and adjust the copy.

**Check 4: Build**
Run the context file's *Build or preview command* from the site root.
- Passes: continue.
- Fails: read the error, fix the failing file, re-run.
- Stop and report after 3 failed attempts.

If no build command is set, render one new post in a local preview (or ask the user to) before publishing.

**Check 5: Post registry integrity (run before every commit)**
Parallel writers often collide in a shared registry. Check:

- **5a. Duplicate slugs** across all registry files. Keep the newest entry, delete the older one.
- **5b. Duplicate IDs** (if entries have IDs). Reassign duplicates to the next free ID.
- **5c. Missing entries.** Every new post directory or file has a matching registry entry with all required fields (slug, title, description, date, category, tags, image). A post without one will not appear on the blog index or sitemap.
- **5d. Registry wiring.** If a new registry file was created, it is imported or included wherever the site collects posts.

Example for a registry stored as TypeScript files (adapt the paths and field names):

```bash
# duplicate slugs / ids across registry files
grep -h 'slug:' content/blog/posts-*.ts | sed 's/.*slug: "//;s/".*//' | sort | uniq -d
grep -h '_id:' content/blog/posts-*.ts | sed 's/.*_id: "//;s/".*//' | sort | uniq -d

# post folders with no registry entry
ls -d app/blog/*/ | xargs -n1 basename | sort > dirs.txt
grep -h 'slug:' content/blog/posts-*.ts | sed 's/.*slug: "//;s/".*//' | sort > slugs.txt
comm -23 dirs.txt slugs.txt
```

Write scratch files like `dirs.txt` to a temporary directory, not the site repo. Fix every integrity issue before moving on.

**Check 6: Banners**
If the context file sets a *Banner image command*, every new post has a banner URL that returns HTTP 200. Generate missing banners with the command (title, category label, slug). If no banner command is set, report that banners were skipped.

Keep running checks until nothing fails.

### Step 5 — Update tracking files (after each batch)

For each post that passed the checks:

1. **Remove its row from the planner** (match on `target-keyword`).
2. **Append it to the published log:**
   ```
   [slug] | [title] | [YYYY-MM-DD]
   ```
   Spaces around the pipes, matching the existing format.

Then return to Step 3 for the next batch until the queue is empty.

### Step 6 — Pre-publish gate (once, after all tasks)

**Do not commit, push, or publish until every check below passes.** Parallel writers frequently introduce duplicate slugs, broken images, and build failures after earlier batches passed.

**6a. Re-run all checks** against the full set of new posts from this run. Do not trust per-batch results.

| # | Check | Pass criteria |
|---|-------|---------------|
| 1 | Post template | All posts use the template with required fields |
| 1b | No duplicated template content | Zero hand-written dates, read times, or duplicate banners |
| 2 | Keyword presence | Keyword in slug, H2, meta description, first paragraph for every post |
| 3 | Images | Every URL returns 200; every image has descriptive alt text |
| 4 | Build | Build command exits 0 |
| 5 | Registry integrity | 0 duplicate slugs, 0 duplicate IDs, 0 missing entries, registry wired in |
| 6 | Banners | Every banner URL returns 200 (or banners explicitly skipped) |

**If any check fails:** fix it and restart the checklist from Check 1. Do not re-run selectively; the build check catches knock-on effects of earlier fixes.

**6b. Print the gate summary:**

```
Pre-Publish Gate
================
[PASS] Check 1: Post template — N posts
[PASS] Check 1b: No duplicated template content
[PASS] Check 2: Keyword presence — N posts
[PASS] Check 3: Images — N URLs return 200
[PASS] Check 4: Build — exit code 0
[PASS] Check 5: Registry — 0 duplicate slugs, 0 duplicate IDs, 0 missing entries
[PASS] Check 6: Banners — N URLs return 200

All checks passed.
```

If any line shows `[FAIL]`, stop. Fix and re-run.

### Step 7 — Publish

Follow the context file's *Publish method*:

- **git**: stage only the files this run created or changed (posts, registry, planner, published log), never the whole tree. Commit with a message like `blog: add N posts — YYYY-MM-DD`. **Ask the user before pushing** unless the context file says publishing is automatic. If the push is rejected because the branch moved, pull with rebase, re-run Check 4, then push.
- **CMS API**: create the posts as drafts, then ask the user before switching them to published.
- **Manual**: list the files and steps for the user to publish.

### Step 8 — Final report

```
Blog Manager Summary
====================
Total assigned: N
Completed: N
Failed: N
  - [failed titles and why]
Skipped (already published): N
Quality issues fixed: N
  - [list fixes]
Build: passed
Published: yes / waiting for approval
Published log updated: yes
```

---

## Rules

- Never run more than 4 blog-writer agents at once.
- The `content-type` column decides the blog-writer type. Do not override it.
- **Never publish until the full pre-publish gate (Step 6) passes end to end.** Per-batch checks are preliminary; the gate is authoritative.
- If an agent fails 3 times on the same post, skip it and report it.
- Writers write posts. The manager only edits posts to fix quality-check failures.
- Published log format is exactly `slug | title | YYYY-MM-DD` with spaces around the pipes.
- Pause for the user before any outward action (push, publish, CMS status change) unless the context file says publishing is automatic.
- Content scheduling on social channels is out of scope.

---

## Related Skills

- **blog-planner**: fills the planner this skill reads
- **blog-writer**: spawned once per planned row to write the post
- **seo-audit**: deeper on-page review if a post keeps failing Check 2
- **content-strategy**: decide what should go into the planner next
