#!/usr/bin/env python3
"""Write tests/COVERAGE.md and tests/coverage.json: what the repository's tests cover.

The report reads the repository only. It makes no network call. The build runs it.
Both files are generated. Do not edit them by hand. The output has no date and no
time stamp, so running it twice changes no file.

It holds six tables: cases by version and build, cases by model, expected values, IDs, check
errors, and agreement between runs. Old run folders have no stamp.json. The report
reads their version and model from RESULTS.md where it can. Where it cannot, it
writes "not recorded". It does not guess.

Standard library only. Python 3.9 or later.
"""
import ast
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)

NOT_RECORDED = "not recorded"
MODEL_ID = re.compile(r"\bclaude-[a-z0-9][a-z0-9.-]*[a-z0-9]\b")


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


check = load(os.path.join(ROOT, "skill", "media-line-test", "scripts", "check.py"), "check")
check_form = load(os.path.join(HERE, "check_form.py"), "check_form")
compare_runs = load(os.path.join(HERE, "compare_runs.py"), "compare_runs")
from harness import cases as cases_mod  # noqa: E402
from harness import context as context_mod  # noqa: E402


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as handle:
        return handle.read()


def version_key(text):
    return tuple(int(x) for x in text.split("."))


def current_version():
    return read("VERSION").strip()


def current_build():
    """The manifest hash of the skill folder as it is now. One version can have more than
    one build before its release. The conditions of STABILITY.md are for one build."""
    return context_mod.manifest_hash(ROOT)


# -- runs ------------------------------------------------------------------------

def read_runs(case_names):
    """Return a list of run records. Each has: folder, version, models, harness (bool),
    and an entry for each case run: {case, count, record (a harness record or None)}."""
    base = os.path.join(ROOT, "tests", "runs")
    runs = []
    for folder in sorted(os.listdir(base)):
        full = os.path.join(base, folder)
        if not os.path.isdir(full):
            continue
        results = os.path.join(full, "RESULTS.md")
        text = read(os.path.relpath(results, ROOT)) if os.path.exists(results) else ""
        stamp = None
        stamp_path = os.path.join(full, "stamp.json")
        if os.path.exists(stamp_path):
            with open(stamp_path, encoding="utf-8") as handle:
                stamp = json.load(handle)
        version = stamp["version"] if stamp else None
        if version is None:
            match = re.search(r"Version: (\d+\.\d+\.\d+)", text)
            version = match.group(1) if match else None
        if version is None:
            match = re.search(r"-v(\d+\.\d+\.\d+)", folder)
            version = match.group(1) if match else NOT_RECORDED
        if stamp:
            models = [stamp["model_requested"]]
        else:
            models = sorted(set(MODEL_ID.findall(text))) or [NOT_RECORDED]
        entries = []
        harness_dir = os.path.join(full, "harness")
        if stamp and os.path.isdir(harness_dir):
            for case in sorted(os.listdir(harness_dir)):
                for rep in sorted(os.listdir(os.path.join(harness_dir, case))):
                    rec = os.path.join(harness_dir, case, rep, "record.json")
                    if os.path.exists(rec):
                        with open(rec, encoding="utf-8") as handle:
                            record = json.load(handle)
                        answer = None
                        for name in ("answer.corrected.json", "answer.json"):
                            path = os.path.join(harness_dir, case, rep, name)
                            if os.path.exists(path):
                                with open(path, encoding="utf-8") as handle:
                                    answer = json.load(handle)
                                break
                        entries.append({"case": case, "record": record, "answer": answer, "where": "%s/%s/%s" % (folder, case, rep)})
        else:
            # An old folder: count the answer files for each case in each subfolder.
            for sub in sorted(os.listdir(full)):
                subdir = os.path.join(full, sub)
                if not os.path.isdir(subdir):
                    continue
                units = {}
                for name in sorted(os.listdir(subdir)):
                    stem = name.split(".")[0]
                    if stem not in case_names or name.endswith((".reading.json", ".input.txt")):
                        continue
                    kind = "json" if name.endswith(".json") else ("md" if name.endswith(".md") else None)
                    if kind:
                        units.setdefault(stem, {"json": 0, "md": 0})[kind] += 1
                for stem, count in sorted(units.items()):
                    entries.append({"case": stem, "record": None, "answer": None,
                                    "count": count["json"] or 1, "where": "%s/%s" % (folder, sub)})
        runs.append({"folder": folder, "version": version, "models": models, "harness": bool(stamp),
                     "build": stamp.get("manifest_hash") if stamp else None, "entries": entries})
    return runs


