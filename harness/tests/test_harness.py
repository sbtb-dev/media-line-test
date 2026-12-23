"""Tests of the harness. They use the fake adapter and make no network call."""
import json
import os
import unittest

from harness import __main__ as cli, cases as cases_mod, config as config_mod, messages
from harness.adapters.base import AdapterError
from harness.adapters.fake import FakeAdapter
from harness.guards import GuardStop
from harness.runner import CaseFailure, find_blocks, one_block, put
from harness.tests.helpers import HELPER_REPLY, ROOT, SELLER_TEXT, World, base_config, block


def reasons(world):
    return [r.get("failure") or r.get("stop") or r["status"] for r in world.records()]


class Cases(unittest.TestCase):
    def test_parser_reads_all_31_numbered_cases(self):
        names = [n for n in cases_mod.all_case_names(ROOT) if n[:2].isdigit()]
        self.assertEqual(len(names), 31)
        for name in names:
            case = cases_mod.load_case(ROOT, name)
            self.assertIn(case.type, ("offer", "proposed_line"), name)
            self.assertTrue(case.input_text.strip(), name)
            self.assertNotIn("Expected result", case.input_text, name)
            self.assertFalse(case.input_text.startswith(">"), name)
        self.assertEqual(cases_mod.load_case(ROOT, "08-gaming-line-in-every-plan").input_text,
                         "Every plan should have a gaming line. All gaming offers go in it.")
        self.assertEqual(cases_mod.load_case(ROOT, "08-gaming-line-in-every-plan").type, "proposed_line")
        self.assertEqual(cases_mod.load_case(ROOT, "05-esports-sponsorship").type, "offer")

    def test_folder_case_drops_the_heading(self):
        case = cases_mod.load_case(ROOT, "seller-counted-installs")
        self.assertTrue(case.input_text.startswith("An in-game ad network sells"))
        self.assertIsNone(case.reply_text)

    def test_a_case_with_a_form_and_no_text_loads_with_its_fact_reply(self):
        case = cases_mod.load_case(ROOT, "fact-reply-names-a-line")
        self.assertIsNone(case.input_text)
        self.assertTrue(case.reply_text.startswith("An independent mobile measurement partner"))
        cases_mod.check_form(ROOT, case)

    def test_every_case_loads(self):
        for name in cases_mod.all_case_names(ROOT):
            cases_mod.load_case(ROOT, name)

    def test_a_case_with_no_form_loads_but_has_no_checked_form(self):
        case = cases_mod.load_case(ROOT, "01-retailer-gaming-hub")
        case.form_path = None
        with self.assertRaises(cases_mod.CaseError) as ctx:
            cases_mod.check_form(ROOT, case)
        self.assertIn("no form", str(ctx.exception))

    def test_every_form_of_a_case_passes_the_form_check(self):
        count = 0
        for name in cases_mod.all_case_names(ROOT):
            case = cases_mod.load_case(ROOT, name)
            cases_mod.check_form(ROOT, case)
            count += 1
        self.assertEqual(count, 51)

    def test_the_run_folder_does_not_make_the_working_tree_dirty(self):
        import subprocess
        import tempfile
        from harness import records
        with tempfile.TemporaryDirectory() as root:
            git = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t"] + list(a),
                                            cwd=root, check=True, capture_output=True)
            git("init")
            git("commit", "--allow-empty", "-m", "x")
            run_dir = os.path.join(root, "tests", "runs", "new")
            os.makedirs(run_dir)
            open(os.path.join(run_dir, "record.json"), "w").close()
            self.assertFalse(records.git_info(root)["working_tree_clean"])
            self.assertTrue(records.git_info(root, run_dir)["working_tree_clean"])
            open(os.path.join(root, "changed.txt"), "w").close()
            self.assertFalse(records.git_info(root, run_dir)["working_tree_clean"])

    def test_a_bad_form_and_a_wrong_type_are_errors(self):
        w = World(self)
        path = os.path.join(w.root, "tests", "cases", "fx-offer", "form.txt")
        for text, words in ((w.offer_form.replace("Payer: buyer\n", "", 1), "missing_field"),
                            (w.line_form, "the form says 'proposed_line', the case says 'offer'")):
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            with self.assertRaises(cases_mod.CaseError) as ctx:
                w.runner(cases=("fx-offer",)).execute()
            self.assertIn(words, str(ctx.exception))
        self.assertEqual(w.adapter.calls, [])

    def test_unknown_case(self):
        with self.assertRaises(cases_mod.CaseError):
            cases_mod.load_case(ROOT, "no-such-case")


