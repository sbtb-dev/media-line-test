#!/usr/bin/env python3
"""Build everything that is generated from the source files.

Run it through scripts/build.sh. Steps, in order:
1. Check data/mapping.yaml, data/units.yaml, and data/instructions.yaml against the source files.
2. Render the mapping table in mapping/MAPPING.md, and write mapping/UNIT_LIST.md.
3. Build prompt/PROMPT.md.
4. Copy the source files into skill/media-line-test/ (references/, data/, and
   scripts/check_form.py).
5. Write skill/media-line-test/MANIFEST.txt.
6. Write dist/media-line-test-<VERSION>-claude-skill.zip
   and dist/media-line-test-<VERSION>-chatgpt-plugin.zip.
   Steps 4 to 6 are done for the helper skill too, skill/media-line-form/. Its version is in
   skill/media-line-form/VERSION.
7. Write tests/COVERAGE.md and tests/coverage.json (scripts/coverage_report.py), and
   tests/CONFIRM_QUEUE.md (scripts/confirm_queue.py).
8. Run scripts/test_check.py and tests/run_check_tests.py.
9. Run the harness tests (harness/tests/). They use the fake adapter. No network.
10. Run the tests of the other scripts: test_compare_runs.py, test_first_message.py,
    test_coverage.py, test_units.py, test_check_form.py, test_check_draft.py, and test_cases.py.

Standard library only. No network. Running it twice changes no file.
"""
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "skill", "media-line-test")
NAME = "media-line-test"
HELPER = os.path.join(ROOT, "skill", "media-line-form")
HELPER_NAME = "media-line-form"

BEGIN = "<!-- BEGIN GENERATED TABLE -->"
END = "<!-- END GENERATED TABLE -->"
ROW_FIELDS = ("id", "sold_as", "line", "compare_on", "support", "second_rules",
              "differs_from_iab", "status")

# Order of the files in prompt/PROMPT.md.
PROMPT_SOURCES = [
    "prompt/INSTRUCTIONS.md",
    "line-test/RULE.md",
    "line-test/DECISION_TERMS.md",
    "mapping/README.md",
    "mapping/MAPPING.md",
    "mapping/UNIT_LIST.md",
    "forms/INPUT_FORM.md",
    "forms/OFFER_FORM.md",
    "forms/PROPOSED_LINE_FORM.md",
]
# Source file -> file in skill/media-line-test/references/.
REFERENCES = [
    ("prompt/INSTRUCTIONS.md", "INSTRUCTIONS.md"),
    ("line-test/RULE.md", "RULE.md"),
    ("line-test/DECISION_TERMS.md", "DECISION_TERMS.md"),
    ("mapping/README.md", "MAPPING_README.md"),
    ("mapping/MAPPING.md", "MAPPING.md"),
    ("forms/INPUT_FORM.md", "INPUT_FORM.md"),
    ("forms/OFFER_FORM.md", "OFFER_FORM.md"),
    ("forms/PROPOSED_LINE_FORM.md", "PROPOSED_LINE_FORM.md"),
    ("GLOSSARY.md", "GLOSSARY.md"),
]
# The same for the helper skill. Its unit list has no mapping rows: the helper names none.
HELPER_REFERENCES = [
    ("prompt/HELPER_INSTRUCTIONS.md", "INSTRUCTIONS.md"),
    ("forms/INPUT_FORM.md", "INPUT_FORM.md"),
    ("GLOSSARY.md", "GLOSSARY.md"),
]
# Files that may cite IDs. Every ID in them must exist in the data file.
ID_SCAN_FILES = [
    "skill/media-line-test/SKILL.md", "tests/README.md", "README.md", "CONTRIBUTING.md", "GLOSSARY.md", "prompt/INSTRUCTIONS.md",
    "line-test/RULE.md", "line-test/DECISION_TERMS.md", "line-test/APPLIED.md", "mapping/README.md",
    "mapping/MAPPING.md", "forms/OFFER_FORM.md", "forms/PROPOSED_LINE_FORM.md",
    "mapping/UNIT_LIST.md", "schema/README.md", "STABILITY.md", "forms/INPUT_FORM.md",
    "prompt/HELPER_INSTRUCTIONS.md", "skill/media-line-form/SKILL.md",
]
ID_TOKEN = re.compile(r"\b(M-\d{2}|N-\d+|C-\d\.\d|R-\d|S-\d\.\d|SR-[a-z]+(?:-[a-z]+)*|F-\d|I-\d+|H-\d+|U-\d{2}|P-\d{2})\b")


