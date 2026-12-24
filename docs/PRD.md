# CDB — Product Requirements Document (PRD)

**Version**: 0.2
**Status**: ICP and USP locked; Daily Home specified
**Last Updated**: 2026-12-24

> **Org architecture:** CDB is a satellite product ([codice repo classification](https://github.com/Data-Biz-AI-Consultancy/codice/blob/main/docs/repo-classification.md)). Regia consumes it over HTTP and does not absorb it ([ADR 0006](https://github.com/Data-Biz-AI-Consultancy/codice/blob/main/adr/0006-nexus-operator-monolith.md)). Canonical product home: [Data-Biz-AI-Consultancy/cdb](https://github.com/Data-Biz-AI-Consultancy/cdb). Org contracts: [codice](https://github.com/Data-Biz-AI-Consultancy/codice).

---

## 1. Product Overview & Vision

### What is CDB?

**CDB (Client DataBase)** is an open-source, self-hosted business relationship OS and Customer Data Platform (CDP). It gives founder-led firms a single view of the people and accounts they sell through, then runs follow-up on autopilot.

CDB solves a fundamental problem: client and partner context is scattered across LinkedIn, email, WhatsApp, meeting notes, spreadsheets, and every SaaS tool the firm uses. No single place holds the full picture of a person or account. CDB is that place.

Locked ICP, USP, and killer features: [POSITIONING.md](POSITIONING.md). Daily Home slice: [DAILY_HOME_SPEC.md](DAILY_HOME_SPEC.md).

At its core, CDB:
- **Unifies** person and company data from many sources into a single golden record per entity
- **Resolves** duplicate identities across sources using rule-based and ML-powered entity resolution
- **Tracks** all activities (meetings, messages, emails) against those records
- **Manages** opportunities (deals, partnerships, collaborations) linked to people and companies

### Vision Statement

> Give founder-led B2B firms the relationship memory and follow-through of an enterprise CRM, then turn a fading relationship into a deal, a delivery risk, or a retained account — without the cost, lock-in, or complexity.

### Design Principles

1. **People-first**: The person is the primary unit of value, not the lead or the deal.
2. **Source-agnostic**: Any data source can feed into CDB. The product is not tied to any single platform.
3. **Transparent by default**: Entity resolution decisions are visible and overridable by the user.
4. **Open and self-hostable**: One `docker compose up -d` to run it. No SaaS required.
5. **Grows with the firm**: Designed for a 2–15 person relationship-led firm first. Mid-market is a later expansion.

---

## 2. Target Users & Personas

Canonical ICP: [POSITIONING.md](POSITIONING.md).

### Persona 1: Founder or partner at a 2–15 person firm *(Primary ICP)*
**Who**: Founder, partner, or head of delivery at a boutique consultancy, agency, fractional practice, specialist recruiter, or partnership-led startup.
**Pain**: Meetings happen constantly. Follow-ups live in LinkedIn, email, Notion, and WhatsApp. Warm relationships go quiet. HubSpot feels like a sales machine.
**Goal**: Never walk into a client, candidate, investor, or partner conversation cold, and never let a warm relationship fade for months.
**Key needs**: Daily Home (who, when, why), keep-in-touch on champions and accounts, conversation memory, commercial conversion from a nudge.

### Persona 2: Relationship-led team *(5–25 people, secondary ICP)*
**Who**: VC, search firm, foundation, or agency that sells through who-knows-whom.
**Pain**: Multiple people track the same person. No shared ownership of the relationship. No commercial objects on the personal CRM.
**Goal**: Shared view of contacts, deals, and delivery, including who on the team owns the relationship.
**Key needs**: Multi-user access, shared timeline with private notes, opportunity and engagement context, role-based access.

### Persona 3: Mid-Market Team *(50–500 FTE, later expansion)*
**Who**: Growth-stage company, professional services firm, VC fund.
**Pain**: Existing CRMs are expensive, rigid, and require manual data entry.
**Goal**: Automated, high-quality contact intelligence platform integrated with existing workflows.
**Key needs**: API-first integration, ML entity resolution, segment evaluation, audit logs, SSO.

**Anti-ICP:** enterprise sales orgs that want forecasting, sequences, and CPQ; friends-and-family rolodex users; teams that will not connect at least one live channel.

---

## 3. Core Features

Killer features and ranking: [POSITIONING.md](POSITIONING.md). Daily Home is specified in [DAILY_HOME_SPEC.md](DAILY_HOME_SPEC.md) and is the next product slice. Until it ships, `/` remains a counts dashboard.

### 3.0 Daily Home *(specified, not implemented)*
**As a user, I want CDB to open on who to contact today, when, and why, so follow-up runs without a spreadsheet.**

- Morning sections: Today, Reconnect, Keep-in-touch, Important changes, Account risk, Reminders
- Every row carries a commercial reason and can draft a starter or convert to an opportunity
- Keep-in-touch cadences on people and strategic accounts
- Conversation memory notes from LinkedIn and Notion first; Gmail, Calendar, and WhatsApp later

### 3.1 Unified Contact Profile
**As a user, I want a single profile for every person I know, regardless of where I met them or what tool they came from.**

- Search and find any contact by name, email, company, or LinkedIn URL
- See all known contact details (emails, phone, LinkedIn, socials) in one place
- See exactly which sources contributed to this person's record (LinkedIn, Notion, manual import, etc.)
- Edit or enrich a profile manually at any time
- Soft-delete contacts without losing history
- **Automatic deduplication across sources**: CDB recognises when the same person appears in LinkedIn, Notion, and a spreadsheet — and merges them into one record
- Ambiguous matches surface in a **Review Queue** to accept or reject proposed merges side-by-side
- Re-run deduplication at any time without data loss

**Contact sources supported:**

| Source | Mechanism | Phase |
|--------|-----------|-------|
| LinkedIn connections | Upload LinkedIn GDPR export CSV | 1 |
| Any spreadsheet | Upload CSV/XLSX + map columns | 1 |
| Substack subscribers | Upload subscriber export CSV | 2 |
| Gmail contacts | Connect via Google OAuth | 3 |
| Facebook connections | Upload Facebook export ZIP | 4 |

### 3.2 Company Intelligence
**As a user, I want to see all the people I know at a company in one place, so I can understand my relationship with that organisation as a whole.**

- View a company profile with all linked contacts and their current/past roles
- See all activities and opportunities associated with a company, not just individual people
- Manually create companies or have them auto-extracted from person profiles
- Navigate between a person and their company with one click

### 3.3 Full History
**As a user, I want to see the complete history of a person — both my interactions with them and what has happened in their career — so I always have full context.**

#### My interactions with them
- Browse a chronological activity timeline per person or company
- Activities are auto-imported from connected sources (Notion meeting notes, LinkedIn messages, Gmail — future)
- Log manual notes, calls, or meetings directly in CDB
- Filter the global activity feed by type, source, date range, or person

**Activity sources supported:**

| Source | What's captured | Phase |
|--------|----------------|-------|
| Notion meeting notes | Meeting title, date, attendees, summary, to-dos | 1 |
| LinkedIn messages | Message threads and participants | 1 |
| Manual entry | Notes, calls, meetings logged directly in CDB | 1 |
| WhatsApp | Conversation exports | 3 |
| Gmail | Email threads | 3 |
| Google / Outlook Calendar | Meeting events and attendees | 3 |

#### Their personal timeline
- Track a person's career history: previous companies, roles, and dates
- Record when someone changes jobs, gets promoted, or starts a new venture
- See their full employment timeline (past and current roles) on their profile
- Get prompted to re-engage when a key contact changes companies (future: notification trigger)


### 3.4 Lead Management
**As a user, I want to track people who have shown interest or who I'm actively qualifying, so I can manage my pipeline before committing them to a formal opportunity.**

A **Lead** is a Person who has a relevant interest signal — an inbound LinkedIn message, a referral, an inbound inquiry — that hasn't yet been qualified into a specific deal. Leads are the qualification layer between a contact and an opportunity.

**Lead lifecycle:**
```
New → Contacted → Qualified → Converted (→ Opportunity) / Disqualified
```

- Create a lead from any Person profile with one click
- Capture the lead source (LinkedIn message, referral, inbound, event, manual)
- Record intent signals and signal strength (e.g. actively hiring, open to consulting)
- Add notes on qualification progress
- Convert a qualified lead directly into an Opportunity — person and company are carried over
- Disqualify with a reason (wrong timing, wrong fit, no budget, etc.)
- View all leads in a list filterable by stage, source, and owner

> **Leads vs. Opportunities**: A Lead is about *qualifying a person's interest*. An Opportunity is about *pursuing a specific, named deal*. One person can have multiple leads over time, and a lead can convert into one or more opportunities.

### 3.5 Opportunity Pipeline
**As a user, I want to track deals, partnerships, and collaborations through a clear pipeline, so I always know what needs action.**

- Visualise all opportunities in a Kanban board (stages: prospect → qualified → proposal → negotiation → closed)
- Link each opportunity to one or more persons and companies
- Add value, probability, and expected close date
- Advance stages by dragging cards or from person/company detail pages
- Assign opportunities to team members (multi-user)
- Create opportunities manually or by converting a qualified Lead


---

## 4. Key UX Screens

### 🏠 Daily Home *(specified)*
- Default landing route `/`
- Who to contact today, with commercial reason
- Draft starter, snooze, mark done, convert to opportunity
- Spec: [DAILY_HOME_SPEC.md](DAILY_HOME_SPEC.md)

### 👤 People

#### Persons List
- Full-text search (name, email, company)
- Filter: source, country, has open opportunity, has open lead
- Sortable columns: name, last activity, created date
- Slide-in quick-view panel on row click
- Source badges per row (LinkedIn, Notion, manual, etc.)

#### Person Detail
- Header: avatar, name, current title + company
- Contact info: email, phone, LinkedIn, social handles
- Source attribution badges
- **Career timeline**: full employment history (current + past roles with dates)
- **Interaction timeline**: chronological feed of all activities with this person
- Linked leads and open opportunities mini-view
- Deduplication Review Queue entry (if flagged as a potential duplicate)

---

### 🏢 Companies

#### Companies List
- Search by name or domain
- Filter by industry, country, size
- Columns: name, domain, # of known contacts, # of open opportunities

#### Company Detail
- Header: company name, domain, industry, size, location
- **Linked Persons**: table of all contacts with role and is_current
- **Interaction timeline**: activities associated with this company
- Linked leads and open opportunities

---

### 📋 Activities

#### Activities Feed
- Global chronological feed across all persons and companies
- Filter by type (meeting, email, message, call, note), source, date range, person, company
- Click-through to the associated person or company record

---

### 🎯 Leads

#### Leads List
- Filter by stage (new, contacted, qualified, converted, disqualified), source, owner
- Columns: person name, company, stage, source, last updated
- Quick-convert to Opportunity from the list view

#### Lead Detail
- Linked person and company
- Stage progression tracker
- Intent signals and signal strength
- Activity thread for this lead (calls, notes, messages)
- Convert to Opportunity / Disqualify actions

---

### 💼 Opportunities

#### Opportunities Pipeline
- Kanban board with columns per stage (prospect → qualified → proposal → negotiation → closed)
- Card: person name, company, value, expected close date
- Drag-to-advance stage
- Quick-add from any person, company, or lead

#### Opportunity Detail
- Linked persons and companies (with their roles in this deal)
- Stage history log
- Related activities and notes

---

### ⚙️ System

#### Entity Resolution Review Queue
- Side-by-side comparison of two candidate person records
- Matched signals highlighted (email, LinkedIn URL, name, company)
- ML confidence score (Phase 3)
- Accept Merge / Keep Separate actions — decision feeds back into ML training

#### Settings
- Connected sources (Notion API key, Gmail OAuth — future)
- Users and roles (Phase 2+)
- Data export (full JSON/CSV)


---

## 5. Non-Functional Requirements

### Authentication & Multi-User
- JWT-based auth from day 1
- `users` table with `role`: `admin`, `member`
- RBAC introduced in Phase 2
- SSO (SAML/OIDC) in Phase 4

### Open Source
- License: **Apache 2.0**
- One-command self-host: `docker compose up -d`
- Future hosted cloud tier (same codebase, managed infra)

### Data Privacy
- All data stays in the user's own PostgreSQL instance
- No data leaves the server in self-hosted mode
- Passwords hashed with bcrypt

### Performance Targets

| Operation | Target |
|-----------|--------|
| Persons list (1,000 records) | < 200ms |
| Person detail page | < 300ms |
| Daily Home (`GET /api/v1/home`) | < 400ms |
| ER rule-based run (10k records) | < 60s |
| LinkedIn ingestion (500 connections) | < 30s |

---

## 6. Integration with Regia

CDB is a standalone product, but co-exists with Regia in its initial deployment. **CDB is the source of truth for all person and company data.**

Data flows bidirectionally:
- **Regia → CDB**: n8n workflows push raw data after each sync (LinkedIn, Notion, manual uploads)
- **CDB → Regia**: n8n workflows query CDB for enriched person/company context (identity lookups, activity logging, opportunity checks)

Connected via `CDB_API_URL=http://cdb-api:8000` over a shared Docker network — no public internet round-trip.

See [Implementation_plan.md](Implementation_plan.md) for full technical details.

---

## 7. Deployment

- **CDB repo** publishes a Docker image to **GitHub Container Registry (GHCR)** on every merge to `main` via GitHub Actions, tagged as `ghcr.io/data-biz-ai-consultancy/cdb:production`
- **Regia's `docker-compose.yml`** adds `cdb-api` and `cdb-db` services that pull this image directly — no separate compose file, no cross-stack network complexity
- Both `cdb-api` and `cdb-db` join Regia's existing Docker network, so n8n reaches CDB at `http://cdb-api:8000`
- `cdb-db` runs on host port `5433` to avoid collision with Regia's Postgres on `5432`
- **To upgrade**: `docker compose pull cdb-api && docker compose up -d cdb-api`

---

## 8. Phased Roadmap

| Phase | Focus | Timeline |
|-------|-------|----------|
| **Phase 0** | Repo scaffold, Docker Compose, DB migrations, auth skeleton | Immediate |
| **Phase 1** | Core CRUD API, migrate ingestion from Regia, rule-based ER | Weeks 1–3 |
| **Phase 2** | Frontend MVP (all 4 entity screens + ER Review Queue) | Weeks 3–6 |
| **Phase 3** | Daily Home, keep-in-touch, conversation memory, ML entity resolution, Gmail, Calendar | Next product slice |
| **Phase 4** | WhatsApp/Facebook, who-knows-whom, RBAC, Segments, SSO, hosted cloud tier | Ongoing |

---

## 9. Open Questions

| # | Question | Priority |
|---|----------|----------|
| 1 | Frontend framework: Next.js 15 (recommended) or SvelteKit? | High |
| 2 | New repo disk location: `/Users/jimmypang/AntigravityProjects/RegiaProjects/CDB/`? | High |
| 3 | Regia decoupling: remove `src/cdp/` immediately after CDB is live, or transition period? | Medium |
| 4 | Should `evaluate_segments.py` move to CDB (Phase 4 Segments) or stay in Regia? | Low |
| 5 | UI component library: shadcn/ui (recommended) or other? | Medium |

---

*This PRD is a living document and will be updated as decisions are made.*