class Blocks(unittest.TestCase):
    def test_one_block(self):
        self.assertEqual(one_block(block("answer", {"a": 1}), "answer"), {"a": 1})

    def test_no_block(self):
        with self.assertRaises(CaseFailure) as ctx:
            one_block("Only words. ```json\n{}\n```", "answer")
        self.assertEqual(ctx.exception.reason, "no_json_block:answer")

    def test_two_blocks(self):
        with self.assertRaises(CaseFailure) as ctx:
            one_block(block("answer", {}) + block("answer", {}), "answer")
        self.assertEqual(ctx.exception.reason, "two_json_blocks:answer")

    def test_bad_json(self):
        with self.assertRaises(CaseFailure) as ctx:
            one_block("```json answer\n{nope\n```\n", "answer")
        self.assertEqual(ctx.exception.reason, "bad_json:answer")

    def test_other_labels_are_not_counted(self):
        text = block("other", []) + block("questions", []) + block("answer", {})
        self.assertEqual(sorted(find_blocks(text)), ["answer", "other", "questions"])


class Flow(unittest.TestCase):
    def test_pass_path_uses_two_calls_for_each_case(self):
        w = World(self)
        r = w.runner()
        self.assertIsNone(r.execute())
        self.assertEqual([c["meta"]["turn"] for c in w.adapter.calls], [1, 2, 1, 2])
        recs = w.records()
        self.assertEqual([x["first_pass"] for x in recs], [True, True])
        self.assertEqual([x["final_pass"] for x in recs], [True, True])
        self.assertEqual([x["turns"] for x in recs], [2, 2])

    def test_one_correction_round_and_no_more(self):
        w = World(self)
        r = w.runner(script=lambda m, msgs: w.good(m, msgs, fail_always=True), cases=("fx-offer",))
        self.assertIsNone(r.execute())
        self.assertEqual([c["meta"]["turn"] for c in w.adapter.calls], [1, 2, 3])  # the limit of 3
        rec = w.records()[0]
        self.assertFalse(rec["first_pass"])
        self.assertFalse(rec["final_pass"])
        rep = os.path.join(w.run_dir, "harness", "fx-offer", "rep-1")
        for name in ("answer.json", "answer.corrected.json", "check.txt", "check.corrected.txt",
                     "turn3.sent.md", "form.txt", "form_check.txt", "checked_form.json", "turn1.sent.md",
                     "events.jsonl", "calls.jsonl"):
            self.assertTrue(os.path.exists(os.path.join(rep, name)), name)
        with open(os.path.join(rep, "turn3.sent.md")) as handle:
            sent = handle.read()
        self.assertIn("error(s)", sent)

    def test_correction_that_works(self):
        w = World(self)
        r = w.runner(script=lambda m, msgs: w.good(m, msgs, fail_first=True), cases=("fx-offer",))
        r.execute()
        rec = w.records()[0]
        self.assertFalse(rec["first_pass"])
        self.assertTrue(rec["final_pass"])
        self.assertEqual(rec["turns"], 3)

    def test_every_call_sets_max_tokens_and_the_sampling_values(self):
        w = World(self)
        w.runner().execute()
        for call in w.adapter.calls:
            self.assertEqual(call["max_tokens"], 500)
            self.assertEqual(call["sampling"], {"temperature": 0.3})

    def test_with_no_question_the_first_message_is_the_answer(self):
        w = World(self)
        w.runner(script=lambda m, s: w.good(m, s, ask=False)).execute()
        self.assertEqual([c["meta"]["turn"] for c in w.adapter.calls], [1, 1])
        rep = os.path.join(w.run_dir, "harness", "fx-line", "rep-1")
        self.assertFalse(os.path.exists(os.path.join(rep, "questions.json")))
        self.assertFalse(os.path.exists(os.path.join(rep, "turn2.sent.md")))
        self.assertEqual([(r["final_pass"], r["turns"], r["questions"]) for r in w.records()], [(True, 1, 0)] * 2)

    def test_with_no_question_the_correction_is_turn_2(self):
        w = World(self)
        w.runner(script=lambda m, s: w.good(m, s, ask=False, fail_first=True), cases=("fx-offer",)).execute()
        self.assertEqual([c["meta"]["turn"] for c in w.adapter.calls], [1, 2])
        rec = w.records()[0]
        self.assertEqual((rec["first_pass"], rec["final_pass"], rec["turns"]), (False, True, 2))

    def test_an_empty_list_of_questions_gets_the_fixed_sentence(self):
        w = World(self)
        w.runner(script=lambda m, s: block("questions", []) if m["turn"] == 1 else w.good(m, s),
                 cases=("fx-offer",)).execute()
        self.assertEqual(w.adapter.calls[1]["messages"][-1]["content"], messages.NO_USER)
        self.assertTrue(w.records()[0]["final_pass"])

    def test_the_model_gets_the_checked_form_and_never_the_sellers_text(self):
        w = World(self)
        w.runner().execute()
        for call in w.adapter.calls:
            sent = json.dumps(call["messages"])
            self.assertIn("checked_form", call["messages"][0]["content"])
            for secret in (SELLER_TEXT, HELPER_REPLY):
                self.assertNotIn(secret, sent)
        line = [c for c in w.adapter.calls if c["meta"]["case"] == "fx-line"][0]
        self.assertIn("Notice: The form lists no units.", line["messages"][0]["content"])

    def test_the_quotes_of_the_form_are_not_sent(self):
        w = World(self)
        path = os.path.join(w.root, "tests", "cases", "fx-offer", "form.txt")
        with open(path, "a", encoding="utf-8") as handle:
            handle.write("Quote: the exact words of a seller\n")
        w.runner(cases=("fx-offer",)).execute()
        self.assertNotIn("the exact words of a seller", json.dumps(w.adapter.calls[0]["messages"]))

    def test_no_reply_sends_the_fixed_sentence(self):
        w = World(self)
        w.runner(cases=("fx-offer",)).execute()
        second = w.adapter.calls[1]["messages"][-1]["content"]
        self.assertEqual(second, messages.NO_USER)

    def test_the_fact_reply_is_sent_when_the_case_has_one(self):
        w = World(self)
        with open(os.path.join(w.root, "tests", "cases", "fx-offer", "fact_reply.md"), "w") as handle:
            handle.write("# Reply\n\nThe seller counts.\n")
        w.runner(cases=("fx-offer",)).execute()
        self.assertEqual(w.adapter.calls[1]["messages"][-1]["content"], "The seller counts.")
        self.assertEqual(w.records()[0]["reply_sent"], "fact_reply.md")

    def test_cache_flag_only_with_the_capability(self):
        w = World(self)
        w.runner().execute()
        self.assertTrue(all(c["cache_system"] for c in w.adapter.calls))
        w2 = World(self)
        r = w2.runner()
        r.adapter.capabilities = frozenset()
        r.execute()
        self.assertFalse(any(c["cache_system"] for c in w2.adapter.calls))

    def test_the_form_is_saved_before_turn_1_is_sent(self):
        w = World(self)
        seen = {}

        def script(meta, msgs):
            if meta["turn"] == 1:
                for name in ("form.txt", "checked_form.json"):
                    seen[name] = os.path.exists(os.path.join(meta["rep_dir"], name))
            return w.good(meta, msgs)
        w.runner(script=script, cases=("fx-offer",)).execute()
        self.assertEqual(seen, {"form.txt": True, "checked_form.json": True})
        with open(os.path.join(w.run_dir, "harness", "fx-offer", "rep-1", "events.jsonl")) as handle:
            events = [json.loads(l) for l in handle]
        names = [e["event"] for e in events]
        self.assertLess(names.index("form_saved"), names.index("call_start"))
        turn2 = [i for i, e in enumerate(events) if e["event"] == "call_start" and e["turn"] == 2][0]
        self.assertLess(names.index("questions_saved"), turn2)
        self.assertTrue(all("t" in e for e in events))

    def test_a_file_is_never_overwritten(self):
        w = World(self)
        path = os.path.join(w.dir, "x.txt")
        put(path, "a")
        with self.assertRaises(FileExistsError):
            put(path, "b")


