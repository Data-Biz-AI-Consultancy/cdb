# CDB Daily Home specification

**Status**: Specified, not implemented  
**Last Updated**: 2026-12-24  
**Audience ICP**: founder-led B2B firms of 2–15 people ([POSITIONING.md](POSITIONING.md))

Daily Home is the morning briefing that answers **who to contact, when, and why**, then converts that into a commercial action. Current `/` ([`src/frontend/src/app/page.tsx`](../src/frontend/src/app/page.tsx)) is a counts dashboard. After this slice, `/` is Daily Home.

```
Channels and meetings → golden record and timeline → Daily Home → who/when/why → deal or account move
```

---

## 1. Goals

- Open CDB on work, not inventory.
- Show a commercial reason on every row.
- Reuse existing persons, activities, signals, NBA, opportunities, and engagements.
- Keep data in the customer's PostgreSQL instance.

Non-goals for this slice: map view, network universe, mail merge, friends-and-family birthday product, personal-life surveillance, Gmail/Calendar/WhatsApp connectors (those are later fuel; LinkedIn + Notion + manual activities can seed v1).

---

## 2. Home layout

`GET /` renders these sections, in order:

| Section | Source today | Row must show |
| --- | --- | --- |
| **Today** | `activities` of type `meeting` dated today; Calendar later | person, company, time, open opportunity or engagement if any |
| **Reconnect** | active `unanswered_conversation`; waiting lead/opportunity notes | person, last inbound excerpt, days waiting, commercial object |
| **Keep-in-touch** | new cadence records (below) | person or strategic account, cadence, last touch, overdue days |
| **Important changes** | active `leadership_change` | person, old → new role/company, champion/opportunity context |
| **Account risk** | `dormant_strategic_account`, `expiring_contract` | company, days quiet or days to renewal, owner |
| **Reminders** | operator-created follow-ups | title, person/company, due date |

Each row has: open record, mark done / snooze, draft starter, and convert to opportunity or flag engagement risk when a commercial object exists.

Empty Home: if no live channel is connected, show connect/import CTAs for LinkedIn and Notion. Do not invent people.

---

## 3. Keep-in-touch

Cadence belongs on strategic accounts and champions, not only on a personal inner circle.

**Rules**

- Frequency in days (examples: 14, 30, 60, 90).
- Last interaction is the latest `activities.occurred_at` for that person or company, in either direction.
- Next due = last interaction + frequency. No last interaction → due today + frequency.
- Any new activity resets the clock.
- Overdue rows sort first.
- Snooze to a date. Mark done counts from today.
- Completing keep-in-touch does not send a message. The operator sends it.

**Proposed table `keep_in_touch`**

| Column | Notes |
| --- | --- |
| `id` | UUID |
| `person_id` | nullable FK `persons` |
| `company_id` | nullable FK `companies`; exactly one of person/company |
| `frequency_days` | integer > 0 |
| `owner_user_id` | FK `users` |
| `snoozed_until` | timestamptz, nullable |
| `last_completed_at` | timestamptz, nullable |
| `created_at`, `updated_at` | |

`dormant_strategic_account` remains the risk detector for accounts with no cadence or a long silence. Keep-in-touch is the daily habit loop on top of it.

**API**

- `PUT /api/v1/persons/{id}/keep-in-touch` `{ "frequency_days": 30 }`
- `PUT /api/v1/companies/{id}/keep-in-touch` same body
- `POST /api/v1/keep-in-touch/{id}/complete`
- `POST /api/v1/keep-in-touch/{id}/snooze` `{ "until": "YYYY-MM-DD" }`
- `DELETE /api/v1/keep-in-touch/{id}`

Person and company detail pages show last touch (`last_activity_at` already exists on person list/detail) plus cadence and next due.

---

## 4. Reconnect queue

Reconnect is unfinished commercial conversation, not a generic "people you have not emailed."

Include:

- Active `unanswered_conversation` detected signals
- Leads in `contacted` with no newer outbound
- Opportunities whose last activity is outbound pricing/proposal and no inbound since

