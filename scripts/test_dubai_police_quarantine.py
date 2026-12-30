import importlib.util
import json
import pathlib
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name("validate_dubai_police_candidates.py")
SPEC = importlib.util.spec_from_file_location("dubai_police_validator", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class DubaiPoliceQuarantineTests(unittest.TestCase):
    def test_current_candidate_register_is_quarantined(self):
        payload = MODULE.load_candidates()
        self.assertEqual(payload["publication_status"], "quarantine_only")
        self.assertGreaterEqual(len(payload["candidates"]), 1)

    def test_duplicate_external_reference_is_rejected(self):
        payload = MODULE.load_candidates()
        payload["candidates"].append(dict(payload["candidates"][0]))
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "candidates.json"
            path.write_text(json.dumps(payload), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate external reference"):
                MODULE.load_candidates(path)

    def test_missing_evidence_url_is_rejected(self):
        payload = MODULE.load_candidates()
        payload["candidates"][0]["evidence_urls"] = []
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "candidates.json"
            path.write_text(json.dumps(payload), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "traceable evidence URLs"):
                MODULE.load_candidates(path)

    def test_candidate_cannot_be_marked_verified(self):
        payload = MODULE.load_candidates()
        payload["candidates"][0]["status"] = "verified"
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "candidates.json"
            path.write_text(json.dumps(payload), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "publication status"):
                MODULE.load_candidates(path)

    def test_non_https_evidence_url_is_rejected(self):
        payload = MODULE.load_candidates()
        payload["candidates"][0]["evidence_urls"] = ["http://example.com/notice"]
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "candidates.json"
            path.write_text(json.dumps(payload), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "absolute HTTPS"):
                MODULE.load_candidates(path)


    def test_feed_object_items_detect_quarantine_leak(self):
        payload = MODULE.load_candidates()
        ref = payload["candidates"][0]["external_ref"]
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "data.json"
            path.write_text(json.dumps({"updated": "2026-12-30", "items": [
                {"id": "dubai-police-" + ref}
            ]}), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "quarantine leakage"):
                MODULE.assert_no_quarantine_leak(payload, path)

    def test_json_string_wrapped_feed_detects_quarantine_leak(self):
        payload = MODULE.load_candidates()
        ref = payload["candidates"][0]["external_ref"]
        inner = json.dumps({"updated": "2026-12-30", "items": [
            {"id": "dubai-police-" + ref}
        ]})
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "data.json"
            path.write_text(json.dumps(inner), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "quarantine leakage"):
                MODULE.assert_no_quarantine_leak(payload, path)

if __name__ == "__main__":
    unittest.main()
