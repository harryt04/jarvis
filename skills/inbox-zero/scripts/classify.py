#!/usr/bin/env python3
"""Propose one Gmail label per inbox thread, plus hints for the keep-or-file decision.

Usage: classify.py INBOX_TSV [RULES_TSV] > plan.tsv

INBOX_TSV columns (header row required): thread_id, date, sender_email,
sender_name, subject, category, user_labels, unread, starred, message_count,
snippet. `date` is YYYY-MM-DD of the newest message and `sender_email` is the
sender of the newest message.

RULES_TSV (default ~/.jarvis/inbox-zero/rules.tsv) holds personal rules, one
per line: label<TAB>sender_regex<TAB>subject_regex<TAB>note. Leave
subject_regex empty to match any subject. Lines starting with # are comments.
FIRST_RULES (security and calendar wording) run first, then personal
rules, then GENERIC_RULES. First match wins.

Output columns: thread_id, date, label, matched_by, human, action_hint,
sender_email, subject. `matched_by` is "personal", "generic" or "unmatched".
`human` is y when the sender looks like a person rather than a system, and
"me" when the sender matches the user's own addresses, which means the thread
is waiting on someone else. The addresses come from the INBOX_ZERO_ME regex or,
when that is unset, from the file ~/.jarvis/inbox-zero/me.
`action_hint` is y when the subject reads like a deadline or a required step.
Both hints are inputs to judgment, not decisions.
"""
import csv
import os
import re
import sys

# Generic rules hold no personal data. They match on subject wording that is
# the same across senders. (label, sender_regex, subject_regex)
# FIRST_RULES beat personal rules: a sign-in alert from a bank is Security,
# a showing invite from a landlord is Calendar, a receipt is a receipt.
FIRST_RULES = [
    ("Security", r".", r"verification code|login code|sign-in code|one-time (pass)?code|single-use code|security code|security alert|new sign[- ]?in|log in to|confirm your subscription|new login|new device|signed in|passkey|password (removed|changed?|reset)|reset your .*password|login attempt|access from new computer|shared some google account data|third-party oauth|personal access token|two-factor|\b2fa\b|account (has been )?unlocked|verify your .*(email|e-mail)|e-mail address verification|recent sign-in"),
    ("Calendar", r".", r"^(invitation|updated invitation|accepted|declined|tentatively accepted|canceled event|cancelled event|new event)\b|appointment reminder|upcoming appointment|appointment today|confirm (your )?appointment|pre-register|booking confirmation|your showing|showing canceled|property viewing"),
    ("Finance/Receipts", r".", r"\breceipt\b|thank you for your payment|payment received|order confirmation"),
]

GENERIC_RULES = [
    ("Jobs", r"jobalerts|jobs-noreply|match\.indeed|ziprecruiter|glassdoor", None),
    ("Shopping", r".", r"^(shipped|delivered|out for delivery|arriving)\b|delivery estimate|your package"),
    ("Finance/Banking", r".", r"statement is (ready|available)|new statement|transfer request|transaction declined"),
    ("Newsletters", r"newsletter|digest|substack", None),
]

SYSTEM_SENDER = re.compile(
    r"no-?reply|do-?not-?reply|donotreply|notification|notify|alert|mailer|"
    r"marketing|news|updates?@|info@|hello@|hey@|team@|support@|service@|"
    r"billing|account|security|postmaster|automated|bounce|@e\.|@em\.|@mail\.|"
    r"@email\.|@m\.|@go\.|@comms?\.|@relay\.|@messaging\.|founders@|members@|"
    r"contact@|connect@|reminder|office@|intake@|admin@|careers@|jobs@|yourprovider|"
    r"shipment|tracking|school@|mail@|registration@|noresponse|invite@|developer@|"
    r"energyuse|elections|^id@|skywardemail|deals|offers|promo|sales@|rewards",
    re.I,
)


def is_system(sender):
    """True when the address looks automated rather than written by a person."""
    sender = sender.lower()
    if SYSTEM_SENDER.search(sender):
        return True
    local, _, domain = sender.partition("@")
    parts = domain.split(".")
    # Mail sent from a subdomain (alerts.bank.com) is almost always automated.
    if len(parts) >= 3 and parts[-2] not in ("co", "com", "org", "ac", "gov"):
        return True
    # brand@brand.com is a company mailbox, not a person.
    return len(parts) >= 2 and local == parts[-2]

ACTION_SUBJECT = re.compile(
    r"payment (is )?due|past due|overdue|due (today|soon|in \d+ days?)|final notice|"
    r"second notice|action (required|needed|requested)|requires? (immediate )?attention|"
    r"needs attention|cancell?ation|declined|can't process|couldn't be|not received|"
    r"expired|expiring|renew|update your (card|payment|information)|complete your|"
    r"documents? to complete|questionnaire|please (review|sign|respond|confirm)|"
    r"sign your|messaged you|awaits your response|invited you to|offer",
    re.I,
)


def load_personal_rules(path):
    rules = []
    if not path or not os.path.exists(path):
        return rules
    with open(path) as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            parts = line.split("\t")
            label, sender = parts[0], parts[1]
            subject = parts[2] if len(parts) > 2 and parts[2] else None
            rules.append((label, sender, subject))
    return rules


def match(rules, sender, subject):
    for label, srx, jrx in rules:
        if re.search(srx, sender, re.I) and (jrx is None or re.search(jrx, subject, re.I)):
            return label
    return None


def main():
    inbox = sys.argv[1]
    rules_path = sys.argv[2] if len(sys.argv) > 2 else os.path.expanduser("~/.jarvis/inbox-zero/rules.tsv")
    personal = load_personal_rules(rules_path)
    me = os.environ.get("INBOX_ZERO_ME", "")
    me_path = os.path.expanduser("~/.jarvis/inbox-zero/me")
    if not me and os.path.exists(me_path):
        me = open(me_path).read().strip()
    rows = list(csv.DictReader(open(inbox), delimiter="\t"))
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(["thread_id", "date", "label", "matched_by", "human", "action_hint", "sender_email", "subject"])
    for r in rows:
        sender, subject = r["sender_email"], r["subject"]
        label, how = match(FIRST_RULES, sender, subject), "generic"
        if label is None:
            label, how = match(personal, sender, subject), "personal"
        if label is None:
            label, how = match(GENERIC_RULES, sender, subject), "generic"
        if label is None:
            label, how = "Notifications", "unmatched"
        if me and re.search(me, sender, re.I):
            human = "me"
        else:
            human = "n" if is_system(sender) else "y"
        action = "y" if ACTION_SUBJECT.search(subject) else "n"
        out.writerow([r["thread_id"], r["date"], label, how, human, action, sender, subject])


if __name__ == "__main__":
    main()
