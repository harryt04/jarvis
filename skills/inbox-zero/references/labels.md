# Labels and the keep rule

Harry approved this label set on 2026-12-12. Every thread that leaves the inbox
gets exactly one of these labels. Look up label ids with `list_labels` on each
run, because ids differ per account and change when a label is recreated.

## Label set

| Label | What goes there |
| --- | --- |
| Security | Verification and 2FA codes, sign-in and new-device alerts, passkey and password changes, OAuth grants, leaked-secret alerts |
| Calendar | Invites, invite updates, RSVPs, appointment reminders, showing and viewing confirmations |
| Finance/Banking | Card and bank alerts, statements, transfers, declined transactions, credit reports |
| Finance/Bills | Utility, phone, internet and insurance bills, card payment-due notices |
| Finance/Receipts | Receipts and payment confirmations |
| Finance/Investments | Brokerage, retirement plan and crypto mail |
| Shopping | Order, shipping and delivery updates, store accounts |
| Home | Rent, landlord and property manager, inspections, house hunting, utility setup |
| Family | Family-group and kids' account notices, family members' mail, family events |
| Family/<child> | Therapy, evaluations and services for that child. Read the exact names from `list_labels` |
| Family/School | School district, teacher and classroom mail, flyers, picture day |
| Family/Health | Doctors, counseling, patient portals, insurance explanation-of-benefits |
| Work | The current employer, payroll, benefits, onboarding, background checks |
| Jobs | Job alerts, recruiters, applications, LinkedIn messages |
| Dev/GitHub | GitHub notifications |
| Dev/Firebase | Firebase |
| Dev/Services | Hosting, domains, cloud, API and SaaS vendor mail for Harry's projects |
| Newsletters | Product updates and newsletters Harry reads |
| Promos | Marketing and sales mail. This label is the source of the unsubscribe list |
| Notifications | Everything else automated: app accounts, subscriptions, government notices |
| Travel | Flights, lodging, trips |
| Mission Letters | Harry's own archive. Never add to or remove from it |

Do not create a new label without Harry's approval. When mail fits no label,
use Notifications and suggest a new label in the report.

## The keep rule

The inbox is Harry's to-do list. A thread stays only when Harry must do
something: reply, pay, sign, fill in, renew, decide, or show up. A thread that
only informs leaves, however important it is.

Stays in the inbox:

- A person wrote to Harry within the last 60 days, the newest message is
  theirs, and it asks or expects something from him.
- An automated message with a live deadline or a failed step: payment due or
  past due, payment declined or failed, policy cancellation, overdue
  inspection, registration or domain expiring, card expired, documents or a
  questionnaire to complete, an offer that expires.
- A message that says someone messaged Harry on another service (for example
  "X just messaged you" from LinkedIn) within the last 30 days.

Leaves the inbox:

- Verification codes, sign-in alerts and other Security mail, even recent
  ones. Codes are useless after a few minutes.
- Calendar invites and reminders. The calendar holds them.
- Statements, "payment received", autopay-scheduled notices, transfers,
  shipping updates, receipts, newsletters, promos, job alerts, FYI notices.
- Threads where Harry sent the newest message. He is waiting on someone else.
- Person-to-person threads older than 60 days, unless Harry says otherwise.

Collapse repeats. When a sender sends a series about the same obligation (five
"inspection overdue" reminders, three "past due" bills), keep only the newest
one and file the rest.

Drop resolved items. A kept thread leaves when a later message shows it is
done: a "payment received" after a "payment due", Harry's own reply, a due date
that passed with a confirmation, or a domain that was deleted.

Borderline items (an old security warning, cold outreach, a questionnaire past
60 days) go in a separate list for Harry to decide. Default them to filed.
