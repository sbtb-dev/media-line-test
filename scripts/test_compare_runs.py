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
    with open(os.path.join(ROOT, "tests", "check_fixtures", "pass", "pass_reading_confirmed.json"),
              encoding="utf-8") as handle:
        data = json.load(handle)
    data = {k: v for k, v in data.items() if not k.startswith("_")}
    data["items"].append({
        "item": "A creator series", "format": "creator", "line": "Creator", "compare_with": "Other creator units",
        "cite": ["M-14"], "source": ["a creator series with the players"]})
    data["no_native_line"] = [{
        "item": "Challenges", "route": "neither", "cite": ["M-28"], "source": ["challenges built around the brand"]}]
    data["judgment_calls"] = [{
        "item": "A creator series", "gap": "The text does not say who makes the series.", "reading": "As creator media.",
        "cite": ["M-14"]}]
    return data


def proposed():
    return {"version": "x", "input_type": "proposed_line",
            "items": [{"item": "A gaming line", "line": "Each unit in its own line", "cite": ["N-2"]}],
            "result": {"value": "Placed", "cite": ["F-1"]}, "judgment_calls": []}


class PartAgreement(unittest.TestCase):
    def test_same_answers_agree_in_every_part(self):
        pa = cr.part_agreement([base_answer(), copy.deepcopy(base_answer())])
        self.assertEqual(pa["agree"], pa["parts"])
        self.assertEqual(pa["share"], 1.0)
        self.assertEqual(pa["disagree"], [])

    def test_text_and_order_do_not_matter(self):
        a = base_answer()
        b = copy.deepcopy(a)
        b["items"].reverse()
        b["items"][0]["item"] = "other words"
        b["items"][0]["compare_with"] = "other words"
        self.assertEqual(cr.part_agreement([a, b])["share"], 1.0)

    def test_a_different_line_is_one_part_that_does_not_agree(self):
        a = base_answer()
        b = copy.deepcopy(a)
        b["items"][0]["line"] = "Video"
        pa = cr.part_agreement([a, b])
        self.assertEqual(pa["parts"] - pa["agree"], 1)
        self.assertLess(pa["share"], 1.0)

    def test_a_part_that_one_run_lacks_does_not_agree(self):
        a = base_answer()
        b = copy.deepcopy(a)
        removed = b["items"].pop()
        pa = cr.part_agreement([a, b])
        self.assertEqual(pa["parts"] - pa["agree"], 1)
        self.assertTrue(any(removed["source"][0].lower() in name for name in pa["disagree"]))

    def test_placed_against_unplaced_does_not_agree(self):
        a = base_answer()
        b = copy.deepcopy(a)
        b["items"][0]["unplaced"] = True
        self.assertEqual(cr.part_agreement([a, b])["parts"] - cr.part_agreement([a, b])["agree"], 1)

    def test_the_result_of_a_proposed_line_is_a_part(self):
        a, b = proposed(), proposed()
        self.assertEqual(cr.part_agreement([a, b])["share"], 1.0)
        b["result"]["value"] = "Not a boundary"
        b["result"]["failed_step"] = "F-2"
        pa = cr.part_agreement([a, b])
        self.assertIn("result", pa["disagree"])

    def test_the_case_09_shape(self):
        # Three items placed in one run, one unplaced item in the other: the result
        # agrees, the items do not.
        a = {"items": [{"item": "d", "line": "Display"}, {"item": "v", "line": "Video"}],
             "result": {"value": "Placed"}}
        b = {"items": [{"item": "units", "unplaced": True, "reason": "x"}], "result": {"value": "Placed"}}
        pa = cr.part_agreement([a, b])
        self.assertEqual((pa["agree"], pa["parts"]), (1, 4))
        self.assertNotIn("result", pa["disagree"])

    def offer(self, *entries):
        return {"input_type": "offer", "items": [
            {"item": "x", "line": line, "source": [quote]} for quote, line in entries]}

    def test_quotes_cut_at_other_points_are_the_same_part(self):
        a = self.offer(("You can have a display banner on the home screen of the game.", "Display"))
        b = self.offer(("a display banner on the home screen of the game", "Display"))
        pa = cr.part_agreement([a, b])
        self.assertEqual((pa["parts"], pa["agree"]), (1, 1))

    def test_the_same_part_with_another_line_does_not_agree(self):
        a = self.offer(("targeted with our first-party gaming audience data", "That line's targeting"))
        b = self.offer(("targeted with our first-party gaming audience data", "Display or video, by format"))
        pa = cr.part_agreement([a, b])
        self.assertEqual((pa["parts"], pa["agree"]), (1, 0))

    def test_different_quotes_are_different_parts(self):
        a = self.offer(("display banners on other sites", "Display"), ("video spots on other sites", "Video"))
        b = self.offer(("display banners on other sites", "Display"))
        pa = cr.part_agreement([a, b])
        self.assertEqual((pa["parts"], pa["agree"]), (2, 1))

    def test_two_parts_of_one_run_are_not_merged(self):
        a = self.offer(("display banners and video spots", "Display"), ("video spots", "Video"))
        b = self.offer(("display banners and video spots", "Display"), ("video spots", "Video"))
        pa = cr.part_agreement([a, b])
        self.assertEqual((pa["parts"], pa["agree"]), (2, 2))

    def test_a_short_quote_is_too_small_to_match(self):
        a = self.offer(("ads", "Display"))
        b = self.offer(("ads and more words of the input", "Display"))
        pa = cr.part_agreement([a, b])
        self.assertEqual(pa["parts"], 2)

    def test_overlapping_quotes_of_two_parts_can_be_taken_for_one_not_caught(self):
        # Known limit: a part whose quote holds the quote of another part, in another run
        # with only one of them, is matched with the first group that fits.
        a = self.offer(("display banners on other sites and video spots", "Display"))
        b = self.offer(("video spots", "Video"))
        pa = cr.part_agreement([a, b])
        self.assertEqual((pa["parts"], pa["agree"]), (1, 0))  # one part, with two lines

    def test_compare_answers_carries_the_measure(self):
        result = cr.compare_answers([base_answer(), copy.deepcopy(base_answer())])
        self.assertEqual(result["part_agreement"]["share"], 1.0)


