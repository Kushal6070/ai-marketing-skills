---
name: prospect-search
description: "Find people who match an ideal customer profile and enrich them with work emails, using whatever people-search, profile-enrichment, and email-finder provider is connected (an MCP server or an API the user names). Produces a deduplicated prospect CSV that keeps every field the provider returned. Use when asked to 'search profiles', 'find prospects', 'build a lead list', 'find contacts matching my ICP', 'search for people', or 'find emails for these people'. To send LinkedIn connection requests to the list, see linkedin-outreach."
license: MIT
metadata:
  version: 1.0.0
  category: outbound
  author: Kushal6070
---

# Prospect Search

Turns an ideal customer profile into a ready-to-use prospect list: people search, profile enrichment, and work email lookup, written to one CSV.

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing-context.md` exists (or `.claude/product-marketing-context.md`), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

Take ICP defaults from the context file's **Audience** section (ideal customer profile, personas, buying triggers). Confirm or ask for anything missing:

- Job titles or keywords
- Seniority (e.g. C-suite, VP, Director, Manager)
- Industry or company type
- Company size range (e.g. 50-500 employees)
- Location (optional)
- Exclusions: existing customers, competitors, current lists to dedupe against (optional)
- How many prospects

### Identify the provider

This skill is provider-agnostic. Check which connected tools cover each capability:

| Capability | Needed |
|---|---|
| People search by ICP filters | Required |
| Profile enrichment (name, headline, company, domain, location) | Required if search results are thin |
| Work email finder | Required |
| Personal email finder | Optional fallback |
| Email verification | Optional, recommended |
| Credit / balance check | Optional |

If several providers are connected, ask which one to use. If none is, ask the user which MCP server or API to use. API keys come from environment variables; never ask the user to paste a key into the chat or write one into a file.

Read the provider's tool schema or API docs before the first call. Filter names and enum values differ between providers, so map the ICP onto the exact fields the provider accepts.

## Workflow

### Step 0: Pre-flight

1. **Check credits** if the provider exposes a balance. Estimate the cost of the run (search + enrichment + email lookups). Abort and tell the user if the balance can't cover it.
2. **Confirm before large runs.** Always confirm with the user before enriching more than 50 profiles.

### Step 1: Search people

Run the people search with the ICP filters. Request up to 25 results per batch and page until you reach the requested count.

Zero results → relax one filter (seniority or company size first), tell the user what you relaxed, and retry once.

### Step 2: Enrich profiles

For each result missing core fields, call profile enrichment to get full name, headline/title, current company, company domain, and location. Work in batches of 10 to stay within rate limits. Skip enrichment for rows with no profile URL or identifier.

### Step 3: Find emails

For each enriched profile, call the work email finder with the best identifiers available (profile URL, full name, company domain). If it returns nothing and a personal email finder is connected, fall back to it and label the result as personal.

Check each work email's domain against the person's **current** company domain. A different domain often means an email from a previous employer: flag it, don't silently keep it.

### Step 4: Verify (optional)

If a verifier is connected, verify found emails and record the status (`valid`, `catch-all`, `invalid`, `unknown`). Keep invalid rows in the file but mark them, so the user can see what was dropped from sending.

### Step 5: Dedupe

Dedupe by profile URL, then by email, then by full name + company domain. If the user gave existing lists or a customer list, remove matches and report how many.

### Step 6: Write the CSV

Default path: `marketing/outbound/prospects-YYYY-MM-DD-HHMM.csv` (override from the context file if an outbound directory is set).

Column order:

1. Curated columns first: `Full Name`, `First Name`, `Last Name`, `Title`, `Company`, `Company Domain`, `Person Linkedin Url`, `Work Email`, `Email Type` (work/personal), `Email Status`, `Location`, `Flags`.
2. Then **every other field the provider returned**, one column each, even when blank for most rows. Flatten nested objects to dotted keys (`company.industry`); join lists with `; `.

Use a CSV library for writing. Never build rows by string concatenation.

## Output

- The prospect CSV.
- A summary:

```
Prospect Search Summary
=======================
ICP: [one line]
Provider: [name]
Found: N
Enriched: N
Emails found: N (work N, personal N)
Verified valid: N | catch-all: N | invalid: N
Flagged (old-employer domain, missing data): N
Duplicates removed: N
Credits used: N (if reported)
File: [path]
```

## Rules

- Never invent or pattern-guess emails and present them as found. Label any guessed address as a guess, or leave it out.
- Keep every provider field; the curated columns are a view, not a filter.
- Confirm cost before runs over 50 profiles.
- Respect the provider's rate limits and terms of use.

## Related Skills

- **linkedin-outreach**: send personalized connection requests to the list
- **product-marketing-context**: store the ICP so every run starts from the same defaults
- **emails**: plan the follow-up sequences once prospects become leads
