#!/usr/bin/env python3
"""Tests of scripts/compare_runs.py and of the pinned judgment calls in compare_case.py.
Run: python3 -B scripts/test_compare_runs.py"""
import copy
import json
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import compare_case  # noqa: E402
import compare_runs as cr  # noqa: E402


def base_answer():
    return {
        "version": "x", "input_type": "offer", "buyer": "Example Brand",
        "items": [{"unit": 1, "item": "Onsite placements", "format_id": "U-12", "price_basis_id": "not_stated",
                   "line": "Retail media", "compare_with": "Other onsite units", "cite": ["M-10", "N-2"]},
                  {"unit": 2, "item": "A creator series", "format_id": "U-06", "price_basis_id": "not_stated",
                   "line": "Creator", "compare_with": "Other creator units", "cite": ["M-07"]}],
        "no_native_line": [{"unit": 3, "item": "Challenges", "route": "neither", "cite": ["M-28"]}],
        "outside_the_test": [{"unit": 4, "item": "A fee", "cite": ["S-6.2"]}],
        "not_bought": [{"unit": 5, "item": "A past takeover", "payer": "Viewers", "cite": ["S-6.7"]}],
        "judgment_calls": [{"unit": 2, "gap": "The form does not say who makes the series.",
                            "reading": "As creator media.", "cite": ["M-07"]}],
        "to_confirm": []}


def proposed():
    return {"version": "x", "input_type": "proposed_line",
            "items": [{"unit": 1, "item": "Display sold under the label", "line": "Display", "cite": ["N-2"]}],
            "result": {"value": "Placed", "cite": ["F-1"]}, "judgment_calls": []}


def changed(change, answer=None):
    a = answer or base_answer()
    b = copy.deepcopy(a)
    change(b)
    return [a, b]


class UnitAgreement(unittest.TestCase):
    def agreement(self, change, answer=None):
        ua = cr.unit_agreement(changed(change, answer))
        return ua["agree"], ua["units"], ua["disagree"]

    def test_text_order_and_cites_do_not_matter(self):
        def change(b):
            b["items"].reverse()
            b["items"][0].update(item="other words", compare_with="other words", cite=["N-7"])
        self.assertEqual(self.agreement(change), (5, 5, []))

    def test_each_part_of_the_placement_counts(self):
        for change, unit in ((lambda b: b["items"][0].update(line="Video"), 1),
                             (lambda b: b["items"][0].update(unplaced=True), 1),
                             (lambda b: b["no_native_line"][0].update(route="record"), 3)):
            self.assertEqual(self.agreement(change), (4, 5, [unit]))

    def test_a_unit_that_moves_to_another_section_counts_once(self):
        self.assertEqual(self.agreement(lambda b: b["not_bought"].append(b["items"].pop(0))), (4, 5, [1]))

    def test_a_unit_that_one_run_lacks_does_not_agree(self):
        self.assertEqual(self.agreement(lambda b: b["items"].pop(0)), (4, 5, [1]))

    def test_a_unit_with_two_entries_does_not_agree(self):
        self.assertEqual(self.agreement(lambda b: b["not_bought"].append({"unit": 1}))[2], ["1 (again)"])

    def test_the_result_of_a_proposed_line_is_apart(self):
        a, b = changed(lambda b: b["result"].update(value="Not a boundary", failed_step="F-2"), proposed())
        ua = cr.unit_agreement([a, b])
        self.assertEqual((ua["agree"], ua["units"], ua["result_agrees"]), (1, 1, False))
        self.assertTrue(cr.unit_agreement([a, a])["result_agrees"])
        self.assertIsNone(cr.unit_agreement([base_answer(), base_answer()])["result_agrees"])

    def test_no_unit_in_any_run(self):
        a = dict(proposed(), items=[])
        self.assertEqual(cr.unit_agreement([a, a])["share"], 1.0)

    def test_three_runs_need_all_three(self):
        a, b = changed(lambda b: b["items"][0].update(line="Video"))
        self.assertEqual(cr.unit_agreement([a, a, b])["disagree"], [1])

    def test_an_answer_from_before_0_10_0_is_an_error(self):
        old = {"items": [{"item": "x", "line": "Display", "source": ["words"]}]}
        with self.assertRaises(cr.CompareError) as ctx:
            cr.compare_answers([old, old])
        self.assertIn("v0.9.1", str(ctx.exception))


