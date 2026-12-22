# AI Marketing Skills

28 ready-to-use marketing skills for Claude Code and other AI agents. Each skill teaches the agent one marketing job, step by step: audit a site's SEO, get cited in AI search, plan and write blog posts, create social posts and visuals, build email sequences, run outbound, and read Search Console data.

The skills are grouped into 9 categories: strategy, SEO, AI search, content, social, design, email, outbound, and analytics. Each one is a folder with a `SKILL.md`, plus reference docs or helper scripts where needed. None of them is tied to a company. Your product, audience, voice, and file paths go in one context file that every skill reads.

## Goals

- **A marketing team in a folder.** Cover the whole funnel in one place: positioning, SEO, AI search, content, social, email, outbound, and analytics.
- **Works for any business.** No company names, paths, or tools are built in. Every skill reads your details from one shared context file.
- **One standard format.** Every skill uses the same frontmatter and section order, so it is easy to read, compare, and extend.
- **Skills that work together.** One skill's output feeds the next, for example keyword plan → blog posts → Search Console tracking.
- **Safe by default.** Skills ask before anything outward-facing, such as publishing, sending, or submitting. API keys stay in environment variables.
- **Built on open source.** Adapted skills credit their original authors and keep their MIT licenses.

## How to use

The fastest way to start is to let Claude read this repo and your website, then suggest what to run.

1. Open Claude Code, ideally in your website's project folder so it can make changes there too.
2. Paste this prompt, with your own URL:

   ```
   Clone https://github.com/Kushal6070/ai-marketing-skills and read its README.
   My website is https://example.com. Look through the site, then tell me which
   of these skills would help it most and how you would use them here, in order.
   ```

