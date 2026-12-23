#!/usr/bin/env python3
"""Check one input form of the Media Line Test, and write the checked form.

Usage: python3 scripts/check_form.py <form-file> [--out <checked-form-file>]

The form file is plain text (its first line is "INPUT FORM 1") or JSON. The fields are
listed in forms/INPUT_FORM.md. The script reads data/units.yaml, in the folder beside
the folder of this script.

If the form has no error, the script writes the checked form to the --out file. The
checked form is JSON. It is the form with these changes, and no other:
- "buyer" and "seller" stand in place of the names that the form gives to them;
- a format word that data/units.yaml holds has its ID in "format_id", and a price basis
  ID or title has its ID in "price_basis_id";
- a proposal that names only a label has the units of that label;
- the quotes are left out;
- "form_sha256" is the hash of the facts of the form, quotes included. The same facts in
  plain text and in JSON have the same hash.

The script does not repair a form. It names each missing or bad field.

Standard library only. No network. Python 3.9 or later.
Prints one line for each error: the code of the error, the place, and the message.
Exit code 0 if there are none, 1 if there are any, 2 for a usage error.

A pass does not show that:
- a fact is right, or that it is in the seller's text;
- the split into units is right, or that every unit is listed;
- a description holds one thing only, or names no line;
- a person confirmed the form. "prepared_by" is a claim.
"""
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
UNITS_FILE = os.path.join(os.path.dirname(HERE), "data", "units.yaml")

FORM_VERSION = 1
FIRST_LINE = "INPUT FORM"
HELPER = "media-line-form"
NOT_STATED = "not stated"
MIN_TEXT = 4
MAX_DESCRIPTION = 300

# The code of each error. A code keeps its meaning.
ERRORS = {
    "not_a_form": "The input is not an input form. It looks like free text. Use the helper skill "
                  + HELPER + " to draft a form from a seller's text, confirm the form, and run this "
                  "check on it. If the input is a form, its first line must be \"INPUT FORM 1\".",
    "bad_json": "The JSON cannot be read: %s",
    "form_version": "The form version must be 1.",
    "bad_line": "Line %d is not \"Field: value\", a heading, a comment, or a continued line: %r",
    "indented_field": "Line %d starts with two spaces, so it continues the line above, but it looks like "
                      "the field %s. Remove the spaces.",
    "repeated_field": "The field %s is there twice.",
    "unknown_field": "The field %r does not exist here.",
    "missing_field": "The required field %s is missing or empty.",
    "empty_field": "The field %s is empty. %s or remove the line.",
    "bad_type": "The field %s must be %s.",
    "bad_value": "The field %s must be one of: %s.",
    "wrong_word": "The field %s cannot be %r. Write the fact, or \"not stated\".",
    "write_none": "The field %s cannot be %r. If there is no other seller, write \"none\". If you do not know, "
                  "write \"not stated\".",
    "draft": "The form is a draft. A person must confirm it. Then change Prepared by.",
    "proposal_in_offer": "An offer has no PROPOSAL part.",
    "no_units": "An offer needs one unit or more.",
    "unit_numbers": "The unit numbers must be 1, 2, 3, with no gap and no repeat. The form has: %s",
    "text_length": "The field %s must have %s.",
    "unknown_format": "The format %r is not in the unit list. Use an ID or a word from it, \"not listed\", "
                      "or \"not stated\".",
    "unknown_price_basis": "The price basis ID %s does not exist.",
    "hosts_mixed": "Hosts has \"not stated\" beside a name. Write the hosts that you know, or only \"not stated\".",
    "hosts_separator": "Hosts has two parties in one name: %r. Put a semicolon between hosts in plain text. In JSON, "
                       "give one text for each host.",
    "reward_of": "Reward of names unit %s. It must be the number of a different unit, and that unit must have "
                 "Reward branded: yes.",
    "reward_needs_unit": "The reward is branded, so it needs a unit of its own, with Reward of: %d (N-11).",
    "evidence_place": "In a proposed line, the field %s goes in the PROPOSAL part, not in a unit.",
    "amount": "The field %s holds an amount of money. Only Quote can hold one.",
}

EVIDENCE = ["event", "same_count", "comparison", "what_changes", "written_in_order", "read_on",
            "difference_only", "verifier"]
