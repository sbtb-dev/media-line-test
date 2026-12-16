#!/usr/bin/env python3
"""Check a draft form against the text that it comes from, and print the tables for the user.

Usage: python3 scripts/check_draft.py <form-file> --text <text-file> --report <report-file>

The form is an input form (references/INPUT_FORM.md). "Prepared by: draft" is permitted here.
The text file holds the seller's text, with nothing added or removed.
The report is JSON (SKILL.md, "The report").

The script runs check_form.py, and then finds these errors:
- a unit has no quote, and the report does not say that the user added it;
- a quote is not in the text;
- a sentence of the text is in no quote and not in the list of unused text;
- the report does not mark each unit as sure or not sure, or has a bad entry.
It prints a notice for a party of the form that the text does not name.

It does not show that:
- the split into units is right. Two things in one sentence can be one unit by mistake;
- a fact is right, or that a quote supports it;
- the reason of an unused text is right;
- the user confirmed the form.

Standard library only. No network. Python 3.9 or later.
Exit code 0 if there is no error, 1 if there is one, 2 for a usage error.
"""
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MIN_QUOTE = 4
REASONS = ("claim", "context", "instruction", "term")
REPORT_FIELDS = {"units", "other_quotes", "unused"}

# Markers at the start of a line of markdown: quotation, heading, and list markers.
LINE_MARKERS = re.compile(r"^\s*(?:>\s*)*(?:#{1,6}\s+|(?:[-*+•]|\d{1,3}[.)])\s+)?")
STRAIGHT_QUOTES = str.maketrans("‘’“”", "''\"\"")
NUMBER = r"\d[\d.,]*(?:\s*(?:k|m|thousand|million)\b)?"
AMOUNT = re.compile(r"[$€£¥₹]\s*" + NUMBER + "|" + NUMBER + r"\s*[$€£¥₹]"
                    r"|\b(?:USD|EUR|GBP)\s*" + NUMBER + "|" + NUMBER + r"\s*(?:USD|EUR|GBP)\b", re.I)


