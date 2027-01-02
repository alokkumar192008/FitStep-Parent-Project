#!/usr/bin/env python3
"""Validate FitStep City registries, cross-references, Markdown links and live branches."""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

SCHEMA_MAP = {
    "AGENTS.yml": "agents.schema.json",
    "BRANCHES.yml": "branches.schema.json",
    "TASKS.yml": "tasks.schema.json",
    "BUILDS.yml": "builds.schema.json",
    "VERSIONS.yml": "versions.schema.json",
    "FEATURES.yml": "features.schema.json",
}
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
SHA1_RE = re.compile(r"^[0-9a-f]{40}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
TASK_ID_RE = re.compile(r"^FIT-[0-9]{3,}$")
# Dependabot owns short-lived automation branches; they are not human/agent task branches.
AUTOMATED_BRANCH_PREFIXES = ("dependabot/",)


def load_yaml(path: Path):
    with path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle) or {}


def validate_schemas(root: Path):
    errors = []
    loaded = {}
    schema_dir = root / "REGISTRY" / "schemas"
    for filename, schema_name in SCHEMA_MAP.items():
        data_path = root / "REGISTRY" / filename
        schema_path = schema_dir / schema_name
        try:
            data = load_yaml(data_path)
            schema = json.loads(schema_path.read_text(encoding="utf-8"))
            validator = Draft202012Validator(schema)
            for error in sorted(validator.iter_errors(data), key=lambda item: list(item.path)):
                where = ".".join(str(part) for part in error.path) or "root"
                errors.append(f"{data_path.relative_to(root)}:{where}: {error.message}")
            loaded[filename] = data
        except (OSError, ValueError, yaml.YAMLError, json.JSONDecodeError) as exc:
            errors.append(f"{data_path.relative_to(root)}: cannot load/validate: {exc}")
    return errors, loaded


def validate_unique_ids(loaded):
    errors = []
    keys = {
        "AGENTS.yml": ("agents", "id"),
        "BRANCHES.yml": ("branches", "id"),
        "TASKS.yml": ("tasks", "id"),
        "BUILDS.yml": ("builds", "id"),
        "FEATURES.yml": ("features", "id"),
    }
    for filename, (collection_name, key_name) in keys.items():
        rows = loaded.get(filename, {}).get(collection_name, [])
        values = [row.get(key_name) for row in rows]
        duplicates = sorted(value for value in set(values) if values.count(value) > 1)
        if duplicates:
            errors.append(f"REGISTRY/{filename}: duplicate {key_name}: {duplicates}")
    return errors


def validate_build_integrity(loaded):
    """Reject incomplete or malformed source and artifact digests in build records."""
    errors = []
    for build in loaded.get("BUILDS.yml", {}).get("builds", []):
        build_id = build.get("id", "<unknown>")
        source_commit = build.get("source_commit", "")
        if not isinstance(source_commit, str) or not SHA1_RE.fullmatch(source_commit):
            errors.append(f"Build {build_id}: source_commit must be a 40-character lowercase Git SHA-1")
        artifact = build.get("artifact") or {}
        archive_sha256 = artifact.get("archive_sha256", "")
        if not isinstance(archive_sha256, str) or not SHA256_RE.fullmatch(archive_sha256):
            errors.append(f"Build {build_id}: artifact.archive_sha256 must be a 64-character lowercase SHA-256")
        apk = build.get("apk") or {}
        if apk:
            apk_sha256 = apk.get("sha256", "")
            if not isinstance(apk_sha256, str) or not SHA256_RE.fullmatch(apk_sha256):
                errors.append(f"Build {build_id}: apk.sha256 must be a 64-character lowercase SHA-256")
    return errors


def validate_cross_references(loaded):
    errors = []
    agents = {row.get("id") for row in loaded.get("AGENTS.yml", {}).get("agents", [])}
    tasks = {row.get("id") for row in loaded.get("TASKS.yml", {}).get("tasks", [])}
    branches = loaded.get("BRANCHES.yml", {}).get("branches", [])
    branch_ids = {row.get("id") for row in branches}

    for branch in branches:
        if branch.get("task_id") and branch["task_id"] not in tasks:
            errors.append(f"Branch {branch.get('id')} references missing task {branch['task_id']}")
        if branch.get("agent_id") and branch["agent_id"] not in agents:
            errors.append(f"Branch {branch.get('id')} references missing agent {branch['agent_id']}")
        if branch.get("parent_branch_id") and branch["parent_branch_id"] not in branch_ids:
            errors.append(f"Branch {branch.get('id')} references missing parent branch {branch['parent_branch_id']}")

    for task in loaded.get("TASKS.yml", {}).get("tasks", []):
        if task.get("primary_agent_id") and task["primary_agent_id"] not in agents:
            errors.append(f"Task {task.get('id')} references missing agent {task['primary_agent_id']}")
        for branch_id in task.get("branch_ids", []):
            if branch_id not in branch_ids:
                errors.append(f"Task {task.get('id')} references missing branch {branch_id}")
        for dependency in task.get("dependencies", []):
            if dependency not in tasks:
                errors.append(f"Task {task.get('id')} references missing dependency {dependency}")
    return errors