class Signature(unittest.TestCase):
    def differs(self, change, answer=None):
        a = answer or base_answer()
        b = copy.deepcopy(a)
        change(b)
        result = cr.compare_answers([a, b])
        return result["differences"], result

    def test_identical_answers_agree(self):
        result = cr.compare_answers([base_answer(), base_answer()])
        self.assertEqual((result["runs"], result["distinct"], result["differences"]), (2, 1, {}))

    def test_free_text_and_order_can_differ(self):
        def change(b):
            b["items"][0]["item"] = "Hub placements"
            b["items"][0]["compare_with"] = "Something else"
            b["items"][1]["item"] = "Series"
            b["items"].reverse()
            b["to_confirm"] = ["Anything"]
            b["not_bought"][0]["item"] = "The old takeover"
            b["no_native_line"][0]["item"] = "Brand challenges"
        diff, _ = self.differs(change)
        self.assertEqual(diff, {})

    def test_a_different_line_is_a_difference(self):
        diff, result = self.differs(lambda b: b["items"][0].update(line="Display"))
        self.assertEqual(len(diff), 1)
        self.assertIn(".line", list(diff)[0])
        self.assertEqual(result["distinct"], 2)

    def test_a_different_section_is_a_difference(self):
        def change(b):
            b["outside_the_test"].append(b["items"].pop(1))
        diff, _ = self.differs(change)
        self.assertTrue(any(k.startswith("part[") for k in diff))
        self.assertIn("split.items", diff)

    def test_placed_against_unplaced_is_a_difference(self):
        diff, _ = self.differs(lambda b: b["items"][0].update(unplaced=True))
        self.assertTrue(any(k.endswith(".place") for k in diff))

    def test_a_different_route(self):
        diff, _ = self.differs(lambda b: b["no_native_line"][0].update(route="a record"))
        self.assertTrue(any(k.endswith(".route") for k in diff))

    def test_a_different_cite_set(self):
        diff, _ = self.differs(lambda b: b["items"][0]["cite"].append("N-2"))
        self.assertTrue(any(k.endswith(".cite") for k in diff))

    def test_the_order_of_cites_does_not_matter(self):
        def change(b):
            b["items"][0]["cite"] = ["N-2", "M-10"]
        a = base_answer()
        a["items"][0]["cite"] = ["M-10", "N-2"]
        b = copy.deepcopy(a)
        change(b)
        self.assertEqual(cr.compare_answers([a, b])["differences"], {})

    def test_a_different_source_set(self):
        diff, _ = self.differs(lambda b: b["items"][0]["source"].append("a new quote"))
        self.assertIn("split.items", diff)

    def test_not_a_part_and_its_reason(self):
        diff, _ = self.differs(lambda b: b["not_a_part"][0].update(reason="context"))
        self.assertIn("split.not_a_part", diff)

    def test_reading_status_and_corrections(self):
        diff, _ = self.differs(lambda b: b["reading"].update(status="not_confirmed"))
        self.assertIn("reading.status", diff)
        diff, _ = self.differs(lambda b: b["reading"].update(corrections=[
            {"quote": "x", "was": "offered", "now": "claim", "by": "user"}]))
        self.assertIn("reading.corrections", diff)

    def test_buyer(self):
        diff, _ = self.differs(lambda b: b.update(buyer="Another brand"))
        self.assertIn("buyer", diff)

    def test_buyer_words_with_no_name_are_one_role(self):
        for a, b in [("Your brand", "The brand addressed as \"you\""),
                     ("Your company (the brand addressed as you)", "Your brand (not named)"),
                     ("The brand that the text addresses as \"you\" (not named)", "Your brand")]:
            self.assertEqual(cr.buyer_role(a), cr.buyer_role(b), (a, b))

    def test_buyer_not_stated_and_names_stay_apart(self):
        self.assertNotEqual(cr.buyer_role("not stated"), cr.buyer_role("Your brand"))
        self.assertNotEqual(cr.buyer_role("T-Mobile"), cr.buyer_role("Your brand"))
        self.assertNotEqual(cr.buyer_role("T-Mobile (the brand addressed as you)"), cr.buyer_role("Your brand"))
        diff, _ = self.differs(lambda b: b.update(buyer="not stated"), dict(base_answer(), buyer="Your brand"))
        self.assertIn("buyer", diff)

    def test_buyer_the_advertiser_and_the_company_are_not_told_apart_not_caught(self):
        # Known limit: "brand", "company", "advertiser" and "client" are generic words.
        # Two answers that name the addressed party with different ones read as the same.
        self.assertEqual(cr.buyer_role("Your advertiser"), cr.buyer_role("Your company"))

    def test_proposed_line_parts_are_matched_by_line(self):
        a = {"items": [{"item": "In-game display sold under the label", "line": "Display", "cite": ["N-2"]}]}
        b = {"items": [{"item": "Display units of the label", "line": "Display", "cite": ["N-2"]}]}
        self.assertEqual(cr.compare_answers([a, b])["differences"], {})

    def test_proposed_line_with_a_different_split_differs(self):
        a = {"items": [{"item": "Display", "line": "Display", "cite": ["N-2"]},
                       {"item": "Video", "line": "Video", "cite": ["N-2"]}]}
        b = {"items": [{"item": "Units", "line": "Each unit in its own line", "cite": ["N-2"]}]}
        diff = cr.compare_answers([a, b])["differences"]
        self.assertTrue(any("line: display" in k for k in diff))
        self.assertTrue(any("each unit in its own line" in k for k in diff))

    def test_a_quote_on_a_proposed_line_part_is_not_part_of_its_name(self):
        a = {"input_type": "proposed_line", "result": {"value": "Placed"},
             "items": [{"item": "d", "line": "Display", "source": ["It holds display, video"]}]}
        b = {"input_type": "proposed_line", "result": {"value": "Placed"},
             "items": [{"item": "d", "line": "Display"}]}
        c = {"input_type": "proposed_line", "result": {"value": "Placed"},
             "items": [{"item": "d", "line": "Display", "source": ["display, video, and audio units"]}]}
        self.assertEqual(cr.part_agreement([a, b, c])["share"], 1.0)
        self.assertEqual(cr.compare_answers([a, b, c])["differences"], {})

    def test_the_result_is_reported_apart(self):
        a, b = proposed(), proposed()
        self.assertTrue(cr.part_agreement([a, b])["result_agrees"])
        b["result"]["value"] = "Not a boundary"
        self.assertFalse(cr.part_agreement([a, b])["result_agrees"])
        self.assertIsNone(cr.part_agreement([base_answer(), base_answer()])["result_agrees"])

    def test_an_offer_part_still_uses_its_quote(self):
        a = {"input_type": "offer", "items": [{"item": "d", "line": "Display", "source": ["first quote"]}]}
        b = {"input_type": "offer", "items": [{"item": "d", "line": "Display", "source": ["second quote"]}]}
        self.assertEqual(cr.part_agreement([a, b])["agree"], 0)

    def test_proposed_line_with_no_line_uses_the_item_text(self):
        self.assertEqual(cr.entry_key({"item": "A thing"}), "item: a thing")

    def test_proposed_line_result_and_failed_step(self):
        diff, _ = self.differs(lambda b: b["result"].update(value="Not a boundary"), proposed())
        self.assertIn("result.value", diff)
        diff, _ = self.differs(lambda b: b["result"].update(failed_step="F-2"), proposed())
        self.assertIn("result.failed_step", diff)
        diff, _ = self.differs(lambda b: b["result"]["cite"].append("F-2"), proposed())
        self.assertIn("result.cite", diff)

    def test_three_answers_count_distinct_results(self):
        a, b, c = base_answer(), base_answer(), base_answer()
        c["items"][0]["line"] = "Display"
        result = cr.compare_answers([a, b, c])
        self.assertEqual((result["runs"], result["distinct"]), (3, 2))

    def test_one_answer_is_an_error(self):
        with self.assertRaises(cr.CompareError):
            cr.compare_answers([base_answer()])


class Judgment(unittest.TestCase):
    PIN = [{"source_key": "creator series", "gap_words": ["who makes"], "status": "draft"}]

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
        self.assertEqual(list(result["unpinned_judgment_calls"].values()), [2])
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
            {"source_key": "no such words", "gap_words": ["x"], "status": "draft"}]})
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
    def make_run(self, folder, name, answers, model="m1", manifest="a" * 64, input_sha="i", sampling=None):
        run = os.path.join(folder, name)
        os.makedirs(run)
        with open(os.path.join(run, "stamp.json"), "w") as handle:
            json.dump({"manifest_hash": manifest, "protocol_hash": "p", "messages_hash": "m", "vendor": "v",
                       "model_requested": model, "sampling": sampling or {}}, handle)
        for number, answer in enumerate(answers, 1):
            rep = os.path.join(run, "harness", "case-1", "rep-%d" % number)
            os.makedirs(rep)
            with open(os.path.join(rep, "record.json"), "w") as handle:
                json.dump({"key_fields": {"input_sha256": input_sha, "reply_sha256": None}}, handle)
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
            for field, kwargs in (("manifest_hash", {"manifest": "b" * 64}), ("input_sha256", {"input_sha": "z"}),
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