class BadAnswers(unittest.TestCase):
    def run_with(self, text_for_turn2, stop_reason="end_turn"):
        w = World(self)

        def script(meta, msgs):
            if meta["turn"] == 2:
                return {"text": text_for_turn2, "stop_reason": stop_reason}
            return w.good(meta, msgs)
        w.runner(script=script, cases=("fx-offer",)).execute()
        return w

    def test_truncated_answer_is_a_failure_and_is_not_parsed(self):
        w = self.run_with(block("answer", {"version": "x"}), stop_reason="max_tokens")
        self.assertEqual(reasons(w), ["truncated"])
        rep = os.path.join(w.run_dir, "harness", "fx-offer", "rep-1")
        self.assertFalse(os.path.exists(os.path.join(rep, "answer.json")))
        self.assertEqual(len(w.adapter.calls), 2)  # no second ask

    def test_no_json_block(self):
        w = self.run_with("I have no JSON.")
        self.assertEqual(reasons(w), ["no_json_block:answer"])
        self.assertEqual(len(w.adapter.calls), 2)

    def test_two_json_blocks(self):
        w = self.run_with(block("answer", {}) + block("answer", {}))
        self.assertEqual(reasons(w), ["two_json_blocks:answer"])
        self.assertEqual(len(w.adapter.calls), 2)

    def test_answer_that_is_not_an_object(self):
        w = self.run_with(block("answer", [1]))
        self.assertEqual(reasons(w), ["bad_json:answer"])

    def test_an_answer_in_the_same_message_as_questions_is_a_failure(self):
        w = World(self)
        w.runner(script=lambda m, s: block("questions", ["Who pays?"]) + block("answer", w.offer_answer),
                 cases=("fx-offer",)).execute()
        self.assertEqual(reasons(w), ["answer_with_questions"])
        self.assertEqual(len(w.adapter.calls), 1)

    def test_turn_1_with_no_block(self):
        w = World(self)
        w.runner(script=lambda m, s: "No blocks here.", cases=("fx-line",)).execute()
        self.assertEqual(reasons(w), ["no_json_block:answer"])
        self.assertEqual(len(w.adapter.calls), 1)

    def test_refusal_is_a_failure(self):
        w = self.run_with("no", stop_reason="refusal")
        self.assertEqual(reasons(w), ["refused"])

    def test_failed_check_after_the_correction_is_a_recorded_result_with_no_third_ask(self):
        w = World(self)
        w.runner(script=lambda m, s: w.good(m, s, fail_always=True), cases=("fx-offer",)).execute()
        self.assertEqual(len(w.adapter.calls), 3)
        self.assertEqual(w.records()[0]["status"], "complete")