TOP_FIELDS = ["input_form", "type", "prepared_by", "buyer", "seller", "terms", "proposal", "units"]
PROPOSAL_FIELDS = ["label", "reason"] + EVIDENCE + ["membership_decided_by", "sorted_before_buy", "buy_can_fail"]
UNIT_FIELDS = ["unit", "description", "format", "status", "payer", "payment", "price_basis", "counter", "hosts",
               "also_sold_by", "where", "slot", "reward", "reward_grantor", "reward_branded", "reward_of", "reported_results", "terms",
               "quote"] + EVIDENCE

YES_NO = ["yes", "no", NOT_STATED]
VALUES = {
    "type": ["offer", "proposed_line"],
    "prepared_by": ["user", "helper_confirmed", "other_tool_confirmed", "draft"],
    "status": ["offered_now", "past_buy", NOT_STATED],
    "payment": ["money", "in_kind", "given_as_payment", "paid_to_buyer", "none", NOT_STATED],
    "same_count": YES_NO, "written_in_order": YES_NO, "difference_only": YES_NO,
    "slot": YES_NO, "reward_branded": YES_NO, "sorted_before_buy": YES_NO, "buy_can_fail": YES_NO,
}
INTEGERS = {"reward_of"}
LISTS = {"hosts", "quote"}

REQUIRED_TOP = ["type", "prepared_by"]
REQUIRED_UNIT = ["description", "price_basis", "counter", "hosts"]
REQUIRED_OFFER_UNIT = ["status", "payer", "payment"]
REQUIRED_PROPOSAL = ["label", "event", "comparison"]
# If the first field is stated, the other fields are required.
NEEDS = {
    "event": ["same_count"],
    "comparison": ["what_changes", "written_in_order", "read_on", "difference_only", "verifier"],
    "reward": ["reward_grantor", "reward_branded"],
}
PROPOSAL_NEEDS = ["membership_decided_by", "sorted_before_buy", "buy_can_fail"]
# Fields that can be left out of every form. If one is empty, the user can remove the line.
OPTIONAL = {"seller", "terms", "reason", "format", "also_sold_by", "where", "slot", "reward_of", "quote"}

# Words with a fixed meaning, and the free-text fields that can hold them.
FIXED_WORDS = {
    "none": {"event", "comparison", "reward", "reported_results", "also_sold_by"},
    "no payer": {"payer"},
    "not listed": {"format"},
}
NEVER_NOT_STATED = {"label", "description"}
# Words that people write for a fact that they do not have. As a name, such a word could
# pass for a party that is not a host.
OPEN_WORDS = {"", "unknown", "not known", "n/a", "na", "tbd", "tbc", "unstated", "not sure", "unclear",
              "not stated", "none", "no payer", "not listed", "not given", "not specified"}
# Words that people write in Also sold by when there is no other seller. Without this check,
# they would pass as the name of a seller. A real name, such as "Nobody Studios", passes.
NO_OTHER_SELLER = re.compile(
    r"^(no|nil|nothing|nobody|no one|noone|no ones)$"
    r"|^(nobody|no one|noone|none)\b,? (else|other|that|known|i|we|does|sells|in|at|of|yet|so|to)\b"
    r"|^(there (is|are) )?(no|not any) (other|others|another|seller|sellers|known|similar|competitor|competitors)\b"
    r"|^(only (us|we|the seller|this seller)|just us|we are the only|the seller is the only)\b")
PARTIES = {"payer", "counter", "hosts", "reward_grantor", "verifier"}

# A currency symbol, or a currency code, next to a number. The same pattern as check.py.
AMOUNT = re.compile(
    r"[$€£¥₹]\s*\d|\d\s*[$€£¥₹]"
    r"|\b(?:USD|EUR|GBP)\s*\d|\d\s*(?:USD|EUR|GBP)\b"
)


class NotAForm(Exception):
    pass


def shown(field):
    """The name of a field as a person writes it: price_basis -> Price basis."""
    return field.replace("_", " ").capitalize()


def fold(text):
    """Compare words without regard to case, spaces, underscores, and hyphens."""
    return re.sub(r"[\s_\-]+", " ", text).strip().lower()


