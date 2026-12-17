#!/usr/bin/env python3
"""Tests of check_form.py. Standard library only. No network.

tests/form_fixtures/fail/EXPECTED.json gives the code of the one error of each fail
fixture, and words of its message. tests/form_fixtures/pass/NOTES.json says what each
pass fixture shows.
"""
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FIXTURES = os.path.join(ROOT, "tests", "form_fixtures")
EXAMPLES = os.path.join(ROOT, "forms", "examples")
SCRIPT = os.path.join(HERE, "check_form.py")


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


cf = load("check_form", SCRIPT)
UNITS = cf.load_units()


def read(*parts):
    with open(os.path.join(*parts), encoding="utf-8", newline="") as handle:
        return handle.read()


def files(folder):
    return sorted(n for n in os.listdir(folder) if n not in ("EXPECTED.json", "NOTES.json"))


def checked(name, folder=os.path.join(FIXTURES, "pass")):
    errors, form, notices = cf.check_form(read(folder, name), UNITS)
    assert not errors, errors
    return form, notices


class Fixtures(unittest.TestCase):
    def test_each_fail_fixture_gives_its_one_error(self):
        expected = json.loads(read(FIXTURES, "fail", "EXPECTED.json"))
        self.assertEqual(sorted(expected), files(os.path.join(FIXTURES, "fail")))
        for name, want in expected.items():
            with self.subTest(name):
                errors, form, _ = cf.check_form(read(FIXTURES, "fail", name), UNITS)
                self.assertEqual([e[0] for e in errors], [want["code"]], errors)
                self.assertIn(want["message_has"], errors[0][2])
                self.assertIsNone(form)

    def test_each_error_has_a_fail_fixture(self):
        expected = json.loads(read(FIXTURES, "fail", "EXPECTED.json"))
        self.assertEqual(set(cf.ERRORS), {want["code"] for want in expected.values()})

    def test_the_pass_fixtures_pass(self):
        self.assertEqual(sorted(json.loads(read(FIXTURES, "pass", "NOTES.json"))),
                         files(os.path.join(FIXTURES, "pass")))
        for name in files(os.path.join(FIXTURES, "pass")):
            with self.subTest(name):
                checked(name)

    def test_a_bad_unit_number_does_not_stop_the_script(self):
        for number in ({}, [], None, "1", True):
            data = json.loads(read(FIXTURES, "pass", "offer_json.json"))
            data["units"][0]["unit"] = number
            errors, _, _ = cf.check_form(json.dumps(data), UNITS)
            self.assertEqual([e[0] for e in errors], ["unit_numbers"])

    def test_several_errors_are_all_reported(self):
        text = read(FIXTURES, "fail", "counter_missing.txt").replace("Payment: money\n", "")
        errors, _, _ = cf.check_form(text, UNITS)
        self.assertEqual([e[0] for e in errors], ["missing_field", "missing_field"])


class CheckedForm(unittest.TestCase):
    def test_the_quotes_are_left_out(self):
        form, _ = checked("offer_with_a_quoted_price.txt")
        self.assertNotIn("$5", json.dumps(form))
        self.assertNotIn("quote", form["units"][0])
        self.assertEqual((form["units"][0]["format_id"], form["units"][0]["price_basis_id"]), ("U-01", "P-01"))

    def test_the_examples_are_the_same_in_both_formats(self):
        names = sorted(n[:-4] for n in os.listdir(EXAMPLES) if n.endswith(".txt"))
        self.assertEqual(len(names), 4)
        for name in names:
            with self.subTest(name):
                self.assertEqual(checked(name + ".txt", EXAMPLES), checked(name + ".json", EXAMPLES))

    def test_the_layout_does_not_change_the_facts(self):
        form, _ = checked("layout_is_free.txt")
        plain, _ = checked("offer_with_a_quoted_price.txt")
        self.assertEqual(form["units"], plain["units"])

    def test_the_names_of_the_seller_become_seller(self):
        form, _ = checked("seller_by_name.txt")
        self.assertEqual(form["units"][0]["counter"], "seller")
        self.assertEqual(form["units"][0]["hosts"], ["seller", "The game's publisher"])

    def test_a_changed_fact_changes_the_hash(self):
        text = read(FIXTURES, "pass", "offer_with_a_quoted_price.txt")
        one = cf.check_form(text, UNITS)[1]["form_sha256"]
        two = cf.check_form(text.replace("Payer: buyer", "Payer: seller"), UNITS)[1]["form_sha256"]
        self.assertNotEqual(one, two)


