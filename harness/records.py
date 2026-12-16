"""Write stamp.json and RESULTS.md for a run folder. A file is never overwritten.
A resumed run adds numbered files and changes none."""
import json
import os
import subprocess

from . import HARNESS_VERSION
from .runner import put

THIRD_PATH = ("A harness run is a third path, beside the skill in a host and the pasted prompt. "
              "It does not show that the other two paths give the same answer.")


def git_info(root, run_dir=None):
    """The commit, and if the working tree is clean. The run's own new folder does not count."""
    def run(*args):
        try:
            out = subprocess.run(["git"] + list(args), cwd=root, capture_output=True, text=True, check=True)
            return out.stdout.strip()
        except (OSError, subprocess.CalledProcessError):
            return None
    paths = ["--", "."]
    if run_dir and os.path.realpath(run_dir).startswith(os.path.realpath(root) + os.sep):
        paths.append(":(exclude)" + os.path.relpath(os.path.realpath(run_dir), os.path.realpath(root)))
    commit = run("rev-parse", "HEAD")
    return {"commit": commit,
            "working_tree_clean": (run("status", "--porcelain", *paths) == "") if commit else None}


def next_name(run_dir, stem, ext):
    name = "%s.%s" % (stem, ext)
    n = 1
    while os.path.exists(os.path.join(run_dir, name)):
        n += 1
        name = "%s.resume-%d.%s" % (stem, n, ext)
    return name


def read_records(run_dir):
    rows = []
    base = os.path.join(run_dir, "harness")
    if not os.path.isdir(base):
        return rows
    for case in sorted(os.listdir(base)):
        for sub in sorted(os.listdir(os.path.join(base, case))):
            for name in ("record.json", "record.partial.json"):
                path = os.path.join(base, case, sub, name)
                if os.path.exists(path):
                    with open(path, encoding="utf-8") as handle:
                        row = json.load(handle)
                    row["_folder"] = "%s/%s" % (case, sub)
                    rows.append(row)
                    break
    return rows


def build_stamp(runner, version, started, ended, stop):
    git = git_info(runner.root, runner.run_dir)
    budget = runner.budget
    cfg = runner.cfg
    stamp = {
        "version": version,
        "manifest_hash": runner.identity["manifest_hash"],
        "source_commit": git["commit"],
        "working_tree_clean": git["working_tree_clean"],
        "protocol_hash": runner.identity["protocol_hash"],
        "messages_hash": runner.identity["messages_hash"],
        "context_sha256": runner.info["context_sha256"],
        "harness_version": HARNESS_VERSION,
        "vendor": cfg.vendor,
        "model_requested": cfg.model,
        "model_returned": sorted(runner.models_returned),
        "sampling": cfg.sampling,
        "max_output_tokens": cfg.max_output_tokens,
        "adapter_options": {k: v for k, v in cfg.adapter_options.items()},
        "started": started.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "ended": ended.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "totals": {"calls": budget.calls, "tokens": budget.tokens, "cost": round(budget.cost, 6)},
        "context_tokens": {"value": runner.ctx_tokens, "how": runner.ctx_tokens_source},
        "limits": {k: getattr(cfg, k) for k in (
            "max_calls", "max_output_tokens", "max_input_tokens", "token_budget",
            "daily_token_limit", "call_timeout_s", "run_time_limit_s",
            "max_consecutive_failures", "concurrency", "repetitions")},
        "guard_stop": ({"reason": stop.reason, "detail": stop.detail} if stop else None),
        "provenance": {
            "version": "observed (VERSION file)", "manifest_hash": "observed (MANIFEST.txt)",
            "source_commit": "observed (git)", "protocol_hash": "observed",
            "harness_version": "observed", "vendor": "config", "model_requested": "config",
            "model_returned": "vendor response", "sampling": "config, sent as written",
            "started": "observed", "ended": "observed", "totals.calls": "observed",
            "totals.tokens": "vendor response (usage fields)",
            "totals.cost": "computed from vendor token counts and the owner's local rates",
            "context_tokens": "vendor response when counted, else estimated by the harness"},
    }
    return stamp


