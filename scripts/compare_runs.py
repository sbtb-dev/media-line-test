#!/usr/bin/env python3
"""Compare two or more answers to the same form, with the same reply, on the same build
and the same model.

Usage:
  python3 scripts/compare_runs.py <run-folder> [<run-folder> ...] [--first] [--cases-dir DIR]

Each run folder is a folder of tests/runs/ that the harness wrote (it holds
stamp.json and harness/<case>/rep-<n>/). The script groups the answers by case and
model, and compares the answers of a group. By default it reads the final answer of
a case run (the corrected answer, if there is one). With --first it reads the first
answer.

It refuses to compare answers whose stamps differ in the manifest hash, the protocol
hash, the vendor, the model, the sampling values, the form hash, or the reply hash.

Entries are matched by their unit: its number in the form. An answer from before 0.10.0
has no unit numbers, so this script cannot read it. Use the script at tag v0.9.1.

These must be the same:
  section            items, no_native_line, outside_the_test, or not_bought, for each unit
  place              placed or unplaced, for each unit
  line               the line of each placed unit
  route              the route of each no_native_line entry
  format_id, price_basis_id  of each unit in items
  cite               the IDs in cite, as a set, for each unit and for the result
  result             for a proposed line, result.value and failed_step
  buyer              the buyer, as text
These can differ: the text of item, compare_with, to_confirm, notes, and the order
of entries.

Judgment calls are a special case. Their number is not compared. A judgment call that
tests/cases/<case>/expected.json pins ("judgment_calls": [{unit, gap_words}]) must be
flagged: a run that does not flag it has a difference. A judgment call that no case pins
is not a difference. It is listed, with the number of runs that flagged it.

Unit agreement (a looser measure, in addition to the strict one above). A unit agrees if
every run puts it in the same section, with the same placement (placed or unplaced), the
same line, and the same route. The measure is the share of units that agree. The result of
a proposed line is not a unit: it is reported apart. The text of item, the cites, the
format, and the buyer are not read.

Exit code: 0 if every group agrees, 1 if a group has a difference or is refused,
2 for a usage error.

Standard library only. No network. Python 3.9 or later.
"""
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SECTIONS = ("items", "no_native_line", "outside_the_test", "not_bought")
STAMP_FIELDS = ("manifest_hash", "protocol_hash", "messages_hash", "vendor", "model_requested", "sampling")
KEY_FIELDS = ("form_sha256", "reply_sha256")


class CompareError(Exception):
    pass


