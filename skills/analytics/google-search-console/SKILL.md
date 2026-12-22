---
name: google-search-console
description: "Pull and analyse Google Search Console data through the Search Console API: clicks, impressions, CTR, and position by query, page, country, or device; URL Inspection index status; and sitemap status. Finds quick-win keywords, low-CTR pages, traffic decay, keyword cannibalization, and pages Google has not indexed. Use when the user mentions 'Google Search Console', 'GSC', 'search console', 'search performance', 'impressions', 'average position', 'is this page indexed', 'indexing status', or 'submit sitemap'. For a full SEO audit, see seo-audit. For on-site analytics such as GA4 events, see analytics-tracking."
license: MIT
metadata:
  version: 1.0.0
  category: analytics
  author: Kushal6070
---

# Google Search Console

Pulls Search Console data with `scripts/gsc.py` and turns it into a short list of SEO actions.

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing-context.md` exists (or `.claude/product-marketing-context.md`), read its Product and Website & Content sections for the site URL and the blog URL pattern.

Then confirm:

1. **Property.** Domain property `sc-domain:example.com` or URL-prefix property `https://www.example.com/`. Run `python scripts/gsc.py sites` to list what the credentials can see. Set `GSC_SITE_URL` or pass `--site`.
2. **Credentials.** One of:
   - A service account key file in `GSC_SERVICE_ACCOUNT_FILE` (or `GOOGLE_APPLICATION_CREDENTIALS`). In Search Console, add the key's `client_email` as a user on the property (Settings → Users and permissions). Restricted access is enough for reading.
   - Application Default Credentials: `gcloud auth application-default login --scopes=https://www.googleapis.com/auth/webmasters,https://www.googleapis.com/auth/cloud-platform`
3. **Packages.** `pip install google-api-python-client google-auth`
4. **Question.** What the user wants to learn decides the date range, dimensions, and filters.

Never print or commit key files. Keep them out of the repo and reference them through environment variables.

## Commands

```bash
# Properties the credentials can access
python scripts/gsc.py sites

# Last 28 days of final data by query and page, saved as CSV
python scripts/gsc.py query --dims query,page --limit 5000 --out gsc-query-page.csv

# Blog pages only, explicit dates
python scripts/gsc.py query --start 2026-01-01 --end 2026-01-28 --dims page \
  --filter page:contains:/blog/ --out blog-pages.csv

# Index status for specific URLs
python scripts/gsc.py inspect https://www.example.com/pricing https://www.example.com/blog/post-a

# Sitemaps and their errors
python scripts/gsc.py sitemaps

# Submit a sitemap (write scope, ask the user first)
python scripts/gsc.py submit-sitemap https://www.example.com/sitemap.xml
```

Each subcommand accepts `--site` and `--out`. Without `--out`, rows print as JSON.

## API facts that change the analysis

- Data lags 2 to 3 days. The default end date is 3 days ago, and `--data-state all` includes fresher, incomplete data.
- History goes back 16 months.
- Dates follow Pacific Time.
- A single query returns up to 25,000 rows. The script pages until `--limit`.
- Grouping by `query` drops anonymized queries, so query totals come out below page totals. Compare like with like.
- URL Inspection allows about 2,000 calls per day and 600 per minute per property. Inspect a sample, not the whole site.
- The API cannot request indexing. That stays a manual action in the Search Console UI (URL Inspection → Request indexing). The separate Indexing API only covers job posting and livestream pages.

## Analysis Playbooks

Run the ones that match the question. Save raw exports to `marketing/seo/gsc/` (or the path in the context file) and name files with the date range.

### 1. Quick wins (striking distance)
Pull `--dims query,page` for 28 days. Keep rows with average position 8 to 20 and impressions in the top quartile. These pages already rank. Better titles, a section that answers the query directly, and internal links can move them onto page one.

### 2. Low CTR
Keep rows with position ≤ 5 and a CTR well below the site's median CTR for the same position band. Rewrite the title and meta description to match the query intent. Check whether a rich result or an AI Overview takes the click.

### 3. Content decay
Pull `--dims page` for the last 28 days and for the 28 days before that. Join on page and sort by click loss. For the biggest losers, pull `--dims query --filter page:equals:<url>` for both periods to see which queries dropped.

### 4. Cannibalization
From `--dims query,page`, find queries where two or more pages each get a meaningful share of impressions. Choose one page to own the query, then merge, redirect, or re-angle the other.

### 5. Indexing check
Take the sitemap URLs or the recently published posts and inspect a sample. Report `verdict`, `coverageState`, and any mismatch between `googleCanonical` and `userCanonical`. "Crawled - currently not indexed" usually means thin or duplicate content. "Discovered - currently not indexed" usually means weak internal links or crawl budget.

### 6. New content tracking
For posts published in the last 30 to 60 days, inspect each URL and pull its queries. Flag posts with no impressions after 30 days.

## Output

1. CSV exports in the GSC folder.
2. A summary for the user:

```
Search Console summary: <property>, <date range>
Clicks / impressions / CTR / avg position: N / N / N% / N  (vs previous period: ±%)

Top actions
1. [Quick win] /page: "query" pos 11.2, 8,400 impr → add a section answering X, link from /hub
2. [Low CTR] /page: pos 2.1, CTR 1.4% → rewrite title
3. [Decay] /page: -42% clicks, lost "query" → refresh the stats and the year
4. [Indexing] 3 of 20 sampled URLs not indexed: list with coverage state
```

Name the page and query in every action. Skip generic advice.

## Rules

- Read-only by default. Ask before submitting or deleting sitemaps.
- Report numbers as the API returns them. Do not extrapolate traffic or revenue.
- Compare periods of equal length that cover the same weekdays.

## Related Skills

- **seo-audit**: Full on-page and technical audit of the pages flagged here
- **seo-technical**: Crawl, canonical, and Core Web Vitals issues behind indexing problems
- **blog-writer**: Refresh decaying posts or write for the quick-win queries
- **analytics-tracking**: On-site behaviour and conversions after the click
