import csv
import hashlib
import tempfile
import unittest
from pathlib import Path

from scripts.library_audit import audit_external_assets, audit_manifest, git_blob_sha1


class LibraryAuditTests(unittest.TestCase):
    def write_empty_external_assets(self, root: Path):
        with (root / "LIBRARY" / "EXTERNAL_ASSET_CHECKSUMS.csv").open(
            "w", encoding="utf-8", newline=""
        ) as handle:
            writer = csv.writer(handle)
            writer.writerow([
                "asset_id", "original_filename", "added_at", "mime_type",
                "size_bytes", "sha256", "asset_class", "duplicate_group",
                "verification_status", "notes"
            ])
    def make_root(self, content: bytes, expected_sha1: str | None = None, expected_sha256: str | None = None):
        temp = tempfile.TemporaryDirectory()
        root = Path(temp.name)
        snapshot = root / "LIBRARY" / "SOURCE_SNAPSHOTS" / "doc.md"
        snapshot.parent.mkdir(parents=True)
        snapshot.write_bytes(content)
        self.write_empty_external_assets(root)
        fields = [
            "document_id", "source_git_blob_sha1", "source_size_bytes", "sha256",
            "snapshot_path", "status"
        ]
        row = {
            "document_id": "FTDOC-TEST",
            "source_git_blob_sha1": expected_sha1 or git_blob_sha1(content),
            "source_size_bytes": str(len(content)),
            "sha256": expected_sha256 or hashlib.sha256(content).hexdigest(),
            "snapshot_path": "LIBRARY/SOURCE_SNAPSHOTS/doc.md",
            "status": "imported",
        }
        with (root / "LIBRARY" / "MANIFEST.csv").open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerow(row)
        return temp, root

    def test_exact_git_blob_and_sha256_pass(self):
        content = b"# FitStep\nOriginal text\n"
        temp, root = self.make_root(content)
        self.addCleanup(temp.cleanup)
        errors, report = audit_manifest(root, require_sha256=True)
        self.assertEqual(errors, [])
        self.assertEqual(report["status"], "passed")
        self.assertEqual(report["source_git_blob_sha1_verified"], 1)
        self.assertEqual(report["snapshot_sha256_recomputed"], 1)

    def test_modified_snapshot_fails_git_blob_check(self):
        content = b"# FitStep\nOriginal text\n"
        temp, root = self.make_root(content, expected_sha1="0" * 40)
        self.addCleanup(temp.cleanup)
        errors, report = audit_manifest(root, require_sha256=True)
        self.assertTrue(any("Git blob mismatch" in e for e in errors))
        self.assertEqual(report["status"], "failed")

    def test_pointer_record_requires_sha256_but_no_local_snapshot(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        (root / "LIBRARY").mkdir()
        self.write_empty_external_assets(root)
        fields = ["document_id", "source_git_blob_sha1", "source_size_bytes", "sha256", "snapshot_path"]
        row = {"document_id":"FTDOC-PRIVATE","source_git_blob_sha1":"1"*40,
               "source_size_bytes":"100","sha256":"2"*64,"snapshot_path":""}
        with (root / "LIBRARY" / "MANIFEST.csv").open("w",encoding="utf-8",newline="") as h:
            w=csv.DictWriter(h,fieldnames=fields); w.writeheader(); w.writerow(row)
        errors, report=audit_manifest(root,require_sha256=True)
        self.assertEqual(errors,[])
        self.assertEqual(report["private_pointer_records"],1)
        self.assertEqual(report["private_pointer_sha256_format_validated"],1)
        self.assertEqual(report["snapshot_sha256_recomputed"],0)


    def write_external_assets(self, root: Path, rows):
        fields = ["asset_id", "original_filename", "size_bytes", "sha256",
                  "asset_class", "duplicate_group", "verification_status"]
        with (root / "LIBRARY" / "EXTERNAL_ASSET_CHECKSUMS.csv").open(
            "w", encoding="utf-8", newline=""
        ) as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    def test_external_asset_ledger_accepts_verified_duplicate_pair(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        (root / "LIBRARY").mkdir()
        digest = "a" * 64
        rows = [
            {"asset_id":"A1","original_filename":"copy-a.zip","size_bytes":"123",
             "sha256":digest,"asset_class":"source_archive","duplicate_group":"ZIP-1",
             "verification_status":"materialized_and_sha256_verified"},
            {"asset_id":"A2","original_filename":"copy-b.zip","size_bytes":"123",
             "sha256":digest,"asset_class":"source_archive","duplicate_group":"ZIP-1",
             "verification_status":"materialized_and_sha256_verified"},
        ]
        self.write_external_assets(root, rows)
        errors, report = audit_external_assets(root)
        self.assertEqual(errors, [])
        self.assertEqual(report["external_asset_rows"], 2)
        self.assertEqual(report["external_asset_digest_entries_validated"], 2)
        self.assertEqual(report["external_exact_duplicate_groups"], 1)

    def test_external_asset_ledger_rejects_ungrouped_exact_duplicates(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        (root / "LIBRARY").mkdir()
        digest = "b" * 64
        rows = [
            {"asset_id":"A1","original_filename":"copy-a.zip","size_bytes":"123",
             "sha256":digest,"asset_class":"source_archive","duplicate_group":"",
             "verification_status":"materialized_and_sha256_verified"},
            {"asset_id":"A2","original_filename":"copy-b.zip","size_bytes":"123",
             "sha256":digest,"asset_class":"source_archive","duplicate_group":"",
             "verification_status":"materialized_and_sha256_verified"},
        ]
        self.write_external_assets(root, rows)
        errors, _ = audit_external_assets(root)
        self.assertTrue(any("not consistently grouped" in error for error in errors))

    def test_external_asset_ledger_rejects_invalid_sha256(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        (root / "LIBRARY").mkdir()
        rows = [
            {"asset_id":"A1","original_filename":"copy.zip","size_bytes":"123",
             "sha256":"bad","asset_class":"source_archive","duplicate_group":"",
             "verification_status":"materialized_and_sha256_verified"},
        ]
        self.write_external_assets(root, rows)
        errors, _ = audit_external_assets(root)
        self.assertTrue(any("invalid/missing SHA-256" in error for error in errors))

    def test_external_asset_ledger_rejects_shifted_extra_column_header(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        (root / "LIBRARY").mkdir()
        fields = ["asset_id", "original_filename", "store", "added_at", "mime_type",
                  "size_bytes", "sha256", "asset_class", "duplicate_group",
                  "verification_status", "notes"]
        values = ["A1", "copy.zip", "2027-01-01T00:00:00Z", "application/zip",
                  "123", "a" * 64, "source_archive", "",
                  "materialized_and_sha256_verified", ""]
        with (root / "LIBRARY" / "EXTERNAL_ASSET_CHECKSUMS.csv").open(
            "w", encoding="utf-8", newline=""
        ) as handle:
            writer = csv.writer(handle)
            writer.writerow(fields)
            writer.writerow(values)
        errors, _ = audit_external_assets(root)
        self.assertTrue(any("invalid external asset byte size" in error for error in errors))

    def test_pointer_record_rejects_non_hex_sha256(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        (root / "LIBRARY").mkdir()
        self.write_empty_external_assets(root)
        fields = ["document_id", "source_git_blob_sha1", "source_size_bytes", "sha256", "snapshot_path"]
        row = {"document_id":"FTDOC-PRIVATE","source_git_blob_sha1":"1"*40,
               "source_size_bytes":"100","sha256":"g"*64,"snapshot_path":""}
        with (root / "LIBRARY" / "MANIFEST.csv").open("w",encoding="utf-8",newline="") as h:
            w=csv.DictWriter(h,fieldnames=fields); w.writeheader(); w.writerow(row)
        errors, _ = audit_manifest(root,require_sha256=True)
        self.assertTrue(any("valid 64-character SHA-256" in error for error in errors))

if __name__ == "__main__":
    unittest.main()