def run_count(entry):
    return entry.get("count", 1)


# -- table 1 and 2 --------------------------------------------------------------

def table_by_version(cases, runs, current, build=None):
    rows = []
    for case in cases:
        versions = []
        current_runs = build_runs = 0
        models = set()
        for run in runs:
            for entry in run["entries"]:
                if entry["case"] != case.name:
                    continue
                if run["version"] != NOT_RECORDED:
                    versions.append(run["version"])
                if run["version"] == current:
                    current_runs += run_count(entry)
                    if build and run.get("build") == build:
                        build_runs += run_count(entry)
                    models.update(run["models"])
        rows.append({"case": case.name, "type": case.type,
                     "last_version": max(versions, key=version_key) if versions else "none",
                     "runs_on_current": current_runs, "runs_on_build": build_runs, "models": sorted(models),
                     "no_run_on_current": current_runs == 0, "no_run_on_build": build_runs == 0})
    return rows


def table_by_model(runs, current, build=None):
    cells = {}
    for run in runs:
        if run["version"] != current:
            continue
        for entry in run["entries"]:
            for model in run["models"]:
                cell = cells.setdefault((entry["case"], model), {"runs": 0, "passed_first": 0, "passed_final": 0,
                                                                  "no_difference": 0, "compared": 0, "recorded": 0,
                                                                  "runs_on_build": 0, "passed_final_on_build": 0})
                cell["runs"] += run_count(entry)
                record = entry.get("record")
                if build and run.get("build") == build:
                    cell["runs_on_build"] += run_count(entry)
                    cell["passed_final_on_build"] += bool(record and record.get("final_pass"))
                if record:
                    cell["recorded"] += 1
                    cell["passed_first"] += bool(record.get("first_pass"))
                    cell["passed_final"] += bool(record.get("final_pass"))
                    if record.get("compare") is not None:
                        cell["compared"] += 1
                        cell["no_difference"] += record["compare"]["differences"] == 0
    return [dict(case=c, model=m, **v) for (c, m), v in sorted(cells.items())]


# -- table 3 and 4 --------------------------------------------------------------

def expected_values(cases):
    """Return {case: {"file", "values": [{field, value, status, spec}]}}."""
    out = {}
    for case in cases:
        values = []
        if case.expected_path:
            with open(case.expected_path, encoding="utf-8") as handle:
                data = json.load(handle)
            for index, spec in enumerate(data.get("items", [])):
                label = compare_runs.cc.label(spec)
                for field, content in spec.items():
                    if isinstance(content, dict) and "value" in content:
                        values.append({"item": label, "field": field, "value": content["value"],
                                       "status": content.get("status", "draft"), "spec": spec, "index": index})
            for pin in data.get("judgment_calls", []) or []:
                values.append({"item": compare_runs.cc.label(pin), "field": "judgment_call",
                               "value": pin.get("gap_words"), "status": pin.get("status", "draft"),
                               "spec": pin, "index": None})
            if isinstance(data.get("result"), dict):
                values.append({"item": "(result)", "field": "result", "value": data["result"].get("value"),
                               "status": data["result"].get("status", "draft"), "spec": data["result"], "index": None})
        out[case.name] = {"file": os.path.relpath(case.expected_path, ROOT) if case.expected_path else None,
                          "values": values}
    return out


def table_expected(expected):
    rows = []
    totals = {"values": 0, "confirmed": 0, "draft": 0}
    for name, info in expected.items():
        confirmed = sum(1 for v in info["values"] if v["status"] == "confirmed")
        row = {"case": name, "file": info["file"], "values": len(info["values"]), "confirmed": confirmed,
               "draft": len(info["values"]) - confirmed}
        rows.append(row)
        for key in totals:
            totals[key] += row[key]
    return rows, totals


