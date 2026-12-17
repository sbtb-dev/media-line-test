#!/usr/bin/env python3
"""Compare one answer with the expected values of a placement case.

Usage: python3 scripts/compare_case.py <answer.json> <expected.json>

Standard library only. No network. Python 3.9 or later.

For each expected item, the script reports: found or missing; line match or
mismatch; required cites present or absent; hosts and counter match or mismatch.
It does not judge anything else. Every expected value is an object with a "value"
and a "status". Names are compared after trimming spaces and ignoring case.

An expected item has:
  unit          the number of the unit in the form. Use it for an answer of 0.10.0 or
                later. With it, "outside_the_test" is also a value of line: the unit is
                in outside_the_test.
  name          optional. Words for the report. The script does not compare them.
  item_key      a phrase that must appear in the answer's "item" text
  source_key    for an answer from before 0.10.0: a phrase of the input that must appear in one of the entry's
                "source" quotes. Use it in place of item_key where a run can
                name the entry in many ways. With both, both must hold.
  item_not      a list of phrases. An entry whose "item" text holds one of them
                does not match. Use it when item_key also fits another part.
  line          value: a string, or a list of strings (any one matches). A line
                matches if the expected text appears in the answer's line.
                "unplaced" means the item is unplaced. "no_native_line" means the
                item is in no_native_line. "not_bought" means the item is in
                not_bought: a part that this buyer does not pay for (S-6.7).
  line_not      value: a list of texts that must not appear in the answer's line.
                It is a difference if the entry is in not_bought, because such a
                part has no line to test.
  route         value: the expected route of a no_native_line entry
  cites         value: a list. Each element is an ID that must appear, or a list
                of IDs of which at least one must appear.
  hosts         value: a list. Each element is a name that must appear in the
                answer's hosts, or a list of names of which one must appear.
  counter       value: a string, or a list of strings (any one matches)
For a proposed line, the file can hold a top-level "result": {"value": a string or a
list of strings, "status": ...}. The answer's result.value must be one of them.
It can also have "failed_step", such as "F-3". The answer's failed_step must be the same.
The file can also hold a top-level list "judgment_calls": pinned judgment calls.
Each pin has:
  unit          the number of the unit. Or source_key, for an answer from before 0.10.0:
                words of the input that must appear in the "source" of the part.
  gap_words     a list of words. The "gap" of the judgment call for that part must
                hold every one of them (ignoring case).
  status        "draft" or "confirmed", as for every expected value
A run that does not flag a pinned judgment call has a difference. A judgment call
that no pin names is not a difference.
An item needs unit, item_key, or source_key. With more than one, all must hold. Other fields are optional. Only the fields that are present are checked.
Every entry that matches is checked, not only the first one. A key that fits a
wrong entry then shows a difference, and cannot pass on the right entry alone.
Exit code: 0 if every check matches, 1 if any does not.
"""
import json
import sys


STRAIGHT_QUOTES = str.maketrans("\u2018\u2019\u201c\u201d", "''\"\"")


def norm(text):
    return str(text).strip().lower()


def value_of(field):
    return field["value"] if isinstance(field, dict) and "value" in field else field


def as_list(value):
    return value if isinstance(value, list) else [value]


def plain(text):
    """A quote, with one space for each run of white space, straight quotation
    marks, and no case."""
    return " ".join(str(text).translate(STRAIGHT_QUOTES).split()).casefold()


def label(spec):
    """The name of an expected item or a pin in a report."""
    return spec.get("name") or spec.get("item_key") or spec.get("source_key") or "unit %s" % spec["unit"]


def find_entries(answer, key=None, skip=(), source_key=None, unit=None):
    """Return (section, entry) for every entry whose item text holds the key and
    none of the skip phrases, and whose source holds the source key. A key that is
    None is not tested. The sections are items, no_native_line, not_bought, and, with a
    unit, outside_the_test."""
    found = []
    for section in ("items", "no_native_line", "not_bought") + (("outside_the_test",) if unit is not None else ()):
        for entry in answer.get(section, []) or []:
            if not isinstance(entry, dict):
                continue
            if unit is not None and entry.get("unit") != unit:
                continue
            text = norm(entry.get("item", ""))
            quotes = entry.get("source")
            in_source = source_key is None or (isinstance(quotes, list) and any(
                plain(source_key) in plain(q) for q in quotes))
            if (key is None or norm(key) in text) and in_source \
                    and not any(norm(s) in text for s in skip):
                found.append((section, entry))
    return found


def check_line(expected, section, entry):
    want = [norm(x) for x in as_list(value_of(expected))]
    if section in ("no_native_line", "not_bought", "outside_the_test"):
        return section in want
    if entry.get("unplaced") is True:
        return "unplaced" in want
    line = norm(entry.get("line", ""))
    return any(w in line for w in want if w not in ("unplaced", "no_native_line", "not_bought", "outside_the_test"))