class Signature(unittest.TestCase):
    def differs(self, change, answer=None):
        return sorted(cr.compare_answers(changed(change, answer))["differences"])

    def test_identical_answers_agree(self):
        result = cr.compare_answers([base_answer(), base_answer()])
        self.assertEqual((result["runs"], result["distinct"], result["differences"]), (2, 1, {}))
        self.assertEqual(result["unit_agreement"]["share"], 1.0)

    def test_free_text_and_order_can_differ(self):
        def change(b):
            b["items"].reverse()
            b["items"][0].update(item="Series", compare_with="Something else")
            b["items"][1]["cite"].reverse()
            b["to_confirm"] = ["Anything"]
        self.assertEqual(self.differs(change), [])

    def test_each_field_that_must_be_the_same(self):
        for change, field in ((lambda b: b["items"][0].update(line="Display"), "unit 1.line"),
                              (lambda b: b["items"][0].update(format_id="U-01"), "unit 1.format_id"),
                              (lambda b: b["items"][0].update(price_basis_id="P-01"), "unit 1.price_basis_id"),
                              (lambda b: b["items"][0]["cite"].append("N-7"), "unit 1.cite"),
                              (lambda b: b["no_native_line"][0].update(route="record"), "unit 3.route"),
                              (lambda b: b.update(buyer="Another brand"), "buyer")):
            self.assertEqual(self.differs(change), [field])
        self.assertIn("unit 1.section", self.differs(lambda b: b["not_bought"].append(b["items"].pop(0))))
        self.assertIn("unit 1.place", self.differs(lambda b: b["items"][0].update(unplaced=True)))

    def test_the_result_of_a_proposed_line(self):
        for change, field in ((lambda b: b["result"].update(value="Not a boundary"), "result.value"),
                              (lambda b: b["result"].update(failed_step="F-2"), "result.failed_step"),
                              (lambda b: b["result"]["cite"].append("F-2"), "result.cite")):
            self.assertEqual(self.differs(change, proposed()), [field])

    def test_three_answers_count_distinct_results(self):
        a, c = changed(lambda b: b["items"][0].update(line="Display"))
        result = cr.compare_answers([a, a, c])
        self.assertEqual((result["runs"], result["distinct"]), (3, 2))

    def test_one_answer_is_an_error(self):
        with self.assertRaises(cr.CompareError):
            cr.compare_answers([base_answer()])


class Judgment(unittest.TestCase):
    PIN = [{"unit": 2, "gap_words": ["who makes"], "status": "draft"}]

    def test_the_number_of_judgment_calls_is_not_compared(self):
        a, b = base_answer(), base_answer()
        b["judgment_calls"] = []
        result = cr.compare_answers([a, b])
        self.assertEqual(result["differences"], {})

    def test_a_pinned_judgment_call_must_be_flagged(self):
        a, b = base_answer(), base_answer()
        b["judgment_calls"] = []
        result = cr.compare_answers([a, b], self.PIN)
        self.assertEqual(result["pinned_not_flagged"][0], [])
        self.assertEqual(len(result["pinned_not_flagged"][1]), 1)

    def test_the_gap_must_hold_the_words(self):
        a = base_answer()
        a["judgment_calls"][0]["gap"] = "Something else."
        result = cr.compare_answers([a, base_answer()], self.PIN)
        self.assertEqual(len(result["pinned_not_flagged"][0]), 1)

    def test_an_unpinned_judgment_call_is_listed_with_its_count(self):
        a, b, c = base_answer(), base_answer(), base_answer()
        c["judgment_calls"] = []
        result = cr.compare_answers([a, b, c])
        self.assertEqual(result["unpinned_judgment_calls"], {"unit 2": 2})
        self.assertEqual(result["differences"], {})
        pinned = cr.compare_answers([a, b, c], self.PIN)
        self.assertEqual(pinned["unpinned_judgment_calls"], {})

    def test_compare_case_checks_pins(self):
        answer = base_answer()
        expected = {"items": [], "judgment_calls": self.PIN}
        lines, bad = compare_case.compare(answer, expected)
        self.assertEqual(bad, 0)
        self.assertIn("flagged", lines[0])
        answer["judgment_calls"] = []
        lines, bad = compare_case.compare(answer, expected)
        self.assertEqual(bad, 1)
        self.assertIn("NOT FLAGGED", lines[0])

    def test_compare_case_pin_with_no_part(self):
        lines, bad = compare_case.compare(base_answer(), {"judgment_calls": [
            {"unit": 9, "gap_words": ["x"], "status": "draft"}]})
        self.assertEqual(bad, 1)
        self.assertIn("no part found", lines[0])

    def test_a_pin_in_a_file_counts_as_a_draft(self):
        with tempfile.TemporaryDirectory() as folder:
            paths = []
            for name, data in (("a.json", base_answer()), ("e.json", {"items": [], "judgment_calls": self.PIN})):
                paths.append(os.path.join(folder, name))
                with open(paths[-1], "w") as handle:
                    json.dump(data, handle)
            self.assertEqual(compare_case.main(["x"] + paths), 0)