class Guards(unittest.TestCase):
    def stop_of(self, runner):
        stop = runner.execute()
        return stop.reason if stop else None

    # calls for each run
    def test_max_calls_reached(self):
        w = World(self)
        self.assertEqual(self.stop_of(w.runner(max_calls=3)), "max_calls")  # 1 count + 2 calls
        self.assertEqual(len(w.adapter.calls), 2)

    def test_max_calls_not_reached(self):
        w = World(self)
        self.assertIsNone(self.stop_of(w.runner(max_calls=6)))  # 1 count + 4 calls = 5

    # input size
    def test_input_size_reached(self):
        w = World(self)
        self.assertEqual(self.stop_of(w.runner(max_input_tokens=100)), "input_size")
        self.assertEqual(w.adapter.calls, [])

    def test_input_size_not_reached(self):
        w = World(self)
        self.assertIsNone(self.stop_of(w.runner(max_input_tokens=200000)))

    # token budget for the run
    def test_token_budget_reached_before_the_call(self):
        w = World(self)
        stop = self.stop_of(w.runner(token_budget=100))
        self.assertEqual(stop, "token_budget")
        self.assertEqual(w.adapter.calls, [])

    def test_token_budget_not_reached(self):
        w = World(self)
        self.assertIsNone(self.stop_of(w.runner(token_budget=5000000)))

    def test_token_budget_counts_reported_tokens(self):
        w = World(self)

        def script(meta, msgs):
            reply = w.good(meta, msgs)
            return {"text": reply, "input_tokens": 300000, "output_tokens": 100}
        r = w.runner(script=script, token_budget=700000, max_input_tokens=10 ** 7)
        self.assertEqual(self.stop_of(r), "token_budget")
        self.assertLessEqual(r.budget.tokens, 700000)

    # money
    RATES = {"input_per_mtok": 1.0, "output_per_mtok": 5.0}

    def test_money_budget_reached(self):
        w = World(self)
        r = w.runner(rates=self.RATES, money={"budget": 0.0001, "rates_file": "x"})
        self.assertEqual(self.stop_of(r), "money_budget")

    def test_money_budget_not_reached(self):
        w = World(self)
        r = w.runner(rates=self.RATES, money={"budget": 100, "rates_file": "x"})
        self.assertIsNone(self.stop_of(r))
        self.assertGreater(r.budget.cost, 0)

    # the ledger across runs
    def test_daily_limit_reached(self):
        w = World(self)
        self.assertEqual(self.stop_of(w.runner(daily_token_limit=1000000, ledger_tokens=999999)),
                         "daily_token_limit")

    def test_daily_limit_not_reached_and_the_ledger_keeps_the_total(self):
        w = World(self)
        r = w.runner(daily_token_limit=100000000)
        self.assertIsNone(self.stop_of(r))
        with open(w.ledger_path) as handle:
            data = json.load(handle)
        self.assertEqual(data["2026-12-11"]["tokens"], r.budget.tokens)
        w2 = World(self)
        w2.ledger_path = w.ledger_path
        r2 = w2.runner(daily_token_limit=r.budget.tokens + 10)
        self.assertEqual(self.stop_of(r2), "daily_token_limit")

    # time
    def test_run_time_reached(self):
        w = World(self)

        def script(meta, msgs):
            w.ticks[0] += 600
            return w.good(meta, msgs)
        r = w.runner(script=script, run_time_limit_s=1000)
        self.assertEqual(self.stop_of(r), "run_time")

    def test_run_time_not_reached(self):
        w = World(self)
        self.assertIsNone(self.stop_of(w.runner(run_time_limit_s=1000)))

    def test_call_timeout_is_passed_and_capped_by_the_time_left(self):
        w = World(self)
        seen = []
        orig = FakeAdapter.send

        def send(self, *a, **k):
            seen.append(a[4])
            return orig(self, *a, **k)
        FakeAdapter.send = send
        self.addCleanup(setattr, FakeAdapter, "send", orig)
        w.runner(call_timeout_s=30, run_time_limit_s=20, cases=("fx-line",)).execute()
        self.assertTrue(all(t <= 20 for t in seen))

    # retries
    def flaky(self, w, kinds, retry_after=None):
        state = {"n": 0}

        def script(meta, msgs):
            if meta["turn"] == 1 and state["n"] < len(kinds):
                kind = kinds[state["n"]]
                state["n"] += 1
                return {"error": kind, "retry_after": retry_after, "message": "scripted"}
            return w.good(meta, msgs)
        return script

    def test_retry_twice_then_success(self):
        w = World(self)
        r = w.runner(script=self.flaky(w, ["rate_limit", "server"]), cases=("fx-line",))
        self.assertIsNone(r.execute())
        self.assertEqual(w.sleeps, [1.0, 2.0])  # a longer wait each time
        self.assertTrue(w.records()[0]["final_pass"])

    def test_no_third_retry(self):
        w = World(self)
        r = w.runner(script=self.flaky(w, ["network"] * 5), cases=("fx-line",))
        r.execute()
        self.assertEqual(len(w.adapter.calls), 3)  # one try and 2 retries
        self.assertEqual(reasons(w), ["call_failed:network"])

    def test_retry_after_header_is_followed(self):
        w = World(self)
        r = w.runner(script=self.flaky(w, ["rate_limit"], retry_after=7.0), cases=("fx-line",))
        r.execute()
        self.assertEqual(w.sleeps, [7.0])

    def test_retry_wait_longer_than_the_time_left_stops_the_run(self):
        w = World(self)
        r = w.runner(script=self.flaky(w, ["rate_limit"], retry_after=5000.0), cases=("fx-line",),
                     run_time_limit_s=100)
        self.assertEqual(self.stop_of(r), "run_time")

    def test_each_attempt_counts_as_a_call(self):
        w = World(self)
        r = w.runner(script=self.flaky(w, ["rate_limit"]), cases=("fx-line",), max_calls=100)
        r.execute()
        self.assertEqual(r.budget.calls, 1 + 3)  # the count, the failed attempt, turn 1, turn 2

    def test_other_errors_are_not_retried(self):
        w = World(self)
        r = w.runner(script=self.flaky(w, ["http_error"]), cases=("fx-line",))
        r.execute()
        self.assertEqual(len(w.adapter.calls), 1)
        self.assertEqual(w.sleeps, [])

    # a refused value
    def test_refused_request_is_recorded_and_stops_the_run(self):
        w = World(self)
        r = w.runner(script=self.flaky(w, ["bad_request"]))
        stop = r.execute()
        self.assertEqual(stop.reason, "request_refused")
        self.assertEqual(len(w.adapter.calls), 1)
        self.assertEqual(w.records()[0]["status"], "stopped")

    # failures in a row
    def test_failure_limit_reached(self):
        w = World(self)

        def script(meta, msgs):
            return "no blocks"
        r = w.runner(script=script, cases=("fx-line", "fx-offer"), repetitions=3, max_consecutive_failures=2)
        self.assertEqual(self.stop_of(r), "failure_limit")
        self.assertEqual(len(w.records()), 2)

    def test_failure_limit_not_reached_when_a_run_succeeds_between(self):
        w = World(self)
        state = {"n": 0}

        def script(meta, msgs):
            if meta["turn"] == 1:
                state["n"] += 1
                if state["n"] % 2 == 1:
                    return "no blocks"
            return w.good(meta, msgs)
        r = w.runner(script=script, cases=("fx-line",), repetitions=4, max_consecutive_failures=2)
        self.assertIsNone(self.stop_of(r))
        self.assertEqual(len(w.records()), 4)

    # concurrency
    def test_concurrency_default_is_one_and_two_works(self):
        self.assertEqual(base_config().concurrency, 1)
        w = World(self)
        r = w.runner(concurrency=2, repetitions=3, cases=("fx-line",))
        self.assertIsNone(r.execute())
        self.assertEqual(len(w.records()), 3)
        self.assertEqual(len({x["key"] for x in w.records()}), 3)

    # stop writes what it has
    def test_a_stop_writes_a_partial_record_and_the_run_records(self):
        w = World(self)
        r = w.runner(max_calls=2, cases=("fx-offer",))
        r.execute()
        rep = os.path.join(w.run_dir, "harness", "fx-offer", "rep-1")
        self.assertTrue(os.path.exists(os.path.join(rep, "record.partial.json")))
        self.assertTrue(os.path.exists(os.path.join(rep, "turn1.response.md")))


