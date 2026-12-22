---
name: social-content
description: "Generate, repurpose, and queue social media posts for LinkedIn and X (Twitter): ideation, hook and caption writing, thread formatting, visuals (via social-creatives), CSV content queues, a content log to avoid repeats, and adapted versions for teammates to post under their own name. Use when the user says 'write a LinkedIn post', 'create a tweet', 'write a thread', 'repurpose this post', 'schedule this for the team', 'post about this workflow', 'carousel caption', 'what have we posted about X', or shares a framework, playbook, or result to turn into a post. For the visual itself, see social-creatives. For long-form articles, see blog-writer."
license: MIT
metadata:
  version: 1.0.0
  category: social
  author: Kushal6070
---

# Social Content

End-to-end social pipeline: idea → caption → visual → queue → log. Covers LinkedIn and X. Produces posts that lead with outcomes, carry specific numbers, and read like a person wrote them.

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing-context.md` exists (or `.claude/product-marketing-context.md`), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

Sections used:
- **Audience**: personas and their pains, to pick the angle.
- **Brand Voice**: tone, point of view, words to avoid.
- **Proof Points**: the only numbers, customers, and results you may cite.
- **Social**: platforms, primary account, team accounts and their queue files, content queue directory, content log path, recurring proof point.

If the Social section is missing, use the defaults below and tell the user.

Inputs to confirm for each run:
- Topic, or raw material (a framework, playbook, result, workflow) to turn into a post
- Platform (default: LinkedIn)
- Persona the post is for (if the context lists more than one)
- The data point to anchor on (must come from Proof Points or the user; never invent one)

## File Map

Defaults (override from the context file):

```
marketing/social/
├── content-log.txt     ← one line per post created (date, platform, type, hook)
├── primary.csv         ← main account's queue
├── <teammate>.csv      ← one queue per team account listed in the context file
└── media/              ← visuals from social-creatives
```

Create any missing file with its headers before writing.

Primary queue columns:
```
topic,LinkedIn caption,X caption,media,date,time,LinkedIn status,X status
```

Teammate queue columns:
```
LinkedIn caption,X caption,media,date,LinkedIn status,X status
```

## Mode Detection

| User says | Mode |
|---|---|
| "write a post about X", "create content for X" | **1. Ideate + Generate** |
| "repurpose this", "schedule for the team" | **2. Repurpose** |
| "what have we posted about X?" | **3. Log lookup** (search content-log.txt and the queues, report matches with dates) |

## Mode 1: Ideate + Generate

### Step 1: Check the content log

```bash
grep -i "<topic keyword>" marketing/social/content-log.txt 2>/dev/null \
  || echo "No existing posts found on this topic"
