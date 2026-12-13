---
name: inbox-zero
description: Sort Harry's Gmail inbox down to a to-do list. Files every thread that only informs (2FA codes, sign-in alerts, calendar invites, statements, shipping, receipts, newsletters, promos, job alerts, notifications) under one label and archives it, and leaves only mail that needs Harry to reply, pay, sign, renew or decide. Use for /inbox-zero, "clean up my inbox", "triage my email", "get me to inbox zero", "what in my email needs me", or any request to sort, label, archive or file Gmail, even when Harry doesn't say "inbox zero". Not for drafting replies or searching old mail for a fact.
---

# Inbox zero

Harry's inbox is a to-do list of communications and actions. After a run, the
only threads left in it are ones where Harry has to do something. Everything
else gets exactly one label and leaves the inbox. Nothing is ever deleted,
trashed, marked as spam or marked read: filing means label plus archive, so
any thread can be found again by its label or by search.

Read [references/labels.md](references/labels.md) before sorting. It holds the
label set Harry approved and the rule for what stays.

## What you need

- The Gmail connector tools: `list_labels`, `search_threads`, `get_thread`,
  `label_thread`, `unlabel_thread`, `create_label`. Load them with ToolSearch
  if they are deferred.
- [scripts/classify.py](scripts/classify.py), which proposes a label for each
  thread from rules.
- Harry's personal sender rules at `~/.jarvis/inbox-zero/rules.tsv`. This file
  names his banks, landlord, doctors, schools and contacts, so it stays on the
  machine and never goes into Jarvis, which is a public repository. If it is
  missing, rebuild it (see "Rebuilding the rules file").
- `~/.jarvis/inbox-zero/me`: one regex matching Harry's own addresses, so the
  script can tell when Harry sent the newest message. If it is missing, ask
  Harry which addresses are his and write it.

The Gmail connector cannot create Gmail filters. New mail is sorted when this
skill runs, not when it arrives. The connector also withholds some automated
Anthropic account mail, so the inbox count Gmail shows can be a little higher
than the number of threads you can see. Mention that gap; don't chase it.

## Steps

### 1. Resolve labels

Call `list_labels` and map each label name in references/labels.md to its id.
If a label from the set is missing, create it with `create_label` (nested
names such as `Finance/Bills` create their parents). Do not rename, merge or
delete labels without Harry's approval.

### 2. Take a census of the inbox

Page through `search_threads` with query `in:inbox`, `pageSize` 50 and view
`THREAD_VIEW_SUMMARY` until `nextPageToken` is empty. The summary view gives the
newest message of each thread, which is what the keep rule needs. Write one row
per thread to a TSV in the session scratchpad with these columns:
`thread_id, date, sender_email, sender_name, subject, category, user_labels,
unread, starred, message_count, snippet`. Use the newest message for date and
sender, strip tabs and newlines, and cut the snippet to 120 characters. Never
write a verification code into the file; replace it with `[code]`.

For more than about 150 threads, hand the census to one worker with the column
list above and the output path, so the raw search results stay out of your
context. Choose the worker's model with the orchestration-model-routing skill.
This is a mechanical task, so a small model is enough.

### 3. Propose labels

```sh
python3 -I <skill-dir>/scripts/classify.py inbox.tsv > plan.tsv
```

The script applies security and calendar wording first, then the personal
rules, then generic rules. Unmatched threads fall to Notifications with
`matched_by=unmatched`. Look at every unmatched row: either it belongs in
Notifications, or a new rule is needed. It also adds two hints:

- `human`: `y` for a person, `n` for a system, `me` when Harry sent the newest
  message.
- `action_hint`: `y` when the subject reads like a deadline or a required step.

The hints are starting points. Read subjects and snippets, and open a thread
with `get_thread` when the snippet doesn't settle it.

### 4. Decide what stays

Apply the keep rule in references/labels.md to every thread. In short: a person
waiting on Harry within 60 days, or an automated message with a live deadline
or failed step. Collapse a series of reminders about one obligation to its
newest thread. Today's date matters for every deadline, so check it.

Kept threads still get their label. The label stays when Harry later archives
the thread himself.

On a later run, threads already in the inbox from an earlier run go through the
same rule. Propose filing those that are resolved: Harry replied, a later
"payment received" or confirmation arrived, or the deadline passed and was met.

### 5. Show Harry the plan

Before changing anything, show Harry:

1. The threads that stay, grouped (money, home and car, family, work and
   people, dev), one line each: who, what action, date.
2. Borderline threads you would file unless he says keep.
3. Counts per label for the threads you will file.
4. New senders you could not place, with the label you propose.

Ask for approval with AskUserQuestion. Skip the question only when Harry's
request says to apply without asking. Then go ahead with the approved plan
as written. Apply his corrections and, when a correction is about a sender
rather than a single thread, add a rule (step 7).

### 6. Apply

For each approved thread, call `label_thread` with its label id. For each
thread being filed, also call `unlabel_thread` with `["INBOX"]`. Send calls in
parallel batches. For more than about 150 threads, split the work into a file
of `thread_id<TAB>label_id<TAB>keep|archive` lines and give equal chunks to
two to four workers, each told to log every thread as ok or error. Retry an
error once; a thread that is no longer found was deleted, so skip it.

Afterwards, list the inbox with `search_threads` (`in:inbox`,
`THREAD_VIEW_IDS_ONLY`) and compare it with the keep list. Workers can log a
thread as ok without archiving it (this happened on the first run), so file
any planned thread still there yourself. Mail that arrived during the run goes
through steps 3 to 6 on its own. A thread that `get_thread` returns empty with
an `account_mail_notice` is Anthropic account mail the connector hides. Leave
it alone and tell Harry how many there are, since you can't see what it is.

### 7. Keep the rules current

Add a line to `~/.jarvis/inbox-zero/rules.tsv` for each new sender Harry
approved: `label<TAB>sender_regex<TAB>subject_regex<TAB>note`. Put a specific
rule above a broader one for the same sender, since the first match wins.
Subject-only wording that applies to anyone's mail (a new kind of 2FA subject,
for example) belongs in the generic rules in scripts/classify.py instead. That
change goes to Jarvis by pull request, and it must not contain a name, address,
account number or provider of Harry's.

### 8. Report

End with:

- Inbox count before and after.
- The to-do list: every kept thread, grouped, with the action it needs and its
  date.
- The unsubscribe list: Promos senders ranked by thread count over the last 90
  days (`label:Promos newer_than:90d`). List them for Harry; never unsubscribe
  or click links yourself.
- Rules added and any label suggestions.

## Rebuilding the rules file

When `~/.jarvis/inbox-zero/rules.tsv` is missing, build it from the mail Harry
already filed. For each label in references/labels.md, search `label:"<name>"
newer_than:1y` with `THREAD_VIEW_METADATA_ONLY`, count sender domains, and add
a rule for each domain that appears mainly under that label. Show Harry the
rules before the first sort that uses them.