class Resume(unittest.TestCase):
    def test_second_run_makes_no_call(self):
        w = World(self)
        w.runner().execute()
        first = len(w.adapter.calls)
        self.assertGreater(first, 0)
        r2 = w.runner()
        r2.execute()
        self.assertEqual(len(w.adapter.calls), 0)
        self.assertEqual(len(w.records()), 2)

    def test_a_change_of_the_sampling_values_is_a_new_key(self):
        w = World(self)
        w.runner().execute()
        r2 = w.runner(sampling={"temperature": 0.9}, cases=("fx-line",))
        r2.execute()
        self.assertGreater(len(w.adapter.calls), 0)

    def test_a_stopped_case_run_is_run_again_into_a_new_folder(self):
        w = World(self)
        w.runner(max_calls=2, cases=("fx-offer",)).execute()
        r2 = w.runner(cases=("fx-offer",))
        r2.execute()
        folders = sorted(os.listdir(os.path.join(w.run_dir, "harness", "fx-offer")))
        self.assertEqual(folders, ["rep-1", "rep-1-a2"])

    def test_resume_changes_no_file(self):
        w = World(self)
        w.runner().execute()

        def snapshot():
            out = {}
            for folder, _, files in os.walk(w.run_dir):
                for name in files:
                    with open(os.path.join(folder, name), "rb") as handle:
                        out[os.path.join(folder, name)] = handle.read()
            return out
        before = snapshot()
        w.runner().execute()
        after = snapshot()
        for path, data in before.items():
            self.assertEqual(after[path], data)