def flatten_ids(value):
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        out = []
        for x in value:
            out.extend(flatten_ids(x))
        return out
    return []


def cites_in(node, found):
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "cite" and isinstance(value, list):
                found.update(c for c in value if isinstance(c, str))
            else:
                cites_in(value, found)
    elif isinstance(node, list):
        for x in node:
            cites_in(x, found)


def table_ids(expected, runs, current):
    mapping = check.load_data(os.path.join(ROOT, "data", "mapping.yaml"))
    instr = check.load_data(os.path.join(ROOT, "data", "instructions.yaml"))
    ids = [(e["id"], "mapping row" if e["id"].startswith("M-") else "other", e["status"]) for e in mapping["rows"]]
    ids += [(e["id"], "reading note, check, scope, rule, or form" if not e["id"].startswith("SR-") else "second rule", e["status"])
            for e in mapping["others"]]
    ids += [(e["id"], "instruction", e["status"]) for e in instr["others"]]
    named = {}
    for case, info in expected.items():
        for value in info["values"]:
            if value["field"] == "cites":
                for ident in flatten_ids(value["value"]):
                    named.setdefault(ident, set()).add(case)
    cited = {}
    for run in runs:
        if run["version"] != current:
            continue
        for entry in run["entries"]:
            if entry.get("answer"):
                found = set()
                cites_in(entry["answer"], found)
                for ident in found:
                    cited[ident] = cited.get(ident, 0) + 1
    rows = [{"id": i, "kind": kind, "status": status, "cases": sorted(named.get(i, [])),
             "runs_on_current": cited.get(i, 0)} for i, kind, status in ids]
    return rows


# -- table 5 ---------------------------------------------------------------------

