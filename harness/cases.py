"""Load the cases from tests/cases/.

- A folder case: input.md without its heading, and reply.md without its heading.
- A numbered case (01 to 31): one file. The input is the quoted text of its
  "Input" section.
"""
import hashlib
import os
import re

CASES_DIR = os.path.join("tests", "cases")


class CaseError(Exception):
    pass


class Case:
    def __init__(self, name, kind, input_text, reply_text, source_path, expected_path=None):
        self.name = name
        self.type = kind  # "offer" or "proposed_line"
        self.input_text = input_text
        self.reply_text = reply_text
        self.source_path = source_path
        self.expected_path = expected_path

    @property
    def input_sha(self):
        return hashlib.sha256(self.input_text.encode("utf-8")).hexdigest()

    @property
    def reply_sha(self):
        if self.reply_text is None:
            return None
        return hashlib.sha256(self.reply_text.encode("utf-8")).hexdigest()


def strip_heading(text):
    """Remove the first line if it is a heading, and the blank lines after it."""
    lines = text.replace("\r\n", "\n").split("\n")
    if lines and lines[0].startswith("#"):
        lines = lines[1:]
    return "\n".join(lines).strip("\n")


def parse_numbered(text):
    """Return (type, input text) from a numbered case file."""
    text = text.replace("\r\n", "\n")
    kind = re.search(r"^\*\*Type:\*\*\s*(.+?)\s*$", text, re.M)
    if not kind:
        raise CaseError("no type line")
    label = kind.group(1).strip().lower()
    if label.startswith("offer"):
        case_type = "offer"
    elif label.startswith("proposed line"):
        case_type = "proposed_line"
    else:
        raise CaseError("unknown type %r" % kind.group(1))
    match = re.search(r"^## Input\s*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not match:
        raise CaseError("no Input section")
    quoted = []
    for line in match.group(1).split("\n"):
        if line.startswith(">"):
            quoted.append(line[1:][1:] if line.startswith("> ") else line[1:])
    body = "\n".join(quoted).strip("\n")
    if not body.strip():
        raise CaseError("the Input section has no quoted text")
    return case_type, body


def read(path):
    with open(path, encoding="utf-8", newline="") as handle:
        return handle.read()


def load_case(root, name):
    base = os.path.join(root, CASES_DIR)
    stem = name[:-3] if name.endswith(".md") else name
    folder = os.path.join(base, stem)
    single = os.path.join(base, stem + ".md")
    if os.path.isdir(folder):
        input_path = os.path.join(folder, "input.md")
        if not os.path.exists(input_path):
            raise CaseError("%s: no input.md" % stem)
        reply = os.path.join(folder, "reply.md")
        expected = os.path.join(folder, "expected.json")
        return Case(stem, "offer", strip_heading(read(input_path)),
                    strip_heading(read(reply)) if os.path.exists(reply) else None,
                    input_path, expected if os.path.exists(expected) else None)
    if os.path.isfile(single):
        try:
            kind, body = parse_numbered(read(single))
        except CaseError as problem:
            raise CaseError("%s: %s" % (stem, problem))
        expected = os.path.join(base, stem + ".expected.json")
        return Case(stem, kind, body, None, single, expected if os.path.exists(expected) else None)
    raise CaseError("no case named %r" % name)


def all_case_names(root):
    base = os.path.join(root, CASES_DIR)
    names = []
    for entry in sorted(os.listdir(base)):
        full = os.path.join(base, entry)
        if os.path.isdir(full):
            names.append(entry)
        elif re.match(r"^\d\d-.*\.md$", entry):
            names.append(entry[:-3])
    return names
