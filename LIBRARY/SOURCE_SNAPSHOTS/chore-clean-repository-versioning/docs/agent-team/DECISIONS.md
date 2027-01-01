# Agent-team decision log

## 2026-12-28 — Use Antigravity Remote Agents and Swarm as the first mobile-first team surface

- **Decision:** Use Google Antigravity Remote Agents as the first execution surface, with `/swarm` for parallel agents and its shared message board for team coordination. Keep GitHub as the durable source of truth for code, branches, pull requests, checkpoints, and project state.
- **Reason:** Official documentation confirms Remote Agents can attach GitHub repositories, execute in Google's cloud without an always-on local computer, resume across web/app/CLI surfaces, and be used from mobile browsers. Swarm provides a coordinator, named workers, a verifier, a shared board with @mentions, sleeping idle workers, and a monitor for stalled teams.
- **Free-tier qualification:** Swarm is listed as available on all plans, but each worker consumes agent quota and free Individual quota refreshes weekly. Scheduled cloud Automations are not included in the free Individual plan. Free model selection is limited compared with paid plans; cross-vendor models depend on plan/model-picker availability.
- **Phone qualification:** The Antigravity native mobile app requires Android 14+; use the web app at https://antigravity.google.com in Chrome on Android 11.
- **Security:** Set Remote permissions to Request Review rather than the default Turbo / Always proceed.
- **Scope:** This decision changes only repository collaboration guidance. It does not change FitStep app features, nutrition data, or Anatomy Atlas assets/behavior.
- **Sources:** https://antigravity.google/docs/remote-agents/ ; https://antigravity.google/docs/swarm/ ; https://antigravity.google/docs/subagents/ ; https://antigravity.google/pricing/

## 2027-01-01 — Human-readable repository layout and X.Y product versions

- Active Android Gradle project: `android/`. Maintained Anatomy Atlas source: `anatomy-source/`. Current docs: `docs/`. Original ZIPs, baselines and superseded project notes: `archive/`.
- HTML/JavaScript under Android assets are embedded UI, Atlas or migration resources for the native APK, not independent installable apps. Moving them requires checking the native asset loader and tests.
- Product version is X.Y. Increment X and reset Y for a feature release; increment Y for a fix-only release. Always include both numbers, e.g. 1.0 and 1.1. APK name is exactly `FitStep_vX.Y.apk`.
- Android `versionCode` remains monotonically increasing and independent of X.Y; initial 1.0 uses code 10, following previous code 9.
- Original source archive, V26 baseline/checksum manifest, old project docs, old repository agent instructions and retired expansion workflow are retained under `archive/`.