def validate_branch_names(loaded):
    """Enforce the mandatory contributor/task branch format for every branch record."""
    errors = []
    agents = {row.get("id"): row for row in loaded.get("AGENTS.yml", {}).get("agents", [])}
    for branch in loaded.get("BRANCHES.yml", {}).get("branches", []):
        # The sole integration-branch exemption is the canonical main ref.
        # Any other integration record must not bypass contributor naming rules.
        if branch.get("branch_type") == "integration" and branch.get("name") == "main":
            continue
        status = branch.get("status")
        if branch.get("compliance_status") == "non_compliant":
            if status != "abandoned" or not branch.get("notes"):
                errors.append(f"Branch {branch.get('id')}: non-compliant history must be abandoned and explained")
            continue
        task_id = branch.get("task_id")
        if not isinstance(task_id, str) or not TASK_ID_RE.fullmatch(task_id):
            errors.append(f"Branch {branch.get('id')}: task_id must use FIT-### format")
            continue
        agent = agents.get(branch.get("agent_id")) if branch.get("agent_id") else None
        if agent and agent.get("agent_type") == "AI":
            short_name = agent.get("branch_short_name")
            prefix = f"ai/{short_name}/" if isinstance(short_name, str) and SLUG_RE.fullmatch(short_name) else None
            kind = "AI"
        elif agent and agent.get("agent_type") == "human":
            short_name = branch.get("contributor_short_name")
            prefix = f"human/{short_name}/" if isinstance(short_name, str) and SLUG_RE.fullmatch(short_name) else None
            kind = "human"
        elif agent and agent.get("agent_type") in {"automation", "service"}:
            short_name = branch.get("automation_system")
            prefix = f"automation/{short_name}/" if isinstance(short_name, str) and SLUG_RE.fullmatch(short_name) else None
            kind = "automation"
        elif not agent and branch.get("contributor_short_name"):
            short_name = branch.get("contributor_short_name")
            prefix = f"human/{short_name}/" if SLUG_RE.fullmatch(short_name) else None
            kind = "human"
        elif not agent and branch.get("automation_system"):
            short_name = branch.get("automation_system")
            prefix = f"automation/{short_name}/" if SLUG_RE.fullmatch(short_name) else None
            kind = "automation"
        else:
            errors.append(f"Branch {branch.get('id')}: contributor identity/short name is required for branch naming")
            continue
        expected_prefix = prefix or f"{kind}/<registered-short-name>/"
        pattern = re.escape(prefix) + re.escape(task_id) + r"-[a-z0-9]+(?:-[a-z0-9]+)*$" if prefix else None
        if not pattern or not re.fullmatch(pattern, branch.get("name", "")):
            errors.append(
                f"Branch {branch.get('id')}: {branch.get('name')!r} violates required format "
                f"{expected_prefix}{task_id}-<short-purpose>"
            )
    return errors


def check_markdown_links(root: Path):
    errors = []
    checked = 0
    passed = 0
    for md_path in sorted(root.rglob("*.md")):
        if any(part in {".git", ".venv", "node_modules"} for part in md_path.parts) or "SOURCE_SNAPSHOTS" in md_path.parts:
            continue
        text = md_path.read_text(encoding="utf-8")
        for raw in LINK_RE.findall(text):
            target = raw.strip().strip("<>").split(" ", 1)[0]
            if not target or target.startswith("#"):
                continue
            parsed = urllib.parse.urlparse(target)
            if parsed.scheme or target.startswith("//"):
                continue
            path_part = urllib.parse.unquote(parsed.path)
            if not path_part:
                continue
            checked += 1
            resolved = (md_path.parent / path_part).resolve()
            if resolved.exists():
                passed += 1
            else:
                errors.append(f"{md_path.relative_to(root)}: broken local link {target}")
    return errors, checked, passed


def validate_pull_request_branch(loaded, head_ref, head_actor=None):
    if not head_ref:
        return []
    # Automation-owned Dependabot heads are intentionally excluded from the
    # manual human/AI branch registry, matching validate_live_branches().
    if head_ref.startswith(AUTOMATED_BRANCH_PREFIXES) and head_actor == "dependabot[bot]":
        return []
    by_name = {row.get("name"): row for row in loaded.get("BRANCHES.yml", {}).get("branches", [])}
    branch = by_name.get(head_ref)
    if branch is None:
        return [f"PR head branch {head_ref!r} is not registered in REGISTRY/BRANCHES.yml"]
    if branch.get("branch_type") == "integration":
        return [f"PR head branch {head_ref!r} is an integration branch and cannot be used as a contributor PR head"]
    if branch.get("status") in {"abandoned", "closed"} or branch.get("compliance_status") == "non_compliant":
        return [f"PR head branch {head_ref!r} is abandoned/non-compliant and cannot be accepted"]
    return []


