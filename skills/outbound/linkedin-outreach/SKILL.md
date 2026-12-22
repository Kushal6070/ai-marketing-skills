---
name: linkedin-outreach
description: "Send pre-written, personalized LinkedIn connection requests from a CSV and draft replies to unread LinkedIn DMs, driving the user's own logged-in browser with a browser automation CLI such as playwright-cli. Handles account-to-browser-profile mapping, name-scoped Connect clicks, pending and already-connected detection, daily caps, status write-back, and post-batch verification. Use when asked to 'send LinkedIn connections', 'run LinkedIn outreach', 'send connection requests', 'reply to LinkedIn DMs', 'answer LinkedIn messages', or 'check LinkedIn inbox'. For building the prospect list first, see prospect-search."
license: MIT
allowed-tools: Bash(playwright-cli:*), Bash(sleep:*), Bash(python3:*)
metadata:
  version: 1.0.0
  category: outbound
  author: Kushal6070
---

# LinkedIn Outreach

Sends personalized connection requests from an outbound CSV and drafts replies to unread DMs, using the user's own logged-in LinkedIn session in a persistent browser profile.

> LinkedIn's User Agreement restricts automated activity. The user runs this at their own risk, on accounts they own, at low volumes.

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing-context.md` exists (or `.claude/product-marketing-context.md`), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

From the context file's **Outreach** section, read:

- **Sender accounts** (name → browser profile path)
- **Outbound list** path (default `marketing/outbound/outbound.csv`)
- **Daily limits** for connection requests and messages
- **Follow-up DM call to action** (only needed for Mode A2)
- Optional **CRM queue** file (a second list whose rows are removed once sent)

If sender accounts are missing, ask which account sends and which browser profile path belongs to it. Never guess a profile.

**Requirements:**

- A browser automation CLI such as `playwright-cli` (`open`, `goto`, `snapshot`, `click`, `fill`, `press`).
- One persistent browser profile per sender account, already logged in to LinkedIn.

## Input

The connection copy is **already written**. This skill only sends it. The outbound CSV needs these columns:

| Column | Use |
|---|---|
| `First Name`, `Last Name` | Prospect name |
| `Company Name` | Company |
| `Person Linkedin Url` | Profile URL (may be empty) |
| `Outbound signal` | The trigger (context only) |
| `LinkedIn connection request` | Pre-written, personalized note (multi-line, under 300 characters). Send verbatim. |
| `LinkedIn account` | Which sender account sends it |
| `LinkedIn status` | Write-back column |

The note and account columns are filled upstream, by the user or by whatever copy process builds the list. This skill does not write copy or re-prioritize the list. If those columns are empty, stop and say so.

## Mode Selection

| Request signals | Mode |
|---|---|
| "send connections", "connection requests", "LinkedIn outreach", "connect with prospects" | **A: Connection Requests** |
| "message the rest", "DM the ones we couldn't connect with" (explicit request only) | **A2: Follow-up DMs** |
| "reply to DMs", "answer LinkedIn messages", "check LinkedIn inbox" | **B: DM Replies** |

If unclear, ask. "Full outreach" means Mode A, then Mode B. Mode A2 never starts on its own.

---

## Shared Setup

### Account → browser profile

Read the `LinkedIn account` column and open the **matching** profile from the context file's sender accounts. Match on first name, case-insensitive. Unknown or blank account → skip those rows and report them. Do not guess.

```bash
playwright-cli open https://www.linkedin.com --persistent --headed --profile={profile_path}
```

If one run mixes accounts, process **one account at a time**: open that account's profile, send its whole batch, close it, then move to the next account.

### Limits

| Action | Cap per account per run |
|---|---|
| Connection requests | Context daily limit, default **20 per account per day** |
| Follow-up DMs (Mode A2) | Context message limit, default **20** |
| DM replies (Mode B) | **15** |

Stop earlier if LinkedIn shows any invitation-limit or rate-limit warning (see Mode A, step 7).

### Randomized delays

Never run two `playwright-cli` actions back-to-back without a sleep:

| Action | Range | Bash |
|---|---|---|
| Between profile visits | 3-8 s | `sleep $(( RANDOM % 6 + 3 ))` |
| Between UI clicks | 2-4 s | `sleep $(( RANDOM % 3 + 2 ))` |
| After sending a request or DM | 5-10 s | `sleep $(( RANDOM % 6 + 5 ))` |

### Click the RIGHT Connect: name-scope, never a blind "last ref"

A profile page renders "Invite X to connect" / "Message" / "More" in **three** places:

1. **Sticky toolbar** (first in the snapshot): often obscured and unclickable (`TimeoutError`).
2. **Profile body** (later, inside the main content): reliably clickable.
3. **"People you may know" / "More profiles" sidebars**: these are **other people**, each with their own `link "Invite <SomeoneElse> to connect"`.

⚠️ **The sidebar-stranger bug:** the LAST `Invite … to connect` on the page is almost always a **sidebar stranger**, not your prospect. Clicking it sends a connection request, with your prospect's personalized note, to the **wrong person**. It fails silently: the run reports "Sent" but the invite went to a stranger.

**Rule: match Connect/Invite by the PROSPECT'S NAME, never a bare `Invite` or the last ref overall.**

- Find the ref whose label is `Invite <First> <Last> to connect`. If toolbar **and** body both carry that same named label, use the **last of those named refs** (the body one).
- **Never** fall back to a bare `"Invite"` / `"Connect"` substring match. That matches sidebar people.
- For `button "More"`, take the **last** `button "More"` (body, not toolbar), matching role and label exactly so you don't hit "see more" expanders.

Example snapshot (fictional names):

```
89:  link "Invite Jane Placeholder to connect"  [ref=e120]   ← toolbar (named, but obscured)
152: link "Invite Jane Placeholder to connect"  [ref=e601]   ← profile body (USE THIS: named + last of the named)
880: link "Invite Sam Sample to connect"        [ref=e1178]  ← SIDEBAR stranger (NEVER click: wrong name)
```

Click `e601`, not `e1178`.

**Creator-mode profiles have no direct Connect**, only Follow / Message / **More**. Connect sits in the More dropdown as `menuitem "Invite <First> <Last> to connect"`. Open the body `button "More"`, then click the name-matched menuitem. Confirm the name even there.

**Pending detection is name-scoped too.** Treat a row as `Skipped-Pending` only when a `Withdraw invitation sent to <First> <Last>` / `Pending … <First> <Last>` label names **this** prospect. A bare `Pending` or `Withdraw` can belong to a sidebar person and cause a false skip.

### Shell quoting for `playwright-cli fill`

`fill` takes exactly two arguments, `ref` and `text`. Unquoted text with spaces splits into extra arguments (`too many arguments: expected 2, received N`). Always quote:

```bash
playwright-cli fill {ref} "Your message text here"
playwright-cli fill {ref} "Text with \"quoted\" words"
```

### Preserve line breaks in the connection note

The note is multi-line and the note field is a real `<textarea>`, so newlines survive. Do **not** flatten it. Use bash ANSI-C quoting so `\n` becomes a real newline:

```bash
playwright-cli fill {ref} $'Jane, saw Example Robotics is hiring its first sales rep.\n\nI work on tools for small sales teams.\n\nWould love to connect'
```

Escape a literal single quote as `\'` (e.g. `don\'t`). Snapshot after filling to confirm the blank lines survived.

