# FitStep City Map

The city has districts with one canonical responsibility each.

| District | Canonical path | Purpose |
|---|---|---|
| City Hall | GOVERNANCE/ | Constitution, laws, contributor procedures and decision authority |
| Transport Authority | PROJECT_MAP/ | Master map, routes, architecture and file navigation |
| Central Library | LIBRARY/ | Preserved original documents and indexed knowledge |
| Registry Office | REGISTRY/ | Structured records for agents, tasks, branches, builds, versions and features |
| Research & Engineering | DEVELOPMENT/ | Baselines, architecture, implementation records, testing and ADRs |
| Factory | RELEASES/ plus external app repository | Build/release process; APKs remain CI artifacts/Releases |
| Records Office | ACTIVITY/ | Chronology and changelog |
| Planning Office | ROADMAP/ | Current state, planned work and completed milestones |
| City Inspector | REPORTS/ and scripts/ | Health, drift and audit evidence |
| Security Office | SECURITY/ | Threats, secrets, dependencies and supply-chain controls |

## Navigation laws

A newcomer enters through README.md, reads AGENTS.md, then follows MASTER_INDEX.md. Do not navigate by guessed filenames. If a link is missing, record a map defect and repair it with the owner of the canonical document.

Every district owns its records and updates its own navigation. The Master Index is the citywide route map; district READMEs are local directories. A file should not be copied into multiple districts to make it easy to find.