class RunFolders(unittest.TestCase):
    def make_run(self, folder, name, answers, model="m1", manifest="a" * 64, form_sha="i", sampling=None):
        run = os.path.join(folder, name)
        os.makedirs(run)
        with open(os.path.join(run, "stamp.json"), "w") as handle:
            json.dump({"manifest_hash": manifest, "protocol_hash": "p", "messages_hash": "m", "vendor": "v",
                       "model_requested": model, "sampling": sampling or {}}, handle)
        for number, answer in enumerate(answers, 1):
            rep = os.path.join(run, "harness", "case-1", "rep-%d" % number)
            os.makedirs(rep)
            with open(os.path.join(rep, "record.json"), "w") as handle:
                json.dump({"key_fields": {"form_sha256": form_sha, "reply_sha256": None}}, handle)
            with open(os.path.join(rep, "answer.json"), "w") as handle:
                json.dump(answer, handle)
        return run

    def test_same_stamps_are_compared(self):
        with tempfile.TemporaryDirectory() as folder:
            run = self.make_run(folder, "r1", [base_answer(), base_answer()])
            text, code = cr.report(cr.collect([run]), folder)
            self.assertEqual(code, 0)
            self.assertIn("Runs: 2. Distinct results: 1.", text)
            self.assertIn("No difference.", text)

    def test_a_difference_gives_exit_code_1(self):
        with tempfile.TemporaryDirectory() as folder:
            other = base_answer()
            other["buyer"] = "x"
            run = self.make_run(folder, "r1", [base_answer(), other])
            text, code = cr.report(cr.collect([run]), folder)
            self.assertEqual(code, 1)
            self.assertIn("DIFFERS buyer", text)

    def test_stamps_that_differ_are_refused(self):
        with tempfile.TemporaryDirectory() as folder:
            one = self.make_run(folder, "r1", [base_answer()])
            for field, kwargs in (("manifest_hash", {"manifest": "b" * 64}), ("form_sha256", {"form_sha": "z"}),
                                  ("sampling", {"sampling": {"top_p": 1}})):
                two = self.make_run(folder, "r-" + field, [base_answer()], **kwargs)
                text, code = cr.report(cr.collect([one, two]), folder)
                self.assertEqual(code, 1, field)
                self.assertIn("REFUSED", text)
                self.assertIn(field, text)

    def test_models_are_compared_apart(self):
        with tempfile.TemporaryDirectory() as folder:
            one = self.make_run(folder, "r1", [base_answer(), base_answer()], model="m1")
            two = self.make_run(folder, "r2", [base_answer(), base_answer()], model="m2")
            text, code = cr.report(cr.collect([one, two]), folder)
            self.assertEqual(code, 0)
            self.assertIn("model m1", text)
            self.assertIn("model m2", text)

    def test_a_folder_with_no_stamp_is_an_error(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(cr.CompareError):
                cr.collect([folder])

    def test_the_corrected_answer_is_read_unless_first_is_asked(self):
        with tempfile.TemporaryDirectory() as folder:
            run = self.make_run(folder, "r1", [base_answer(), base_answer()])
            fixed = base_answer()
            fixed["buyer"] = "corrected"
            with open(os.path.join(run, "harness", "case-1", "rep-2", "answer.corrected.json"), "w") as handle:
                json.dump(fixed, handle)
            self.assertEqual(cr.report(cr.collect([run]), folder)[1], 1)
            self.assertEqual(cr.report(cr.collect([run], first=True), folder)[1], 0)

    def test_old_answers_are_refused(self):
        with tempfile.TemporaryDirectory() as folder:
            old = {"items": [{"item": "x", "line": "Display"}]}
            text, code = cr.report(cr.collect([self.make_run(folder, "r1", [old, old])]), folder)
            self.assertEqual(code, 1)
            self.assertIn("REFUSED: an entry of items has no unit number", text)

    def test_pins_from_the_cases_folder(self):
        with tempfile.TemporaryDirectory() as folder:
            os.makedirs(os.path.join(folder, "cases", "case-1"))
            with open(os.path.join(folder, "cases", "case-1", "expected.json"), "w") as handle:
                json.dump({"items": [], "judgment_calls": Judgment.PIN}, handle)
            silent = base_answer()
            silent["judgment_calls"] = []
            run = self.make_run(folder, "r1", [base_answer(), silent])
            text, code = cr.report(cr.collect([run]), os.path.join(folder, "cases"))
            self.assertEqual(code, 1)
            self.assertIn("PINNED judgment call not flagged", text)


if __name__ == "__main__":
    unittest.main()
