# Capstone 1 build status

This repository snapshot is prepared as a separate GitHub repository, but the assessment itself requires several validations that cannot be truthfully marked complete from the supplied ZIP alone.

## Scenario 1

- Implemented: Python file importer, CSV/XLSX cleaning and alias mapping, source row lineage, 2025/2026 BOM comparison, 2027 quote display, exact decimal calculations, FX configuration, optional OpenAI explanation, deterministic fallback, AI cost guard/log, FastAPI UI and tests.
- Verified here: Python compile; 6 pytest tests; API health, products and product report routes; fictional sample output and CS03 sample reconciliation.
- Still required: actual course-generated SAP exports and company workbooks, exact CS03 cost-rule reconciliation, unseen product evaluation, two-model live evaluation, measured provider costs, first-run installer setup and clean Windows installer test, demo video.

## Scenario 2

- Implemented in source: Nuxt 4 pages and server routes, SQLite schema migration, bcrypt accounts, HMAC-backed opaque sessions, role checks, supplier-item ownership, pending/approval/rejection workflow, audit append-only triggers, Decimal costing, effective dates in Malaysia time, FX configuration, file import/export, server-side AI fallback/cost guard, Docker production files, runbook, backup/restore scripts and test suite.
- Verified here: TypeScript syntax transpilation; SQLite migration execution; append-only audit triggers; pending-submission uniqueness constraint; Node backup-script syntax.
- Not verified here: npm dependency install/build/typecheck/test/CI/npm audit, Docker production deployment, browser journey, real file-import mapping, SAP cost reproduction on course exports, deployed backup/restore, 20-user load test, WCAG audit, and standalone Windows installer. `npm install` timed out in this environment and Docker is unavailable.

## Shared submission evidence still needed

- Replace author and GitHub username placeholders; create two public repositories and push each folder separately.
- Add the real cross-repository links to both READMEs and `name_capstone1.txt`.
- Record a demo video under 3 minutes and embed it in both READMEs.
- Run the systems on the actual generated course data and update evaluation/cost/time-saved evidence with measured results.

Do not describe the systems as production-certified until the remaining checks are completed.
