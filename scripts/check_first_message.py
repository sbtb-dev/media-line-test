#!/usr/bin/env python3
"""Check the first message of a run (turn 1) against four rules of the instructions.

Usage:
  python3 scripts/check_first_message.py --message <first-message-file> \\
      --questions <questions-file> [--reading <reading-file>] [--mapping <mapping.yaml>]

The questions file is a JSON list of strings. The reading file is the JSON list of rows
of an offer. Without a reading file, the message is for a proposed line, and the rule
"the reading names no line" is not checked.

The script prints one finding for each failure. It does not change the result of
check.py. Exit code: 0 if there is no finding, 1 if there is one, 2 for a usage error.

Rule                                              Known miss
I-13  No more than three questions about facts.   A question that asks for two facts counts as one.
                                                  A question in the prose that is not in the list is not counted.
I-13, I-21  Ask before you place. Turn 1 holds    A placement stated in plain words passes.
      no answer JSON, no ID of a mapping row, and
      no field named "line".
I-21  The reading names no line. Outside the      A seller's own words can hold a line name,
      quoted source text, turn 1 holds no line    so quotes are not read. A changed spelling of
      name from data/mapping.yaml.                a line name passes. A capitalized word that is
                                                  also a line name (such as "Production" at the
                                                  start of a sentence) is a false finding.
I-14  Never offer lines to choose from. No        The same as above.
      question holds a line name.

These checks work only where the first message is recorded. The harness records it. The
skill in a host does not run this script: it is not in the skill folder.

Standard library only. No network. Python 3.9 or later.
"""
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MAPPING = os.path.join(ROOT, "data", "mapping.yaml")
MAX_QUESTIONS = 3

BLOCK = re.compile(r"^```json[ \t]*([a-z]*)[ \t]*\n(.*?)^```[ \t]*$", re.M | re.S)
MAPPING_ID = re.compile(r"\bM-\d{2,}\b")
LINE_FIELD = re.compile(r'"line"\s*:')
QUOTED = re.compile(r'"[^"\n]*"|“[^”\n]*”')
SKIP_LINES = ("No native line", "That line", "That media")


def load_data(path):
    spec = importlib.util.spec_from_file_location(
        "check", os.path.join(ROOT, "skill", "media-line-test", "scripts", "check.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.load_data(path)


def line_names(data):
    """The base names of the lines in the mapping: 'Display or video, by format'
    gives Display and Video."""
    names = set()
    for row in data["rows"]:
        if row.get("status") != "active":
            continue
        line = row["line"].replace("**", "").strip()
        if line.startswith(SKIP_LINES):
            continue
        line = line.split(", by")[0]
        for part in re.split(r",\s*(?:or\s+)?|\s+or\s+", line):
            part = part.strip()
            if part:
                names.add(part[0].upper() + part[1:])
    return sorted(names)


def has_name(text, names):
    """Return the names that the text holds, as whole words, with this spelling."""
    found = []
    for name in names:
        if re.search(r"(?<![A-Za-z])" + re.escape(name) + r"(?![A-Za-z])", text):
            found.append(name)
    return found


def without_quotes(text, reading):
    """Remove the quoted words of the input: each source string of the reading, text
    in quotation marks, and lines that start with '>'."""
    for row in reading or []:
        source = row.get("source") if isinstance(row, dict) else None
        if isinstance(source, str) and source:
            for form in (source, json.dumps(source)[1:-1], json.dumps(source, ensure_ascii=False)[1:-1]):
                text = text.replace(form, " ")
    text = "\n".join(l for l in text.split("\n") if not l.lstrip().startswith(">"))
    return QUOTED.sub(" ", text)


def check(message, questions, reading=None, names=None, is_offer=None):
    """Return a list of findings: {"rule", "check", "message"}."""
    names = names if names is not None else line_names(load_data(MAPPING))
    offer = (reading is not None) if is_offer is None else is_offer
    findings = []

    def add(rule, check_name, text):
        findings.append({"rule": rule, "check": check_name, "message": text})

    if len(questions) > MAX_QUESTIONS:
        add("I-13", "question_count", "The list holds %d questions. The limit is %d." % (len(questions), MAX_QUESTIONS))

    # Ask before you place.
    for match in BLOCK.finditer(message):
        label, body = match.group(1), match.group(2)
        if label == "answer":
            add("I-13", "answer_json", "Turn 1 holds an answer block (json answer).")
            continue
        try:
            data = json.loads(body)
        except ValueError:
            continue
        if isinstance(data, dict) and ("items" in data or "no_native_line" in data or "input_type" in data):
            add("I-13", "answer_json", "Turn 1 holds a block that looks like an answer.")
    ids = sorted(set(MAPPING_ID.findall(message)))
    if ids:
        add("I-21", "mapping_id", "Turn 1 names a mapping row: %s." % ", ".join(ids))
    if LINE_FIELD.search(message):
        add("I-21", "line_field", 'Turn 1 holds a field named "line".')

    # The reading names no line.
    if offer:
        outside = without_quotes(message, reading)
        found = has_name(outside, names)
        if found:
            add("I-21", "reading_line_name", "Outside the quoted words, turn 1 holds a line name: %s." % ", ".join(found))

    # Never offer lines to choose from.
    for number, question in enumerate(questions, 1):
        found = has_name(without_quotes(question, None), names)
        if found:
            add("I-14", "question_line_name", "Question %d holds a line name: %s." % (number, ", ".join(found)))
    return findings


def read(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def main(argv):
    options = {"--message": None, "--questions": None, "--reading": None, "--mapping": MAPPING}
    args = argv[1:]
    while args:
        if args[0] not in options or len(args) < 2:
            print(__doc__.split("\n\n")[0])
            return 2
        options[args[0]] = args[1]
        args = args[2:]
    if not options["--message"] or not options["--questions"]:
        print("usage: python3 scripts/check_first_message.py --message <file> --questions <file> [--reading <file>]")
        return 2
    try:
        message = read(options["--message"])
        questions = json.loads(read(options["--questions"]))
        reading = json.loads(read(options["--reading"])) if options["--reading"] else None
        names = line_names(load_data(options["--mapping"]))
    except (OSError, ValueError) as problem:
        print("cannot read a file (%s)" % problem)
        return 2
    if not isinstance(questions, list) or not all(isinstance(q, str) for q in questions):
        print("the questions file must be a JSON list of strings")
        return 2
    findings = check(message, questions, reading, names)
    for f in findings:
        print("%s %s: %s" % (f["rule"], f["check"], f["message"]))
    print("%d finding(s)." % len(findings))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