class BuildError(Exception):
    pass


def path(rel):
    return os.path.join(ROOT, *rel.split("/"))


def read(rel):
    with open(path(rel), encoding="utf-8") as handle:
        return handle.read()


def write(rel, text):
    """Write a file only if the text changed. Returns True if it changed."""
    full = path(rel)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    if os.path.exists(full) and read(rel) == text:
        return False
    with open(full, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return True


def load_check_module():
    spec = importlib.util.spec_from_file_location("check", os.path.join(SKILL, "scripts", "check.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def plain_links(text):
    """Pasted text has no files to link to. Turn relative links into plain text."""
    return re.sub(r"\[([^\]]+)\]\(([^h)][^)]*)\)", r"\1", text)


def drop_markers(text):
    """Remove the markers, and the parts that are for a reader of the repository only."""
    text = re.sub(r"<!-- BEGIN REPOSITORY ONLY -->\n.*?<!-- END REPOSITORY ONLY -->\n", "", text, flags=re.S)
    return "".join(l for l in text.splitlines(True) if l.strip() not in (BEGIN, END) and
                   not l.startswith(("<!-- Generated from data/mapping.yaml", "<!-- Generated file. Do not edit")))


# 1. Validate the data file ------------------------------------------------

def validate(check, data, version):
    problems = []
    seen = set()
    for row in data["rows"]:
        for field in ROW_FIELDS:
            if field not in row:
                problems.append("row %s: field '%s' is missing" % (row.get("id", "?"), field))
        if row.get("status") not in ("active", "retired"):
            problems.append("row %s: status must be 'active' or 'retired'" % row.get("id"))
        if not re.match(r"^M-\d{2,}$", str(row.get("id"))):
            problems.append("row id %r is not of the form M-01" % row.get("id"))
    for entry in data["others"]:
        for field in ("id", "title", "status"):
            if field not in entry:
                problems.append("entry %s: field '%s' is missing" % (entry.get("id", "?"), field))
    for entry in data["rows"] + data["others"]:
        if entry.get("id") in seen:
            problems.append("duplicate ID %s" % entry.get("id"))
        seen.add(entry.get("id"))
    problems += validate_lines(data)
    sr_ids = {e["id"] for e in data["others"] if e["id"].startswith("SR-")}
    for row in data["rows"]:
        for sr in row.get("second_rules", []):
            if sr not in sr_ids:
                problems.append("row %s: unknown second rule %s" % (row["id"], sr))
    # Instruction IDs have their own data file. check.py does not read it.
    instructions = check.load_data(path("data/instructions.yaml"))["others"]
    instruction_ids = [e.get("id") for e in instructions]
    for entry in instructions:
        for field in ("id", "title", "status"):
            if field not in entry:
                problems.append("instruction %s: field '%s' is missing" % (entry.get("id", "?"), field))
        if not re.match(r"^I-\d+$", str(entry.get("id"))):
            problems.append("instruction id %r is not of the form I-1" % entry.get("id"))
        if entry.get("status") not in ("active", "retired"):
            problems.append("instruction %s: status must be 'active' or 'retired'" % entry.get("id"))
    for dup in sorted({i for i in instruction_ids if instruction_ids.count(i) > 1}):
        problems.append("duplicate ID %s" % dup)
    in_instructions = re.findall(r"^- \[(I-\d+)\]", read("prompt/INSTRUCTIONS.md"), re.M)
    active_i = {e["id"] for e in instructions if e.get("status") == "active"}
    for dup in sorted({i for i in in_instructions if in_instructions.count(i) > 1}):
        problems.append("prompt/INSTRUCTIONS.md lists %s twice" % dup)
    for missing in sorted(set(in_instructions) - active_i):
        problems.append("INSTRUCTIONS.md has ID %s that is not active in data/instructions.yaml" % missing)
    for missing in sorted(active_i - set(in_instructions)):
        problems.append("ID %s is in data/instructions.yaml but not in INSTRUCTIONS.md" % missing)
    helper = check.load_data(path("data/helper_instructions.yaml"))["others"]
    problems += validate_helper(helper, re.findall(r"^- \[(H-\d+)\]", read("prompt/HELPER_INSTRUCTIONS.md"), re.M),
                                set(instruction_ids))
    units = check.load_data(path("data/units.yaml"))
    problems += validate_units(units, data)
    problems += validate_schema_ids(units, json.loads(read("schema/answer.schema.draft.json")))
    entries = data["rows"] + data["others"] + instructions + helper + units["others"]
    active = {e["id"] for e in entries if e.get("status") == "active"}
    retired = {e["id"] for e in entries if e.get("status") == "retired"}

    # The IDs in the source files must match the data file, both ways.
    def found(rel, pattern):
        return set(re.findall(pattern, read(rel), re.M))
    in_rule = found("line-test/RULE.md", r"\[((?:N|C|R|S)-[0-9.]+)\]")
    in_sr = found("mapping/README.md", r"\[(SR-[a-z-]+)\]")
    in_form = found("forms/PROPOSED_LINE_FORM.md", r"^\| (F-\d+) \|")
    from_data = {e["id"] for e in data["others"] if e["status"] == "active"}
    for label, ids in (("RULE.md", in_rule), ("mapping/README.md", in_sr),
                       ("PROPOSED_LINE_FORM.md", in_form)):
        for missing in sorted(ids - from_data):
            problems.append("%s has ID %s that is not active in the data file" % (label, missing))
    for missing in sorted(from_data - (in_rule | in_sr | in_form)):
        problems.append("ID %s is in the data file but not in the source text" % missing)
    # Every ID that any file cites must exist and must not be retired.
    generated = re.compile(re.escape(BEGIN) + r".*?" + re.escape(END), re.S)
    for rel in ID_SCAN_FILES:
        text = read(rel)
        if rel == "mapping/MAPPING.md":
            # The table is written again from the data file in step 2, and checked there.
            # The old table can hold a row that the data file has just retired.
            text = generated.sub("", text)
        for token in sorted(set(ID_TOKEN.findall(text))):
            if token not in active:
                problems.append("%s cites %s, which %s" % (
                    rel, token, "is retired" if token in retired else "does not exist"))
    return problems


def validate_lines(data):
    """Each row's line must come from the list 'lines': one line, one line 'by' something, or
    a choice of lines. Each line of the list must be in a row."""
    problems = []
    for key in ("lines", "line_exceptions", "row_only_lines"):
        if not data.get(key):
            return ["data/mapping.yaml: the list '%s' is missing" % key]
    lines = {name.lower() for name in data["lines"]}
    if len(lines) != len(data["lines"]):
        problems.append("data/mapping.yaml: the list 'lines' has a name twice")
    other = {name.lower() for name in data["line_exceptions"] + data["row_only_lines"]}
    used = set()
    for row in data["rows"]:
        if row.get("status") != "active":
            continue
        name = str(row.get("line")).strip("*").lower()
        if name in other:
            continue
        name = name.split(", by ", 1)[0]
        parts = [name] if name in lines else re.split(r",\s*(?:or\s+)?|\s+or\s+", name)
        for part in parts:
            if part not in lines:
                problems.append("row %s: %r is not in the list 'lines'" % (row.get("id"), part))
        used.update(parts)
    for name in sorted(lines - used):
        problems.append("data/mapping.yaml: no active row has the line %r" % name)
    return problems


def validate_helper(entries, listed, instruction_ids):
    """Check data/helper_instructions.yaml against prompt/HELPER_INSTRUCTIONS.md."""
    problems = []
    ids = [str(e.get("id")) for e in entries]
    for entry in entries:
        for field in ("id", "title", "from", "status"):
            if field not in entry:
                problems.append("helper instruction %s: field '%s' is missing" % (entry.get("id", "?"), field))
        if not re.match(r"^H-\d+$", str(entry.get("id"))):
            problems.append("helper instruction id %r is not of the form H-1" % entry.get("id"))
        if entry.get("status") not in ("active", "retired"):
            problems.append("helper instruction %s: status must be 'active' or 'retired'" % entry.get("id"))
        if entry.get("from") and entry["from"] not in instruction_ids:
            problems.append("helper instruction %s: 'from' names %s, which does not exist" % (entry.get("id"), entry["from"]))
    active = {e.get("id") for e in entries if e.get("status") == "active"}
    for dup in sorted({i for i in ids if ids.count(i) > 1} | {i for i in listed if listed.count(i) > 1}):
        problems.append("duplicate ID %s" % dup)
    for wrong in sorted(active ^ set(listed)):
        problems.append("%s must be active in data/helper_instructions.yaml and in HELPER_INSTRUCTIONS.md" % wrong)
    return problems


def validate_units(units, data):
    """Check data/units.yaml against itself and against the mapping rows."""
    problems = []
    rows = {r["id"]: r.get("status") for r in data["rows"]}
    seen = set()
    formats = set()
    covered = set(units.get("no_format_rows", []))
    for entry in units["others"]:
        ident = str(entry.get("id"))
        for field in ("id", "title", "status"):
            if field not in entry:
                problems.append("unit %s: field '%s' is missing" % (ident, field))
        if not re.match(r"^[UP]-\d{2}$", ident):
            problems.append("unit id %r is not of the form U-01 or P-01" % ident)
        if entry.get("status") not in ("active", "retired"):
            problems.append("unit %s: status must be 'active' or 'retired'" % ident)
        if ident in seen:
            problems.append("duplicate ID %s" % ident)
        seen.add(ident)
        if ident.startswith("U-") and entry.get("status") == "active":
            formats.add(ident)
            if not entry.get("mapping_rows"):
                problems.append("unit %s: field 'mapping_rows' is missing" % ident)
            covered.update(entry.get("mapping_rows", []))
    for row in units.get("any_format_rows", []):
        if rows.get(row) != "active":
            problems.append("any_format_rows names %s, which is not an active mapping row" % row)
    for row in sorted(covered):
        if rows.get(row) != "active":
            problems.append("data/units.yaml names %s, which is not an active mapping row" % row)
    for row in sorted(r for r, status in rows.items() if status == "active" and r not in covered):
        problems.append("mapping row %s has no format and is not in no_format_rows" % row)
    for label in units["rows"]:
        for ident in label.get("formats", []):
            if ident not in formats:
                problems.append("label %s: %s is not an active format" % (label.get("label"), ident))
    return problems


def validate_schema_ids(units, schema):
    """The ID lists of the answer schema must be those of data/units.yaml."""
    problems = []
    for name, prefix, special in (("formatId", "U-", "special_formats"),
                                  ("priceBasisId", "P-", "special_price_bases")):
        wanted = [e["id"] for e in units["others"]
                  if e["id"].startswith(prefix) and e.get("status") == "active"] + units[special]
        if schema["$defs"][name]["enum"] != wanted:
            problems.append("schema %s does not list the IDs of data/units.yaml" % name)
    return problems


def render_units(units):
    """Write mapping/UNIT_LIST.md from data/units.yaml."""
    entries = [e for e in units["others"] if e["status"] == "active"]
    lines = ["<!-- Generated file. Do not edit by hand. Source: data/units.yaml. -->", "", "# Unit list", "",
             "A **unit** is a format plus its price basis ([GLOSSARY.md](../GLOSSARY.md)). "
             "`check_form.py` uses this list to give a form its IDs. `check.py` uses it to check the IDs of an answer.", "",
             "If the form names no format, the format of a unit is the format of the mapping row that the answer "
             "cites.", "",
             "## Formats", "", "| ID | Format | Mapping rows | Other words for it |", "|---|---|---|---|"]
    lines += ["| %s | %s | %s | %s |" % (e["id"], e["title"], ", ".join(e["mapping_rows"]), ", ".join(e["aliases"]))
              for e in entries if e["id"].startswith("U-")]
    lines += ["", "Rows with no format: %s. They are bundles, presence or objectives inside play, payment in kind, "
              "and targeting." % ", ".join(units["no_format_rows"]), "",
              "## Price bases", "", "| ID | Price basis |", "|---|---|"]
    lines += ["| %s | %s |" % (e["id"], e["title"]) for e in entries if e["id"].startswith("P-")]
    lines += ["", "## Special values", "",
              "- `not_stated`: the form names no format, or no price basis.",
              "- `not_listed`: the form names a format that is not in the list.", "",
              "## What a label holds", "",
              "A proposal that names only a label takes these formats. A label with no row holds `not_stated`.", "",
              "| Label | Formats | Source |", "|---|---|---|"]
    lines += ["| %s | %s | %s |" % (r["label"], ", ".join(r["formats"]), r["source"]) for r in units["rows"]]
    return write("mapping/UNIT_LIST.md", "\n".join(lines) + "\n")


def render_table(data):
    lines = ["| ID | Sold as gaming | Line | Compare on | Support |",
             "|---|---|---|---|---|"]
    for row in data["rows"]:
        if row["status"] != "active":
            continue
        support = row["support"]
        if row["differs_from_iab"]:
            support += ". Differs: " + row["differs_from_iab"]
        lines.append("| %s | %s | %s | %s | %s |" % (
            row["id"], row["sold_as"], row["line"], row["compare_on"], support))
    return "\n".join(lines)


# 2. Render the mapping table ----------------------------------------------

def render_mapping(data):
    text = read("mapping/MAPPING.md")
    pattern = re.compile(re.escape(BEGIN) + r".*?" + re.escape(END), re.S)
    if len(pattern.findall(text)) != 1:
        raise BuildError("mapping/MAPPING.md needs exactly one pair of table markers")
    block = (BEGIN + "\n<!-- Generated from data/mapping.yaml. Do not edit by hand. -->\n\n" +
             render_table(data) + "\n\n" +
             "**The lines.** A placed unit has one of these %d lines: %s. \"CTV or TV\" is one line with two names. "
             "Where a row gives a choice, such as \"Search or performance\", an answer names the one line that the facts decide. "
             "If the facts do not decide it, the unit is unplaced. Targeting (M-24) is the one exception: it has no line of its own.\n"
             % (len(data["lines"]), ", ".join(data["lines"])) + END)
    changed = write("mapping/MAPPING.md", pattern.sub(lambda m: block, text))
    ids = re.findall(r"^\| (M-\d+) \|", read("mapping/MAPPING.md"), re.M)
    wanted = [r["id"] for r in data["rows"] if r["status"] == "active"]
    if ids != wanted:
        raise BuildError("the rendered table does not match the data file")
    return changed


# 3. Prompt ------------------------------------------------------------------

def build_prompt(version):
    parts = [
        "<!-- Generated file. Do not edit by hand. -->\n",
        "# Prompt for the Media Line Test, applied to gaming media\n",
        "\n",
        "Version: %s. Generated file.\n" % version,
        "\n",
        "Paste everything below the line into your model. Then paste one filled input form after it. Do not paste a seller's text: the prompt needs the form. If you can run scripts/check_form.py, paste the checked form.\n",
        "\n",
        "---\n",
    ]
    for rel in PROMPT_SOURCES:
        parts.append("\n")
        parts.append(plain_links(drop_markers(read(rel))))
    return write("prompt/PROMPT.md", "".join(parts))


# 4. Skill folder -------------------------------------------------------------

def header(rel, version, comment):
    text = "Generated file. Do not edit by hand. Source: %s. Version: %s." % (rel, version)
    return ("<!-- %s -->\n\n" % text) if comment == "html" else ("# %s\n" % text)


def stamp_skill_md(rel, version):
    """Write the version into a SKILL.md, which is written by hand."""
    if not os.path.exists(path(rel)):
        raise BuildError("%s is missing" % rel)
    text = read(rel)
    new = re.sub(r'^(  version: ")[^"]*(")', lambda m: m.group(1) + version + m.group(2), text, flags=re.M)
    new = re.sub(r'^(  "version": ")[^"]*(")', lambda m: m.group(1) + version + m.group(2), new, flags=re.M)
    new = re.sub(r"^Skill version: .*$", "Skill version: %s." % version, new, flags=re.M)
    if "Skill version: %s." % version not in new or ('version: "%s"' % version) not in new:
        raise BuildError("%s must have a metadata version line and a 'Skill version:' line" % rel)
    return write(rel, new)


def build_helper(version, units):
    """Copy the source files into skill/media-line-form/."""
    base = "skill/media-line-form/"
    changed = stamp_skill_md(base + "SKILL.md", version)
    for src, name in HELPER_REFERENCES:
        changed |= write(base + "references/" + name, header(src, version, "html")
                         + without_line_test_ids(plain_links(drop_markers(read(src)))))
    changed |= write(base + "references/UNIT_LIST.md", header("data/units.yaml", version, "html")
                     + without_line_test_ids(helper_unit_list(units)))
    changed |= write(base + "data/units.yaml",
                     header("data/units.yaml", version, "yaml") + read("data/units.yaml"))
    changed |= write(base + "scripts/check_form.py", read("scripts/check_form.py"))
    return changed


def without_line_test_ids(text):
    """Remove the IDs of notes and mapping rows. The helper has no file that explains them."""
    return re.sub(r" \(N-\d+\)|, such as M-\d+", "", text)


def helper_unit_list(units):
    """The words for a format and the price bases, with no mapping row and no label."""
    active = [e for e in units["others"] if e["status"] == "active"]
    lines = ["# Unit list", "", "Use these words in the fields `Format` and `Price basis`.", "",
             "## Formats", "", "| ID | Format | Other words for it |", "|---|---|---|"]
    lines += ["| %s | %s | %s |" % (e["id"], e["title"], ", ".join(e["aliases"]))
              for e in active if e["id"].startswith("U-")]
    lines += ["", "If the text names a format that is not here, write `not listed`.", "",
              "## Price bases", "", "| ID | Price basis |", "|---|---|"]
    lines += ["| %s | %s |" % (e["id"], e["title"]) for e in active if e["id"].startswith("P-")]
    lines += ["", "If the words of the text do not fit one of these, write the words of the text."]
    return "\n".join(lines) + "\n"


def build_skill(version):
    changed = stamp_skill_md("skill/media-line-test/SKILL.md", version)
    for src, name in REFERENCES:
        body = plain_links(drop_markers(read(src)))
        changed |= write("skill/media-line-test/references/" + name,
                         header(src, version, "html") + body)
    changed |= write("skill/media-line-test/data/mapping.yaml",
                     header("data/mapping.yaml", version, "yaml") + read("data/mapping.yaml"))
    changed |= write("skill/media-line-test/data/units.yaml",
                     header("data/units.yaml", version, "yaml") + read("data/units.yaml"))
    changed |= write("skill/media-line-test/scripts/check_form.py", read("scripts/check_form.py"))
    return changed


# 5 and 6. Manifest and zip ---------------------------------------------------

def skill_files(skill=SKILL):
    found = []
    for folder, dirs, files in os.walk(skill):
        dirs[:] = sorted(d for d in dirs if d != "__pycache__")
        for name in sorted(files):
            if name in (".DS_Store", "MANIFEST.txt"):
                continue
            full = os.path.join(folder, name)
            found.append(os.path.relpath(full, skill).replace(os.sep, "/"))
    return sorted(found)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def manifest_text(version, commit=None, skill=SKILL):
    entries = []
    for rel in skill_files(skill):
        with open(os.path.join(skill, *rel.split("/")), "rb") as handle:
            entries.append((rel, sha256(handle.read())))
    overall = sha256(("\n".join(sorted(h for _, h in entries)) + "\n").encode("ascii"))
    lines = ["%s skill manifest" % os.path.basename(skill), "Version: %s" % version]
    if commit:
        lines.append("Source commit: %s" % commit)
    lines += ["", "SHA-256 of each file:"]
    lines += ["%s  %s" % (h, rel) for rel, h in entries]
    lines += ["", "SHA-256 of the sorted list of file hashes (one hash per line): %s" % overall]
    return "\n".join(lines) + "\n"


def git_commit():
    try:
        out = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                             text=True, check=True)
        return out.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def build_zip(version, skill=SKILL):
    """The zip is deterministic: sorted entries, a fixed time stamp. Its manifest also
    names the commit the build came from. The committed manifest does not, because
    a commit cannot hold its own hash."""
    name = os.path.basename(skill)
    out = path("dist/%s-%s-claude-skill.zip" % (name, version))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    members = skill_files(skill)
    commit = git_commit()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as archive:
        names = sorted(members + ["MANIFEST.txt"])
        for rel in names:
            if rel == "MANIFEST.txt":
                data = manifest_text(version, commit, skill).encode("utf-8")
            else:
                with open(os.path.join(skill, *rel.split("/")), "rb") as handle:
                    data = handle.read()
            info = zipfile.ZipInfo("%s/%s" % (name, rel), date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, data)
    return out


PLUGINS = {
    NAME: {"displayName": "Media Line Test",
           "short": "Place the units of a filled input form in media-plan lines.",
           "description": "Takes a filled input form for an offer sold on a label such as gaming, or for a "
                          "proposed line. Places each unit in a media-plan line. Cites IDs, lists facts to confirm. "
                          "Does not price, recommend, or rate sellers."},
    HELPER_NAME: {"displayName": "Media Line Form",
                  "short": "Draft the input form of the Media Line Test from a seller's text.",
                  "description": "Drafts the input form of the Media Line Test from a seller's text. Quotes the text, "
                                 "writes \"not stated\" for each missing fact, and asks the user to confirm. "
                                 "Does not place, price, recommend, or rate sellers."},
}


def build_plugin_zip(version, skill=SKILL):
    """A second zip for hosts that load plugins (ChatGPT, Codex). It holds the same
    skill files under skills/<name>/ and a plugin manifest in .codex-plugin/ and
    .claude-plugin/. The Claude.ai zip stays as it is."""
    name = os.path.basename(skill)
    out = path("dist/%s-%s-chatgpt-plugin.zip" % (name, version))
    description = PLUGINS[name]["description"]
    base = {"name": name, "version": version, "description": description,
            "author": {"name": "SBTB", "url": "https://github.com/sbtb-dev"},
            "homepage": "https://github.com/sbtb-dev/media-line-test",
            "repository": "https://github.com/sbtb-dev/media-line-test",
            "license": "CC-BY-4.0", "keywords": ["media planning", "advertising"],
            "skills": "./skills/"}
    codex = dict(base, interface={
        "displayName": PLUGINS[name]["displayName"],
        "shortDescription": PLUGINS[name]["short"],
        "longDescription": description,
        "developerName": "SBTB",
        "category": "Productivity",
        "capabilities": ["Read"],
    })
    codex_text = json.dumps(codex, indent=2) + "\n"
    claude_text = json.dumps(base, indent=2) + "\n"
    commit = git_commit()
    entries = {}
    for rel in skill_files(skill):
        with open(os.path.join(skill, *rel.split("/")), "rb") as handle:
            entries["skills/%s/%s" % (name, rel)] = handle.read()
    entries["skills/%s/MANIFEST.txt" % name] = manifest_text(version, commit, skill).encode("utf-8")
    entries[".codex-plugin/plugin.json"] = codex_text.encode("utf-8")
    entries[".claude-plugin/plugin.json"] = claude_text.encode("utf-8")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as archive:
        for entry in sorted(entries):
            info = zipfile.ZipInfo(entry, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, entries[entry])
    return out


# Main ---------------------------------------------------------------------------

def main():
    version = read("VERSION").strip()
    helper_version = read("skill/media-line-form/VERSION").strip()
    check = load_check_module()
    data = check.load_data(path("data/mapping.yaml"))

    # Before the checks: the ID scan reads the generated unit list.
    units = check.load_data(path("data/units.yaml"))
    render_units(units)
    print("1. checking data/mapping.yaml")
    problems = validate(check, data, version)
    if problems:
        raise BuildError("data file and source files do not match:\n  " + "\n  ".join(problems))
    print("2. rendering the mapping table")
    render_mapping(data)
    print("3. building prompt/PROMPT.md")
    build_prompt(version)
    print("4. copying the source files into the skill folder")
    build_skill(version)
    build_helper(helper_version, units)
    print("5. writing MANIFEST.txt")
    write("skill/media-line-test/MANIFEST.txt", manifest_text(version))
    write("skill/media-line-form/MANIFEST.txt", manifest_text(helper_version, None, HELPER))
    print("6. writing the zips")
    out = build_zip(version)
    build_plugin_zip(version)
    build_zip(helper_version, HELPER)
    build_plugin_zip(helper_version, HELPER)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    steps = [("7", "scripts/coverage_report.py", [path("scripts/coverage_report.py")]),
             ("8", "scripts/confirm_queue.py", [path("scripts/confirm_queue.py")]),
             ("9", "scripts/test_check.py", [path("scripts/test_check.py")]),
             ("10", "tests/run_check_tests.py", [path("tests/run_check_tests.py")]),
             ("11", "the harness tests", ["-m", "unittest", "discover", "-s", "harness/tests", "-t", "."]),
             ("12", "scripts/test_compare_runs.py", [path("scripts/test_compare_runs.py")]),
             ("13", "scripts/test_first_message.py", [path("scripts/test_first_message.py")]),
             ("14", "scripts/test_coverage.py", [path("scripts/test_coverage.py")]),
             ("15", "scripts/test_units.py", [path("scripts/test_units.py")]),
             ("16", "scripts/test_check_form.py", [path("scripts/test_check_form.py")]),
             ("17", "scripts/test_check_draft.py", [path("scripts/test_check_draft.py")]),
             ("18", "scripts/test_cases.py", [path("scripts/test_cases.py")])]
    for number, label, args in steps:
        print("%s. running %s" % (number, label))
        result = subprocess.run([sys.executable, "-B"] + args, cwd=ROOT, env=env)
        if result.returncode != 0:
            raise BuildError("%s failed" % label)
    print("built version %s: %s" % (version, os.path.relpath(out, ROOT)))


if __name__ == "__main__":
    try:
        main()
    except BuildError as problem:
        print("BUILD FAILED: %s" % problem, file=sys.stderr)
        sys.exit(1)