def load_check_form():
    """check_form.py is beside this file in the skill, and in scripts/ in the repository."""
    for folder in (HERE, os.path.join(HERE, "..", "..", "..", "scripts")):
        path = os.path.join(folder, "check_form.py")
        if os.path.exists(path):
            spec = importlib.util.spec_from_file_location("check_form", path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            return module
    raise ImportError("check_form.py is missing")


cf = load_check_form()


# The text and its quotes --------------------------------------------------------

def norm_text(text):
    """The text and each quote are compared after the same changes: the markers at the start
    of a line are removed, curly quotation marks become straight, each run of white space
    becomes one space, and case is ignored."""
    lines = (LINE_MARKERS.sub("", line, count=1) for line in str(text).splitlines())
    return " ".join(" ".join(lines).translate(STRAIGHT_QUOTES).split()).casefold()


def find_quote(text, quote):
    """Every (start, end) where the quote is in the text, both already normalised.
    A quote must start and end at a word boundary."""
    spans = []
    start = text.find(quote) if quote else -1
    while start != -1:
        end = start + len(quote)
        cut_before = quote[0].isalnum() and start > 0 and text[start - 1].isalnum()
        cut_after = quote[-1].isalnum() and end < len(text) and text[end].isalnum()
        if not cut_before and not cut_after:
            spans.append((start, end))
        start = text.find(quote, start + 1)
    return spans


def split_text(raw):
    """Return the normalised text and the (start, end) of each sentence in it.

    A sentence ends at a blank line, before a list item, and at '.', '?', or '!' followed by
    white space or the end of the text. A heading line can be quoted, but it is not a
    sentence. A piece with no letter is not a sentence."""
    text = ""
    blocks = []  # [start, end] of each run of lines that sentences are cut from
    block = None
    for line in raw.splitlines():
        markers = LINE_MARKERS.match(line).group()
        heading = "#" in markers
        item = re.search(r"[-*+•\d]", markers) is not None and not heading
        words = norm_text(line)
        if heading or item or not words:
            block = None
        if not words:
            continue
        start = len(text) + 1 if text else 0
        text = text + " " + words if text else words
        if heading:
            continue
        if block is None:
            block = [start, len(text)]
            blocks.append(block)
        else:
            block[1] = len(text)
    sentences = []
    for first, last in blocks:
        start = first
        for end in [m.end() for m in re.compile(r"[.?!](?=\s|$)").finditer(text, first, last)] + [last]:
            piece = text[start:end]
            if any(c.isalpha() for c in piece):
                sentences.append((end - len(piece.lstrip()), end))
            start = end
    return text, sentences


# The check ------------------------------------------------------------------------

def read_form(text):
    """Return (errors, data). The data keeps the quotes. A draft is not an error here."""
    errors, _, _ = cf.check_form(text, cf.load_units())
    errors = [e for e in errors if e[0] != "draft"]
    if errors:
        return ["Form: [%s] %s: %s" % e for e in errors], None
    return [], cf.check_data(cf.parse(text, cf.Form()), cf.Form())


def is_text(value):
    return isinstance(value, str) and bool(value.strip())


def check_report(report, numbers):
    """The shape of the report."""
    errors = []
    if not isinstance(report, dict):
        return ["Report: it must be a JSON object"]
    for name in sorted(set(report) - REPORT_FIELDS):
        errors.append("Report: the field %r does not exist" % name)
    for name in sorted(REPORT_FIELDS):
        if not isinstance(report.get(name), list) or not all(isinstance(e, dict) for e in report[name]):
            errors.append("Report: '%s' must be a list of objects. It can be empty" % name)
    if errors:
        return errors
    seen = []
    for index, entry in enumerate(report["units"], 1):
        where = "Report: units[%d]" % index
        if type(entry.get("unit")) is not int or entry["unit"] not in numbers:
            errors.append("%s: 'unit' must be the number of a unit of the form" % where)
            continue
        seen.append(entry["unit"])
        if not isinstance(entry.get("sure"), bool):
            errors.append("%s: 'sure' must be true or false" % where)
        elif not entry["sure"] and not is_text(entry.get("why")):
            errors.append("%s: a unit that is not sure needs 'why'" % where)
        if not isinstance(entry.get("added_by_user", False), bool):
            errors.append("%s: 'added_by_user' must be true or false" % where)
    for number in numbers:
        if seen.count(number) != 1:
            errors.append("Report: unit %d needs one entry in 'units'. It has %d" % (number, seen.count(number)))
    for index, entry in enumerate(report["other_quotes"], 1):
        if entry.get("field") not in cf.TOP_FIELDS + cf.PROPOSAL_FIELDS or not is_text(entry.get("quote")):
            errors.append("Report: other_quotes[%d]: it needs 'field', a field of the form that is not in a unit, "
                          "and 'quote'" % index)
    for index, entry in enumerate(report["unused"], 1):
        if not is_text(entry.get("quote")):
            errors.append("Report: unused[%d]: 'quote' is missing" % index)
        if entry.get("reason") not in REASONS:
            errors.append("Report: unused[%d]: 'reason' must be one of %s" % (index, ", ".join(REASONS)))
    return errors


def check_draft(form_text, seller_text, report):
    """Return (errors, notices, data of the form)."""
    errors, data = read_form(form_text)
    if errors:
        return errors, [], None
    errors = check_report(report, [u["unit"] for u in data["units"]])
    if errors:
        return errors, [], data
    text, sentences = split_text(seller_text)
    added = {e["unit"] for e in report["units"] if e.get("added_by_user")}
    quotes = []
    for unit in data["units"]:
        own = unit.get("quote", [])
        if not own and unit["unit"] not in added:
            errors.append("Unit %d has no quote (H-6)" % unit["unit"])
        quotes += [("Unit %d" % unit["unit"], q) for q in own]
    quotes += [("Report: other_quotes[%d]" % i, e["quote"]) for i, e in enumerate(report["other_quotes"], 1)]
    quotes += [("Report: unused[%d]" % i, e["quote"]) for i, e in enumerate(report["unused"], 1)]
    covered = []
    for where, quote in quotes:
        spans = find_quote(text, norm_text(quote))
        if len(norm_text(quote)) < MIN_QUOTE:
            errors.append("%s: the quote is shorter than %d characters: %r" % (where, MIN_QUOTE, quote))
        elif not spans:
            errors.append("%s: the quote is not in the text: %r" % (where, quote))
        covered += spans
    for start, end in sentences:
        if not any(a < end and start < b for a, b in covered):
            errors.append("No quote and no unused text covers this sentence (H-20): %s" % text[start:end][:120])
    return errors, notices(data, text), data


def notices(data, text):
    """Parties that the text does not name. They can be a guess (H-11), other words for the
    party, or a fact from the user."""
    found = []
    for part, where in [(data.get("proposal") or {}, "Proposal")] + [(u, "Unit %d" % u["unit"]) for u in data["units"]]:
        for field in cf.UNIT_FIELDS:
            if field not in cf.PARTIES or field not in part:
                continue
            for name in part[field] if isinstance(part[field], list) else [part[field]]:
                if name not in ("buyer", "seller", "no payer", cf.NOT_STATED) and not find_quote(text, norm_text(name)):
                    found.append("%s: the text does not hold the words %r (%s). Keep them only if the text or the "
                                 "user states this party." % (where, name, cf.shown(field)))
    return found


# The tables for the user -----------------------------------------------------------

def cell(value):
    value = "; ".join(value) if isinstance(value, list) else str(value)
    return AMOUNT.sub("[amount]", " ".join(value.split())).replace("|", "\\|")


def row(cells):
    return "| " + " | ".join(cells) + " |"


def tables(data, report):
    """The units, with those that are not sure first, the open facts, and the unused text."""
    marks = {e["unit"]: e for e in report["units"]}
    out = []
    top = [(cf.shown(k), cell(data[k])) for k in ("type", "buyer", "seller", "terms") if k in data]
    top += [(cf.shown(k), cell(v)) for k, v in (data.get("proposal") or {}).items()]
    out += [row(["The form", "Value"]), row(["---"] * 2)] + [row(list(t)) for t in top] + [""]
    if data["units"]:
        out += [row(["Unit", "Mark", "What it is", "Words of the text", "Facts"]), row(["---"] * 5)]
        for unit in sorted(data["units"], key=lambda u: (marks[u["unit"]]["sure"], u["unit"])):
            mark = marks[unit["unit"]]
            facts = ["%s: %s" % (cf.shown(f), cell(unit[f])) for f in cf.UNIT_FIELDS
                     if f in unit and f not in ("unit", "description", "quote")]
            out.append(row([str(unit["unit"]), "sure" if mark["sure"] else "**not sure**: " + cell(mark["why"]),
                            cell(unit["description"]),
                            " / ".join('"%s"' % cell(q) for q in unit.get("quote", [])) or "Added by the user",
                            "<br>".join(facts)]))
        out.append("")
    else:
        out += ["The form lists no units.", ""]
    open_facts = []
    for name, part in [("The form", data), ("The proposal", data.get("proposal") or {})] + \
            [("Unit %d" % u["unit"], u) for u in data["units"]]:
        fields = [cf.shown(f).lower() for f, v in part.items()
                  if v == cf.NOT_STATED or v == [cf.NOT_STATED]]
        if fields:
            open_facts.append("- %s: %s" % (name, ", ".join(fields)))
    out += ["**Not stated.** You can add these facts:", ""] + (open_facts or ["- None."]) + [""]
    if report["unused"]:
        out += [row(["Text that the form does not use", "Reason"]), row(["---"] * 2)]
        out += [row(['"%s"' % cell(e["quote"]), e["reason"]]) for e in report["unused"]]
    else:
        out.append("The form uses every sentence of the text.")
    return "\n".join(out)


def main(argv):
    args = list(argv)
    options = {"--text": None, "--report": None}
    for name in options:
        if name in args:
            at = args.index(name)
            if at + 1 < len(args):
                options[name] = args[at + 1]
                del args[at:at + 2]
    if len(args) != 1 or args[0].startswith("-") or None in options.values():
        print("Usage: python3 scripts/check_draft.py <form-file> --text <text-file> --report <report-file>",
              file=sys.stderr)
        return 2
    try:
        with open(args[0], encoding="utf-8") as handle:
            form_text = handle.read()
        with open(options["--text"], encoding="utf-8") as handle:
            seller_text = handle.read()
        with open(options["--report"], encoding="utf-8") as handle:
            report = json.load(handle)
    except (OSError, ValueError) as problem:
        print("Cannot read a file: %s" % problem, file=sys.stderr)
        return 2
    errors, found, data = check_draft(form_text, seller_text, report)
    if errors:
        for message in errors:
            print(message)
        print("%d error(s). Correct the draft and run the check again." % len(errors))
        return 1
    print("The draft check passed. Units: %d." % len(data["units"]))
    for message in found:
        print("Notice: " + message)
    print("The form is a draft. The user must confirm it." if data["prepared_by"] == "draft" else
          "The form says that a person prepared or confirmed it. No script can check that.")
    print("\n" + tables(data, report))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