def template_of(node):
    """The fixed text of a message, with a marker for each value that is filled in.
    Return None if the message is not built from text (a variable)."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod):
        return template_of(node.left)
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        left, right = template_of(node.left), template_of(node.right)
        if left is not None and right is not None:
            return left + right
        return None
    if isinstance(node, ast.JoinedStr):
        parts = []
        for value in node.values:
            parts.append(value.value if isinstance(value, ast.Constant) else "%s")
        return "".join(parts)
    return None


def error_templates():
    source = read("skill/media-line-test/scripts/check.py")
    tree = ast.parse(source)
    found = {}
    dynamic = 0
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call) or not node.args:
            continue
        func = node.func
        is_err = (isinstance(func, ast.Name) and func.id == "err") or \
                 (isinstance(func, ast.Attribute) and func.attr == "append" and
                  isinstance(func.value, ast.Name) and func.value.id == "errors")
        if not is_err:
            continue
        template = template_of(node.args[0])
        if template is None:
            dynamic += 1
        elif template.strip():
            found.setdefault(template, node.lineno)
    return found, dynamic


def template_regex(template):
    parts = re.split(r"%[-#0 +]*\d*(?:\.\d+)?[sdirfc]|%%", template)
    return re.compile(".*?".join(re.escape(p) for p in parts), re.S)


def fixture_form(source):
    """The checked form of a fixture, or None. A fixture that gives an object tests the
    reading of the file, which is not a message of check_answer."""
    if not isinstance(source, (list, str)):
        return None
    text = "\n".join(source) + "\n" if isinstance(source, list) else read(source)
    errors, checked, _ = check_form.check_form(text, check_form.load_units())
    if errors:
        raise ValueError("a fixture has a bad form: %s" % errors)
    return checked


def fixture_outputs(version):
    """Run the check, in this process, on every fail fixture. Return {fixture: output}."""
    data = check.load_data(os.path.join(ROOT, "data", "mapping.yaml"))
    folder = os.path.join(ROOT, "tests", "check_fixtures", "fail")
    outputs = {}
    for name in sorted(os.listdir(folder)):
        if not name.endswith(".json"):
            continue
        with open(os.path.join(folder, name), encoding="utf-8") as handle:
            answer = json.load(handle)
        if isinstance(answer, dict) and answer.get("version") == "@VERSION":
            answer["version"] = version
        form = fixture_form(answer.get("_form"))
        if form and answer.get("form_sha256") == "@FORM":
            answer["form_sha256"] = form["form_sha256"]
        errors = check.check_answer(answer, data, version, form)
        outputs[name[:-5]] = "\n".join(errors)
    return outputs


def table_errors(version):
    templates, dynamic = error_templates()
    outputs = fixture_outputs(version)
    rows = []
    for template, line in sorted(templates.items(), key=lambda kv: kv[1]):
        pattern = template_regex(template)
        fixtures = sorted(name for name, out in outputs.items() if pattern.search(out))
        rows.append({"error": template, "line": line, "fixtures": fixtures})
    return rows, dynamic, len(outputs)


# -- table 6 ---------------------------------------------------------------------

def table_agreement(runs, current):
    """Group the harness runs by case, model, and build (the manifest hash). Only runs
    of the same build can agree: a change of the build changes what the model reads."""
    groups = {}
    for run in runs:
        if run["version"] != current or not run["harness"]:
            continue
        with open(os.path.join(ROOT, "tests", "runs", run["folder"], "stamp.json"), encoding="utf-8") as handle:
            stamp = json.load(handle)
        build = str(stamp.get("manifest_hash", "not recorded"))[:8]
        for entry in run["entries"]:
            if entry.get("answer") is None:
                continue
            groups.setdefault((entry["case"], run["models"][0], build), []).append((run, stamp, entry))
    rows = []
    for (case, model, build), members in sorted(groups.items()):
        if len(members) < 2:
            continue
        stamps = [{"stamp": stamp, "key_fields": entry["record"].get("key_fields", {})}
                  for _, stamp, entry in members]
        bad = compare_runs.stamp_differences(stamps)
        if bad:
            rows.append({"case": case, "model": model, "build": build, "runs": len(members),
                         "result": "refused: stamps differ in " + ", ".join(bad)})
            continue
        result = compare_runs.compare_answers([e["answer"] for _, _, e in members],
                                              compare_runs.find_pins(os.path.join(ROOT, "tests", "cases"), case))
        rows.append({"case": case, "model": model, "build": build, "runs": result["runs"],
                     "distinct": result["distinct"],
                     "units": result["unit_agreement"]["units"], "units_agree": result["unit_agreement"]["agree"],
                     "result_agrees": result["unit_agreement"]["result_agrees"],
                     "differing_fields": sorted(result["differences"]),
                     "result": "agree" if not result["differences"] else "differ"})
    return rows


# -- output ----------------------------------------------------------------------

def md_row(cells):
    return "| " + " | ".join(str(c).replace("|", "\\|") for c in cells) + " |"


def render(data):
    cur = data["version"]
    out = ["<!-- Generated file. Do not edit by hand. Source: scripts/coverage_report.py. Version: %s. -->" % cur, "",
           "# Coverage report", "",
           "Version: %s. Generated by `scripts/coverage_report.py`. The build writes this file." % cur, "",
           "**What this report does not show.** It does not show that a placement is right. It does not show that a draft value is right. "
           "It counts what the repository holds: cases, recorded runs, expected values, IDs, and fixtures. "
           "A model's answer is not a record. An old run folder has no `stamp.json`. For such a folder, the version and model come from its `RESULTS.md` where it states them. "
           "Where it does not, the report says \"not recorded\".", ""]

    out += ["## 1. Cases by version", "",
            "**This build** is the skill folder as it is now: manifest hash `%s` (the first 8 characters). A version that is not released can have more than one build. "
            "Conditions 2, 4, and 6 of [STABILITY.md](../STABILITY.md) count the runs of the release build only." % data["build"][:8], "",
            "Cases with no run on this build: **%d of %d**." % (
                sum(1 for r in data["by_version"] if r["no_run_on_build"]), len(data["by_version"])), "",
            "Cases with no run on the current version (%s): **%d of %d**." % (
                cur, sum(1 for r in data["by_version"] if r["no_run_on_current"]), len(data["by_version"])), "",
            md_row(["Case", "Type", "Last version with a run", "Runs on %s" % cur, "Runs on this build", "Models of the runs on %s" % cur, "Mark"]),
            md_row(["---"] * 7)]
    for r in data["by_version"]:
        out.append(md_row([r["case"], r["type"], r["last_version"], r["runs_on_current"], r["runs_on_build"],
                           ", ".join(r["models"]) or "-", "NO RUN ON CURRENT VERSION" if r["no_run_on_current"] else
                           "NO RUN ON THIS BUILD" if r["no_run_on_build"] else ""]))

    out += ["", "## 2. Cases by model", "", "Current version only. Only harness runs record whether a run passed the check and what `compare_case.py` found. "
            "A run from an old-style folder counts as a run, and its columns say \"not recorded\".", ""]
    if data["by_model"]:
        out += [md_row(["Case", "Model", "Runs", "Passed the check (first answer)", "Passed the check (after correction)",
                        "No difference in compare_case.py", "Runs on this build", "Passed on this build (after correction)"]), md_row(["---"] * 8)]
        for r in data["by_model"]:
            rec = r["recorded"]
            out.append(md_row([r["case"], r["model"], r["runs"],
                               r["passed_first"] if rec else NOT_RECORDED, r["passed_final"] if rec else NOT_RECORDED,
                               ("%d of %d compared" % (r["no_difference"], r["compared"])) if r["compared"] else
                               ("no expected values to compare" if rec else NOT_RECORDED), r["runs_on_build"], r["passed_final_on_build"]]))
    else:
        out.append("No run is recorded on %s." % cur)

    t = data["expected_totals"]
    out += ["", "## 3. Expected values", "",
            "Values (an expected value is a field with a `value` and a `status`, or a pinned judgment call): **%d**. Confirmed: **%d**. Draft: **%d**." % (
                t["values"], t["confirmed"], t["draft"]),
            "Only the owner sets a value to `confirmed`.", "",
            md_row(["Case", "File", "Values", "Confirmed", "Draft"]), md_row(["---"] * 5)]
    for r in data["expected"]:
        out.append(md_row([r["case"], r["file"] or "no expected.json", r["values"], r["confirmed"], r["draft"]]))

    unnamed = [r["id"] for r in data["ids"] if not r["cases"] and r["status"] == "active"]
    out += ["", "## 4. IDs", "",
            "Cases name an ID in an expected value only through `cites`. Runs are the harness runs on %s that cite the ID in their final answer. "
            "An instruction ID (I-n) is not cited in an answer, so no case or run names it." % cur, "",
            "IDs that no case names: **%d of %d active IDs**." % (len(unnamed), sum(1 for r in data["ids"] if r["status"] == "active")), "",
            md_row(["ID", "Kind", "Status", "Cases that name it", "Runs on %s that cite it" % cur]), md_row(["---"] * 5)]
    for r in data["ids"]:
        out.append(md_row([r["id"], r["kind"], r["status"], ", ".join(r["cases"]) or "none", r["runs_on_current"]]))
    out += ["", "No case names: " + (", ".join(unnamed) or "none") + ".", ""]

    no_fixture = [r for r in data["errors"] if not r["fixtures"]]
    out += ["## 5. Check errors", "",
            "Each error that `check.py` can report (a message built from fixed text, found in the source), and the fail fixtures that produce it. "
            "The report runs the check on %d fail fixtures. `check.py` also has %d error site(s) that a variable builds. The report does not list them." % (
                data["error_fixture_count"], data["error_dynamic"]), "",
            "Errors with no fixture: **%d of %d**." % (len(no_fixture), len(data["errors"])), "",
            md_row(["Error (`%s` marks a filled-in value)", "check.py line", "Fail fixtures"]), md_row(["---"] * 3)]
    for r in data["errors"]:
        out.append(md_row(["`%s`" % r["error"].replace("`", "'"), r["line"], ", ".join(r["fixtures"]) or "**none**"]))

    out += ["", "## 6. Agreement", "",
            "Cases and models with two or more harness runs on %s and on the same build (the first 8 characters of the manifest hash), compared by `scripts/compare_runs.py`." % cur, ""]
    if data["agreement"]:
        out += [md_row(["Case", "Model", "Build", "Runs", "Distinct results", "Result", "Units that agree", "Proposed-line result", "Fields that differ"]),
                md_row(["---"] * 9)]
        for r in data["agreement"]:
            units = "%d of %d" % (r["units_agree"], r["units"]) if "units" in r else "-"
            out.append(md_row([r["case"], r["model"], r["build"], r["runs"], r.get("distinct", "-"), r["result"],
                               units, {True: "same", False: "differs", None: "-"}[r.get("result_agrees")],
                               ", ".join(r.get("differing_fields", [])) or "-"]))
        total = sum(r.get("units", 0) for r in data["agreement"])
        agree = sum(r.get("units_agree", 0) for r in data["agreement"])
        now = [r for r in data["agreement"] if r["build"] == data["build"][:8] and r["runs"] >= 3]
        t_now = sum(r.get("units", 0) for r in now)
        a_now = sum(r.get("units_agree", 0) for r in now)
        out += ["", "**For condition 4, this build (%s):** cases with three or more runs: %d of %d. Units that agree in them: **%d of %d**%s. "
                "Proposed lines with the same result: %d of %d." % (
                    data["build"][:8], len({r["case"] for r in now}), len(data["by_version"]), a_now, t_now,
                    " (%d%%)" % (100 * a_now // t_now) if t_now else "",
                    sum(1 for r in now if r.get("result_agrees")), sum(1 for r in now if r.get("result_agrees") is not None)),
                "", "Units that agree, all rows above, all builds: **%d of %d**%s. This number is not for condition 4." % (
            agree, total, " (%d%%)" % round(100 * agree / total) if total else "")]
        for build in sorted({r["build"] for r in data["agreement"]}):
            rows = [r for r in data["agreement"] if r["build"] == build]
            t_build = sum(r.get("units", 0) for r in rows)
            a_build = sum(r.get("units_agree", 0) for r in rows)
            out += ["", "Build %s: **%d of %d**%s." % (
                build, a_build, t_build, " (%d%%)" % round(100 * a_build / t_build) if t_build else "")]
        out += ["",
            "A unit is a numbered unit of the form. It agrees if every run puts it in the same section, with the same placement, "
            "line, and route (see the header of `scripts/compare_runs.py`). The result of a proposed line has its own column. "
            "The strict column, \"Result\", needs every compared field to match. It does not gate."]
    else:
        out.append("No case and model has two or more runs on %s. The table counts the current version only. For the agreement of "
                   "0.9.1, read this file at tag v0.9.1." % cur)
    return "\n".join(out) + "\n"


def build():
    current = current_version()
    this_build = current_build()
    names = cases_mod.all_case_names(ROOT)
    cases = [cases_mod.load_case(ROOT, n) for n in names]
    runs = read_runs(set(names))
    expected = expected_values(cases)
    rows, totals = table_expected(expected)
    errors, dynamic, fixtures = table_errors(current)
    return {"version": current, "build": this_build,
            "by_version": table_by_version(cases, runs, current, this_build),
            "by_model": table_by_model(runs, current, this_build),
            "expected": rows, "expected_totals": totals,
            "ids": table_ids(expected, runs, current),
            "errors": errors, "error_dynamic": dynamic, "error_fixture_count": fixtures,
            "agreement": table_agreement(runs, current)}


def write(rel, text):
    full = os.path.join(ROOT, rel)
    if os.path.exists(full):
        with open(full, encoding="utf-8") as handle:
            if handle.read() == text:
                return False
    with open(full, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return True


def main():
    data = build()
    changed = write("tests/COVERAGE.md", render(data))
    changed |= write("tests/coverage.json", json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n")
    print("coverage report: %d cases, %d without a run on %s, %d expected values (%d draft), %d check errors without a fixture"
          % (len(data["by_version"]), sum(1 for r in data["by_version"] if r["no_run_on_current"]), data["version"],
             data["expected_totals"]["values"], data["expected_totals"]["draft"],
             sum(1 for r in data["errors"] if not r["fixtures"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