Exclude contacts that already have a keep-in-touch row due today, to avoid double-nudging. Same split as keep-in-touch vs reconnect on Home.

Surface on Home. Signals Radar stays the investigation view. Home is the work queue.

Existing conversion: `POST /api/v1/signals/detected/{id}/create-opportunity`.

---

## 5. Conversation memory

Nightly (Celery) job, plus on-demand rebuild for a person.

For each person with activities that day:

- Write a 1–3 sentence note of what was discussed.
- Skip low-value exchanges (`ok`, `👍`, thanks-only, reactions, automated mail).
- Store the note as a regular activity `type=note`, `source=memory`, or a dedicated `conversation_memories` table linked to `person_id` and source `activity_id`. Prefer a dedicated table so operators can edit/delete without rewriting the original thread.
- Keep the note, not a permanent transcript copy beyond what `activities` already stores.
- Group notes only when the activity already has multiple `detected_signal_persons` / attendees.

**Proposed table `conversation_memories`**

| Column | Notes |
| --- | --- |
| `id` | UUID |
| `person_id` | FK |
| `company_id` | nullable FK |
| `activity_id` | nullable FK to source activity |
| `occurred_on` | date |
| `body` | 1–3 sentences |
| `source` | `linkedin` \| `notion` \| `gmail` \| `whatsapp` \| `manual` |
| `created_at`, `updated_at` | |

v1 sources: LinkedIn messages and Notion meeting notes already ingested. Gmail, Calendar, and WhatsApp plug in later without changing the Home contract.

Person timeline shows memory notes alongside raw activities.

---

## 6. AI conversation starters

On a Home row, **Draft** calls `POST /api/v1/persons/{id}/conversation-starters`.

The draft must use:

- latest conversation memory
- last activity
- `leadership_change` or other active signals
- open opportunity stage and last proposal, if any
- active engagement status, if any
- keep-in-touch overdue reason

Return 2–3 drafts. Never send automatically. If no LLM key is configured, return a deterministic template from the same fields.

Reuse account-brief LLM plumbing in [`cdb.services.account_briefs`](../src/backend/cdb/services/account_briefs.py) rather than a second client.

---

## 7. Important changes and pre-meeting briefs

`leadership_change` already exists. Daily Home lists active instances as morning nudges with a draft action.

Pre-meeting brief, when Today has a meeting:

- `GET /api/v1/persons/{id}/meeting-brief` composes last memory, last activity, open deal, engagement risk, and NBA items.
- Company-level context reuses `GET /api/v1/companies/{id}/ai-brief`.

---

## 8. Commercial conversion

From a Home row:

- Create or open opportunity (existing signal conversion).
- Attach the person as champion when converting a leadership or reconnect nudge.
- Flag engagement risk by linking the row to the active engagement; do not auto-change contract status.

This is the CDB-only step after the draft.

---

## 9. Aggregation API

`GET /api/v1/home` returns the six sections as typed lists. Implementation may compose:

- `GET /api/v1/signals/nba/feed`
- `GET /api/v1/signals/detected?status=active`
- person `last_activity_at`
- new keep-in-touch and memory tables

Do not require the frontend to fan out those calls.

Auth: JWT for UI; `X-API-Key` for operators, same as other `/api/v1` routes.

---

## 10. Later, not this slice

- Team **who knows whom** (secondary ICP)
- Gmail, Calendar, WhatsApp live memory
- Birthday reminders
- Push/email morning digest

---

## 11. Acceptance

- `/` shows Daily Home sections, not only entity counts.
- A person with a 30-day cadence and last activity 31 days ago appears under Keep-in-touch as overdue.
- An active `unanswered_conversation` appears under Reconnect with a commercial reason.
- Conversation memory writes a short note for a LinkedIn or Notion activity and skips a thanks-only message.
- Draft uses memory plus opportunity or engagement context when present.
- Convert from a Home row can open or create an opportunity.
- Docs, schema, API, and skills stay aligned when this slice is implemented.
