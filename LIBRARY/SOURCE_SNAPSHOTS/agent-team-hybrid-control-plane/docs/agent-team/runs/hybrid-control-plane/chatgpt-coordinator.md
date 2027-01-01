# Hybrid control-plane setup — coordinator checkpoint

## Identity and assignment

- Task ID / title: HYBRID-TEAM-BOOTSTRAP — provider-neutral multi-agent control plane
- Agent name: ChatGPT coordinator
- Role: Coordinator, researcher and implementation owner
- Coordinator: ChatGPT in this session
- Start date (UTC): 2026-12-28
- Last updated (UTC): 2026-12-28
- Task status: NEEDS REVIEW
- Dependencies: Independent verifier from an Antigravity Swarm or other authorized provider has not yet reviewed this branch.
- Owned files / paths: `AGENTS.md`, `.agents/agents/`, `docs/agent-team/`, `scripts/agent-team/`, `.github/workflows/agent-team-quality.yml`
- Explicitly excluded paths: all application source, Gradle, assets, databases, Anatomy Atlas files/models/viewer/dictionaries/tests, and all nutrition features/data/calculations.

## Exact repository state

- Repository: `alokkumar192008/FitStep-Android-v4`
- Base branch: `work/expand-v4-source`
- Base HEAD at task start: `d3a7f5fea2669b5a8a76584dd92195f0170a3b23`
- Task branch: `agent-team/hybrid-control-plane`
- Latest task branch HEAD before checkpoint update: `4c05a66a15951e0a3ce5b932b101b5ab8ef39c0c`
- PR: https://github.com/alokkumar192008/FitStep-Android-v4/pull/2 (draft; targets `work/expand-v4-source`)
- Working tree: Not available in this GitHub-connector-only session; only committed remote branch state can be inspected.
- Existing uncommitted changes observed: Cannot inspect unpushed files on a workstation; no claim is made about local-only state.
- Related PR / issue / Actions run: PR #1 was already merged to the development branch. Latest inspected application workflows passed on `f004d991390fb9e43b4590f22e01b633464a079c` (APK workflow run 52219195469; API 35 instrumentation run 52219195601).

## Goal and acceptance criteria

- Provide a hybrid provider-neutral team protocol with Antigravity Swarm as the live worker runtime and GitHub as durable cross-provider control plane.
- Document Android 11 browser access and accurate current free-tier limits.
- Preserve leader appointment, named roles, worker coordination, blocker escalation, idle reassignment, independent verification and restart-safe checkpoints.
- Add a lightweight path/safety validator that rejects agent-team PRs containing unrelated or protected product paths.
- Do not change application source or alter Anatomy Atlas/nutrition features or data.

## Research and decisions

- Verified current official Antigravity docs: /swarm exists on all plans (preview), provides a shared board with @mentions, verifier/monitor and sleeping idle workers; active workers consume quota.
- Verified current official pricing: Individual is $0/month, Remote Agents and weekly baseline quota are included; free models listed are Gemini Helium and Gemini Hydrogen.
- Verified current official mobile docs: the native app requires Android 14+, so the Android 11 path is mobile web.
- Verified OpenAI help: ChatGPT and API usage are billed separately.
- Verified Anthropic docs: Claude API currently has no free tier.
- Verified GitHub billing docs: GitHub Free has a limited monthly compute allowance and 500 MB artifact storage.
- Verified GitHub docs: `issues` and `issue_comment` Actions workflows, plus repository issue forms, must exist on the default branch. This project keeps `main` untouched, so this PR intentionally does not claim that an issue bot or issue forms are active.
- Sources:
  - https://antigravity.google/docs/swarm/
  - https://antigravity.google/docs/remote-agents/
  - https://antigravity.google/docs/mobile/overview/
  - https://antigravity.google/pricing/
  - https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform
  - https://platform.claude.com/docs/en/about-claude/pricing
  - https://docs.github.com/en/billing/reference/product-usage-included
  - https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows
  - https://docs.github.com/en/enterprise-cloud%40latest/communities/using-templates-to-encourage-useful-issues-and-pull-requests/about-issue-and-pull-request-templates
- Access date: 2026-12-28

## Work completed

| Step | Result | Evidence / commit |
|---|---|---|
| Inspect repository status, branch, PRs, ledger, Actions and team docs | Completed; PR #1 already merged; remote uncommitted state remains unknowable | Base commit `d3a7f5f`; progress ledger inspected; runs 52219195469 and 52219195601 succeeded |
| Research hybrid provider architecture and cost/mobile constraints | Completed with current official sources | `ARCHITECTURE.md`, `DECISIONS.md` |
| Add provider-neutral instructions and command protocol | In progress until PR is independently reviewed | `README.md`, `PROVIDER_HANDOFF.md`, `COMMAND_PROTOCOL.md`, `AGENTS.md` |
| Add scope/recovery validator and lightweight Actions workflow | PASSED — GitHub Actions run 52297640184 succeeded, including scope and static checks | `scripts/agent-team/validate.py`, `.github/workflows/agent-team-quality.yml` |
| Independent verification | Not started | External verifier required after PR creation |

## Next exact action

1. Open PR to `work/expand-v4-source`; do not merge to `main`.
2. Have a different agent inspect the complete diff and run the workflow. Fix any findings before marking this task DONE.
3. Once the verifier approves, have the coordinator update ACTIVE.md and close the task as DONE.
