# CDB product positioning

**Status**: Locked  
**Last Updated**: 2026-12-24

This brief locks ICP, USP, and killer features for CDB as a business product. Functional requirements stay in [PRD.md](PRD.md). The Daily Home product slice is specified in [DAILY_HOME_SPEC.md](DAILY_HOME_SPEC.md).

CDB is relationship intelligence for firms that sell through people. It is a business relationship OS: remember the client, run follow-up on autopilot, then turn a fading relationship into a deal, a delivery risk, or a retained account.

---

## ICP

### Primary ICP

Founder-led B2B firms of **2–15 people** whose revenue depends on remembering people:

- boutique consultancies
- agencies
- fractional operators
- specialist recruiters
- partnership-led startups

Buyer and user are often the same person: the founder, partner, or head of delivery. They meet constantly, promise to follow up, and lose the thread across LinkedIn, email, Notion, and WhatsApp. HubSpot feels like a sales machine. A spreadsheet dies. A personal rolodex has no commercial objects.

**Job to be done:** never walk into a client, candidate, investor, or partner conversation cold, and never let a warm relationship go quiet for months.

**Buying trigger:** a missed follow-up that cost a deal, a champion who changed jobs unnoticed, or a teammate who did not know someone else already owned the relationship.

### Secondary ICP

Relationship-led teams of **5–25** people (VC, search firms, foundations, agencies) that need *who on our team knows this person* without turning into Salesforce. CDB wins here only if it adds commercial context: opportunities, engagements, contracts, and risk.

### Later expansion

Mid-market organizations (50–500 FTE) remain a later expansion. The current ICP is the operator whose network *is* the business.

### Anti-ICP

- Enterprise sales orgs that want forecasting, sequences, and CPQ
- People who want a friends-and-family rolodex
- Teams that will not connect at least one live channel; without memory, Daily Home is empty

---

## USP

**One line:** CDB is the business relationship OS that runs client follow-up on autopilot, then turns a fading relationship into a deal, a delivery risk, or a retained account.

**Against personal CRMs:** those products consolidate a personal network, remind you to keep in touch, and draft a thoughtful note. They do not own deals, stages, forecasts, or delivery.

**Against sales CRMs (HubSpot, Attio, folk):** those products organize around deals and outbound. They assume a sales motion. CDB organizes around the person and the account, then attaches commercial work when it appears.

**Against current CDB:** storing contacts is table stakes. The USP is **autopilot follow-up with a commercial reason**. The same memory that tells you to congratulate a job change also knows whether that person is a champion on an open opportunity or a sponsor on a live engagement.

**Trust:** positioning stays commercial and consented. Client memory and follow-through. Data stays in the customer's database. Self-hosted and API-first are trust advantages, not the USP.

---

## Killer features

Ranked by whether a buyer would switch for them.

1. **Daily Home: who, when, why** — CDB opens on a morning briefing, not a contact list. Calendar today, reconnect, keep-in-touch, reminders. Each row needs a commercial reason: asked for an intro, waiting on pricing, CIO keep-in-touch due, unanswered thread, dormant account.
2. **Keep-in-touch cadences on people and accounts** — per-contact or strategic-account frequency, last interaction in either direction, overdue, snooze, mark done.
3. **Reconnect queue from unfinished conversations** — asked for an introduction, discussed partnership, sent pricing and waiting. Surface `unanswered_conversation` on Home as work.
4. **Conversation memory** — short notes from LinkedIn, email, meetings, WhatsApp. Skip low-value chatter. Keep the note, not the transcript.
5. **AI conversation starters with context** — drafts that remember the last chat and also know the open opportunity, last proposal, and engagement status.
6. **Important change alerts** — morning nudge with a draft when a champion changes jobs (`leadership_change`).
7. **Person golden record with last touch and timeline** — last interaction, cadence, and what you talked about, on top of the existing career and activity timelines.
8. **Pre-meeting brief** — before a client lunch, show last conversation, open deal, delivery risk, and suggested talking points. Account briefs are the seed.
9. **Who on the team knows whom** — required as soon as the ICP is a firm. Search a person or company, see which teammate owns the relationship, share a timeline without exposing private notes.
10. **One-click commercial conversion** — from a reconnect or job-change nudge, create or update an opportunity, attach the champion, or flag engagement risk. Relationship autopilot that stops at a nice message is a personal CRM. Autopilot that moves revenue is CDB.

**Not killer, even if useful:** map view, 3D network graphs, mail merge, birthday confetti, Chrome-extension novelty. They demo well. They do not create the daily habit.

---

## What CDB already has vs the daily loop

Already in CDB: unified person/company records, ER review queue, LinkedIn and Notion ingest, activity timelines, leads, opportunities, engagements, signals, NBA, AI account briefs, team users. Current `/` is a counts dashboard.

Missing for the daily loop: Daily Home, keep-in-touch cadences, conversation memory, AI drafts from that memory, job-change nudges as notifications, Gmail/Calendar/WhatsApp as live memory, team "who knows whom."

Gmail and Calendar are fuel for Home, not enrichment extras.

---

## Next product slice

Build Daily Home + keep-in-touch + conversation memory on existing persons, activities, and signals, aimed at the 2–15 person consultancy ICP. Spec: [DAILY_HOME_SPEC.md](DAILY_HOME_SPEC.md).
