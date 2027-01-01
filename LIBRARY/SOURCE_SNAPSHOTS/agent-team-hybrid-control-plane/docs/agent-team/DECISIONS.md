# Agent-team decision log

## 2026-12-28 — Hybrid, provider-neutral coordination with GitHub as durable control plane

- **Decision:** Keep Antigravity `/swarm` as the primary live multi-agent execution surface where available. Use GitHub issues, branches, PRs, checkpoints and the project ledger as the durable cross-provider control plane. Permit ChatGPT or another authorized provider to be appointed coordinator or a bounded worker.
- **Reason:** Antigravity's official Swarm docs describe named workers, a shared @mention board, verifier and monitor roles, and sleeping idle workers. The current official pricing page lists a $0/month Individual plan with baseline weekly quota and Remote Agents; Swarm is available on all plans. GitHub persists code and handoffs regardless of which provider leads.
- **Cross-provider constraint:** Agents outside Antigravity do not automatically see its Swarm board. They communicate through the task GitHub issue and their own branches/PRs. Mirror consequential decisions to GitHub.
- **Phone constraint:** The current Antigravity Mobile native app requires Android 14+. For this Android 11 phone, use https://antigravity.google in a mobile browser; the Remote Agents experience is available on web.
- **Free-tier constraint:** The free Individual plan includes Gemini Helium and Gemini Hydrogen with weekly baseline quota. Active parallel workers consume quota. Do not claim unlimited usage or free cross-vendor models. `/teamwork` and paid model access are not prerequisites for the basic Swarm.
- **API cost constraint:** ChatGPT and OpenAI API billing are separate. Anthropic states that Claude API has no free tier. No provider API key or paid automation is added without explicit approval.
- **GitHub cost constraint:** GitHub Free currently includes limited monthly Actions compute and 500 MB artifact storage. Keep team validation workflows lightweight; do not turn GitHub Actions into a model-hosting loop.
- **Default-branch activation constraint:** GitHub issue forms and `issues`/`issue_comment` workflow events require files on the default branch. The default branch is `main`; this project policy leaves it untouched. The current hybrid protocol therefore uses ordinary issue/PR comments and does not claim automatic issue-bot processing.
- **Sources (checked 2026-12-28):**
  - https://antigravity.google/docs/swarm/
  - https://antigravity.google/docs/remote-agents/
  - https://antigravity.google/docs/mobile/overview/
  - https://antigravity.google/pricing/
  - https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform
  - https://platform.claude.com/docs/en/about-claude/pricing
  - https://docs.github.com/en/billing/reference/product-usage-included

## 2026-12-28 — Protect application scope during agent-team setup

- **Decision:** The team setup may change only repository collaboration instructions, coordination records and its dedicated validation tooling. It must not edit app source, Gradle, assets, databases, Atlas files/models/viewer/dictionaries/tests, or nutrition content/data/calculations.
- **Reason:** The task is to build the collaboration system, not to change product behavior. App changes require a separate user task and an independent verifier.
- **Verification:** A lightweight GitHub Actions validator checks that changes made as part of the agent-team configuration remain inside the allowed coordination paths.