def load_units(path=UNITS_FILE):
    """Read data/units.yaml. The same small subset of YAML as load_data in check.py."""
    data = {"rows": [], "others": []}
    section = None
    with open(path, encoding="utf-8") as handle:
        for number, raw in enumerate(handle, 1):
            line = raw.rstrip("\n")
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            if not line.startswith(" "):
                key, _, value = line.partition(":")
                if key in data and not value.strip():
                    section = key
                else:
                    data[key] = json.loads(value.strip())
                continue
            match = re.match(r"^(  - |    )([a-z_]+): (.*)$", line)
            if not match or section is None or (match.group(1) == "    " and not data[section]):
                raise ValueError("%s line %d: cannot read %r" % (path, number, line))
            if match.group(1) == "  - ":
                data[section].append({})
            data[section][-1][match.group(2)] = json.loads(match.group(3))
    return data


class Form:
    """The errors of one form, in the order in which they are found."""

    def __init__(self):
        self.errors = []

    def err(self, code, where, *values):
        text = ERRORS[code] % values if values else ERRORS[code]
        self.errors.append((code, where, text))


# Read the two formats ----------------------------------------------------------

def known_field(name):
    key = fold(name).replace(" ", "_")
    return key if key in set(TOP_FIELDS + PROPOSAL_FIELDS + UNIT_FIELDS) - {"proposal", "units", "unit"} else None


def parse_text(text, form):
    """Return the data of a plain-text form."""
    data = {"units": []}
    part, where, last = data, "form", None
    for number, line in enumerate(text.split("\n"), 1):
        if not line.strip():
            last = None
            continue
        if line.lstrip().startswith("#"):
            continue
        if line.startswith("  ") and last:
            field = known_field(line.partition(":")[0]) if ":" in line else None
            if field:
                form.err("indented_field", where, number, shown(field))
                continue
            holder, key = last
            if isinstance(holder[key], list):
                holder[key][-1] = (holder[key][-1] + " " + line.strip()).strip()
            else:
                holder[key] = (holder[key] + " " + line.strip()).strip()
            continue
        bare = fold(line)
        last = None
        if "input_form" not in data:
            # The caller has seen that this line starts with the words INPUT FORM.
            version = bare[len(FIRST_LINE):].strip()
            data["input_form"] = int(version) if version.isdigit() else version
            continue
        if bare == "proposal":
            if "proposal" in data:
                form.err("repeated_field", "form", "PROPOSAL")
            part, where = {}, "PROPOSAL"
            data.setdefault("proposal", part)
            continue
        heading = re.match(r"^unit (\d+)$", bare)
        if heading:
            part, where = {"unit": int(heading.group(1))}, "UNIT %s" % heading.group(1)
            data["units"].append(part)
            continue
        name, colon, value = line.partition(":")
        if not colon:
            form.err("bad_line", where, number, line.strip()[:60])
            continue
        key, value = fold(name).replace(" ", "_"), value.strip()
        if key in ("unit", "units", "proposal", "input_form"):
            form.err("bad_line", where, number, line.strip()[:60])
        elif key == "quote":
            part.setdefault(key, []).append(value)
            last = (part, key)
        elif key in part:
            form.err("repeated_field", where, shown(key))
        else:
            part[key] = value
            last = (part, key)
    for holder in [data, data.get("proposal", {})] + data["units"]:
        if isinstance(holder.get("hosts"), str):
            holder["hosts"] = [host.strip() for host in holder["hosts"].split(";") if host.strip()]
        for key in INTEGERS:
            if str(holder.get(key, "")).isdigit():
                holder[key] = int(holder[key])
    return data


def parse_json(text, form):
    def pairs(items):
        found = {}
        for key, value in items:
            if key in found:
                form.err("repeated_field", "form", key)
            found[key] = value
        return found
    try:
        return json.loads(text, object_pairs_hook=pairs)
    except ValueError as problem:
        form.err("bad_json", "form", problem)
        return None


def parse(text, form):
    """Return the data of the form, or None. Raises NotAForm for free text."""
    text = text.lstrip("﻿").replace("\r\n", "\n").replace("\r", "\n")
    if text.lstrip().startswith("{"):
        data = parse_json(text, form)
        if data is not None and "input_form" not in data:
            raise NotAForm()
        return data
    lines = [line for line in text.split("\n") if line.strip() and not line.lstrip().startswith("#")]
    if not lines or not re.match(r"^input form( \S+)?$", fold(lines[0])):
        raise NotAForm()
    return parse_text(text, form)


# Check the data ------------------------------------------------------------------

