#!/usr/bin/env python3
"""Tests of the cases in tests/cases/ (the skill) and tests/helper_cases/ (the helper).
Run: python3 -B scripts/test_cases.py
They test the form of the files. They do not show that a form or an expected value is
right. Standard library only. No network. No model."""
import importlib.util
import json
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from harness import cases as cases_mod  # noqa: E402


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


cd = load(os.path.join(ROOT, "skill", "media-line-form", "scripts", "check_draft.py"), "check_draft")
cf = load(os.path.join(HERE, "check_form.py"), "check_form")
UNITS = cf.load_units()
CASES = cases_mod.all_case_names(ROOT)
HELPER = os.path.join(ROOT, "tests", "helper_cases")
KEYS = {"unit", "name", "line", "line_not", "route", "cites", "hosts", "counter"}
PLACES = {"unplaced", "no_native_line", "not_bought", "outside_the_test"}


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as handle:
        return handle.read()


def quotes(form_text):
    return [q for unit in cd.read_form(form_text)[1]["units"] for q in unit.get("quote", [])]


def quotes_not_in(form_text, seller_text):
    text = cd.norm_text(seller_text)
    return [q for q in quotes(form_text) if not cd.find_quote(text, cd.norm_text(q))]


def checked(case):
    return json.loads(cases_mod.check_form(ROOT, case).text)


class SkillCases(unittest.TestCase):
    def test_each_quote_is_in_the_text_and_each_unit_has_one(self):
        count = 0
        for name in CASES:
            case = cases_mod.load_case(ROOT, name)
            units = cd.read_form(case.form_text())[1]["units"]
            if case.input_text is None:
                self.assertEqual(quotes(case.form_text()), [], name)
                continue
            self.assertEqual(quotes_not_in(case.form_text(), case.input_text), [], name)
            for unit in units:
                self.assertTrue(unit.get("quote"), "%s, unit %s" % (name, unit["unit"]))
                count += 1
        self.assertGreater(count, 60)

    def test_a_quote_that_is_not_in_the_text_is_found(self):
        case = cases_mod.load_case(ROOT, "06-playable-ad")
        bad = case.form_text().replace("We charge per install", "We charge per download")
        self.assertEqual(quotes_not_in(bad, case.input_text), ["We charge per download"])

    def test_each_expected_value_names_a_unit_of_the_form(self):
        for name in CASES:
            case = cases_mod.load_case(ROOT, name)
            self.assertTrue(case.expected_path, name)
            expected = json.loads(read(case.expected_path))
            self.assertEqual(expected["case"], name)
            form = checked(case)
            numbers = [u["unit"] for u in form["units"]]
            given = [item["unit"] for item in expected.get("items", [])]
            self.assertEqual(len(given), len(set(given)), name)
            self.assertTrue(given or "result" in expected, name)
            self.assertEqual("result" in expected, form["type"] == "proposed_line", name)
            for item in expected.get("items", []):
                self.assertIn(item["unit"], numbers, name)
                self.assertEqual(set(item) - KEYS, set(), name)

    def test_no_expected_value_conflicts_with_the_facts_of_the_form(self):
        for name in CASES:
            case = cases_mod.load_case(ROOT, name)
            units = {u["unit"]: u for u in checked(case)["units"]}
            for item in json.loads(read(case.expected_path)).get("items", []):
                unit = units[item["unit"]]
                value = item.get("line", {}).get("value", [])
                wanted = set(value if isinstance(value, list) else [value])
                if not wanted:
                    continue
                if unit.get("payment") == "paid_to_buyer":
                    self.assertEqual(wanted, {"outside_the_test"}, name)
                elif unit.get("status") == "past_buy" or unit.get("payer") not in (None, "buyer", "not stated"):
                    self.assertEqual(wanted, {"not_bought"}, name)
                elif unit.get("payer") == "buyer" and unit.get("status") == "offered_now":
                    self.assertNotIn("not_bought", wanted, name)

    def test_each_place_and_line_has_a_known_name(self):
        mapping = read("data", "mapping.yaml").lower()
        for name in CASES:
            case = cases_mod.load_case(ROOT, name)
            for item in json.loads(read(case.expected_path)).get("items", []):
                value = item.get("line", {}).get("value", [])
                for line in value if isinstance(value, list) else [value]:
                    if line != "TV or CTV":
                        self.assertTrue(line in PLACES or line.lower() in mapping, "%s: %s" % (name, line))


class HelperCases(unittest.TestCase):
    def folders(self):
        return sorted(os.listdir(HELPER))

    def forms(self, folder):
        return sorted(f for f in os.listdir(os.path.join(HELPER, folder)) if f.startswith("expected_form"))

    def test_each_case_has_a_text_a_result_and_a_form(self):
        self.assertEqual(len(self.folders()), 7)
        for folder in self.folders():
            files = os.listdir(os.path.join(HELPER, folder))
            self.assertLessEqual({"input.md", "expected.md"}, set(files), folder)
            self.assertTrue(self.forms(folder), folder)

    def test_no_case_is_in_both_folders(self):
        self.assertEqual(set(self.folders()) & set(CASES), set())

    def test_each_expected_form_is_good_and_quotes_the_text(self):
        for folder in self.folders():
            text = cases_mod.strip_heading(read("tests", "helper_cases", folder, "input.md"))
            has_reply = os.path.exists(os.path.join(HELPER, folder, "reply.md"))
            for name in self.forms(folder):
                form = read("tests", "helper_cases", folder, name)
                errors = [e[0] for e in cf.check_form(form, UNITS)[0]]
                # With no reply, nobody confirmed the form, so it must stay a draft.
                self.assertEqual(errors, [] if has_reply else ["draft"], folder)
                self.assertEqual(quotes_not_in(form, text), [], folder)

    def test_the_expected_results_name_no_mapping_row(self):
        for folder in self.folders():
            self.assertEqual(re.findall(r"\bM-\d{2}\b", read("tests", "helper_cases", folder, "expected.md")), [], folder)


if __name__ == "__main__":
    unittest.main()
