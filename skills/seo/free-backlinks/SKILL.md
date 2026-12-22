---
name: free-backlinks
description: "Submit a product to free directories, tool listing pages, curated GitHub lists, and forums to earn backlinks and brand mentions, driving the user's own logged-in browser with a browser automation CLI such as playwright-cli. Works through a CSV of targets, skips anything that needs payment or phone verification, handles email verification, opens GitHub PRs/issues after showing the diff, and writes the status back per row. Use when asked to 'submit backlinks', 'run free backlinks', 'submit to directories', 'list us on directories', or 'build backlinks'."
license: MIT
allowed-tools: Bash(playwright-cli:*)
metadata:
  version: 1.0.0
  category: seo
  author: Kushal6070
---

# Free Backlinks

Submits your product to free directories, tool pages, GitHub awesome-lists, and forums from a target CSV, then records the outcome of each submission.

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing-context.md` exists (or `.claude/product-marketing-context.md`), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

Listing data comes from the context file's **Product** section plus a **Directory Listing** block. If the block is missing, ask the user to add it (or fill it in with them):

```markdown
## Directory Listing
- Company name:
- Website:
- Short description (≤160 characters):
- Long description (≤1000 characters):
- Primary category:
- Tags:
- Founder / contact name:
- Contact email:
- Social links (LinkedIn, X, YouTube, GitHub, ...):
- Logo file path:
- Screenshot paths (optional):
- Browser profile path:
```

**Requirements:**

- A browser automation CLI such as `playwright-cli`.
- A persistent browser profile (path from the block above, or ask) that is already logged in to the contact email's webmail and, if GitHub targets are in the list, to GitHub.

**Confirm once before the run:** show the listing data you'll use and the number of pending targets, and get a go-ahead. After that, submit row by row; the pauses below still apply.

## Step 1: Read the target list

Default path: `marketing/backlinks/free-backlinks.csv` (override from the context file).

Columns: `URL,Type,Status,Notes`

- **URL**: the submission or listing page
- **Type**: `directory`, `github`, `forum`, `tool-page`, `blog`, `other`
- **Status**: blank = pending, `Submitted`, `Failed`, `Payment Required`, `Skipped`
- **Notes**: date submitted, error reason, PR/issue link, pricing

Read and write it with a CSV library (Python `csv`), never by splitting on commas, because Notes contain commas. Keep the columns and their order. Process only rows where **Status is blank**. None pending → report "no pending submissions" and stop.

## Step 2: Open the browser

```bash
playwright-cli open --persistent --headed --profile={profile_path}
```

The persistent profile keeps login sessions, cookies, and email verification state.

## Step 3: Submit to each target

For each pending row, in order.

### 3a. Navigate and assess

Navigate to the URL, snapshot, and decide the submission type:

- **Form-based directory** → fill and submit the form
- **GitHub repo** (awesome list, curated list) → see Step 5
- **Forum / community** → a short, genuine post or comment introducing the product, following the community's rules; skip if self-promotion is not allowed
- **Tool page** → follow its "submit your tool" flow

### 3b. Skip what isn't free

- **Payment required** to submit or to be listed → don't submit. Status `Payment Required`, pricing in Notes (e.g. "$29/mo", "paid only"). Next row.
- **Phone verification required** → Status `Skipped`, Notes "phone verification required".
- **Login-only site with no sign-up path** → Status `Skipped`, reason in Notes.

### 3c. Fill and submit

1. Fill every field from the listing data. Match fields sensibly:
   - "Company / product name" → Company name
   - "Website / URL" → Website
   - "Description / About / Tagline" → Short or Long description, whichever fits the character limit
   - "Category" → Primary category, else the closest tag
   - "Your name" → Founder / contact name
   - "Email" → Contact email
   - Social fields → the matching social link
2. Upload the logo (and screenshots) if the form accepts images.
3. Pick categories and tags from the dropdowns.
4. Accept required terms checkboxes.
5. Submit and snapshot or screenshot the confirmation.

### 3d. Email verification

If the site sends a verification email:

1. Open a new tab to the contact email's webmail in the same browser profile.
2. Search for the email from the site.
3. Click the verification link.
4. Return to the original tab and confirm verification completed.

## Step 4: Update status after every row

Write the row back immediately after each attempt, not in a batch:

| Outcome | Status | Notes |
|---|---|---|
| Submitted | `Submitted` | `done YYYY-MM-DD` (+ listing URL if shown) |
| Payment required | `Payment Required` | pricing details |
| Form error / site down | `Failed` | error description |
| Already listed | `Skipped` | `already listed` |
| Phone verification | `Skipped` | `phone verification required` |
| Not relevant / broken link | `Skipped` | reason |

## Step 5: GitHub submissions

For awesome-lists and curated repos:

1. Read `CONTRIBUTING.md` or the README for submission rules (format, ordering, required fields, whether self-submissions are allowed). Not allowed → `Skipped`.
2. **Via pull request:**
   - Fork the repo if not already forked.
   - Add the entry in the right section, matching the existing format and ordering exactly.
   - **Pause: show the user the diff, PR title, and PR description.** Open the PR only after they approve.
3. **Via issue:**
   - Draft the issue from the repo's template (name, URL, short description, category).
   - **Pause: show the draft.** Open it only after they approve.
4. Status `Submitted`, PR/issue link in Notes.

## Edge Cases

- **CAPTCHA** → pause, ask the user to solve it, then continue.
- **Rate limiting** → wait 30 seconds between submissions to the same domain.
- **Site down / 404** → `Failed`, Notes "site unreachable".
- **Duplicate listing** → `Skipped`, Notes "already listed".
- **Social login required** → use the account already signed in to the browser profile; never type passwords from chat.
- **Character limits** → Short description for tight limits, Long description for generous ones; never truncate mid-sentence.
- **Reciprocal link or badge required** → don't add it; `Skipped` with a note, and mention it in the summary for the user to decide.

## Output

```
--- free backlinks submission complete ---
date: [today]
total processed: [N]
  submitted: [N]
  payment required: [N]
  failed: [N]
  skipped: [N]
GitHub PRs/issues opened: [N] (links)
remaining pending: [N]
```

## Related Skills

- **product-marketing-context**: store the listing data and browser profile once
- **seo-geo**: brand mentions on third-party sites feed AI search visibility
- **seo-audit**: check the pages these listings point to