def empty(value):
    return value is None or value == "" or value == [] or (isinstance(value, str) and not value.strip())


def stated(value):
    return isinstance(value, str) and fold(value) not in ("", NOT_STATED, "none")


def empty_advice(key):
    if key in INTEGERS | LISTS:
        return "Write a value,"
    return "Write \"none\" or \"not stated\"," if key in FIXED_WORDS["none"] else "Write \"not stated\","


def clean_part(part, where, allowed, form):
    """Check the fields of one part, one by one. Return the good ones, with the
    fixed words in one spelling."""
    good = {}
    for key, value in part.items():
        if key not in allowed:
            form.err("unknown_field", where, key)
            continue
        if key in ("input_form", "proposal", "units", "unit"):
            continue  # checked by the caller
        if empty(value):
            if key in OPTIONAL:
                form.err("empty_field", where, shown(key), empty_advice(key))
            else:
                form.err("missing_field", where, shown(key))
            continue
        if key in INTEGERS:
            if type(value) is not int:
                form.err("bad_type", where, shown(key), "the number of a unit")
            else:
                good[key] = value
            continue
        if key in LISTS:
            if not isinstance(value, list) or not all(isinstance(v, str) and v.strip() for v in value):
                form.err("bad_type", where, shown(key), "a list of texts, none of them empty")
                continue
            values = [v.strip() for v in value]
        elif not isinstance(value, str):
            form.err("bad_type", where, shown(key), "a text")
            continue
        else:
            values = [re.sub(r"\s+", " ", value.strip())]
        if key in VALUES:
            match = [v for v in VALUES[key] if fold(v) == fold(values[0])]
            if not match:
                form.err("bad_value", where, shown(key), ", ".join(v.replace("_", " ") for v in VALUES[key]))
            else:
                good[key] = match[0]
            continue
        if key == "quote":
            if any(len(v) < MIN_TEXT for v in values):
                form.err("text_length", where, shown(key), "%d characters or more" % MIN_TEXT)
            good[key] = values
            continue
        ok = True
        for index, text in enumerate(values):
            word = fold(text)
            if word == NOT_STATED:
                values[index] = NOT_STATED
                if key in NEVER_NOT_STATED:
                    form.err("wrong_word", where, shown(key), NOT_STATED)
                    ok = False
            elif word in FIXED_WORDS:
                values[index] = word
                if key not in FIXED_WORDS[word]:
                    form.err("wrong_word", where, shown(key), word)
                    ok = False
            elif word.strip(" .?!()[]\"'") in OPEN_WORDS:
                form.err("wrong_word", where, shown(key), text)
                ok = False
            elif key == "also_sold_by" and NO_OTHER_SELLER.search(word.strip(" .?!()[]\"'")):
                form.err("write_none", where, shown(key), text)
                ok = False
            if AMOUNT.search(text):
                form.err("amount", where, shown(key))
                ok = False
        if key == "description" and ok and not MIN_TEXT <= len(values[0]) <= MAX_DESCRIPTION:
            form.err("text_length", where, shown(key), "%d to %d characters" % (MIN_TEXT, MAX_DESCRIPTION))
        if key == "hosts" and ok and NOT_STATED in values and len(values) > 1:
            form.err("hosts_mixed", where)
        good[key] = values if key in LISTS else values[0]
    check_host_names(good, where, form)
    return good


def check_host_names(part, where, form):
    """Find "seller, The publisher" as one host. A name can hold a comma, so the script
    reports it only if a piece is a fixed word, or the counter."""
    known = {"buyer", "seller", NOT_STATED} | ({fold(part["counter"])} if "counter" in part else set())
    for host in part.get("hosts", []):
        pieces = [fold(piece) for piece in re.split(r",|;|&|\band\b", host)]
        if len(pieces) > 1 and fold(host) not in known and known & set(pieces):
            form.err("hosts_separator", where, host)


def require(part, where, fields, form):
    """Report a field that is not there. An empty field has its own error already."""
    for field in fields:
        if field not in part:
            form.err("missing_field", where, shown(field))


def require_needs(part, where, form, proposal=False):
    for first, others in NEEDS.items():
        if stated(part.get(first)):
            require(part, where, others, form)
    if proposal and (stated(part.get("event")) or stated(part.get("comparison"))):
        require(part, where, PROPOSAL_NEEDS, form)


