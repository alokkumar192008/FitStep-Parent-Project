#!/usr/bin/env python3
"""Verify Library snapshot bytes against source Git blob IDs and SHA-256 manifest entries."""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
from pathlib import Path

MANIFEST = Path("LIBRARY/MANIFEST.csv")
EXTERNAL_ASSETS = Path("LIBRARY/EXTERNAL_ASSET_CHECKSUMS.csv")
SHA1_LEN = 40
SHA256_LEN = 64


def git_blob_sha1(data: bytes) -> str:
    header = b"blob " + str(len(data)).encode("ascii") + b"\0"
    return hashlib.sha1(header + data).hexdigest()


def audit_external_assets(root: Path):
    path = root / EXTERNAL_ASSETS
    errors = []
    if not path.is_file():
        return [f"Missing external asset checksum ledger: {EXTERNAL_ASSETS}"], {
            "external_asset_rows": 0,
            "external_asset_digest_entries_validated": 0,
            "external_exact_duplicate_groups": 0,
        }
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        fields = set(reader.fieldnames or [])
    required = {"asset_id", "original_filename", "size_bytes", "sha256",
                "asset_class", "duplicate_group", "verification_status"}
    missing = sorted(required - fields)
    if missing:
        return [f"External asset ledger missing columns: {missing}"], {
            "external_asset_rows": len(rows),
            "external_asset_digest_entries_validated": 0,
            "external_exact_duplicate_groups": 0,
        }
    ids = [row.get("asset_id", "").strip() for row in rows]
    if len(ids) != len(set(ids)):
        errors.append("External asset ledger contains duplicate asset_id values")
    by_hash = {}
    by_group = {}
    digest_entries_validated = 0
    for row in rows:
        asset_id = row.get("asset_id", "<unknown>")
        filename = row.get("original_filename", "").strip()
        digest = row.get("sha256", "").strip().lower()
        group = row.get("duplicate_group", "").strip()
        status = row.get("verification_status", "").strip()
        try:
            size = int(row.get("size_bytes", ""))
            if size <= 0:
                raise ValueError("size must be positive")
        except ValueError:
            errors.append(f"{asset_id}: invalid external asset byte size")
            continue
        if not filename:
            errors.append(f"{asset_id}: missing original_filename")
        if len(digest) != SHA256_LEN or any(c not in "0123456789abcdef" for c in digest):
            errors.append(f"{asset_id}: invalid/missing SHA-256")
        else:
            digest_entries_validated += 1
            by_hash.setdefault(digest, []).append(row)
        if status != "materialized_and_sha256_verified":
            errors.append(f"{asset_id}: asset bytes are not marked materialized_and_sha256_verified")
        if group:
            by_group.setdefault(group, []).append(row)
    for digest, same_bytes in by_hash.items():
        if len(same_bytes) > 1:
            groups = {row.get("duplicate_group", "").strip() for row in same_bytes}
            if len(groups) != 1 or "" in groups:
                names = [row.get("original_filename", "") for row in same_bytes]
                errors.append(f"Exact duplicate bytes are not consistently grouped: {names}")
    for group, members in by_group.items():
        digests = {row.get("sha256", "").strip().lower() for row in members}
        if len(members) < 2:
            errors.append(f"Duplicate group {group} has fewer than two members")
        if len(digests) != 1 or "" in digests:
            errors.append(f"Duplicate group {group} contains different or missing SHA-256 values")
    report = {
        "external_asset_rows": len(rows),
        "external_asset_digest_entries_validated": digest_entries_validated,
        "external_exact_duplicate_groups": len(by_group),
    }
    return errors, report

def audit_manifest(root: Path, require_sha256: bool = False, write_sha256: bool = False):
    path = root / MANIFEST
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        fieldnames = list(reader.fieldnames or [])
        rows = list(reader)
    errors = []
    snapshot_count = 0
    sha1_verified = 0
    snapshot_sha256_recomputed = 0
    pointer_sha256_format_validated = 0
    pointer_count = 0

    for row in rows:
        doc_id = row.get("document_id", "<unknown>")
        source_sha = (row.get("source_git_blob_sha1") or "").strip().lower()
        expected_size = (row.get("source_size_bytes") or "").strip()
        expected_sha256 = (row.get("sha256") or "").strip().lower()
        snapshot = (row.get("snapshot_path") or "").strip()

        if len(source_sha) != SHA1_LEN or any(c not in "0123456789abcdef" for c in source_sha):
            errors.append(f"{doc_id}: invalid/missing source Git blob SHA-1")
            continue
        try:
            size = int(expected_size)
            if size <= 0:
                raise ValueError("size must be positive")
        except ValueError:
            errors.append(f"{doc_id}: invalid/missing source byte size")
            continue

        if not snapshot:
            pointer_count += 1
            if len(expected_sha256) != SHA256_LEN or any(c not in "0123456789abcdef" for c in expected_sha256):
                errors.append(f"{doc_id}: pointer record lacks a valid 64-character SHA-256 digest")
            else:
                pointer_sha256_format_validated += 1
            continue

        snapshot_count += 1
        file_path = root / snapshot
        if not file_path.is_file():
            errors.append(f"{doc_id}: missing snapshot file {snapshot}")
            continue
        data = file_path.read_bytes()
        if len(data) != size:
            errors.append(f"{doc_id}: size mismatch expected={size} actual={len(data)}")
            continue
        actual_git_sha = git_blob_sha1(data)
        if actual_git_sha != source_sha:
            errors.append(f"{doc_id}: Git blob mismatch expected={source_sha} actual={actual_git_sha}")
            continue
        sha1_verified += 1
        actual_sha256 = hashlib.sha256(data).hexdigest()
        if write_sha256 and not expected_sha256:
            row["sha256"] = actual_sha256
            expected_sha256 = actual_sha256
        if expected_sha256:
            if actual_sha256 != expected_sha256:
                errors.append(f"{doc_id}: SHA-256 mismatch expected={expected_sha256} actual={actual_sha256}")
            else:
                snapshot_sha256_recomputed += 1
        elif require_sha256:
            errors.append(f"{doc_id}: SHA-256 is not populated in manifest")

    if write_sha256 and not errors:
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(rows)

    external_errors, external_report = audit_external_assets(root)
    errors.extend(external_errors)
    report = {
        **external_report,
        "manifest_rows": len(rows),
        "snapshot_files": snapshot_count,
        "private_pointer_records": pointer_count,
        "source_git_blob_sha1_verified": sha1_verified,
        "snapshot_sha256_recomputed": snapshot_sha256_recomputed,
        "private_pointer_sha256_format_validated": pointer_sha256_format_validated,
        "errors": errors,
        "status": "failed" if errors else "passed",
    }
    return errors, report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--require-sha256", action="store_true")
    parser.add_argument("--write-sha256", action="store_true", help="Populate missing snapshot SHA-256 values")
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    errors, report = audit_manifest(args.root.resolve(), args.require_sha256, args.write_sha256)
    output = json.dumps(report, indent=2, sort_keys=True)
    print(output)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(output + "\n", encoding="utf-8")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
