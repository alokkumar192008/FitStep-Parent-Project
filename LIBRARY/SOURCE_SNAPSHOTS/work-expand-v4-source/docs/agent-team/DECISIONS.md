# Agent-team decision log

## 2026-12-28 — Use Antigravity Remote Agents and Swarm as the first mobile-first team surface

- **Decision:** Use Google Antigravity Remote Agents as the first execution surface, with `/swarm` for parallel agents and its shared message board for team coordination. Keep GitHub as the durable source of truth for code, branches, pull requests, checkpoints, and project state.
- **Reason:** Official documentation confirms Remote Agents can attach GitHub repositories, execute in Google's cloud without an always-on local computer, resume across web/app/CLI surfaces, and be used from mobile browsers. Swarm provides a coordinator, named workers, a verifier, a shared board with @mentions, sleeping idle workers, and a monitor for stalled teams.
- **Free-tier qualification:** Swarm is listed as available on all plans, but each worker consumes agent quota and free Individual quota refreshes weekly. Scheduled cloud Automations are not included in the free Individual plan. Free model selection is limited compared with paid plans; cross-vendor models depend on plan/model-picker availability.
- **Phone qualification:** The Antigravity native mobile app requires Android 14+; use the web app at https://antigravity.google.com in Chrome on Android 11.
- **Security:** Set Remote permissions to Request Review rather than the default Turbo / Always proceed.
- **Scope:** This decision changes only repository collaboration guidance. It does not change FitStep app features, nutrition data, or Anatomy Atlas assets/behavior.
- **Sources:** https://antigravity.google/docs/remote-agents/ ; https://antigravity.google/docs/swarm/ ; https://antigravity.google/docs/subagents/ ; https://antigravity.google/pricing/