class SlotAndAlsoSoldBy(unittest.TestCase):
    def change(self, extra):
        text = read(FIXTURES, "pass", "offer_with_a_quoted_price.txt")
        return cf.check_form(text.replace("Payer: buyer", "Payer: buyer\n" + extra, 1), UNITS)

    def test_they_are_in_the_checked_form(self):
        errors, form, _ = self.change("Slot: Yes\nAlso sold by: A national news site")
        self.assertEqual(errors, [])
        self.assertEqual((form["units"][0]["slot"], form["units"][0]["also_sold_by"]), ("yes", "A national news site"))

    def test_they_accept_the_fixed_words(self):
        for extra in ("Slot: not stated", "Also sold by: none", "Also sold by: not stated"):
            self.assertEqual(self.change(extra)[0], [], extra)

    def test_they_reject_other_words(self):
        for extra, code in (("Slot: maybe", "bad_value"), ("Also sold by: unknown", "wrong_word")):
            self.assertEqual([e[0] for e in self.change(extra)[0]], [code], extra)

    def test_words_for_no_other_seller_are_not_a_name(self):
        for text in ("no one", "No one.", "nobody", "no", "No other seller", "no others", "none that I know of",
                     "nobody else sells it", "No known sellers", "There is no other seller", "only us",
                     "We are the only seller"):
            self.assertEqual([e[0] for e in self.change("Also sold by: " + text)[0]], ["write_none"], text)

    def test_a_real_name_that_starts_the_same_way_passes(self):
        for text in ("Nobody Studios", "No Frills Media", "Nordic News", "Only News Network", "None Such Media",
                     "Other retailers"):
            self.assertEqual(self.change("Also sold by: " + text)[0], [], text)

    def test_the_message_for_an_empty_optional_field(self):
        for extra, has in (("Also sold by:", '"none" or "not stated"'), ("Slot:", 'Write "not stated"'),
                           ("Where:", 'Write "not stated"'), ("Reward of:", "Write a value")):
            errors = self.change(extra)[0]
            self.assertEqual([e[0] for e in errors], ["empty_field"], extra)
            self.assertIn(has, errors[0][2])

    def test_the_optional_fields_are_never_required(self):
        needed = cf.REQUIRED_TOP + cf.REQUIRED_UNIT + cf.REQUIRED_OFFER_UNIT + cf.REQUIRED_PROPOSAL + cf.PROPOSAL_NEEDS
        needed += [name for names in cf.NEEDS.values() for name in names] + ["buyer", "reported_results"]
        self.assertFalse(cf.OPTIONAL & set(needed))


class LabelLookup(unittest.TestCase):
    def test_the_units_come_from_the_entry(self):
        for name, folder in (("mobile-gaming.proposed-line.txt", EXAMPLES),
                             ("label_spelling.txt", os.path.join(FIXTURES, "pass"))):
            form, notices = checked(name, folder)
            self.assertEqual([u["format_id"] for u in form["units"]], ["U-01", "U-02", "U-03"])
            self.assertEqual([u["unit"] for u in form["units"]], [1, 2, 3])
            self.assertTrue(all(u["from_label"] and u["counter"] == "not stated" for u in form["units"]))
            self.assertTrue(form["label_lookup"]["found"])
            self.assertEqual(len(notices), 1)

    def test_a_label_with_no_entry_gives_a_notice_and_no_units(self):
        form, notices = checked("label_with_no_entry.txt")
        self.assertEqual(form["units"], [])
        self.assertFalse(form["label_lookup"]["found"])
        self.assertIn("no entry for the label 'gaming'", notices[0])

    def test_no_lookup_if_the_form_lists_units(self):
        form, notices = checked("label_and_units.txt")
        self.assertEqual((len(form["units"]), notices), (1, []))
        self.assertNotIn("label_lookup", form)


