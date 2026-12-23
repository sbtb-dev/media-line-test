"""Load the cases from tests/cases/.

- A folder case: form.txt, and fact_reply.md (optional) without its heading.
- A numbered case (01 to 31): NN-name.form.txt, and NN-name.fact_reply.md (optional).

The form is the input of the skill. The seller's text (input.md, or the quoted text of the
"Input" section) and reply.md are the input of the helper. The harness never sends them to
the skill. A folder case with a form needs no input.md. A case with no form can be listed,
but it cannot be run. The cases of the helper are in tests/helper_cases/. The harness does
not read them.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile

CASES_DIR = os.path.join("tests", "cases")


class CaseError(Exception):
    pass


class Case:
    def __init__(self, name, kind, input_text, source_path, expected_path=None, form_path=None,
                 reply_text=None):
        self.name = name
        self.type = kind  # "offer" or "proposed_line"
        self.input_text = input_text  # the seller's text, or None. For the helper only.
        self.form_path = form_path
        self.reply_text = reply_text  # the user's answer to the questions about facts
        self.source_path = source_path
        self.expected_path = expected_path

    def form_text(self):
        if self.form_path is None:
            raise CaseError("%s: no form. The skill takes only a form, so this case cannot be run" % self.name)
        return read(self.form_path)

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


def optional(path, use=lambda p: p):
    return use(path) if os.path.exists(path) else None


def load_case(root, name):
    base = os.path.join(root, CASES_DIR)
    stem = name[:-3] if name.endswith(".md") else name
    folder = os.path.join(base, stem)
    single = os.path.join(base, stem + ".md")
    if os.path.isdir(folder):
        input_path = os.path.join(folder, "input.md")
        form_path = optional(os.path.join(folder, "form.txt"))
        text = optional(input_path, lambda p: strip_heading(read(p)))
        if text is None and form_path is None:
            raise CaseError("%s: no form.txt and no input.md" % stem)
        return Case(stem, "offer", text, form_path if text is None else input_path,
                    optional(os.path.join(folder, "expected.json")), form_path,
                    optional(os.path.join(folder, "fact_reply.md"), lambda p: strip_heading(read(p))))
    if os.path.isfile(single):
        try:
            kind, body = parse_numbered(read(single))
        except CaseError as problem:
            raise CaseError("%s: %s" % (stem, problem))
        start = os.path.join(base, stem)
        return Case(stem, kind, body, single, optional(start + ".expected.json"),
                    optional(start + ".form.txt"),
                    optional(start + ".fact_reply.md", lambda p: strip_heading(read(p))))
    raise CaseError("no case named %r" % name)


class CheckedForm:
    """The checked form of a case: what the skill gets."""

    def __init__(self, text, output):
        self.text = text  # the file that check_form.py wrote
        self.output = output
        self.sha = json.loads(text)["form_sha256"]
        self.notices = [l for l in output.split("\n") if l.startswith("Notice: ")]


def check_form(root, case):
    """Run the form check of the skill on the form of a case. Raise CaseError if the case
    has no form, if the form has an error, or if its type is not that of the case."""
    script = os.path.join(root, "skill", "media-line-test", "scripts", "check_form.py")
    with tempfile.TemporaryDirectory() as folder:
        form, out = os.path.join(folder, "form.txt"), os.path.join(folder, "checked.json")
        with open(form, "w", encoding="utf-8", newline="") as handle:
            handle.write(case.form_text())
        result = subprocess.run([sys.executable, "-B", script, form, "--out", out],
                                capture_output=True, text=True)
        if result.returncode != 0:
            raise CaseError("%s: the form check did not accept the form:\n%s" % (
                case.name, (result.stdout + result.stderr).strip()))
        checked = CheckedForm(read(out), result.stdout.replace(out, "checked_form.json"))
    kind = json.loads(checked.text)["type"]
    if kind != case.type:
        raise CaseError("%s: the form says %r, the case says %r" % (case.name, kind, case.type))
    return checked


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