def check_pinned_judgment_calls(answer, pins):
    """Return (lines, number of differences) for the pinned judgment calls.
    A pin holds when its part has a judgment call whose gap holds every gap word. The part
    is the unit of the pin, or an entry whose source holds the source_key. The call names
    the unit, or, in an answer from before 0.10.0, the entry's item text."""
    lines = []
    bad = 0
    for pin in pins or []:
        words = [norm(w) for w in as_list(value_of(pin.get("gap_words", [])))]
        entries = find_entries(answer, source_key=pin.get("source_key"), unit=pin.get("unit"))
        flagged = False
        for _, entry in entries:
            item = norm(entry.get("item", ""))
            for call in answer.get("judgment_calls", []) or []:
                if not isinstance(call, dict):
                    continue
                same = call["unit"] == entry.get("unit") if "unit" in call else norm(call.get("item", "")) == item
                if same and all(w in norm(call.get("gap", "")) for w in words):
                    flagged = True
        lines.append("%-14s judgment call %s" % (label(pin), "flagged" if flagged else (
            "NOT FLAGGED (no part found)" if not entries else "NOT FLAGGED")))
        bad += not flagged
    return lines, bad


def compare(answer, expected):
    lines = []
    bad = 0
    for spec in expected.get("items", []):
        key = label(spec)
        entries = find_entries(answer, spec.get("item_key"), spec.get("item_not", []),
                               spec.get("source_key"), spec.get("unit"))
        if not entries:
            lines.append("%-14s missing" % key)
            bad += 1
            continue
        for section, entry in entries:
            parts = ["found: %s" % str(entry.get("item", ""))[:50]]
            if "line" in spec:
                ok = check_line(spec["line"], section, entry)
                parts.append("line " + ("match" if ok else "MISMATCH (answer: %s)" % (
                    "unplaced" if entry.get("unplaced") else entry.get("line", section))))
                bad += not ok
            if "line_not" in spec:
                line = norm(entry.get("line", ""))
                hit = [x for x in as_list(value_of(spec["line_not"])) if norm(x) in line]
                if section in ("not_bought", "outside_the_test"):
                    hit = ["%s: no line to test" % section.replace("_", " ")]
                parts.append("line_not " + ("MISMATCH (%s)" % ", ".join(hit) if hit else "match"))
                bad += bool(hit)
            if "route" in spec:
                ok = norm(entry.get("route", "")) in [norm(x) for x in as_list(value_of(spec["route"]))]
                parts.append("route " + ("match" if ok else "MISMATCH (answer: %s)" % entry.get("route")))
                bad += not ok
            if "cites" in spec:
                cites = {norm(c) for c in entry.get("cite", []) if isinstance(c, str)}
                absent = []
                for need in value_of(spec["cites"]):
                    options = [norm(n) for n in as_list(need)]
                    if not any(o in cites for o in options):
                        absent.append(" or ".join(as_list(need)))
                parts.append("cites " + ("present" if not absent else "ABSENT (%s)" % ", ".join(absent)))
                bad += bool(absent)
            if "hosts" in spec:
                hosts = {norm(h) for h in entry.get("hosts", []) if isinstance(h, str)}
                absent = []
                for need in value_of(spec["hosts"]):
                    if not any(norm(n) in hosts for n in as_list(need)):
                        absent.append(" or ".join(as_list(need)))
                parts.append("hosts " + ("match" if not absent else "MISMATCH (absent: %s)" % ", ".join(absent)))
                bad += bool(absent)
            if "counter" in spec:
                ok = norm(entry.get("counter", "")) in [norm(x) for x in as_list(value_of(spec["counter"]))]
                parts.append("counter " + ("match" if ok else "MISMATCH (answer: %s)" % entry.get("counter")))
                bad += not ok
            lines.append("%-14s %s" % (key, "; ".join(parts)))
    if "result" in expected:
        got = answer.get("result", {}).get("value") if isinstance(answer.get("result"), dict) else None
        ok = norm(got) in [norm(x) for x in as_list(value_of(expected["result"]))] if got is not None else False
        lines.append("%-14s %s" % ("result", "match" if ok else "MISMATCH (answer: %s)" % got))
        bad += not ok
        step = expected["result"].get("failed_step") if isinstance(expected["result"], dict) else None
        if step:
            got = answer.get("result", {}).get("failed_step") if isinstance(answer.get("result"), dict) else None
            ok = norm(got) == norm(step)
            lines.append("%-14s %s" % ("failed_step", "match" if ok else "MISMATCH (answer: %s)" % got))
            bad += not ok
    more, more_bad = check_pinned_judgment_calls(answer, expected.get("judgment_calls"))
    return lines + more, bad + more_bad


def main(argv):
    if len(argv) != 3:
        print("usage: python3 scripts/compare_case.py <answer.json> <expected.json>")
        return 2
    try:
        with open(argv[1], encoding="utf-8") as handle:
            answer = json.load(handle)
        with open(argv[2], encoding="utf-8") as handle:
            expected = json.load(handle)
    except (OSError, ValueError) as problem:
        print("cannot read a file as JSON (%s)" % problem)
        return 2
    lines, bad = compare(answer, expected)
    drafts = sum(1 for spec in expected.get("items", []) + expected.get("judgment_calls", [])
                 for field in spec.values() if isinstance(field, dict) and field.get("status") == "draft")
    drafts += sum(1 for spec in expected.get("judgment_calls", []) if spec.get("status") == "draft")
    if isinstance(expected.get("result"), dict) and expected["result"].get("status") == "draft":
        drafts += 1
    for line in lines:
        print(line)
    print("%d item(s) with a difference. %d expected value(s) still draft." % (bad, drafts))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
