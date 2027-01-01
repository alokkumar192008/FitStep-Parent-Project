import csv
import hashlib
import tempfile
import unittest
from pathlib import Path

from scripts.library_audit import audit_manifest, git_blob_sha1


class LibraryAuditTests(unittest.TestCase):
    def make_root(self, content: bytes, expected_sha1: str | None = None, expected_sha256: str | None = None):
        temp = tempfile.TemporaryDirectory()
        root = Path(temp.name)
        snapshot = root / "LIBRARY" / "SOURCE_SNAPSHOTS" / "doc.md"
        snapshot.parent.mkdir(parents=True)
        snapshot.write_bytes(content)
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
        fields = ["document_id", "source_git_blob_sha1", "source_size_bytes", "sha256", "snapshot_path"]
        row = {"document_id":"FTDOC-PRIVATE","source_git_blob_sha1":"1"*40,
               "source_size_bytes":"100","sha256":"2"*64,"snapshot_path":""}
        with (root / "LIBRARY" / "MANIFEST.csv").open("w",encoding="utf-8",newline="") as h:
            w=csv.DictWriter(h,fieldnames=fields); w.writeheader(); w.writerow(row)
        errors, report=audit_manifest(root,require_sha256=True)
        self.assertEqual(errors,[])
        self.assertEqual(report["private_pointer_records"],1)


if __name__ == "__main__":
    unittest.main()