class SameAsTheOtherFiles(unittest.TestCase):
    def test_the_schema_has_the_same_fields_and_values(self):
        schema = json.loads(read(ROOT, "schema", "input_form.schema.draft.json"))
        unit, proposal = schema["$defs"]["unit"], schema["$defs"]["proposal"]
        self.assertEqual(set(schema["properties"]), set(cf.TOP_FIELDS))
        self.assertEqual(set(unit["properties"]), set(cf.UNIT_FIELDS))
        self.assertEqual(set(proposal["properties"]), set(cf.PROPOSAL_FIELDS))
        self.assertEqual(set(schema["required"]), set(cf.REQUIRED_TOP) | {"input_form", "units"})
        self.assertEqual(set(unit["required"]), set(cf.REQUIRED_UNIT) | {"unit"})
        self.assertEqual(set(proposal["required"]), set(cf.REQUIRED_PROPOSAL))
        offer = schema["then"]["properties"]["units"]["items"]["required"]
        self.assertEqual(set(offer), set(cf.REQUIRED_OFFER_UNIT))
        self.assertEqual(set(schema["else"]["properties"]["units"]["items"]["properties"]), set(cf.EVIDENCE))
        yes_no = schema["$defs"]["yesNo"]["enum"]
        for part in (schema, unit, proposal):
            for name, rule in part["properties"].items():
                values = rule.get("enum", yes_no if rule.get("$ref") == "#/$defs/yesNo" else None)
                self.assertEqual(values, cf.VALUES.get(name), name)
        for part, needs in ((unit, cf.NEEDS), (proposal, {k: v for k, v in cf.NEEDS.items() if k != "reward"})):
            found = {}
            for rule in part["allOf"]:
                found.setdefault(rule["if"]["required"][0], []).extend(rule["then"]["required"])
            found.pop("status", None)
            for first, others in needs.items():
                extra = cf.PROPOSAL_NEEDS if part is proposal else []
                self.assertEqual(set(found[first]), set(others + extra), first)
        limits = unit["properties"]["description"]
        self.assertEqual((limits["minLength"], limits["maxLength"]), (cf.MIN_TEXT, cf.MAX_DESCRIPTION))

    def test_check_py_reads_the_unit_file_the_same_way(self):
        check = load("check", os.path.join(ROOT, "skill", "media-line-test", "scripts", "check.py"))
        self.assertEqual(check.load_data(cf.UNITS_FILE), UNITS)
        self.assertEqual(check.PRICE_TEXT.pattern, cf.AMOUNT.pattern)

    def test_no_word_of_a_format_lets_the_user_choose_a_line(self):
        for word in ("performance", "retail media"):
            self.assertIsNone(cf.find_entry(UNITS["others"], "U-", word))

    def test_each_decision_term_uses_fields_that_exist(self):
        text = read(ROOT, "line-test", "DECISION_TERMS.md")
        rows = [line.split(" | ") for line in text.split("\n") if line.startswith("| **")]
        self.assertEqual(len(rows), 17)
        for row in rows:
            self.assertEqual(len(row), 5, row[0])  # term, field, yes, no, not stated
            fields = re.findall(r"`([a-z_]+)`", row[1])
            self.assertTrue(fields, row[0])
            for field in fields:
                self.assertIn(field, cf.UNIT_FIELDS + cf.PROPOSAL_FIELDS, row[0])

    def test_the_document_lists_each_field(self):
        text = read(ROOT, "forms", "INPUT_FORM.md")
        for field in set(cf.TOP_FIELDS + cf.UNIT_FIELDS + cf.PROPOSAL_FIELDS):
            self.assertIn("\n| `%s` |" % field, text)
        for code in cf.ERRORS:
            self.assertIn("\n| `%s` |" % code, text)


class CommandLine(unittest.TestCase):
    def run_it(self, *args):
        return subprocess.run([sys.executable, "-B", SCRIPT] + list(args), capture_output=True, text=True)

    def test_exit_codes_and_the_out_file(self):
        with tempfile.TemporaryDirectory() as folder:
            out = os.path.join(folder, "checked.json")
            good = self.run_it(os.path.join(EXAMPLES, "retailer-hub.offer.txt"), "--out", out)
            self.assertEqual(good.returncode, 0, good.stderr)
            self.assertEqual(len(json.loads(read(out))["units"]), 6)
            os.remove(out)
            bad = self.run_it(os.path.join(FIXTURES, "fail", "free_text.txt"), "--out", out)
            self.assertEqual(bad.returncode, 1)
            self.assertIn("[not_a_form]", bad.stdout)
            self.assertIn("media-line-form", bad.stdout)
            self.assertFalse(os.path.exists(out))
        self.assertEqual(self.run_it().returncode, 2)
        self.assertEqual(self.run_it(os.path.join(FIXTURES, "no-such-file")).returncode, 2)


if __name__ == "__main__":
    unittest.main()