def _load_compare_case():
    spec = importlib.util.spec_from_file_location("compare_case", os.path.join(HERE, "compare_case.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


cc = _load_compare_case()
norm = cc.norm


# -- reading the answers ---------------------------------------------------------

def by_unit(answer):
    """Return {unit number: (section, entry)}. check.py reports a unit with two entries.
    Such an answer has no one placement for the unit, so both are kept in the name."""
    found = {}
    for section in SECTIONS:
        for entry in answer.get(section) or []:
            if not isinstance(entry, dict):
                continue
            unit = entry.get("unit")
            if type(unit) is not int:
                raise CompareError("an entry of %s has no unit number. An answer from before 0.10.0 needs the "
                                   "script at tag v0.9.1." % section)
            name = unit
            while name in found:
                name = "%s (again)" % name
            found[name] = (section, entry)
    return found


def placement(section, entry):
    """The place of a unit, as plain data that two runs can compare."""
    place = {"section": section, "place": "unplaced" if entry.get("unplaced") is True else "placed"}
    if section == "items" and place["place"] == "placed":
        place["line"] = norm(entry.get("line", ""))
    if section == "no_native_line":
        place["route"] = norm(entry.get("route", ""))
    return place


def cite_set(entry):
    cites = entry.get("cite")
    return sorted(norm(c) for c in cites if isinstance(c, str)) if isinstance(cites, list) else []


def result_of(answer):
    result = answer.get("result")
    if not isinstance(result, dict):
        return None
    return {"value": norm(result.get("value", "")), "failed_step": norm(result.get("failed_step", ""))}


def signature(answer):
    """The fields that must be the same, as {field name: value}."""
    sig = {}
    for unit, (section, entry) in by_unit(answer).items():
        for name, value in placement(section, entry).items():
            sig["unit %s.%s" % (unit, name)] = value
        sig["unit %s.cite" % unit] = cite_set(entry)
        if section == "items":
            for name in ("format_id", "price_basis_id"):
                sig["unit %s.%s" % (unit, name)] = entry.get(name, "not_stated")
    if result_of(answer):
        for name, value in result_of(answer).items():
            sig["result." + name] = value
        sig["result.cite"] = cite_set(answer["result"])
    if "buyer" in answer:
        sig["buyer"] = norm(answer["buyer"])
    return sig


def judgment_calls(answer):
    """Return the units that the judgment calls name, each one once."""
    return {"unit %s" % c.get("unit") for c in answer.get("judgment_calls") or [] if isinstance(c, dict)}


def pinned_missing(answer, pins):
    """The pins that the answer does not flag."""
    lines, _ = cc.check_pinned_judgment_calls(answer, pins)
    return [l for l in lines if "NOT FLAGGED" in l]


# -- the comparison --------------------------------------------------------------

def differing_fields(signatures):
    """Return {field: [value of each run]} for each field that is not the same."""
    names = sorted({k for s in signatures for k in s})
    out = {}
    for name in names:
        values = [s.get(name, "(absent)") for s in signatures]
        if any(v != values[0] for v in values[1:]):
            out[name] = values
    return out


def unit_agreement(answers):
    """Return {units, agree, share, disagree, result_agrees}: the units that any run lists,
    how many agree in every run, the share, and the units that do not agree."""
    places = [{u: placement(s, e) for u, (s, e) in by_unit(a).items()} for a in answers]
    names = sorted({u for p in places for u in p}, key=str)
    disagree = [u for u in names if any(p.get(u) != places[0].get(u) for p in places)]
    results = [result_of(a) for a in answers]
    total = len(names)
    # The result of a proposed line is the answer that a user acts on. Report it apart.
    return {"units": total, "agree": total - len(disagree),
            "share": (total - len(disagree)) / total if total else 1.0, "disagree": disagree,
            "result_agrees": None if not any(results) else all(r == results[0] for r in results)}


def compare_answers(answers, pins=None):
    """Compare a list of answers. Return a dict with: runs, distinct, differences
    (field -> values), pinned (the pins that each run did not flag), and unpinned
    (judgment calls that no pin names, with the number of runs that flagged them)."""
    if len(answers) < 2:
        raise CompareError("need two answers or more")
    sigs = [signature(a) for a in answers]
    distinct = len({json.dumps(s, sort_keys=True) for s in sigs})
    differences = differing_fields(sigs)
    pinned = [pinned_missing(a, pins) for a in answers] if pins else [[] for _ in answers]
    pinned_names = {"unit %s" % pin.get("unit") for pin in pins or []}
    counts = {}
    for answer in answers:
        for name in judgment_calls(answer):
            if name not in pinned_names:
                counts[name] = counts.get(name, 0) + 1
    return {"runs": len(answers), "distinct": distinct, "differences": differences,
            "pinned_not_flagged": pinned, "unpinned_judgment_calls": counts,
            "unit_agreement": unit_agreement(answers)}


# -- run folders -----------------------------------------------------------------

def read_json(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def collect(folders, first=False):
    """Return {(case, model): [run, ...]}. A run is a dict with: answer, stamp, key_fields, where."""
    groups = {}
    for folder in folders:
        stamp_path = os.path.join(folder, "stamp.json")
        if not os.path.exists(stamp_path):
            raise CompareError("%s has no stamp.json. Only harness runs can be compared." % folder)
        stamp = read_json(stamp_path)
        base = os.path.join(folder, "harness")
        for case in sorted(os.listdir(base)) if os.path.isdir(base) else []:
            for rep in sorted(os.listdir(os.path.join(base, case))):
                rep_dir = os.path.join(base, case, rep)
                record_path = os.path.join(rep_dir, "record.json")
                if not os.path.exists(record_path):
                    continue
                record = read_json(record_path)
                name = "answer.json"
                if not first and os.path.exists(os.path.join(rep_dir, "answer.corrected.json")):
                    name = "answer.corrected.json"
                if not os.path.exists(os.path.join(rep_dir, name)):
                    continue
                groups.setdefault((case, stamp["model_requested"]), []).append({
                    "answer": read_json(os.path.join(rep_dir, name)), "stamp": stamp,
                    "key_fields": record.get("key_fields", {}), "where": "%s/%s/%s" % (
                        os.path.basename(folder.rstrip("/")), case, rep)})
    return groups


def stamp_differences(runs):
    out = []
    for field in STAMP_FIELDS:
        values = {json.dumps(r["stamp"].get(field), sort_keys=True) for r in runs}
        if len(values) > 1:
            out.append(field)
    for field in KEY_FIELDS:
        values = {json.dumps(r["key_fields"].get(field), sort_keys=True) for r in runs}
        if len(values) > 1:
            out.append(field)
    return out


def find_pins(cases_dir, case):
    for path in (os.path.join(cases_dir, case, "expected.json"), os.path.join(cases_dir, case + ".expected.json")):
        if os.path.exists(path):
            return read_json(path).get("judgment_calls") or []
    return []


def report(groups, cases_dir):
    """Return (text, exit code)."""
    lines = []
    code = 0
    for (case, model) in sorted(groups):
        runs = groups[(case, model)]
        lines.append("## %s, model %s" % (case, model))
        if len(runs) < 2:
            lines.append("- %d run. Nothing to compare." % len(runs))
            continue
        bad = stamp_differences(runs)
        if bad:
            lines.append("- REFUSED: the stamps differ in %s. These answers are not comparable." % ", ".join(bad))
            code = 1
            continue
        try:
            result = compare_answers([r["answer"] for r in runs], find_pins(cases_dir, case))
        except CompareError as problem:
            lines.append("- REFUSED: %s" % problem)
            code = 1
            continue
        lines.append("- Runs: %d. Distinct results: %d." % (result["runs"], result["distinct"]))
        ua = result["unit_agreement"]
        lines.append("- Units that agree: %d of %d (%d%%)." % (ua["agree"], ua["units"], round(100 * ua["share"])))
        if ua["result_agrees"] is not None:
            lines.append("- Result of the proposed line: %s." % ("the same" if ua["result_agrees"] else "differs"))
        if result["differences"]:
            code = 1
            for name, values in result["differences"].items():
                lines.append("- DIFFERS %s:" % name)
                for run, value in zip(runs, values):
                    lines.append("    %s: %s" % (run["where"], value))
        for run, missing in zip(runs, result["pinned_not_flagged"]):
            for line in missing:
                code = 1
                lines.append("- PINNED judgment call not flagged in %s: %s" % (run["where"], line.strip()))
        if not result["differences"] and not any(result["pinned_not_flagged"]):
            lines.append("- No difference.")
        if result["unpinned_judgment_calls"]:
            lines.append("- Judgment calls that no case pins (not a difference), with the number of runs that flagged them:")
            for name, count in sorted(result["unpinned_judgment_calls"].items()):
                lines.append("    %d of %d: %s" % (count, result["runs"], name))
    return "\n".join(lines) + "\n", code


def main(argv):
    args = [a for a in argv[1:]]
    first = "--first" in args
    args = [a for a in args if a != "--first"]
    cases_dir = os.path.join(ROOT, "tests", "cases")
    if "--cases-dir" in args:
        i = args.index("--cases-dir")
        if i + 1 >= len(args):
            print("usage: --cases-dir needs a folder")
            return 2
        cases_dir = args[i + 1]
        del args[i:i + 2]
    if not args:
        print(__doc__.split("\n\n")[0])
        print("usage: python3 scripts/compare_runs.py <run-folder> [<run-folder> ...] [--first]")
        return 2
    try:
        groups = collect(args, first)
    except (CompareError, OSError, ValueError) as problem:
        print("error: %s" % problem)
        return 2
    text, code = report(groups, cases_dir)
    print(text, end="")
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv))
