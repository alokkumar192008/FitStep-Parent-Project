# FIT-005 same-provider worker-session exception

**Date:** 2027-01-02  
**Accountable principal:** alokkumar192008  
**Worker session:** `AI-CHATGPT-MANAGER-001` / ChatGPT Manager  
**Provider/model:** OpenAI / GPT-6 (self-declared)  
**Lead session:** `AI-CHATGPT-001` / ChatGPT / OpenAI / GPT-6 (self-declared)

## Owner decision

The project owner explicitly authorized ChatGPT Manager to count as a distinct worker session for FIT-005 despite sharing the lead session's provider and model family. This is a narrow, task-specific exception to the cross-provider expectation. It does not assert that the sessions are different providers, cryptographically verified identities, or adversarially independent systems.

## Evidence

- Manager agent record: `AI-CHATGPT-MANAGER-001` in `REGISTRY/AGENTS.yml`.
- Manager branch: `ai/chatgpt-manager/FIT-005-governance-reconciliation`, registered as `BR-SUPPORT-FIT-005-CHATGPT-MANAGER`.
- Worker contribution: [PR #19](https://github.com/alokkumar192008/FitStep-Parent-Project/pull/19), merged at `fe1fbc2b3de8f35c67b60695842fac7cd002b8b8`.
- Exact PR head: `8d7346123792a55af6144db91f14160b59f7148c`.
- Exact-head PR CI: [run #53214212949](https://github.com/alokkumar192008/FitStep-Parent-Project/actions/runs/53214212949), success.
- Exact-head push CI: [run #53214209162](https://github.com/alokkumar192008/FitStep-Parent-Project/actions/runs/53214209162), success.
- Separate manager handover: `DEVELOPMENT/HANDOVERS/FIT-005-2027-01-02-ai-chatgpt-manager-001.md`.

## Scope and limits

The Manager contribution reconciled governance records after PR #18 and documented the evidence and status in its own handover. It did not modify Android application source, Anatomy Atlas, Nutrition, repository visibility, licensing or GitHub security settings. The exception counts the session as a FIT-005 worker for this project only. It does not count as cross-provider diversity or as an independent external audit.

## Disposition

The owner-authorized exception is recorded in PR #20 and the FIT-005 task/agent/branch registries. The prior GitHub Copilot attempt remains rejected as non-compliant; its history is not rewritten.