def check_data(data, form):
    """Check the whole form. Return the good fields."""
    if data["input_form"] != FORM_VERSION or type(data["input_form"]) is not int:
        form.err("form_version", "form")
    top = clean_part(data, "form", TOP_FIELDS, form)
    require(data, "form", REQUIRED_TOP, form)
    kind = top.get("type")
    if kind == "offer":
        require(data, "form", ["buyer"], form)
    if top.get("prepared_by") == "draft":
        form.err("draft", "form")

    proposal = data.get("proposal")
    if proposal is not None:
        if kind == "offer":
            form.err("proposal_in_offer", "form")
        elif not isinstance(proposal, dict):
            form.err("bad_type", "form", "PROPOSAL", "a part with fields")
        else:
            top["proposal"] = clean_part(proposal, "PROPOSAL", PROPOSAL_FIELDS, form)
            require(proposal, "PROPOSAL", REQUIRED_PROPOSAL, form)
            require_needs(proposal, "PROPOSAL", form, proposal=True)
    elif kind == "proposed_line":
        form.err("missing_field", "form", "PROPOSAL")

    units = data.get("units")
    top["units"] = []
    if "units" not in data:
        form.err("missing_field", "form", "units")
        return top
    if not isinstance(units, list) or not all(isinstance(u, dict) for u in units):
        form.err("bad_type", "form", "units", "a list of units")
        return top
    if kind == "offer" and not units:
        form.err("no_units", "form")
    numbers = [u.get("unit") for u in units]
    if any(type(n) is not int for n in numbers) or sorted(numbers) != list(range(1, len(units) + 1)):
        form.err("unit_numbers", "form", ", ".join(str(n) for n in numbers))
    for unit in units:
        where = "UNIT %s" % unit.get("unit")
        if kind == "proposed_line":
            for field in EVIDENCE:
                if field in unit:
                    form.err("evidence_place", where, shown(field))
        good = clean_part(unit, where, UNIT_FIELDS, form)
        require(unit, where, REQUIRED_UNIT + (REQUIRED_OFFER_UNIT if kind == "offer" else []), form)
        if kind != "proposed_line":
            require_needs(unit, where, form)
        elif stated(unit.get("reward")):
            require(unit, where, NEEDS["reward"], form)
        if good.get("status") == "past_buy":
            require(unit, where, ["reported_results"], form)
        top["units"].append(dict({"unit": unit.get("unit")}, **good))
    if all(type(n) is int for n in numbers):
        check_rewards(top["units"], form)
    return top


def check_rewards(units, form):
    branded = {u["unit"] for u in units if u.get("reward_branded") == "yes"}
    held = {u["reward_of"] for u in units if "reward_of" in u and u["reward_of"] != u["unit"]}
    for unit in units:
        where = "UNIT %s" % unit["unit"]
        if "reward_of" in unit and (unit["reward_of"] == unit["unit"] or unit["reward_of"] not in branded):
            form.err("reward_of", where, unit["reward_of"])
        if unit["unit"] in branded and unit["unit"] not in held:
            form.err("reward_needs_unit", where, unit["unit"])


# Build the checked form -----------------------------------------------------------

def find_entry(entries, prefix, text):
    """The active entry with this ID, title, or alias. The words must be the same."""
    for entry in entries:
        if entry["id"].startswith(prefix) and entry.get("status") == "active" and fold(text) in \
                [fold(name) for name in [entry["id"], entry["title"]] + entry.get("aliases", [])]:
            return entry
    return None


def add_ids(top, units_data, form):
    for unit in top["units"]:
        where = "UNIT %s" % unit["unit"]
        name = unit.get("format")
        if name in (NOT_STATED, "not listed"):
            unit["format_id"] = name.replace(" ", "_")
        elif name:
            entry = find_entry(units_data["others"], "U-", name)
            if entry:
                unit["format_id"] = entry["id"]
            else:
                form.err("unknown_format", where, name)
        basis = unit.get("price_basis")
        if basis == NOT_STATED:
            unit["price_basis_id"] = "not_stated"
        elif basis:
            entry = find_entry(units_data["others"], "P-", basis)
            if entry:
                unit["price_basis_id"] = entry["id"]
                unit["price_basis"] = entry["title"]
            elif re.match(r"^p \d+$", fold(basis)):
                form.err("unknown_price_basis", where, basis)