### CSV row indexing

With `csv.DictReader` and `enumerate(reader, start=2)`, row number `N` maps to `rows[N-1]` in a 0-indexed list from `csv.reader`. Use `row_idx = row_number - 1` when writing statuses back.

---

## Mode A: Connection Requests

### Step 1: Read the CSV and pick the account

Read the outbound list. Map each eligible row's `LinkedIn account` to its profile. State which account(s), profile(s), and cap you will use before opening anything.

### Step 2: Filter to the eligible batch

For each row, in order:

1. `Person Linkedin Url` empty → mark `Skipped-NoURL`.
2. `LinkedIn status` already set (`Sent`, `Messaged`, any `Skipped-*`, `Failed`, `Limit`) → skip, already processed.
3. `LinkedIn connection request` empty → mark `Failed` (no copy to send).
4. `LinkedIn account` doesn't map to a known profile → leave status blank, report it.

Take eligible rows up to the cap. None eligible → report "no new prospects to connect with" and stop.

**Get a go-ahead before sending.** Show, per account: the eligible count, the batch size, the cap, and three sample notes exactly as they will be sent. Start Step 4 only after the user confirms. Skip this pause only when the user explicitly says to run without confirmation.

### Step 3: Normalize and verify the first name

Every note opens with the first name, so a bad name ships a broken message ("JP, saw …"). For each row:

- Trim whitespace and fix casing to Title Case (`jane` → `Jane`, `JANE` → `Jane`).
- **Reject placeholders:** 1-2 letter names, names with non-letters (`J?`), or anything that isn't a plausible given name → mark `Skipped-BadName`. Never send a note that opens with initials.
- If you change the casing, update **both** `First Name` and the leading name inside the note so they match.

### Step 4: Open the browser for this account

```bash
playwright-cli open https://www.linkedin.com --persistent --headed --profile={profile_for_this_account}
```

Snapshot to confirm LinkedIn loaded and the **correct account** is logged in. If not logged in or wrong account, pause and ask the user to log in manually, then continue.

### Step 5: Send connection requests

For each prospect in the batch:

1. **Navigate:**
   ```bash
   sleep $(( RANDOM % 6 + 3 ))
   playwright-cli goto {linkedin_url}
   sleep $(( RANDOM % 3 + 1 ))
   playwright-cli snapshot
   ```

2. **Audience gate (check FIRST).** Read the connection count ("500+ connections", "312 connections"). It is often split across two snapshot lines (a bare `500+` followed by `connections`), so parse both forms. **Creator-mode profiles show only a follower count** ("570 followers"); fall back to it. `audience = connections if present else followers`. Mark `Skipped-LowConnections` only when `audience < 100`, or when neither number can be found.

3. **Assess the page** (all matching name-scoped):
   - `Invite <First> <Last> to connect` visible → proceed (last of the name-matched refs).
   - Pending / Withdraw naming this prospect → `Skipped-Pending`.
   - Follow + Message + More, no named Connect → open body `button "More"`, click the name-matched `menuitem`. This is not "already connected".
   - Message + More, no Follow, no named Connect → open More and look for the name-matched menuitem. None → `Failed`.
   - Message only (no Follow, no More, no Connect) → `Skipped-Connected`.
   - Follow only → open More for the name-matched Connect.
   - Page not found / unavailable → `Failed`.

4. **Click Connect** (the ref that names this prospect):
   ```bash
   playwright-cli click {named_connect_ref}
   sleep $(( RANDOM % 3 + 2 ))
   playwright-cli snapshot
   ```

5. **Add the note** (if the modal offers "Add a note"):
   ```bash
   playwright-cli click {add_note_button_ref}
   sleep $(( RANDOM % 3 + 2 ))
   playwright-cli snapshot
   playwright-cli fill {note_textarea_ref} $'{connection_request_with_real_newlines}'
   sleep $(( RANDOM % 3 + 2 ))
   ```
   Send the column text verbatim. No "Add a note" option → send without a note.

6. **Send** (re-snapshot first to get the enabled Send ref):
   ```bash
   playwright-cli snapshot
   playwright-cli click {send_button_ref}
   sleep $(( RANDOM % 6 + 5 ))
   playwright-cli snapshot
   ```

7. **Limit detection.** Any warning about daily or weekly invitation limits ("You've reached the weekly invitation limit", "Try again later", any rate-limit modal) → mark the current row `Limit` and stop sending for this account. Do not start Mode A2 unless the user asked for it.

8. **Write the status back immediately** (Step 6), then continue.

### Step 6: Write status back after each prospect

Do this right after each prospect, not at the end:

1. **Outbound list (ledger):** set `LinkedIn status`. The row **stays**.
2. **CRM queue (optional, only if configured):** for `Sent` rows only, find the same prospect and **delete the row** (the queue drains as you send). Match on `Person Linkedin Url` normalized (lowercase, strip `http(s)://`, drop trailing `/`), falling back to `First Name` + `Last Name` + `Company Name`. Not found → note it and continue. The outbound list is the source of truth.