class Secrets(unittest.TestCase):
    KEY = "sk-test-0123456789-SECRET"

    def test_the_key_is_in_no_record(self):
        os.environ["HARNESS_TEST_KEY"] = self.KEY
        self.addCleanup(os.environ.pop, "HARNESS_TEST_KEY", None)
        w = World(self)

        def script(meta, msgs):
            if meta["turn"] == 1 and meta["attempt"] == 1:
                return {"error": "server", "message": "boom " + self.KEY}
            return w.good(meta, msgs)
        adapter = FakeAdapter({}, self.KEY, "fake-model", script=script)
        r = w.runner(adapter=adapter)
        r.execute()
        for name in ("stamp",):
            pass
        from harness.records import write_run_records
        import datetime
        now = datetime.datetime(2026, 12, 11, tzinfo=datetime.timezone.utc)
        write_run_records(r, "0.0.0", now, now, None, w.run_dir, "test")
        self.assertNotIn(self.KEY, w.all_text())
        self.assertIn("[key removed]", w.all_text())

    def test_the_config_refuses_a_key(self):
        path = os.path.join(World(self).dir, "c.json")
        with open(path, "w") as handle:
            json.dump(dict(base_config().data, api_key="sk-x"), handle)
        with self.assertRaises(config_mod.ConfigError):
            config_mod.load(path)


class Config(unittest.TestCase):
    def test_every_limit_is_required(self):
        for name in ("max_calls", "max_output_tokens", "max_input_tokens", "token_budget",
                     "daily_token_limit", "max_consecutive_failures", "repetitions",
                     "call_timeout_s", "run_time_limit_s", "model", "vendor"):
            data = dict(base_config().data)
            del data[name]
            with self.assertRaises(config_mod.ConfigError, msg=name):
                config_mod.Config(data)

    def test_a_limit_must_be_positive(self):
        with self.assertRaises(config_mod.ConfigError):
            base_config(max_calls=0)

    def test_sampling_cannot_hold_max_tokens(self):
        with self.assertRaises(config_mod.ConfigError):
            base_config(sampling={"max_tokens": 5})


class FirstMessage(unittest.TestCase):
    def test_findings_are_recorded_and_do_not_change_the_check_result(self):
        w = World(self)

        def script(meta, msgs):
            if meta["turn"] == 1 and meta["case"] == "fx-offer":
                return (block("questions", ["a?", "b?", "c?", "Is it Display?"]) + "\nSee M-01.")
            return w.good(meta, msgs)
        from harness.__main__ import first_message_checker
        r = w.runner(script=script, cases=("fx-offer",))
        r.first_message_check = first_message_checker(w.root)
        r.execute()
        rec = w.records()[0]
        self.assertTrue(rec["final_pass"])  # check.py is not changed by the findings
        checks = sorted(f["check"] for f in rec["first_message_findings"])
        self.assertEqual(checks, ["mapping_id", "question_count", "question_line_name"])
        rep = os.path.join(w.run_dir, "harness", "fx-offer", "rep-1")
        self.assertTrue(os.path.exists(os.path.join(rep, "first_message_findings.json")))

    def test_the_cli_runs_the_check_and_puts_findings_in_results(self):
        w = World(self)
        data = dict(base_config().data, ledger_file=os.path.join(w.dir, "ledger.json"))
        data["case_lists"] = {"one": ["fx-offer"]}
        path = os.path.join(w.dir, "config.json")
        with open(path, "w") as handle:
            json.dump(data, handle)

        def script(meta, msgs):
            if meta["turn"] == 1:
                return block("questions", ["a?", "b?", "c?", "d?"])
            return w.good(meta, msgs)
        factory = lambda cfg: FakeAdapter({}, None, cfg.model, script=script)
        cli.main(["--config", path, "--list", "one", "--runs-dir", w.runs, "--execute"],
                 adapter_factory=factory, root=w.root)
        folder = os.path.join(w.runs, os.listdir(w.runs)[0])
        with open(os.path.join(folder, "RESULTS.md")) as handle:
            text = handle.read()
        self.assertIn("Findings of the first-message checks", text)
        self.assertIn("I-13", text)


