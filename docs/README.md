# CDB product specifications

These files are the CDB product specs. They used to live in the Regia operator repo. Canonical copies now live here.

Colocated implementation notes stay next to the code: [database](../src/backend/db/README.md), [API](../src/backend/cdb/api/README.md), [entity resolution](../src/backend/cdb/services/entity_resolution/README.md). Operator integration with Regia stays in the [CDB–Jager integration skill](../.agents/skills/cdb-jager-integration/SKILL.md) and in Regia [`docs/cdb/REGIA_INTEGRATION.md`](https://github.com/Data-Biz-AI-Consultancy/Regia/blob/main/docs/cdb/REGIA_INTEGRATION.md).

| Spec | Purpose |
| --- | --- |
| [POSITIONING.md](POSITIONING.md) | Locked ICP, USP, and killer features for CDB as a business product |
| [DAILY_HOME_SPEC.md](DAILY_HOME_SPEC.md) | Daily Home, keep-in-touch, reconnect, conversation memory, and AI drafts |
| [PRD.md](PRD.md) | Product requirements, personas, and success criteria |
| [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md) | PostgreSQL tables, relationships, and constraints |
| [API_SPEC.md](API_SPEC.md) | REST API contract |
| [ENTITY_RESOLUTION_SPEC.md](ENTITY_RESOLUTION_SPEC.md) | Matching rules, review queue, and merge precedence |
| [DATA_MIGRATION.md](DATA_MIGRATION.md) | Historical CDP-to-CDB data migration |
| [Implementation_plan.md](Implementation_plan.md) | Standalone product architecture and rollout plan |

Start at the [root README](../README.md).
