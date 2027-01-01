# AI agent operating manual

## Declaration

Each AI declares a stable project Agent ID, visible name (for example ChatGPT, Claude, Gemini, DeepSeek), provider, agent type, declared model/version if known, accountable human principal, execution channel, and current task. A display name is self-declared, not cryptographic proof.

The GitHub actor is recorded separately from the AI name. The actor is the account or integration that actually performed the GitHub operation. Do not invent a user identity when an integration-mediated action is used. Commit signatures and GitHub verification status are independent evidence fields.

## Entry and work

Follow root AGENTS.md, entry/history inspection, repository inspection, task lifecycle and the relevant branch procedure. Never assume an empty chat means an empty project. Retrieve relevant history by source links and exact SHAs.

## Delegation

A lead agent may coordinate agents only when delegated authority is recorded by the human principal. Every sub-agent gets a task ID, scope, parent task, accountable principal, branch or read-only role, expected output, and handover destination. The lead remains responsible for integration and conflict resolution but cannot forge another agent's identity or approval.

## Contributions to the city

Every agent must maintain the paths it changes and propose improvements it discovers. It must update the feature map when behavior changes, architecture map and ADR when architecture changes, branch/task registry for Git work, build registry for produced artifacts, and handover for every stop/finish/block.

## Prohibited actions

No self-approval; no direct main edits; no unregistered branch work; no unreviewed governance/security changes; no secrets in prompts, issues, commits, or registries; no destructive cleanup without authorization; no unsupported claims of identity, testing, build success, signing, or device validation.