class Cli(unittest.TestCase):
    def setup_cli(self, w, **over):
        data = dict(base_config().data, **over)
        data["case_lists"] = {"all": ["fx-offer", "fx-line"], "one": ["fx-line"]}
        path = os.path.join(w.dir, "config.json")
        with open(path, "w") as handle:
            json.dump(data, handle)
        w.cfg_path = path
        w.ledger = os.path.join(w.dir, "ledger.json")
        data["ledger_file"] = w.ledger
        with open(path, "w") as handle:
            json.dump(data, handle)

    def test_dry_run_makes_no_call_and_no_file(self):
        w = World(self)
        self.setup_cli(w)
        calls = []

        def factory(cfg):
            calls.append(1)
            raise AssertionError("the dry run must not build an adapter")
        import io
        import contextlib
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = cli.main(["--config", w.cfg_path, "--list", "all", "--runs-dir", w.runs],
                            adapter_factory=None, root=w.root)
        self.assertEqual(code, 0)
        self.assertFalse(os.path.exists(w.runs))
        self.assertFalse(os.path.exists(w.ledger))
        text = out.getvalue()
        self.assertIn("Plan (dry run)", text)
        self.assertIn("Highest number of calls", text)
        self.assertIn("Highest number of tokens", text)
        self.assertEqual(calls, [])

    def test_credential_command_runs_only_with_execute(self):
        w = World(self)
        self.setup_cli(w, api_key_env=None, credential_command=["some", "command"])
        ran = []
        runner = lambda command: ran.append(command) or "TOKEN-VALUE"
        import io
        import contextlib
        with contextlib.redirect_stdout(io.StringIO()):
            code = cli.main(["--config", w.cfg_path, "--list", "all", "--runs-dir", w.runs],
                            root=w.root, credential_runner=runner)
        self.assertEqual(code, 0)
        self.assertEqual(ran, [])

    def test_credential_command_output_goes_to_the_adapter_and_to_no_record(self):
        from harness import adapters
        w = World(self)
        self.setup_cli(w, api_key_env=None, credential_command=["some", "command"])
        seen = {}

        class Capture(FakeAdapter):
            def __init__(self, options, key, model):
                seen["key"] = key
                FakeAdapter.__init__(self, options, key, model, script=w.good)
        old = cli.get_adapter_class
        cli.get_adapter_class = lambda vendor: Capture
        try:
            code = cli.main(["--config", w.cfg_path, "--list", "all", "--runs-dir", w.runs, "--execute"],
                            root=w.root, credential_runner=lambda command: "SECRET-SIGN-IN-TOKEN")
        finally:
            cli.get_adapter_class = old
        self.assertEqual(code, 0)
        self.assertEqual(seen["key"], "SECRET-SIGN-IN-TOKEN")
        for folder, _, files in os.walk(w.runs):
            for name in files:
                with open(os.path.join(folder, name), encoding="utf-8") as handle:
                    self.assertNotIn("SECRET-SIGN-IN-TOKEN", handle.read(), name)

    def test_credential_command_failure_is_a_config_error_with_no_output_shown(self):
        import sys
        script = "import sys; print('LEAKED-OUTPUT'); sys.exit(3)"
        with self.assertRaises(config_mod.ConfigError) as ctx:
            cli.run_credential_command([sys.executable, "-c", script])
        self.assertNotIn("LEAKED-OUTPUT", str(ctx.exception))
        with self.assertRaises(config_mod.ConfigError):
            cli.run_credential_command(["no-such-command-for-the-harness-test"])
        self.assertEqual(cli.run_credential_command([sys.executable, "-c", "print(' tok \\n')"]), "tok")

    def test_config_refuses_a_key_variable_and_a_command_together(self):
        with self.assertRaises(config_mod.ConfigError):
            base_config(credential_command=["x"])
        with self.assertRaises(config_mod.ConfigError):
            base_config(api_key_env=None, credential_command="not a list")

    def test_execute_with_the_fake_adapter_writes_the_records(self):
        w = World(self)
        self.setup_cli(w)
        factory = lambda cfg: FakeAdapter({}, None, cfg.model, script=w.good)
        code = cli.main(["--config", w.cfg_path, "--list", "all", "--runs-dir", w.runs, "--execute"],
                        adapter_factory=factory, root=w.root)
        self.assertEqual(code, 0)
        folder = os.path.join(w.runs, os.listdir(w.runs)[0])
        for name in ("stamp.json", "RESULTS.md"):
            self.assertTrue(os.path.exists(os.path.join(folder, name)), name)
        with open(os.path.join(folder, "stamp.json")) as handle:
            stamp = json.load(handle)
        for field in ("version", "manifest_hash", "source_commit", "protocol_hash", "harness_version",
                      "vendor", "model_requested", "model_returned", "sampling", "started", "ended",
                      "totals", "provenance"):
            self.assertIn(field, stamp)
        self.assertEqual(stamp["model_returned"], ["fake-model-returned"])
        self.assertEqual(stamp["sampling"], {"temperature": 0.3})
        self.assertEqual(stamp["protocol_hash"], messages.protocol_hash())
        with open(os.path.join(folder, "RESULTS.md")) as handle:
            results = handle.read()
        self.assertIn("a third path", results)
        self.assertIn("does not show that the other two paths give the same answer", results)

    def test_a_stop_gives_an_exit_code_that_is_not_zero_and_writes_the_records(self):
        w = World(self)
        self.setup_cli(w, max_calls=2)
        factory = lambda cfg: FakeAdapter({}, None, cfg.model, script=w.good)
        code = cli.main(["--config", w.cfg_path, "--list", "all", "--runs-dir", w.runs, "--execute"],
                        adapter_factory=factory, root=w.root)
        self.assertEqual(code, 3)
        folder = os.path.join(w.runs, os.listdir(w.runs)[0])
        with open(os.path.join(folder, "stamp.json")) as handle:
            stamp = json.load(handle)
        self.assertEqual(stamp["guard_stop"]["reason"], "max_calls")

    def test_resume_with_the_cli_adds_numbered_files_and_changes_none(self):
        w = World(self)
        self.setup_cli(w)
        factory = lambda cfg: FakeAdapter({}, None, cfg.model, script=w.good)
        args = ["--config", w.cfg_path, "--list", "all", "--runs-dir", w.runs, "--execute"]
        cli.main(args, adapter_factory=factory, root=w.root)
        folder = os.listdir(w.runs)[0]
        with open(os.path.join(w.runs, folder, "stamp.json")) as handle:
            stamp1 = handle.read()
        used = []
        factory2 = lambda cfg: FakeAdapter({}, None, cfg.model, script=lambda m, s: used.append(1))
        cli.main(args + ["--resume", folder], adapter_factory=factory2, root=w.root)
        self.assertEqual(used, [])
        with open(os.path.join(w.runs, folder, "stamp.json")) as handle:
            self.assertEqual(handle.read(), stamp1)
        self.assertTrue(os.path.exists(os.path.join(w.runs, folder, "stamp.resume-2.json")))

    def test_resume_needs_the_name_of_a_folder_that_exists(self):
        w = World(self)
        self.setup_cli(w)
        calls = []
        factory = lambda cfg: FakeAdapter({}, None, cfg.model, script=lambda m, s: calls.append(1))
        args = ["--config", w.cfg_path, "--list", "all", "--runs-dir", w.runs, "--execute", "--resume"]
        os.makedirs(os.path.join(w.runs, "a-run"))
        for name in ("no-such-run", "tests/runs/a-run", os.path.join(w.runs, "a-run")):
            self.assertEqual(cli.main(args + [name], adapter_factory=factory, root=w.root), 2)
        self.assertEqual((calls, os.listdir(w.runs)), ([], ["a-run"]))

    def test_force_new_uses_a_new_folder(self):
        w = World(self)
        self.setup_cli(w)
        factory = lambda cfg: FakeAdapter({}, None, cfg.model, script=w.good)
        args = ["--config", w.cfg_path, "--list", "one", "--runs-dir", w.runs, "--execute"]
        cli.main(args, adapter_factory=factory, root=w.root)
        cli.main(args + ["--force-new"], adapter_factory=factory, root=w.root)
        self.assertEqual(len(os.listdir(w.runs)), 2)

    def test_a_missing_limit_is_a_config_error(self):
        w = World(self)
        self.setup_cli(w)
        with open(w.cfg_path) as handle:
            data = json.load(handle)
        del data["max_calls"]
        with open(w.cfg_path, "w") as handle:
            json.dump(data, handle)
        self.assertEqual(cli.main(["--config", w.cfg_path, "--list", "all"], root=w.root), 2)

    def test_example_config_is_valid_and_has_the_smoke_list(self):
        path = os.path.join(ROOT, "harness", "config.example.json")
        cfg = config_mod.load(path)
        self.assertEqual(len(cfg.case_lists["smoke"]), 3)
        for name in cfg.case_lists["smoke"]:
            cases_mod.check_form(ROOT, cases_mod.load_case(ROOT, name))

    def test_the_stub_adapters_raise(self):
        from harness.adapters import get_adapter_class
        for vendor in ("openai", "google"):
            with self.assertRaises(AdapterError) as ctx:
                get_adapter_class(vendor)({}, "k", "m")
            self.assertEqual(ctx.exception.kind, "not_implemented")
        with self.assertRaises(ValueError):
            get_adapter_class("nope")

    def test_the_core_holds_no_vendor_name(self):
        for name in ("runner.py", "guards.py", "config.py", "cases.py", "context.py", "records.py",
                     "messages.py", "__main__.py"):
            with open(os.path.join(ROOT, "harness", name), encoding="utf-8") as handle:
                text = handle.read().lower()
            for vendor in ("anthropic", "openai", "claude", "gemini"):
                self.assertNotIn(vendor, text, "%s names %s" % (name, vendor))


if __name__ == "__main__":
    unittest.main()