def fetch_live_branches():
    repository = os.environ.get("GITHUB_REPOSITORY")
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not repository or not token:
        raise RuntimeError("--github requires GITHUB_REPOSITORY and GH_TOKEN/GITHUB_TOKEN")
    names = []
    page = 1
    while True:
        url = f"https://api.github.com/repos/{repository}/branches?per_page=100&page={page}"
        request = urllib.request.Request(url, headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28",
        })
        with urllib.request.urlopen(request, timeout=30) as response:
            rows = json.loads(response.read().decode("utf-8"))
        names.extend(row["name"] for row in rows)
        if len(rows) < 100:
            break
        page += 1
    return names


def validate_live_branches(loaded):
    actual = set(fetch_live_branches())
    registry = loaded.get("BRANCHES.yml", {})
    current_repository = os.environ.get("GITHUB_REPOSITORY")
    registry_repository = registry.get("repository")
    rows = registry.get("branches", [])
    # The Parent registry may also hold cross-repository branch pointers. They
    # remain useful project records, but must not be counted as stale refs in
    # the repository whose live branch API is being queried.
    current_rows = []
    for row in rows:
        if not current_repository:
            current_rows.append(row)
            continue
        # Rows without an explicit repository field belong to the registry's
        # home repository (the current repository by default). Cross-repository
        # pointers must opt in with their own repository field.
        row_repository = row.get("repository") or registry_repository or current_repository
        if row_repository == current_repository:
            current_rows.append(row)
    registered = {row.get("name") for row in current_rows}
    automated = {name for name in actual if name.startswith(AUTOMATED_BRANCH_PREFIXES)}
    accountable = actual - automated
    missing = sorted(accountable - registered)
    stale = sorted(registered - actual)
    errors = [f"Live GitHub branch is not registered: {name}" for name in missing]
    metrics = {
        "live_branch_count": len(actual),
        "accountable_live_branch_count": len(accountable),
        "registered_live_branch_count": len(accountable & registered),
        "registered_branch_coverage_percent": round(100 * len(accountable & registered) / len(accountable), 2) if accountable else None,
        "automated_branch_count": len(automated),
        "automated_live_branches": sorted(automated),
        "unregistered_live_branches": missing,
        "stale_registry_branches": stale,
        "cross_repository_registry_branch_count": len(rows) - len(current_rows),
    }
    return errors, metrics


def run_audit(root: Path, github=False):
    errors, loaded = validate_schemas(root)
    errors.extend(validate_unique_ids(loaded))
    errors.extend(validate_build_integrity(loaded))
    errors.extend(validate_cross_references(loaded))
    errors.extend(validate_branch_names(loaded))
    errors.extend(validate_pull_request_branch(loaded, os.environ.get("GITHUB_HEAD_REF"), os.environ.get("GITHUB_PR_AUTHOR")))
    link_errors, link_count, link_passed = check_markdown_links(root)
    errors.extend(link_errors)
    report = {
        "registry_files_validated": len(loaded),
        "markdown_local_links_checked": link_count,
        "markdown_local_links_passed": link_passed,
        "markdown_link_pass_rate_percent": round(100 * link_passed / link_count, 2) if link_count else None,
        "build_records": len(loaded.get("BUILDS.yml", {}).get("builds", [])),
        "build_digest_format_coverage_percent": None,
    }
    builds = loaded.get("BUILDS.yml", {}).get("builds", [])
    if builds:
        complete = 0
        for build in builds:
            artifact = build.get("artifact", {})
            apk = build.get("apk", {})
            source_valid = isinstance(build.get("source_commit"), str) and SHA1_RE.fullmatch(build["source_commit"])
            archive_valid = isinstance(artifact.get("archive_sha256"), str) and SHA256_RE.fullmatch(artifact["archive_sha256"])
            apk_valid = not apk or (isinstance(apk.get("sha256"), str) and SHA256_RE.fullmatch(apk["sha256"]))
            if source_valid and archive_valid and apk_valid:
                complete += 1
        report["build_digest_format_coverage_percent"] = round(100 * complete / len(builds), 2)
    if github:
        branch_errors, branch_metrics = validate_live_branches(loaded)
        errors.extend(branch_errors)
        report.update(branch_metrics)
    return errors, report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--github", action="store_true", help="Reconcile registry with live GitHub branch refs")
    parser.add_argument("--report", type=Path, help="Optional JSON report output path")
    args = parser.parse_args()

    errors, report = run_audit(args.root.resolve(), github=args.github)
    report["status"] = "failed" if errors else "passed"
    report["errors"] = errors
    output = json.dumps(report, indent=2, sort_keys=True)
    print(output)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(output + "\n", encoding="utf-8")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
