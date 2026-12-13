# Architecture

![Architecture diagram](docs/architecture.png) and data flow

## Legacy boundary

The legacy SAP system remains display-only and unchanged. The application reads only files exported by its EXPORT page and company-owned Excel price lists. It never connects to the legacy SQL Server database. All source files are treated as read-only.

## Data flow

1. Read CSV/XLSX files from the selected export and company folders.
2. Normalize identifiers, supplier names, currencies, price units and dates while retaining source file/sheet/row metadata.
3. Link product BOM components to items and supplier price history.
4. Calculate comparisons in deterministic application code.
5. Select only relevant, sanitized remarks for AI summarization.
6. Validate that every cited evidence ID exists in the selected data; otherwise use the deterministic fallback.
7. Present changes, contributions, caveats and exact evidence locations.

## Source and installed layouts

- Developer layout: source code, `.env` supplied by developer, and selected external data folders.
- Installed layout target: bundled runtime and application, user settings/data outside the install directory, selected legacy folders or included small sample. The Windows installer must be built and clean-machine tested on Windows; this repository includes the build workflow but no signed or locally verified installer binary.

## Scenario-specific components

See `README.md` and `DEVELOPING.md` for the concrete source map. Scenario 2 adds Nuxt server routes, SQLite, role checks, audit trail and an approved-price export. The legacy system is updated manually from that export; no direct database write occurs.
