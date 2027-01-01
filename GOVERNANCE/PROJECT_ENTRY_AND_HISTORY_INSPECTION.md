# Project entry and history inspection procedure

This is the required first operational procedure for every new AI or human contributor.

## Entry sequence

1. Read root AGENTS.md and the Constitution.
2. Read Master Index, City Map, Repository Map, Current Status, Source of Truth and City Health.
3. Identify the exact repository, default branch, current branch, task, PR, base commit and contributor principal.
4. Read the matching agent, task and branch registry entries.
5. Read feature/architecture/file maps for the affected area.
6. Find and read the controlling original requirement, PDF, design guide or research record. Follow its manifest entry to the preserved original.
7. Search relevant implementation records, ADRs, changelog, prior commits, closed/open PRs, build records, workflow logs and previous handovers.
8. Check unresolved defects, incidents, test gaps and other branches touching the same files.
9. Verify the live state against the documentation. Record mismatches; do not assume either source is correct without evidence.
10. Prepare a short inspection summary containing what is authoritative, what was inspected, what remains uncertain, and the next files or records to consult.
11. Only then begin branch creation/joining or code/document edits.

## Complete history means traceable history

Do not attempt to load every byte of the repository into an AI context. Instead, inspect the complete indexed history relevant to the assigned task and recursively follow references that identify dependencies, prior decisions, original requirements, previous implementations and handovers. A task touching shared architecture or project-wide rules requires wider inspection.

## Recovery after interruption

Read the current registry, GitHub state, uncommitted changes if locally available, recent commits, current CI and latest handover. Continue from the last verified point. Do not repeat completed work or claim missing local-only work was recovered.
