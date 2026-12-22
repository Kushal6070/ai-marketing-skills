# Skill Standard

Every skill in this repo follows the same layout, frontmatter, and writing rules. Follow them when you add or edit one.

## Layout

```
skills/<category>/<skill-name>/
├── SKILL.md          # required
├── references/       # optional: long tables, templates, examples loaded on demand
├── scripts/          # optional: helper scripts the skill runs
└── evals/            # optional: test prompts
```

- `<skill-name>` is kebab-case and identical to the `name` field.
- Categories: `strategy`, `seo`, `ai-search`, `content`, `social`, `design`, `email`, `outbound`, `analytics`.
- Keep `SKILL.md` under ~500 lines. Move long reference material into `references/` and link to it.

## Frontmatter

```yaml
---
name: skill-name
description: "What the skill does and when to use it, with the phrases that should trigger it. Point to sibling skills for neighbouring jobs."
license: MIT
metadata:
  version: 1.0.0
  category: seo
  author: <author>
  source: <upstream repo URL>    # only for skills adapted from another repo
---
```

- `description`: third person, max 1024 characters. It is the only text the agent sees before deciding to load the skill, so put the trigger phrases in it.
- `allowed-tools`: only when the skill depends on a specific CLI, e.g. `Bash(playwright-cli:*)`.
- No `model:` pins. No hardcoded model IDs in the body.

## Body

```markdown
# Skill Title

One or two sentences on what the skill produces.

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing-context.md` exists (or `.claude/product-marketing-context.md`), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

Then list the inputs the skill needs.

## <Workflow>        numbered steps or modes

## Output            what gets produced and where it is saved

## Rules / Quality Checklist   (optional)

## Related Skills    - **skill-name**: when to use it instead (skills in this repo only)
```

## Content rules

1. **No company specifics.** No brand names, people, emails, internal URLs, CDN hosts, file paths from one machine, brand colours, or private competitive strategy. Anything that changes per company comes from the context file, or the skill asks for it.
2. **Configurable paths.** When a skill reads or writes files, give a relative default (for example `marketing/blog/blog-planner.csv`) and let the context file override it.
3. **Generic tools.** Name the capability first and give examples second: "a browser automation CLI such as `playwright-cli`", "a people-search or enrichment provider (MCP server or API)".
4. **Neutral examples.** Pick examples a reader in any industry understands.
5. **Secrets stay in environment variables.** Never inline a key, token, or password.
6. **Ask before outward actions.** Skills that send messages, submit forms, publish, or push must say where they pause for the user.

## The context file

`.agents/product-marketing-context.md` holds everything company-specific: product, audience, positioning, competitors, voice, visual brand, proof points, website and content settings, outreach settings. Run the `product-marketing-context` skill to create it. Each skill reads only the sections it needs.

## Adapted skills

Skills adapted from other open-source repos keep their original author in `metadata.author`, link the upstream repo in `metadata.source`, and are listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) with the upstream license.