3. Claude reviews your site against the skills and proposes a plan, for example "fix these SEO issues first, then plan 10 blog posts around these keywords".
4. Ask it to **"set up my product marketing context from my website"**. The `product-marketing-context` skill writes `.agents/product-marketing-context.md` with your product, audience, competitors, voice, and settings. Check it and correct anything wrong, because every other skill reads it.
5. Install the skills you want to keep (see [Install](#install)), or ask Claude to copy them into your project's `.claude/skills/` folder.
6. Ask for the work: "audit the SEO on my homepage", "plan blog posts for these keywords", "write a LinkedIn post about our onboarding results".

## Install

### Claude Code plugin marketplace

Install everything:

```
/plugin install all --marketplace Kushal6070/ai-marketing-skills
```

Or install only the categories you need:

```
/plugin install strategy --marketplace Kushal6070/ai-marketing-skills
/plugin install seo --marketplace Kushal6070/ai-marketing-skills
/plugin install ai-search --marketplace Kushal6070/ai-marketing-skills
/plugin install content --marketplace Kushal6070/ai-marketing-skills
/plugin install social --marketplace Kushal6070/ai-marketing-skills
/plugin install design --marketplace Kushal6070/ai-marketing-skills
/plugin install email --marketplace Kushal6070/ai-marketing-skills
/plugin install outbound --marketplace Kushal6070/ai-marketing-skills
/plugin install analytics --marketplace Kushal6070/ai-marketing-skills
```

Install either `all` or individual categories, not both. Otherwise every skill loads twice.

On older Claude Code versions, add the marketplace first with `/plugin marketplace add Kushal6070/ai-marketing-skills`, then run `/plugin install seo@ai-marketing-skills`.

### Copy the folders

Clone the repo and copy the skill folders you want into a skills directory:

```bash
git clone https://github.com/Kushal6070/ai-marketing-skills.git
# For one project
mkdir -p .claude/skills && cp -R ai-marketing-skills/skills/seo/* .claude/skills/
# For every project
mkdir -p ~/.claude/skills && cp -R ai-marketing-skills/skills/*/* ~/.claude/skills/
```

### Other agents

The skills are plain Markdown with YAML frontmatter. Agents that support the `SKILL.md` format, such as Codex CLI, can load them. Copy each skill folder into that agent's skills directory.

## Skills

### Strategy

| Skill | What it does |
|---|---|
| [product-marketing-context](skills/strategy/product-marketing-context) | Creates the shared context file the other skills read. Run it first. |
| [marketing-psychology](skills/strategy/marketing-psychology) | 70+ mental models and cognitive biases applied to marketing decisions |

### SEO

| Skill | What it does |
|---|---|
| [seo-audit](skills/seo/seo-audit) | Full SEO audit: technical, on-page, content, and ranking problems |
| [seo-technical](skills/seo/seo-technical) | Technical audit in 8 categories: crawlability, indexability, security, URLs, mobile, Core Web Vitals, structured data, JS rendering |
| [seo-images](skills/seo/seo-images) | Image alt text, file size, format, responsive images, lazy loading, layout shift |
| [seo-hreflang](skills/seo/seo-hreflang) | Hreflang and international SEO: validation, common mistakes, correct tags |
| [seo-schema](skills/seo/seo-schema) | Detect and validate the structured data already on a page |
| [schema-markup](skills/seo/schema-markup) | Plan and implement JSON-LD schema with full examples |
| [programmatic-seo](skills/seo/programmatic-seo) | Template-driven pages at scale: directories, comparisons, locations, integrations |
| [site-architecture](skills/seo/site-architecture) | Page hierarchy, navigation, URL structure, internal linking |
| [free-backlinks](skills/seo/free-backlinks) | Submit your product to free directories, tool lists, and curated GitHub lists |

### AI search

| Skill | What it does |
|---|---|
| [ai-seo](skills/ai-search/ai-seo) | Write and structure content so ChatGPT, Perplexity, and AI Overviews cite it |
| [seo-geo](skills/ai-search/seo-geo) | GEO audit of a URL: AI crawler access, llms.txt, brand signals, citability scoring |

### Content

| Skill | What it does |
|---|---|
| [content-strategy](skills/content/content-strategy) | Topic clusters, content pillars, and what to write next |
| [copywriting](skills/content/copywriting) | Copy for homepages, landing pages, pricing pages, and feature pages |
| [blog-planner](skills/content/blog-planner) | Turns keywords into a deduplicated, dated blog plan (CSV) |
| [blog-writer](skills/content/blog-writer) | Writes SEO blog posts in 6 formats: listicles, X vs Y, reviews, product tutorials, third-party tool tutorials, guides |
| [blog-manager](skills/content/blog-manager) | Runs the plan: parallel writers, quality gate, publish, tracking |

### Social

| Skill | What it does |
|---|---|
| [social-content](skills/social/social-content) | LinkedIn and X posts and threads, a content queue, and adapted versions for teammates |
| [social-creatives](skills/social/social-creatives) | Flow diagrams, journey maps, infographics, and carousels as SVG, exported to JPEG |

### Design

| Skill | What it does |
|---|---|
| [design-reference](skills/design/design-reference) | Turns screenshots, competitor sites, or Figma exports into specs, components, or a design audit |
| [web-graphics](skills/design/web-graphics) | Diagrams, flowcharts, and comparison graphics as React components for blog posts and landing pages |

### Email

| Skill | What it does |
|---|---|
| [emails](skills/email/emails) | Welcome, nurture, onboarding, and re-engagement sequences |
| [lead-magnets](skills/email/lead-magnets) | Plan, gate, and distribute lead magnets |

### Outbound

| Skill | What it does |
|---|---|
| [prospect-search](skills/outbound/prospect-search) | Builds an ICP prospect list with work emails using any people-search or enrichment provider you connect |
| [linkedin-outreach](skills/outbound/linkedin-outreach) | Sends pre-written connection requests from a CSV and drafts DM replies, using your own browser session |

### Analytics

| Skill | What it does |
|---|---|
| [analytics-tracking](skills/analytics/analytics-tracking) | Tracking plans, GA4, Google Tag Manager, events, UTMs |
| [google-search-console](skills/analytics/google-search-console) | Search Console API: quick wins, low CTR, content decay, cannibalization, indexing checks |

## Workflows

Some skills hand off to each other:

- **Blog:** `content-strategy` → `blog-planner` → `blog-manager` (runs several `blog-writer` agents) → `google-search-console` to track results
- **Social:** `social-content` writes the post → `social-creatives` makes the visual
- **Outbound:** `prospect-search` builds the list → `linkedin-outreach` sends the requests
- **SEO:** `seo-audit` → `seo-technical`, `seo-images`, `seo-schema` for deeper checks → `ai-seo` and `seo-geo` for AI search

## Requirements

Most skills need nothing beyond the agent. A few need extra tools:

| Skill | Needs |
|---|---|
| blog-writer, free-backlinks, linkedin-outreach | A browser automation CLI such as [playwright-cli](https://github.com/microsoft/playwright-cli) (`npm install -g @playwright/cli`) |
| social-creatives | Python 3 with Pillow and Playwright, or cairosvg, to export SVG to JPEG |
| google-search-console | Python 3, `pip install google-api-python-client google-auth`, and Search Console credentials |
| prospect-search | A people-search or enrichment provider connected as an MCP server or API |
| blog-planner | Python 3 for the bundled sort script |

API keys and credentials go in environment variables. They never go in the context file or the skills.

## Use with care

`linkedin-outreach` and `free-backlinks` act in a logged-in browser under your name. LinkedIn's User Agreement restricts automated activity. Keep volumes low and review what gets sent. Both skills pause for approval before the steps that are hard to undo.

## Credits

Several skills are adapted from MIT-licensed open-source projects:

- [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) by Corey Haines: ai-seo, analytics-tracking, content-strategy, copywriting, emails, lead-magnets, marketing-psychology, programmatic-seo, schema-markup, seo-audit, site-architecture
- [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo): seo-geo, seo-hreflang, seo-images, seo-schema, seo-technical

The upstream licenses are in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Both projects keep adding skills, so check them for newer versions.

## Contributing

Every skill follows the format in [CONTRIBUTING.md](CONTRIBUTING.md): the frontmatter fields, the section order, and the rules that keep skills free of company-specific details.

## License

[MIT](LICENSE)