Non-`Sent` outcomes go to the outbound list only.

Reference helper (save it in a scratch folder if you script it):

```python
import csv, sys

STATUS = "LinkedIn status"
URL_COL = "Person Linkedin Url"

def norm(u):
    return (u or "").strip().lower().replace("https://", "").replace("http://", "").rstrip("/")

def update_ledger(path, url, status):
    with open(path, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f); rows = list(r); cols = r.fieldnames
    for row in rows:
        if norm(row.get(URL_COL)) == norm(url):
            row[STATUS] = status
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)

def drain_queue(path, url):
    with open(path, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f); rows = list(r); cols = r.fieldnames
    rows = [row for row in rows if norm(row.get(URL_COL)) != norm(url)]
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)

# usage: python3 helper.py <outbound.csv> <url> <status> [crm_queue.csv]
outbound, url, status = sys.argv[1], sys.argv[2], sys.argv[3]
update_ledger(outbound, url, status)
if status == "Sent" and len(sys.argv) > 4:
    drain_queue(sys.argv[4], url)
```

### Step 7: Verify recipients after the batch

Open `https://www.linkedin.com/mynetwork/invitation-manager/sent/`. The recent "Sent just now / X minutes ago" names must match the prospects you marked `Sent`. Any mismatch is a wrong-person send: withdraw it immediately (the confirm dialog's `Withdraw invitation sent to <name>` button), mark the intended prospect `Failed`, and re-check the click logic before continuing.

### Status values

| Status | Meaning |
|---|---|
| `Sent` | Connection request sent (removed from the CRM queue if one is configured) |
| `Messaged` | Follow-up DM sent in Mode A2 |
| `Skipped-Connected` | Already connected |
| `Skipped-Pending` | Invitation already pending |
| `Skipped-NoURL` | No LinkedIn URL in the row |
| `Skipped-LowConnections` | Fewer than 100 connections/followers |
| `Skipped-BadName` | First name is an initial or placeholder; nothing sent |
| `Failed` | Profile not found, no copy, wrong-person send withdrawn, or error |
| `Limit` | Stopped at LinkedIn's daily/weekly limit |

---

## Mode A2: Follow-up DMs (opt-in)

Runs **only when the user asks**, typically after the invitation limit is hit. Messaging is only possible where LinkedIn allows it (existing connections, open profiles, or InMail).

### Who to message

The next rows (same account, same order as Mode A) whose `LinkedIn status` is still empty, up to the Mode A2 cap. Apply the Mode A pre-flight checks (URL present, known account, audience gate).

### Message

Short and casual, 2-3 sentences. Use `First Name`, `Company Name`, and `Outbound signal`. End with the **follow-up DM call to action from the context file**. If none is set, ask for one. Shape:

```
Hey {First Name}, saw {brief reference to the signal or company}. {One line on what you do, from the context file}. {CTA from context}
```

Adapt the middle sentence to the signal (hiring, funding, new role). No hard sell.

### Approve, then send

Show the full batch of composed messages to the user. Send only after they approve (edits welcome). Then, per prospect:

```bash
sleep $(( RANDOM % 6 + 3 ))
playwright-cli goto {linkedin_url}
sleep $(( RANDOM % 3 + 1 ))
playwright-cli snapshot
# find Message (directly or under the body "More"); none → Failed
playwright-cli click {message_button_ref}
sleep $(( RANDOM % 3 + 1 ))
playwright-cli snapshot
playwright-cli fill {message_input_ref} "{composed_message}"
sleep $(( RANDOM % 3 + 1 ))
playwright-cli press Enter
sleep $(( RANDOM % 6 + 5 ))
playwright-cli snapshot
```

Write `Messaged` (or `Failed`) to the outbound list immediately. No CRM queue change.

---

## Mode B: DM Replies

Drafts by default. Sends only after the user approves the batch, or when the user explicitly says to auto-send.

### Step 1: Open messaging

Ask which account's inbox to work (default: the account just used). Open its profile, then:

```bash
playwright-cli goto https://www.linkedin.com/messaging/
sleep $(( RANDOM % 3 + 1 ))
playwright-cli snapshot
```

### Step 2: Collect unread conversations

Find conversations with unread indicators (bold text, dot, badge). Collect up to 15. None → report "no unread LinkedIn messages" and stop.

### Step 3: Read and classify

For each, open it (`click`, `sleep`, `snapshot`) and classify:

| Type | Action |
|---|---|
| Genuine reply / interest | Draft a reply |
| Connection thank-you | Draft a brief friendly reply |
| Recruiter / job offer | Skip |
| Spam / sales pitch | Skip |
| Group conversation | Skip |

### Step 4: Draft replies

Tone rules:

- Casual and human: a founder texting a peer, not a sales bot.
- 2-4 sentences.
- Reference their message so it's clear you read it.
- No hard sell. Mention the product (from the context file) only if it answers their question.
- Lowercase where natural ("hey", "sounds good").
- Ask a question back to keep the conversation going.
- Max 1 emoji; zero is fine.
- Non-English message → reply in the same language if possible.

Example tones:

- "hey {name}, appreciate the reply! we're building {one-line description from context}. happy to show you a quick walkthrough if you're curious?"
- "thanks for connecting {name}! saw you run a small agency. how are you handling {relevant problem} today?"

### Step 5: Approve, then send

Show a table: person, their last message (short), classification, draft. Send only the approved drafts (with any edits):

```bash
playwright-cli click {conversation_ref}
sleep $(( RANDOM % 3 + 1 ))
playwright-cli click {message_input_ref}
sleep $(( RANDOM % 3 + 1 ))
playwright-cli fill {message_input_ref} "{reply_text}"
sleep $(( RANDOM % 3 + 1 ))
playwright-cli press Enter
sleep $(( RANDOM % 6 + 5 ))
```

DM replies don't update a CSV. The inbox is the source of truth.

---

## Edge Cases

- **CAPTCHA / verification** → pause, ask the user to solve it, then continue.
- **Not logged in / wrong account** → pause, ask the user to log into the account matching `LinkedIn account`.
- **Unknown or blank `LinkedIn account`** → skip, don't guess a profile, report.
- **Bad first name** (initials, `J?`) → `Skipped-BadName`, nothing sent.
- **Daily/weekly limit** → stop sending for that account immediately, report the count.
- **Connect behind "More"** → open the body More dropdown, click the name-matched menuitem.
- **No "Add a note"** → send without a note.
- **Note over 300 characters** → truncate at the last complete word, keeping line breaks.
- **Prospect not in the CRM queue** → note it and continue.
- **Profile 404** → `Failed`.
- **Recipient mismatch in sent invitations** → withdraw, mark `Failed`, fix click logic.

## Output

End-of-run summary, one block per account:

```
--- linkedin connection requests complete ---
date: [today]
account: [name]  profile: [profile path]
cap: [N]
total processed: [N]
  sent: [N]
  skipped (already connected): [N]
  skipped (pending): [N]
  skipped (no URL): [N]
  skipped (low connections): [N]
  skipped (bad name): [N]
  failed: [N]
  limit: [N]
recipients verified in sent invitations: [yes/no, mismatches withdrawn: N]
remaining eligible in outbound list: [N]
remaining in CRM queue: [N or n/a]
daily/weekly limit hit: [yes/no]
```

If Mode A2 ran:

```
--- follow-up DMs complete ---
account: [name]
messaged: [N]
  skipped (no URL): [N]
  skipped (low connections): [N]
  failed: [N]
```

Mode B:

```
--- linkedin dm replies complete ---
date: [today]
unread found: [N]
  drafted: [N]
  sent (approved): [N]
  skipped (spam/recruiter): [N]
  skipped (group): [N]
```

## Related Skills

- **prospect-search**: build and enrich the prospect list this skill sends to
- **product-marketing-context**: set sender accounts, browser profiles, limits, and the follow-up CTA
- **marketing-psychology**: sharpen the reasoning behind connection notes and follow-ups
