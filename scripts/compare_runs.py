#!/usr/bin/env python3
"""Compare two or more answers to the same input, with the same reply, on the same
build and the same model.

Usage:
  python3 scripts/compare_runs.py <run-folder> [<run-folder> ...] [--first] [--cases-dir DIR]

Each run folder is a folder of tests/runs/ that the harness wrote (it holds
stamp.json and harness/<case>/rep-<n>/). The script groups the answers by case and
model, and compares the answers of a group. By default it reads the final answer of
a case run (the corrected answer, if there is one). With --first it reads the first
answer.

It refuses to compare answers whose stamps differ in the manifest hash, the protocol
hash, the vendor, the model, the sampling values, the input hash, or the reply hash.

These must be the same:
  split              the set of "source" quotes of each section, and the
                     not_a_part entries with their reasons
  section            items, no_native_line, outside_the_test, or not_bought, and
                     placed or unplaced, for each part
  line               the line of each placed part
  route              the route of each no_native_line entry
  result             for a proposed line, result.value and failed_step
  cite               the IDs in cite, as a set, for each part and for the result
  reading            reading.status and the corrections
  buyer              the buyer, by role: "your brand", "the brand addressed as you",
                     and similar words with no name all count as one value
                     ("the brand addressed"). "not stated" is a second value. A name
                     is compared as text.
These can differ: the text of item, compare_with, to_confirm, notes, and the order
of entries. Entries are matched by their source quotes, not by the text of item. A part with no
quote is matched by its line, then by the text of item if it has no line. In a proposed
line, a quote is optional and the runs differ in whether they give one, so a part is
always matched by its line and the quotes of the split are not compared.
Entries with the same source quotes are matched in the order of their item text. That
is a known limit.

Judgment calls are a special case. Their number is not compared. A judgment call that
tests/cases/<case>/expected.json pins ("judgment_calls": [{source_key, gap_words}])
must be flagged: a run that does not flag it has a difference. A judgment call that
no case pins is not a difference. It is listed, with the number of runs that flagged it.

Part agreement (a looser measure, in addition to the strict one above). A part is an
entry that any run listed, or, for a proposed line, the result. A part agrees if every
run lists it, in the same section, with the same placement: placed or unplaced, the
line of a placed item, and the route of a no_native_line entry. For the result of a
proposed line, result.value and failed_step must be the same. The measure is the share
of parts that agree. A part that one run lists and another does not is a part that does
not agree. A part that moves between sections counts twice. In an offer, parts are matched
across runs by the overlap of their quotes (one quote holds the other, and the shorter
has 8 characters or more), because runs cut the same sentence at different points.
In a proposed line, parts are matched by their line. The text of item, the cites, the
buyer, the reading, and the quotes of not_a_part are not read.

Exit code: 0 if every group agrees, 1 if a group has a difference or is refused,
2 for a usage error.

Standard library only. No network. Python 3.9 or later.
"""
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SECTIONS = ("items", "no_native_line", "outside_the_test", "not_bought")
STAMP_FIELDS = ("manifest_hash", "protocol_hash", "messages_hash", "vendor", "model_requested", "sampling")
KEY_FIELDS = ("input_sha256", "reply_sha256")


class CompareError(Exception):
    pass