def add_label_units(top, units_data):
    """Decision of the owner: the units of a label come from data/units.yaml, by lookup.
    Return a notice, or None."""
    if top.get("type") != "proposed_line" or top["units"]:
        return None
    label = top["proposal"]["label"]
    row = next((r for r in units_data["rows"] if fold(r["label"]) == fold(label)), None)
    top["label_lookup"] = {"label": label, "found": row is not None}
    if row is None:
        return ("The form lists no units, and data/units.yaml has no entry for the label %r. The checked form "
                "has no units. The answer must ask which formats the line holds." % label)
    titles = {e["id"]: e["title"] for e in units_data["others"]}
    for number, ident in enumerate(row["formats"], 1):
        top["units"].append({
            "unit": number, "description": "%s sold under the label %s" % (titles[ident], row["label"]),
            "format": titles[ident], "format_id": ident, "price_basis": NOT_STATED,
            "price_basis_id": "not_stated", "counter": NOT_STATED, "hosts": [NOT_STATED], "from_label": True})
    return ("The form lists no units. The checked form has %d units from the entry of the label %r in "
            "data/units.yaml: %s." % (len(row["formats"]), row["label"], ", ".join(
                titles[i] for i in row["formats"])))


def use_roles(top):
    """Write "buyer" and "seller" in place of their names, so that names compare."""
    roles = {}
    for role in ("buyer", "seller"):
        roles[role] = role
        if stated(top.get(role)):
            roles.setdefault(fold(top[role]), role)
    for part in top["units"] + [top.get("proposal", {})]:
        for field in PARTIES & set(part):
            if isinstance(part[field], list):
                part[field] = list(dict.fromkeys(roles.get(fold(v), v) for v in part[field]))
            else:
                part[field] = roles.get(fold(part[field]), part[field])


def check_form(text, units_data):
    """Return (errors, checked form or None, notices). An error is (code, place, message)."""
    form = Form()
    try:
        data = parse(text, form)
    except NotAForm:
        form.err("not_a_form", "input")
        return form.errors, None, []
    if data is None:
        return form.errors, None, []
    top = check_data(data, form)
    top["units"].sort(key=lambda u: u["unit"] if type(u["unit"]) is int else 0)
    plain = json.dumps(top, sort_keys=True, ensure_ascii=False)
    add_ids(top, units_data, form)
    if form.errors:
        return form.errors, None, []
    use_roles(top)
    notice = add_label_units(top, units_data)
    for unit in top["units"]:
        unit.pop("quote", None)
    checked = {"checked_form": FORM_VERSION, "form_sha256": hashlib.sha256(plain.encode("utf-8")).hexdigest()}
    for key in ("type", "prepared_by", "buyer", "seller", "terms", "proposal", "label_lookup", "units"):
        if key in top:
            checked[key] = top[key]
    return [], checked, [notice] if notice else []


def main(argv):
    out = None
    args = list(argv)
    if "--out" in args:
        at = args.index("--out")
        if at + 1 >= len(args):
            print("--out needs a file name", file=sys.stderr)
            return 2
        out = args[at + 1]
        del args[at:at + 2]
    if len(args) != 1 or args[0].startswith("-"):
        print("Usage: python3 scripts/check_form.py <form-file> [--out <checked-form-file>]", file=sys.stderr)
        return 2
    if out and os.path.abspath(out) == os.path.abspath(args[0]):
        print("--out must not be the form file", file=sys.stderr)
        return 2
    try:
        with open(args[0], encoding="utf-8") as handle:
            text = handle.read()
        units_data = load_units()
    except (OSError, ValueError) as problem:
        print("Cannot read a file: %s" % problem, file=sys.stderr)
        return 2
    errors, checked, notices = check_form(text, units_data)
    if errors:
        for code, where, message in errors:
            print("[%s] %s: %s" % (code, where, message))
        print("%d error(s). The form was not accepted. Do not place from it." % len(errors))
        return 1
    for notice in notices:
        print("Notice: %s" % notice)
    if out:
        try:
            with open(out, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(json.dumps(checked, indent=2, ensure_ascii=False) + "\n")
        except OSError as problem:
            print("Cannot write the checked form: %s" % problem, file=sys.stderr)
            return 2
    print("The form check passed. Units: %d. %s" % (
        len(checked["units"]), "The checked form is in %s." % out if out else
        "No checked form was written. Use --out to write it."))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