def results_text(stamp, rows, run_dir, title):
    done = [r for r in rows if r["status"] in ("complete", "failed")]
    answers = [r for r in done if r.get("first_pass") is not None]
    first = sum(1 for r in answers if r["first_pass"])
    final = sum(1 for r in answers if r["final_pass"])
    lines = ["# %s" % title, "",
             "Date: %s. Version: %s. Source commit: `%s`. Harness %s. These files are records. Do not edit them."
             % (stamp["started"][:10], stamp["version"], (stamp["source_commit"] or "not recorded")[:7],
                stamp["harness_version"]), "",
             "## How the runs were made", "",
             "- %s" % THIRD_PATH,
             "- The harness gave the model the files of the skill folder, in a fixed order, and a short protocol text. "
             "It ran `check_form.py` on the form of the case, and gave the model the checked form only, never a seller's text. "
             "It ran `check.py` on the answer, and sent the errors once if there were any (SKILL.md step 9).",
             "- **Vendor and model.** `%s`, requested `%s`, returned `%s`. Sampling values, as sent: `%s`."
             % (stamp["vendor"], stamp["model_requested"], ", ".join(stamp["model_returned"]) or "not recorded",
                json.dumps(stamp["sampling"], sort_keys=True)),
             "- **Build of the skill:** manifest hash `%s`. Protocol hash `%s`." % (
                 stamp["manifest_hash"], stamp["protocol_hash"]),
             "- **Limits.** The models are not clean-room checks of the skill in a host. There is one run for each case and repetition. "
             "A model's answer is not a record. Every expected value that `compare_case.py` used is a draft unless `expected.json` says `confirmed`.",
             "- `stamp.json` marks which values the harness observed and which it took from the vendor's response.", ""]
    if stamp.get("guard_stop"):
        lines += ["**The run stopped at a limit:** `%s`. %s" % (stamp["guard_stop"]["reason"],
                                                               stamp["guard_stop"]["detail"]), ""]
    lines += ["## Results", "",
              "Calls: %d. Tokens (as reported by the vendor): %d. Case runs with an answer: %d. "
              "Pass rate of the first answer: %d of %d. Pass rate after the one correction round: %d of %d."
              % (stamp["totals"]["calls"], stamp["totals"]["tokens"], len(answers), first, len(answers),
                 final, len(answers)), "",
              "| Case | Type | Rep | Turns | First answer | After correction | Compare | Failure |",
              "|---|---|---|---|---|---|---|---|"]

    def mark(value):
        return {True: "pass", False: "fail", None: "none"}[value]
    for r in rows:
        cmp = r.get("compare")
        lines.append("| %s | %s | %s | %s | %s | %s | %s | %s |" % (
            r["case"], r["type"], r["repetition"], r.get("turns", 0),
            mark(r.get("first_pass")), mark(r.get("final_pass")) if r.get("first_pass") is False or r.get("final_pass") is not None else "none",
            ("%d difference(s)" % cmp["differences"]) if cmp else "no expected.json",
            r.get("failure") or (("stopped: " + r.get("stop", "")) if r["status"] == "stopped" else "")))
    findings = [(r["case"], r["repetition"], f) for r in rows for f in r.get("first_message_findings", [])]
    if any("first_message_findings" in r for r in rows):
        lines += ["", "## Findings of the first-message checks", ""]
        if not findings:
            lines.append("None.")
        for case, rep, f in findings:
            lines.append("- %s, rep %s: %s %s" % (case, rep, f.get("rule"), f.get("message", "")))
    return "\n".join(lines) + "\n"


def write_run_records(runner, version, started, ended, stop, run_dir, label):
    rows = read_records(run_dir)
    stamp = build_stamp(runner, version, started, ended, stop)
    stamp_name = next_name(run_dir, "stamp", "json")
    put(os.path.join(run_dir, stamp_name), json.dumps(stamp, indent=2, ensure_ascii=False) + "\n")
    title = "Harness run on %s: %s" % (version, label)
    put(os.path.join(run_dir, next_name(run_dir, "RESULTS", "md")), results_text(stamp, rows, run_dir, title))
    return stamp_name