def _load_compare_case():
    spec = importlib.util.spec_from_file_location("compare_case", os.path.join(HERE, "compare_case.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


cc = _load_compare_case()
plain = cc.plain
norm = cc.norm


# -- reading the answers ---------------------------------------------------------

def entry_key(entry, proposed=False):
    """The key of a part: its source quotes. A part with no quote uses its line, or its
    item text if it has no line. In a proposed line, a quote is optional, and the
    runs differ in whether they give one, so a proposed-line part never uses it."""
    quotes = entry.get("source")
    if not proposed and isinstance(quotes, list) and quotes:
        return " | ".join(sorted(plain(q) for q in quotes if isinstance(q, str)))
    if isinstance(entry.get("line"), str) and entry["line"].strip():
        return "line: " + plain(entry["line"])
    return "item: " + plain(entry.get("item", ""))


GENERIC_BUYER_WORDS = {"your", "you", "the", "a", "brand", "company", "advertiser", "client", "that", "text",
                       "offer", "addresses", "addressed", "as", "not", "named", "name", "is", "of"}


def buyer_role(text):
    """Reduce the buyer text to its role. 'Your brand', 'Your company (the brand
    addressed as you)', and similar words with no name give one value. 'not stated'
    gives a second value. Any other text keeps its words. Known limit: a name that
    is only generic words is read as the addressed brand."""
    value = norm(text)
    if "not stated" in value:
        return "not stated"
    rest = re.sub(r"[()\"'.,;:]", " ", value)
    words = [w for w in rest.split() if w not in GENERIC_BUYER_WORDS]
    if not words and re.search(r"\b(you|your|addressed|addresses)\b", value):
        return "the brand addressed"
    return value


def keyed_entries(answer):
    """Return {(section, key): entry}. Entries with the same key get a number, in
    the order of their item text."""
    result = {}
    proposed = answer.get("input_type") == "proposed_line"
    for section in SECTIONS:
        group = {}
        for entry in answer.get(section) or []:
            if isinstance(entry, dict):
                group.setdefault(entry_key(entry, proposed), []).append(entry)
        for key, entries in group.items():
            entries.sort(key=lambda e: plain(e.get("item", "")))
            for n, entry in enumerate(entries):
                result[(section, key if n == 0 else "%s #%d" % (key, n + 1))] = entry
    return result


def signature(answer):
    """The fields that must be the same, as {field name: value}. Values are plain
    JSON-like data, so that two signatures can be compared and printed."""
    sig = {}
    for section in SECTIONS:
        quotes = set()
        for entry in answer.get(section) or []:
            if isinstance(entry, dict) and isinstance(entry.get("source"), list):
                quotes.update(plain(q) for q in entry["source"] if isinstance(q, str))
        if answer.get("input_type") != "proposed_line":
            sig["split." + section] = sorted(quotes)
    sig["split.not_a_part"] = sorted(
        "%s -> %s [%s]" % (plain(e.get("from", "")), plain(e.get("to", "")), norm(e.get("reason", "")))
        for e in answer.get("not_a_part") or [] if isinstance(e, dict))
    for (section, key), entry in sorted(keyed_entries(answer).items()):
        where = "part[%s: %s]" % (section, key[:60])
        placed = "unplaced" if entry.get("unplaced") is True else "placed"
        sig[where + ".place"] = placed
        if section == "items" and placed == "placed":
            sig[where + ".line"] = norm(entry.get("line", ""))
        if section == "no_native_line":
            sig[where + ".route"] = norm(entry.get("route", ""))
        cites = entry.get("cite")
        sig[where + ".cite"] = sorted(norm(c) for c in cites if isinstance(c, str)) if isinstance(cites, list) else []
    result = answer.get("result")
    if isinstance(result, dict):
        sig["result.value"] = norm(result.get("value", ""))
        sig["result.failed_step"] = norm(result.get("failed_step", ""))
        cites = result.get("cite")
        sig["result.cite"] = sorted(norm(c) for c in cites if isinstance(c, str)) if isinstance(cites, list) else []
    reading = answer.get("reading")
    if isinstance(reading, dict):
        sig["reading.status"] = norm(reading.get("status", ""))
        sig["reading.corrections"] = sorted(
            "%s: %s -> %s (%s)" % (plain(c.get("quote", "")), norm(c.get("was", "")),
                                    norm(c.get("now", "")), norm(c.get("by", "")))
            for c in reading.get("corrections") or [] if isinstance(c, dict))
    if "buyer" in answer:
        sig["buyer"] = buyer_role(answer.get("buyer", ""))
    return sig


def judgment_calls(answer):
    """Return {part key: gap text} for each judgment call. The part is the entry
    whose item text the call names."""
    by_item = {}
    for (section, key), entry in keyed_entries(answer).items():
        by_item.setdefault(norm(entry.get("item", "")), (section, key))
    found = {}
    for call in answer.get("judgment_calls") or []:
        if isinstance(call, dict):
            where = by_item.get(norm(call.get("item", "")))
            name = "%s: %s" % where if where else "item: " + plain(call.get("item", ""))
            found[name] = str(call.get("gap", ""))
    return found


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


def part_signatures(answer):
    """Return {part name: placement} for the part agreement measure. The placement is
    plain data that two runs can compare."""
    parts = {}
    for (section, key), entry in keyed_entries(answer).items():
        placement = {"place": "unplaced" if entry.get("unplaced") is True else "placed"}
        if section == "items" and placement["place"] == "placed":
            placement["line"] = norm(entry.get("line", ""))
        if section == "no_native_line":
            placement["route"] = norm(entry.get("route", ""))
        parts["%s: %s" % (section, key)] = placement
    result = answer.get("result")
    if isinstance(result, dict):
        parts["result"] = {"value": norm(result.get("value", "")), "failed_step": norm(result.get("failed_step", ""))}
    return parts


QUOTE_EDGE = " .,;:!?\"'()[]"
MIN_OVERLAP = 8  # characters. A shorter quote is too small to say that two parts are the same.


def quotes_overlap(a, b):
    """Two quotes name the same words of the input if one holds the other, after the
    same changes as the check applies and without the marks at the ends. Runs cut
    the same sentence at different points ("You can have a display banner" and
    "a display banner")."""
    a = plain(a).strip(QUOTE_EDGE)
    b = plain(b).strip(QUOTE_EDGE)
    short, long_ = (a, b) if len(a) <= len(b) else (b, a)
    return len(short) >= MIN_OVERLAP and short in long_


def offer_part_signatures(answers):
    """Match the parts of an offer across runs by the overlap of their quotes, in the same
    section. An entry joins the first group that has no entry of its own answer. Return
    one {name: placement} for each answer. Known limit: the match is greedy, so it can
    depend on the order of the answers; and two parts whose quotes overlap can be taken for
    one part."""
    groups = []  # {"section", "quotes", "name", "members": {answer index: placement}}
    for index, answer in enumerate(answers):
        for section in SECTIONS:
            for entry in answer.get(section) or []:
                if not isinstance(entry, dict):
                    continue
                quotes = [q for q in entry.get("source") or [] if isinstance(q, str)]
                placement = {"place": "unplaced" if entry.get("unplaced") is True else "placed"}
                if section == "items" and placement["place"] == "placed":
                    placement["line"] = norm(entry.get("line", ""))
                if section == "no_native_line":
                    placement["route"] = norm(entry.get("route", ""))
                home = None
                for group in groups:
                    if (group["section"] == section and index not in group["members"]
                            and any(quotes_overlap(q, g) for q in quotes for g in group["quotes"])):
                        home = group
                        break
                if home is None:
                    name = "%s: %s" % (section, " | ".join(plain(q) for q in quotes)[:60] or "item: " + plain(entry.get("item", "")))
                    home = {"section": section, "quotes": [], "name": name, "members": {}}
                    groups.append(home)
                home["quotes"].extend(quotes)
                home["members"][index] = placement
    per_answer = [{} for _ in answers]
    used = {}
    for group in groups:
        name = group["name"]
        used[name] = used.get(name, 0) + 1
        if used[name] > 1:
            name = "%s #%d" % (name, used[name])
        for index, placement in group["members"].items():
            per_answer[index][name] = placement
    return per_answer


def part_agreement(answers):
    """Return {parts, agree, share, disagree, result_agrees}: the parts that any run lists,
    how many agree in every run, the share, and the names of the parts that do not agree.
    In an offer, parts are matched by the overlap of their quotes. In a proposed line, by
    their line."""
    if all(a.get("input_type") == "proposed_line" for a in answers):
        sigs = [part_signatures(a) for a in answers]
    else:
        sigs = offer_part_signatures(answers)
        for sig, answer in zip(sigs, answers):
            result = answer.get("result")
            if isinstance(result, dict):
                sig["result"] = {"value": norm(result.get("value", "")),
                                 "failed_step": norm(result.get("failed_step", ""))}
    names = sorted({name for s in sigs for name in s})
    disagree = [n for n in names if any(n not in s for s in sigs)
                or any(s[n] != sigs[0][n] for s in sigs[1:])]
    total = len(names)
    # The result of a proposed line is the answer that a user acts on. Report it apart.
    result_agrees = None if "result" not in names else "result" not in disagree
    return {"parts": total, "agree": total - len(disagree),
            "share": (total - len(disagree)) / total if total else 1.0, "disagree": disagree,
            "result_agrees": result_agrees}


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
    pinned_names = set()
    for pin in pins or []:
        for answer in answers:
            for (section, key), entry in keyed_entries(answer).items():
                if any(plain(pin["source_key"]) in plain(q) for q in entry.get("source") or []
                       if isinstance(q, str)):
                    pinned_names.add("%s: %s" % (section, key))
    counts = {}
    for answer in answers:
        for name in judgment_calls(answer):
            if name not in pinned_names:
                counts[name] = counts.get(name, 0) + 1
    return {"runs": len(answers), "distinct": distinct, "differences": differences,
            "pinned_not_flagged": pinned, "unpinned_judgment_calls": counts,
            "part_agreement": part_agreement(answers)}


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
        result = compare_answers([r["answer"] for r in runs], find_pins(cases_dir, case))
        lines.append("- Runs: %d. Distinct results: %d." % (result["runs"], result["distinct"]))
        pa = result["part_agreement"]
        lines.append("- Parts that agree: %d of %d (%d%%)." % (pa["agree"], pa["parts"], round(100 * pa["share"])))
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
