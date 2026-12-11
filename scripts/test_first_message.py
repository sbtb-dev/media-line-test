#!/usr/bin/env python3
"""Tests of scripts/check_first_message.py. They run the fixtures in
tests/first_message_fixtures/.

A pass fixture must give no finding. A fail fixture must give exactly the checks that
its field "_expect_checks" lists. A pass fixture whose name ends in "not_caught" holds a
known miss of the check: the check cannot catch it, and its "_note" says why.
Run: python3 -B scripts/test_first_message.py
"""
import glob
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import check_first_message as cfm  # noqa: E402

FIXTURES = os.path.join(ROOT, "tests", "first_message_fixtures")
NAMES = cfm.line_names(cfm.load_data(cfm.MAPPING))


def load(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


class Fixtures(unittest.TestCase):
    def run_fixture(self, path):
        data = load(path)
        return data, cfm.check(data["message"], data["questions"], data.get("reading"), NAMES)

    def test_pass_fixtures_have_no_finding(self):
        files = sorted(glob.glob(os.path.join(FIXTURES, "pass", "*.json")))
        self.assertGreaterEqual(len(files), 4)
        for path in files:
            data, findings = self.run_fixture(path)
            self.assertEqual(findings, [], os.path.basename(path))

    def test_fail_fixtures_give_their_checks_and_no_other(self):
        files = sorted(glob.glob(os.path.join(FIXTURES, "fail", "*.json")))
        self.assertGreaterEqual(len(files), 6)
        for path in files:
            data, findings = self.run_fixture(path)
            self.assertEqual(sorted(f["check"] for f in findings), sorted(data["_expect_checks"]),
                             os.path.basename(path))

    def test_each_known_miss_has_a_not_caught_fixture_with_a_note(self):
        misses = glob.glob(os.path.join(FIXTURES, "pass", "*not_caught.json"))
        self.assertGreaterEqual(len(misses), 6)
        for path in misses:
            self.assertTrue(load(path).get("_note"), os.path.basename(path))
        # Each rule has at least one known miss.
        text = " ".join(load(p)["_note"] for p in misses)
        for rule in ("(I-13)", "(I-13, I-21)", "(I-21)", "(I-14)"):
            self.assertIn(rule, text)

    def test_findings_name_the_rule(self):
        data = load(os.path.join(FIXTURES, "fail", "fail_four_questions.json"))
        findings = cfm.check(data["message"], data["questions"], data["reading"], NAMES)
        self.assertEqual(findings[0]["rule"], "I-13")
        data = load(os.path.join(FIXTURES, "fail", "fail_question_offers_lines.json"))
        self.assertEqual(cfm.check(data["message"], data["questions"], None, NAMES)[0]["rule"], "I-14")

    def test_every_rule_id_exists_in_the_instructions_data(self):
        spec_ids = {e["id"] for e in cfm.load_data(os.path.join(ROOT, "data", "instructions.yaml"))["others"]}
        for rule in ("I-13", "I-14", "I-21"):
            self.assertIn(rule, spec_ids)

    def test_line_names_come_from_the_mapping(self):
        for name in ("Display", "Video", "Sponsorship", "Out-of-home", "CTV"):
            self.assertIn(name, NAMES)
        self.assertNotIn("No native line", NAMES)

    def test_the_cli_exit_codes(self):
        import subprocess
        import tempfile
        with tempfile.TemporaryDirectory() as folder:
            for kind, code in (("pass/pass_offer_two_questions", 0), ("fail/fail_four_questions", 1)):
                data = load(os.path.join(FIXTURES, kind + ".json"))
                paths = {}
                for key, value in (("message", data["message"]), ("questions", json.dumps(data["questions"])),
                                   ("reading", json.dumps(data["reading"]))):
                    paths[key] = os.path.join(folder, key)
                    with open(paths[key], "w", encoding="utf-8") as handle:
                        handle.write(value)
                result = subprocess.run([sys.executable, "-B", os.path.join(HERE, "check_first_message.py"),
                                         "--message", paths["message"], "--questions", paths["questions"],
                                         "--reading", paths["reading"]], capture_output=True, text=True)
                self.assertEqual(result.returncode, code, result.stdout)


if __name__ == "__main__":
    unittest.main()