```

If the topic was covered in the last 30 days, flag it and ask whether to take a fresh angle or skip. Surface it; don't block.

### Step 2: Classify the content type

| Type | What it is | Best format |
|---|---|---|
| **Workflow** | Step-by-step process, automation stack, how-to | Numbered list or flow diagram, with the specific tools and steps in the order used |
| **Teardown** | Breaking down another company's funnel or growth play | Bullet breakdown + visual |
| **Milestone** | Revenue figure, customer count, growth stat | Short punchy post + image |
| **Tool stack** | Tools for a use case | Carousel or list post |
| **Framework** | Strategic model, scoring system, playbook | Infographic or document post |
| **Insight** | Data point, contrarian take, observation | Short text post |
| **Case study** | Client result, before/after | Story-driven post |

### Step 3: Draft the caption

**Voice rules** (adjust to the context file's Brand Voice):
- First-person voice: "we built", "I tested", "here's how I'd do it"
- Every claim anchored to a number: revenue, headcount, % change, hours saved
- No corporate speak. Write like a message to a smart colleague.
- Short sentences. One idea per line. No paragraphs in the body.

**Hook formula:**
- Lead with the outcome, not the process
- Put an exact figure in the hook: "$2.3M pipeline from 3 tools", "19 APIs, zero manual steps"
- Use contrarian framing where it fits, implying the reader is missing something
- Never open with "I" as the first word; open with the number or outcome

**Body structure:**
- Lists and numbered steps dominate. Scannable, not paragraphs.
- Each bullet is one action or one idea, never compound
- Tag the companies and tools you mention when the platform supports it
- The CTA is implicit. The content is the pitch; no hard sell at the end.

**Platform rules:**

*LinkedIn*
- Hook (1–2 punchy lines) → blank line → body (list or steps) → blank line → closing line
- 150–300 words
- Max 3 hashtags, at the end, only if they add context

*X (Twitter)*
- The first post must stand alone without the thread
- Threads for workflows: 1/ hook → 2–8/ steps → last/ summary or CTA
- Max 280 characters per post; every post in the thread must earn its place

**Recurring anchor:** If the context file names a recurring proof point, work it in wherever it fits naturally. Repetition builds recognition.

### Step 4: Append to the primary queue

Add one row to `primary.csv` (or the file the context names) with `topic`, `LinkedIn caption`, and `X caption` (thread format). Leave date, time, media, and status columns blank for the owner to fill.

### Step 5: Generate the visual (in parallel)

If the type warrants a visual (workflow, teardown, framework, tool stack, carousel), run **social-creatives** at the same time as the queue update. Pass:
- Content type → visual type (workflow → flow diagram, teardown/framework → playbook infographic, tool stack → carousel)
- The caption text, used for title and labels
- Platform → canvas (square or portrait for LinkedIn, landscape for X when requested)

When the file is saved, write its path into the row's `media` column.

### Step 6: Update the content log

```
[YYYY-MM-DD] | <platform> | <content_type> | <first 80 chars of hook>
```

## Mode 2: Repurpose

Adapted versions for teammates to review and post under their own name. Each person approves and edits their own version before it goes live.

### Step 1: Pull the original

Search the primary queue's `LinkedIn caption` column for the keyword. If the user didn't name a post, show the 5 most recent rows and ask which one.

### Step 2: Write one version per team account

Team accounts come from the context file's Social section. If none are listed, ask who the versions are for.

Repurposing rules:
1. **Find the core mechanic.** Strip the specific company, numbers, and original voice. What is the one underlying insight or process? Start there.
2. **Swap the proof point.** Replace the original figure or client with one relevant to that person's angle, from Proof Points. With no data available, use a cited category benchmark.
3. **Mirror the sentence rhythm.** If the original runs `3-word hook → one-line setup → numbered list → closing line`, every version follows the same structure.
4. **Write the hook last.** Same formula (specific number + outcome + implied gap), fresh words. Never copy the hook.
5. **Swap tools where relevant.** Same workflow logic, different tool names if they fit.
6. **Never paraphrase line by line.** Read the post, close it, write from the idea. Words completely different; only structure and rhythm stay.
7. **Match each person's angle.** One writes data-heavy, one persona-specific, one technical. Use the angle noted in the context file, or ask.

### Step 3: Queue the versions

Append one row per person to their queue file. Reuse the original media unless the new angle needs a different visual.

## Content Themes

When the user asks for "a post" with no topic, pick from the context file's audience pains and proof points. A good default rotation:

1. **Workflows and tool stacks** for the audience's core job (highest engagement)
2. **Milestones as social proof**, repeating the recurring anchor
3. **Teardowns**: "What [well-known company]'s [growth motion] looks like" borrows their audience
4. **Emerging practice**: new tools or methods the audience is curious about
5. **Building in public**: how your own distribution works

## Persona Angle Guide

Build this table per persona from the context file, then pick the row matching the post:

| Persona | Primary pain | Angle that works |
|---|---|---|
| Executive buyer | Proving ROI, scaling without headcount | Automation replacing manual hours, revenue per person |
| Operations owner | Data quality, tool sprawl | Process fixes, before/after system diagrams |
| Team manager | Ramp time, conversion rates | Benchmarks, meeting or conversion rates, speed |
| Individual contributor | Doing more with less time | Templates, shortcuts, step-by-step workflows |

## Quality Checklist

Before saving any caption:

- [ ] Hook leads with a number or outcome, not "I" and not a question
- [ ] Every claim in the body has a specific metric, and every metric comes from Proof Points or the user
- [ ] Reads like a message to a smart colleague, not a press release
- [ ] One idea per line, no paragraph walls
- [ ] Platform formatting correct (LinkedIn blank lines, X thread structure and lengths)
- [ ] Content log updated
- [ ] Queue row written; `media` filled if a visual was made
- [ ] Repurposed versions: structurally identical to the original, verbally unique, each with its own angle

## Rules

- Never invent numbers, customers, or results.
- Never post or schedule directly. This skill writes to queues; a person publishes.
- Check the log before writing. No duplicate topics without a new angle.
- Default platform is LinkedIn unless the user says otherwise.

## Related Skills

- **social-creatives**: build the flow diagram, infographic, or carousel for a post
- **copywriting**: sharpen hooks and CTAs
- **marketing-psychology**: pick the persuasion angle for a post
- **content-strategy**: plan which themes and topics to cover
- **blog-writer**: turn a post that performed well into a long-form article
