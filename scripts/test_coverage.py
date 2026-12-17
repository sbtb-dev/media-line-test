#!/usr/bin/env python3
"""Tests of scripts/coverage_report.py and scripts/confirm_queue.py.
Run: python3 -B scripts/test_coverage.py"""
import glob
import hashlib
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, ROOT)
import confirm_queue as cq  # noqa: E402
import coverage_report as cov  # noqa: E402

CURRENT = cov.current_version()


def run(case, answer, model="m1", folder="f1", version=None, record=None, harness=True):
    entry = {"case": case, "record": record or {"first_pass": True, "final_pass": True,
                                                  "compare": {"differences": 0}, "key_fields": {}},
             "answer": answer, "where": "%s/%s/rep-1" % (folder, case)}
    return {"folder": folder, "version": version or CURRENT, "models": [model], "harness": harness, "entries": [entry]}


class Reports(unittest.TestCase):
    def test_the_files_are_up_to_date_and_the_report_is_stable(self):
        data = cov.build()
        with open(os.path.join(ROOT, "tests", "COVERAGE.md"), encoding="utf-8") as handle:
            self.assertEqual(handle.read(), cov.render(data), "run scripts/build.sh")
        with open(os.path.join(ROOT, "tests", "coverage.json"), encoding="utf-8") as handle:
            self.assertEqual(handle.read(), json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n")
        self.assertEqual(cov.render(cov.build()), cov.render(data))  # no date, no time

    def test_the_report_says_what_it_does_not_show(self):
        text = cov.render(cov.build())
        self.assertIn("does not show that a placement is right", text)
        self.assertIn("does not show that a draft value is right", text)

    def test_every_case_is_in_table_1(self):
        data = cov.build()
        names = cov.cases_mod.all_case_names(ROOT)
        self.assertEqual([r["case"] for r in data["by_version"]], names)
        self.assertEqual(len(names), 49)

    def test_old_folders_read_version_and_model_from_results(self):
        runs = {r["folder"]: r for r in cov.read_runs(set(cov.cases_mod.all_case_names(ROOT)))}
        self.assertEqual(runs["2026-12-08-v0.9.0-clean"]["version"], "0.9.0")
        self.assertEqual(runs["2026-12-08-v0.9.0-clean"]["models"], ["claude-sonnet-5-5"])
        self.assertEqual(runs["2026-12-04-v0.7.0"]["models"], [cov.NOT_RECORDED])  # it does not say: no guess
        self.assertFalse(runs["2026-12-08-v0.9.0-clean"]["harness"])

    def test_a_case_with_no_run_on_the_current_version_is_marked(self):
        cases = [cov.cases_mod.load_case(ROOT, n) for n in ("seller-counted-installs", "overwolf-2026-11")]
        runs = [run("seller-counted-installs", {}, version=CURRENT)]
        rows = cov.table_by_version(cases, runs, CURRENT)
        self.assertEqual([r["no_run_on_current"] for r in rows], [False, True])
        self.assertEqual(rows[0]["models"], ["m1"])
        self.assertEqual(rows[0]["runs_on_current"], 1)
        self.assertEqual(rows[1]["runs_on_current"], 0)
        old = cov.table_by_version(cases, [run("overwolf-2026-11", {}, version="0.8.0")], CURRENT)
        self.assertEqual(old[1]["last_version"], "0.8.0")
        self.assertTrue(old[1]["no_run_on_current"])

    def test_runs_of_an_earlier_build_are_counted_apart(self):
        cases = [cov.cases_mod.load_case(ROOT, n) for n in ("seller-counted-installs", "overwolf-2026-11")]
        runs = [dict(run("seller-counted-installs", {}), build="old"),
                dict(run("overwolf-2026-11", {}), build="old"), dict(run("overwolf-2026-11", {}, folder="f2"), build="new")]
        rows = cov.table_by_version(cases, runs, CURRENT, "new")
        self.assertEqual([(r["runs_on_current"], r["runs_on_build"], r["no_run_on_build"]) for r in rows],
                         [(1, 0, True), (2, 1, False)])
        by_model = {r["case"]: r for r in cov.table_by_model(runs, CURRENT, "new")}
        self.assertEqual((by_model["overwolf-2026-11"]["runs"], by_model["overwolf-2026-11"]["runs_on_build"],
                          by_model["overwolf-2026-11"]["passed_final_on_build"]), (2, 1, 1))
        self.assertEqual(by_model["seller-counted-installs"]["runs_on_build"], 0)

    def test_the_line_for_condition_4_reads_this_build_only(self):
        data = cov.build()
        row = {"case": "c", "model": "m", "distinct": 1, "differing_fields": [], "result": "agree", "result_agrees": None}
        data["build"] = "aaaaaaaa1"
        data["agreement"] = [dict(row, build="aaaaaaaa", runs=3, units=20, units_agree=19),
                             dict(row, build="aaaaaaaa", runs=2, units=5, units_agree=0),
                             dict(row, build="bbbbbbbb", runs=3, units=5, units_agree=0)]
        self.assertIn("Units that agree in them: **19 of 20** (95%)", cov.render(data))
        data["agreement"][0].update(units=1000, units_agree=949)  # 94.9 % must not show as 95 %
        self.assertIn("**949 of 1000** (94%)", cov.render(data))

    def test_table_2_counts_passes_and_differences(self):
        good = {"first_pass": True, "final_pass": True, "compare": {"differences": 0}, "key_fields": {}}
        bad = {"first_pass": False, "final_pass": True, "compare": {"differences": 2}, "key_fields": {}}
        rows = cov.table_by_model([run("c", {}, record=good), run("c", {}, record=bad, folder="f2"),
                                   run("c", {}, version="0.0.1")], CURRENT)
        self.assertEqual(len(rows), 1)
        r = rows[0]
        self.assertEqual((r["runs"], r["passed_first"], r["passed_final"], r["no_difference"], r["compared"]),
                         (2, 1, 2, 1, 2))

    def test_expected_values_count_confirmed_and_draft(self):
        cases = [cov.cases_mod.load_case(ROOT, n) for n in ("overwolf-2026-11", "01-retailer-gaming-hub")]
        rows, totals = cov.table_expected(cov.expected_values(cases))
        self.assertEqual(rows[0]["confirmed"], 0)  # drafts again since the form is the input
        self.assertEqual(rows[1]["confirmed"], 0)
        self.assertEqual(rows[1]["values"], 5)
        self.assertEqual(totals["values"], totals["confirmed"] + totals["draft"])

    def test_every_numbered_case_has_a_draft_file_and_no_confirmed_value(self):
        files = glob.glob(os.path.join(ROOT, "tests", "cases", "[0-9][0-9]-*.expected.json"))
        self.assertEqual(len(files), 31)
        for path in files:
            with open(path, encoding="utf-8") as handle:
                data = json.load(handle)
            self.assertEqual(data["status"], "draft", path)
            self.assertNotIn('"confirmed"', json.dumps(data), path)

    def test_ids_table_lists_mapping_and_instruction_ids(self):
        cases = [cov.cases_mod.load_case(ROOT, "overwolf-2026-11")]
        expected = cov.expected_values(cases)
        answer = {"items": [{"cite": ["M-02", "N-7"]}], "result": {"cite": ["F-1"]}}
        rows = {r["id"]: r for r in cov.table_ids(expected, [run("overwolf-2026-11", answer)], CURRENT)}
        self.assertIn("I-13", rows)
        self.assertIn("M-01", rows)
        self.assertEqual(rows["M-02"]["runs_on_current"], 1)
        self.assertEqual(rows["F-1"]["runs_on_current"], 1)
        self.assertEqual(rows["I-13"]["cases"], [])
        self.assertIn("overwolf-2026-11", rows["M-28"]["cases"])

    def test_check_errors_are_found_in_the_source_and_matched_to_fixtures(self):
        rows, dynamic, count = cov.table_errors(CURRENT)
        self.assertGreater(len(rows), 60)
        self.assertEqual(count, len(glob.glob(os.path.join(ROOT, "tests", "check_fixtures", "fail", "*.json"))))
        by_error = {r["error"]: r for r in rows}
        self.assertIn("fail_price_in_text", " ".join(f for r in rows for f in r["fixtures"]))
        self.assertTrue(any(not r["fixtures"] for r in rows))  # the report lists errors with no fixture
        self.assertTrue(any(r["fixtures"] for r in rows))
        self.assertEqual(by_error["%s: the form has no unit %d"]["fixtures"], ["fail_form_unknown_unit"])

    def test_template_regex(self):
        pattern = cov.template_regex("%s: cited ID %s does not exist")
        self.assertTrue(pattern.search("items[1]: cited ID M-99 does not exist"))
        self.assertFalse(pattern.search("items[1]: cited ID M-99 is retired"))

    def test_table_6_agreement(self):
        a1 = {"items": [{"unit": 1, "item": "x", "line": "Display"}]}
        a2 = {"items": [{"unit": 1, "item": "y", "line": "Display"}]}
        a3 = {"items": [{"unit": 1, "item": "x", "line": "Video"}]}
        # The agreement table reads stamp.json from tests/runs, so test the pure parts.
        from harness import cases  # noqa: F401
        import compare_runs
        self.assertEqual(compare_runs.compare_answers([a1, a2])["differences"], {})
        self.assertTrue(compare_runs.compare_answers([a1, a3])["differences"])

    def test_table_6_groups_runs_by_build(self):
        import tempfile
        a1 = {"items": [{"unit": 1, "item": "x", "line": "Display"}]}
        a2 = {"items": [{"unit": 1, "item": "x", "line": "Video"}]}
        old_root = cov.ROOT
        with tempfile.TemporaryDirectory() as root:
            for folder, build in (("f1", "aaaaaaaa1"), ("f2", "aaaaaaaa1"), ("f3", "bbbbbbbb2")):
                os.makedirs(os.path.join(root, "tests", "runs", folder))
                with open(os.path.join(root, "tests", "runs", folder, "stamp.json"), "w") as handle:
                    json.dump({"manifest_hash": build, "protocol_hash": "p", "vendor": "v",
                               "model_requested": "m1", "sampling": {}}, handle)
            cov.ROOT = root
            try:
                rows = cov.table_agreement([run("c", a1, folder="f1"), run("c", a2, folder="f2"),
                                            run("c", a1, folder="f3")], CURRENT)
            finally:
                cov.ROOT = old_root
        # Runs of two builds are not mixed. The two runs of build aaaaaaaa differ. The
        # run of the other build is alone, so it has no row.
        self.assertEqual(len(rows), 1)
        self.assertEqual((rows[0]["build"], rows[0]["runs"], rows[0]["result"]), ("aaaaaaaa", 2, "differ"))
        self.assertEqual((rows[0]["units"], rows[0]["units_agree"], rows[0]["result_agrees"]), (1, 0, None))

    def test_no_run_on_the_current_version_gives_empty_tables(self):
        self.assertEqual(cov.table_by_model([], CURRENT), [])
        self.assertEqual(cov.table_agreement([], CURRENT), [])


class Queue(unittest.TestCase):
    def snapshot(self):
        out = {}
        for path in glob.glob(os.path.join(ROOT, "tests", "cases", "**", "*expected.json"), recursive=True):
            with open(path, "rb") as handle:
                out[path] = hashlib.sha256(handle.read()).hexdigest()
        return out

    def test_it_never_changes_an_expected_file(self):
        before = self.snapshot()
        self.assertGreater(len(before), 40)
        cq.main()
        self.assertEqual(self.snapshot(), before)

    def test_the_worksheet_is_up_to_date(self):
        current, rows = cq.build()
        with open(os.path.join(ROOT, "tests", "CONFIRM_QUEUE.md"), encoding="utf-8") as handle:
            self.assertEqual(handle.read(), cq.render(current, rows), "run scripts/build.sh")

    def test_no_confirmed_value_is_listed(self):
        real = cov.expected_values
        one = lambda cases: {"c": {"file": "f", "values": [
            {"item": i, "field": "line", "value": "Display", "status": s, "spec": {"unit": 1, "line": {"value": "Display"}}}
            for i, s in (("yes", "confirmed"), ("no", "draft"))]}}
        cov.expected_values = one
        try:
            _, rows = cq.build([])
        finally:
            cov.expected_values = real
        self.assertEqual([r["item"] for r in rows], ["no"])

    def test_values_with_the_most_agreement_come_first(self):
        # 01: three runs. Two give Retail media for the onsite placements, one gives Display.
        def ans(line):
            return {"items": [{"unit": 1, "item": "Onsite placements", "line": line}]}
        runs = [run("01-retailer-gaming-hub", ans("Retail media"), folder="f1"),
                run("01-retailer-gaming-hub", ans("Retail media"), folder="f2"),
                run("01-retailer-gaming-hub", ans("Display"), folder="f3"),
                run("02-live-stream-package", {"items": [{"unit": 2, "item": "x", "line": "Display"}]})]
        current, rows = cq.build(runs)
        agree = [r["agree"] for r in rows]
        self.assertEqual(agree, sorted(agree, reverse=True))
        onsite = [r for r in rows if r["case"] == "01-retailer-gaming-hub" and r["item"] == "onsite placements"][0]
        self.assertEqual((onsite["runs"], onsite["agree"]), (3, 2))
        text = cq.render(current, rows)
        self.assertIn("DIFFERS", text)
        self.assertIn("agrees", text)

    def test_runs_of_other_versions_are_not_counted(self):
        answer = {"items": [{"unit": 1, "item": "x", "line": "Retail media"}]}
        _, rows = cq.build([run("01-retailer-gaming-hub", answer, version="0.0.1")])
        self.assertEqual(sum(r["runs"] for r in rows), 0)


if __name__ == "__main__":
    unittest.main()
