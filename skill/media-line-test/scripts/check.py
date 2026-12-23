#!/usr/bin/env python3
"""Check one answer from the Media Line Test skill.

Usage: python3 scripts/check.py <answer-file> --form <checked-form-file>

The checked form is the file that check_form.py writes with --out. With it, the script
compares the answer with the form, unit by unit. Without it, the script checks the
format only, and says that the answer was not compared with a form.

Standard library only. No network. Python 3.9 or later.
Prints one line per error. Exit code 0 if there are none, 1 if there are any.
The check finds format errors. It does not show that an answer is right.

The comparison with the form does not show that:
- a fact of the form is right, or that the split into units is right;
- the form names every host;
- the line of a unit is right for its facts;
- the user gave a recorded answer to a question.
These stay judgment calls for a reader.

A field whose name starts with "_" is ignored.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.dirname(HERE)
DATA_FILE = os.path.join(SKILL_DIR, "data", "mapping.yaml")
UNITS_FILE = os.path.join(SKILL_DIR, "data", "units.yaml")
SKILL_FILE = os.path.join(SKILL_DIR, "SKILL.md")

INPUT_TYPES = ("offer", "proposed_line")
RESULTS = ("Placed", "Not a boundary", "A boundary on paper")
# The route that the form states (DECISION_TERMS.md, "The fields of the answer"). Not if it passes.
ROUTES = ("currency", "record", "both", "neither")

# An entry that cites one of these IDs, or that is placed in performance, rests on who
# counts. It must name its hosts and its counter (N-10).
HOST_CITES = {"N-3", "N-5", "N-9", "N-10", "C-3.1", "M-18"}
PRICE_BASIS_CITES = {"N-9", "SR-price-basis"}
NOT_STATED = "not stated"
NOT_CHECKED = "not checked"  # form_sha256 when the form check did not run
WHOLE_FORM = "all"  # the unit of a question or a judgment call about the whole form

PREPARED_BY = ("user", "helper_confirmed", "other_tool_confirmed")
REPORTED_COUNTS = ("yes", "no", "not stated")
MAX_QUESTIONS = 3
# The fields of the form that a question can ask for (I-13).
FACTS = ("buyer", "payer", "payment", "status", "format", "slot", "price_basis", "also_sold_by", "counter", "hosts", "reward",
         "reward_grantor", "reward_branded", "event", "same_count", "comparison", "what_changes",
         "written_in_order", "read_on", "difference_only", "verifier", "membership_decided_by",
         "sorted_before_buy", "buy_can_fail", "where")
# A question can also ask for these if the form leaves them out: a decision term says to ask.
OPEN_IF_LEFT_OUT = ("slot", "format", "where")
SECTIONS = ("items", "no_native_line", "outside_the_test", "not_bought")
NOT_COMPARED = "The answer was not compared with a form."


def norm(text):
    """Compare names after trimming spaces and ignoring case. No synonyms."""
    return text.strip().lower() if isinstance(text, str) else text


# A currency symbol, or a currency code, next to a number.
PRICE_TEXT = re.compile(
    r"[$€£¥₹]\s*\d|\d\s*[$€£¥₹]"
    r"|\b(?:USD|EUR|GBP)\s*\d|\d\s*(?:USD|EUR|GBP)\b"
)
# A field name that holds a price, a cost, or a rate. The last word of the name
# decides, so "unit_cost" is flagged and "price_basis" is not. Words such as
# "cost per install" in a text value are not flagged: only names of fields.
PRICE_KEY_WORDS = {"price", "prices", "cost", "costs", "rate", "rates", "cpm", "fee", "fees"}


def parse_value(text):
    """Every value in the data file is a JSON string or a JSON list."""
    return json.loads(text)


def load_data(path=DATA_FILE):
    """Read data/mapping.yaml. The file uses a small subset of YAML:
    top-level keys, list items that start with '  - ', and JSON values."""
    data = {"rows": [], "others": []}
    section = None
    item = None
    with open(path, encoding="utf-8") as handle:
        for number, raw in enumerate(handle, 1):
            line = raw.rstrip("\n")
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            if not line.startswith(" "):
                key, _, value = line.partition(":")
                if key in ("rows", "others"):
                    section = key
                    item = None
                else:
                    data[key] = parse_value(value.strip())
                continue
            match = re.match(r"^(  - |    )([a-z_]+): (.*)$", line)
            if not match or section is None:
                raise ValueError("%s line %d: cannot read %r" % (path, number, line))
            lead, key, value = match.groups()
            if lead == "  - ":
                item = {}
                data[section].append(item)
            if item is None:
                raise ValueError("%s line %d: value before a list item" % (path, number))
            item[key] = parse_value(value)
    return data


def skill_version(path=SKILL_FILE):
    """The version is the 'version' key under 'metadata' in the SKILL.md frontmatter."""
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    front = text.split("---")[1] if text.startswith("---") else ""
    match = re.search(r'^\s+version:\s*"?([^"\s]+)"?\s*$', front, re.M)
    return match.group(1) if match else None


def id_status(data):
    """Map every ID in the data file to its status."""
    return {entry["id"]: entry.get("status", "active") for entry in data["rows"] + data["others"]}


def line_names(data):
    """The names that an item's 'line' can hold: the list 'lines' of data/mapping.yaml, the
    exceptions, and a row's own text for one line, such as 'Sponsorship, by parts'. A row
    that names a choice ('Search or performance, by the price basis') adds no name: the
    answer names one line, or leaves the unit unplaced."""
    names = {norm(name) for name in data["lines"]}
    for row in data["rows"]:
        name = norm(row.get("line"))
        if isinstance(name, str) and name.split(", by ", 1)[0] in names:
            names.add(name)
    return names | {norm(name) for name in data["line_exceptions"]}


def formats_of_rows(units_data):
    """Map each mapping row to the IDs of its formats (data/units.yaml)."""
    found = {}
    for entry in units_data["others"]:
        if entry["id"].startswith("U-") and entry.get("status") == "active":
            for row in entry.get("mapping_rows", []):
                found.setdefault(row, set()).add(entry["id"])
    return found


def is_unit(value):
    return type(value) is int and value > 0


def locate(section, index, entry):
    """The place of an entry in an error. The index counts from 1. The unit number of the
    form follows it, so that a reader does not depend on how the list is counted."""
    where = "%s[%d]" % (section, index)
    if isinstance(entry, dict) and is_unit(entry.get("unit")):
        where += " (unit %d)" % entry["unit"]
    return where


def check_answer(answer, data, version, form=None, units_data=None):
    errors = []
    statuses = id_status(data)
    lines = line_names(data)
    units_data = units_data if units_data is not None else load_data(UNITS_FILE)
    row_formats = formats_of_rows(units_data)
    any_format = set(units_data.get("any_format_rows", []))
    active_units = {e["id"] for e in units_data["others"] if e.get("status") == "active"}
    form_units = {u["unit"]: u for u in form["units"]} if form else {}

    def err(message):
        errors.append(message)

    def check_cites(where, cites, required):
        if cites is None:
            if required:
                err("%s: no citation" % where)
            return
        if not isinstance(cites, list) or not all(isinstance(c, str) for c in cites):
            err("%s: 'cite' must be a list of IDs" % where)
            return
        if required and not cites:
            err("%s: no citation" % where)
        for cite in cites:
            if cite not in statuses:
                err("%s: cited ID %s does not exist" % (where, cite))
            elif statuses[cite] != "active":
                err("%s: cited ID %s is retired" % (where, cite))

    def check_terms(where, entry, nnl):
        """Hosts, counter, price basis, and exposed population."""
        cites = entry.get("cite")
        cites = set(cites) if isinstance(cites, list) and all(isinstance(c, str) for c in cites) else set()
        line = entry.get("line") if isinstance(entry.get("line"), str) else ""
        performance = "performance" in line.lower()
        route = entry.get("route")
        need_who = bool(cites & HOST_CITES) or performance or (nnl and route in ("currency", "both"))
        need_basis = bool(cites & PRICE_BASIS_CITES) or performance
        need_population = nnl and route in ("record", "both")

        hosts = entry.get("hosts")
        if hosts is None:
            if need_who:
                err("%s: required field 'hosts' is missing (N-10)" % where)
        elif (not isinstance(hosts, list) or not hosts
              or not all(isinstance(h, str) and h.strip() for h in hosts)):
            err("%s: 'hosts' must be a non-empty list of strings" % where)
            hosts = None
        for name, needed in (("counter", need_who), ("price_basis", need_basis),
                             ("exposed_population", need_population)):
            value = entry.get(name)
            if value is None:
                if needed:
                    err("%s: required field '%s' is missing" % (where, name))
            elif not isinstance(value, str) or not value.strip():
                err("%s: '%s' must be a non-empty string" % (where, name))

        counter = entry.get("counter")
        if isinstance(hosts, list) and isinstance(counter, str):
            host_names = {norm(h) for h in hosts if isinstance(h, str)}
            by_host = norm(counter) in host_names and norm(counter) != NOT_STATED
            if performance and by_host:
                err("%s: placed in performance on a count by a host (N-5, N-10)." % where)
        if performance and isinstance(hosts, list) and NOT_STATED in [norm(h) for h in hosts]:
            err("%s: placed in performance with no stated hosts, so nothing shows that the counter is none of "
                "them (N-5, N-10). Mark the item unplaced or confirm the hosts." % where)
        if performance and isinstance(counter, str) and norm(counter) == NOT_STATED:
            err("%s: placed in performance with no stated counter. "
                "Mark the item unplaced or confirm the counter." % where)

    def check_unit_ids(where, entry):
        """format_id and price_basis_id of an entry in items. The form decides them where it
        states them. Else the format is that of a cited mapping row."""
        unit = form_units.get(entry.get("unit"), {}) if is_unit(entry.get("unit")) else {}
        given, cites = entry.get("format_id"), entry.get("cite")
        stated = unit.get("format_id")
        if stated and stated != "not_stated" and not answered(entry.get("unit"), "format"):
            allowed = {stated}
        else:
            allowed, own = set(), set()
            for cite in cites if isinstance(cites, list) else []:
                if not isinstance(cite, str):
                    continue
                # A row that can carry any format is cited for its line, not for the format.
                (own if cite in any_format else allowed).update(row_formats.get(cite, set()))
            if not allowed:
                allowed = set(own)
                if own:
                    allowed |= {"not_stated", None}
            if len(allowed) != 1 or form is None or entry.get("unplaced") is True:
                # An unplaced unit cites the rows that it could not choose between.
                # They do not decide its format.
                allowed |= {"not_stated", None}
            if form is None or answered(entry.get("unit"), "format"):
                allowed |= {i for i in active_units if i.startswith("U-")} | {"not_listed"}
        if given not in list(allowed):
            err("%s: 'format_id' is %r. It must be %s" % (
                where, given, " or ".join(sorted("left out" if a is None else a for a in allowed))))
        basis = entry.get("price_basis_id")
        stated = unit.get("price_basis_id")
        if stated and not (stated == "not_stated" and answered(entry.get("unit"), "price_basis")):
            if basis != stated:
                err("%s: 'price_basis_id' is %r. The form gives %s" % (where, basis, stated))
        elif basis != "not_stated" and basis not in [i for i in active_units if i.startswith("P-")]:
            err("%s: 'price_basis_id' must be a price basis ID of data/units.yaml, or 'not_stated'" % where)
        elif norm(unit.get("price_basis")) not in (None, NOT_STATED) and basis == "not_stated":
            err("%s: the form states a price basis. Use P-08 if no other ID fits it" % where)

    if not isinstance(answer, dict):
        return ["Format: the answer must be a JSON object"]

    # Format and version
    for field in ("version", "input_type", "prepared_by", "form_sha256", "seller_text_in_conversation",
                  "items", "to_confirm", "judgment_calls", "clarifications"):
        if field not in answer:
            err("Format: required field '%s' is missing" % field)
    if "version" in answer and answer["version"] != version:
        err("Version: the answer says %r, the skill is %r" % (answer["version"], version))
    input_type = answer.get("input_type")
    if "input_type" in answer and input_type not in INPUT_TYPES:
        err("Input type: %r is not 'offer' or 'proposed_line'" % (input_type,))
    if "prepared_by" in answer and answer["prepared_by"] not in PREPARED_BY:
        err("Form: 'prepared_by' must be one of %s" % ", ".join(PREPARED_BY))
    if "form_sha256" in answer and answer["form_sha256"] != NOT_CHECKED and not re.match(
            r"^[0-9a-f]{64}$", str(answer["form_sha256"])):
        err("Form: 'form_sha256' must be the hash of the checked form, or '%s'" % NOT_CHECKED)
    if "seller_text_in_conversation" in answer and not isinstance(answer["seller_text_in_conversation"], bool):
        err("Form: 'seller_text_in_conversation' must be true or false")

    # The fact round: every question that got an answer
    clarifications = answer.get("clarifications")
    if "clarifications" in answer and not isinstance(clarifications, list):
        err("Format: 'clarifications' must be a list")
    clarifications = clarifications if isinstance(clarifications, list) else []
    if len(clarifications) > MAX_QUESTIONS:
        err("Clarifications: there are %d. The limit is %d questions (I-13)" % (len(clarifications), MAX_QUESTIONS))
    facts = set()  # (unit, fact)
    for index, entry in enumerate(clarifications, 1):
        where = "clarifications[%d]" % index
        if not isinstance(entry, dict):
            err("%s: must be an object with 'unit', 'fact', 'question', 'answer', and 'source'" % where)
            continue
        if not is_unit(entry.get("unit")) and entry.get("unit") != WHOLE_FORM:
            err("%s: 'unit' must be the number of a unit, or '%s'" % (where, WHOLE_FORM))
        elif entry.get("fact") not in FACTS:
            err("%s: 'fact' must be one of %s" % (where, ", ".join(FACTS)))
        else:
            facts.add((entry["unit"], entry["fact"]))
            if form and not form_leaves_open(form, entry["unit"], entry["fact"]):
                err("%s: the form does not leave this fact open, so there is nothing to ask (I-13)" % where)
        for field in ("question", "answer"):
            if not isinstance(entry.get(field), str) or not entry.get(field).strip():
                err("%s: field '%s' is missing" % (where, field))
        if entry.get("source") != "user":
            err("%s: 'source' must be 'user'" % where)

    def answered(unit, fact):
        return is_unit(unit) and (unit, fact) in facts

    # The buyer (N-12). Required for an offer.
    to_confirm = answer.get("to_confirm")
    has_to_confirm = isinstance(to_confirm, list) and bool(to_confirm)
    if input_type == "offer":
        for field in ("buyer", "not_bought"):
            if field not in answer:
                err("Buyer: required field '%s' is missing (N-12)" % field)
    buyer = answer.get("buyer")
    if "buyer" in answer and (not isinstance(buyer, str) or not buyer.strip()):
        err("Buyer: 'buyer' must be a non-empty string, or \"not stated\"")
    if isinstance(buyer, str) and norm(buyer) == NOT_STATED and not has_to_confirm:
        err("Buyer: the buyer is not stated, and 'to_confirm' is empty (N-12)")

    # Every entry names one unit of the form. A unit has one entry.
    places = {}
    for section in SECTIONS:
        entries = answer.get(section, [])
        if not isinstance(entries, list):
            err("Format: '%s' must be a list" % section)
            continue
        for index, entry in enumerate(entries, 1):
            where = locate(section, index, entry)
            if not isinstance(entry, dict):
                err("%s: must be an object" % where)
                continue
            if not isinstance(entry.get("item"), str) or not entry["item"].strip():
                err("%s: field 'item' is missing" % where)
            if not is_unit(entry.get("unit")):
                err("%s: 'unit' must be the number of a unit of the form" % where)
            elif entry["unit"] in places:
                err("%s: unit %d already has an entry at %s" % (where, entry["unit"], places[entry["unit"]][0]))
            else:
                places[entry["unit"]] = (where, section, entry)
    if input_type == "offer" and not any(answer.get(s) for s in SECTIONS):
        err("Units: an offer has no entry in %s" % ", ".join(SECTIONS))

    def entries_of(section):
        entries = answer.get(section, [])
        for index, entry in enumerate(entries if isinstance(entries, list) else [], 1):
            if isinstance(entry, dict):
                yield locate(section, index, entry), entry

    # The parts that the buyer does not buy (S-6.7)
    for where, entry in entries_of("not_bought"):
        if not isinstance(entry.get("payer"), str) or not entry["payer"].strip():
            err("%s: field 'payer' is missing" % where)
        if entry.get("produces_reported_counts") not in REPORTED_COUNTS:
            err("%s: 'produces_reported_counts' must be one of %s" % (
                where, ", ".join(REPORTED_COUNTS)))
        check_cites(where, entry.get("cite"), True)
        cites = entry.get("cite")
        if isinstance(cites, list) and "S-6.7" not in cites:
            err("%s: a part not bought must cite S-6.7" % where)

    # Items: placements and unplaced items
    placed = []  # (where, entry) for each placed item and each no_native_line entry
    for where, item in entries_of("items"):
        check_terms(where, item, False)
        check_unit_ids(where, item)
        if item.get("line") and item.get("unplaced") is not True:
            placed.append((where, item))
            if isinstance(item.get("line"), str) and norm(item["line"]) not in lines:
                err("%s: 'line' %r is not a line in data/mapping.yaml. Name one line of its list 'lines', "
                    "or mark the item unplaced with a reason." % (where, item["line"]))
        if item.get("unplaced") is True:
            if item.get("line"):
                err("%s: an unplaced item must not also have a line" % where)
            if not str(item.get("reason", "")).strip():
                err("%s: an unplaced item needs a reason" % where)
            check_cites(where + " (unplaced)", item.get("cite"), True)
        elif item.get("line"):
            check_cites(where, item.get("cite"), True)
        else:
            err("%s: the item has neither a line nor 'unplaced': true" % where)
            check_cites(where, item.get("cite"), False)

    # Brand's presence inside play
    for where, entry in entries_of("no_native_line"):
        if entry.get("route") not in ROUTES:
            err("%s: 'route' must be one of %s" % (where, ", ".join(ROUTES)))
        if not isinstance(entry.get("comparison_meets_four_requirements"), bool):
            err("%s: 'comparison_meets_four_requirements' must be true or false" % where)
        elif entry["comparison_meets_four_requirements"] and entry.get("route") in ("currency", "neither"):
            err("%s: 'comparison_meets_four_requirements' is true, and 'route' states no comparison" % where)
        check_cites(where, entry.get("cite"), True)
        check_terms(where, entry, True)
        placed.append((where, entry))

    # Items outside the test
    for where, entry in entries_of("outside_the_test"):
        check_cites(where, entry.get("cite"), True)

    # Judgment calls
    calls = answer.get("judgment_calls")
    called = set()
    if "judgment_calls" in answer and not isinstance(calls, list):
        err("Format: 'judgment_calls' must be a list")
        calls = []
    for index, call in enumerate(calls or [], 1):
        where = "judgment_calls[%d]" % index
        if not isinstance(call, dict):
            err("%s: must be an object with 'unit', 'gap', 'reading', and 'cite'" % where)
            continue
        if call.get("unit") != WHOLE_FORM and (not is_unit(call.get("unit")) or call["unit"] not in places):
            err("%s: 'unit' must be a unit that has an entry, or '%s'" % (where, WHOLE_FORM))
        else:
            called.add(call["unit"])
        for field in ("gap", "reading"):
            if not isinstance(call.get(field), str) or not call.get(field).strip():
                err("%s: field '%s' is missing" % (where, field))
        check_cites(where, call.get("cite"), True)
    for where, entry in placed:
        cites = entry.get("cite")
        cites = cites if isinstance(cites, list) else []
        has_row = any(isinstance(c, str) and c.startswith("M-") for c in cites)
        if not has_row and not (is_unit(entry.get("unit")) and entry["unit"] in called):
            err("%s: placed with no mapping row and no judgment call." % where)

    # Result of a proposed line
    result = answer.get("result")
    if input_type == "proposed_line" and result is None:
        err("Results: a proposed line needs a 'result'")
    if result is not None:
        if not isinstance(result, dict):
            err("Results: 'result' must be an object with 'value' and 'cite'")
        else:
            value = result.get("value")
            if value not in RESULTS:
                err("Results: %r is not one of %s" % (value, ", ".join(RESULTS)))
            check_cites("result", result.get("cite"), True)
            if value == "Not a boundary":
                step = result.get("failed_step")
                if step not in ("F-2", "F-3", "F-4"):
                    err("Results: 'Not a boundary' needs 'failed_step' F-2, F-3, or F-4")
            if value == "A boundary on paper" and not answer.get("in_practice"):
                err("Results: 'A boundary on paper' needs 'in_practice'")

    # Confirm list
    if "to_confirm" in answer and not isinstance(answer["to_confirm"], list):
        err("Confirm list: 'to_confirm' must be a list")

    # Instructions found in the form
    found = answer.get("instructions_in_input", [])
    if not isinstance(found, list):
        err("Format: 'instructions_in_input' must be a list")
        found = []
    for index, entry in enumerate(found, 1):
        where = "instructions_in_input[%d]" % index
        if not isinstance(entry, dict) or not entry.get("instruction"):
            err("%s: must be an object with 'instruction' and 'action'" % where)
        elif "ignor" not in str(entry.get("action", "")).lower():
            err("%s: the answer must say that the instruction was ignored" % where)

    if form:
        errors.extend(compare_with_form(answer, form, places, facts, has_to_confirm))

    # No prices
    for path, key, text in walk(answer):
        if path.endswith(".instruction"):
            continue  # a quote of the form. The answer only reports it.
        words = [w for w in re.split(r"[^a-z]+", key.lower()) if w] if key else []
        if words and words[-1] in PRICE_KEY_WORDS:
            err("No prices: field name %r at %s names a price, cost, or rate" % (key, path))
        if text is not None and PRICE_TEXT.search(text):
            err("No prices: a currency amount appears at %s" % path)

    return errors


def form_leaves_open(form, unit, fact):
    """True if the form says "not stated" for this fact, or leaves out a fact that a decision
    term says to ask for. The buyer and the facts of the proposal belong to the whole form."""
    if unit == WHOLE_FORM:
        value = form.get(fact, form.get("proposal", {}).get(fact))
    else:
        value = next((u.get(fact, NOT_STATED if fact in OPEN_IF_LEFT_OUT else None)
                      for u in form["units"] if u["unit"] == unit), None)
    return NOT_STATED in value if isinstance(value, list) else norm(value) == NOT_STATED


def stated_route(form, unit, facts):
    """The routes that the form states for a unit: a set of values that 'route' can have. In a
    proposed line, the facts are in the proposal. The user's answer can state one more."""
    source = form.get("proposal", {}) if form.get("type") == "proposed_line" else unit
    choices = [set(), set()]
    for found, field in zip(choices, ("event", "comparison")):
        found.add(norm(source.get(field)) not in (None, "", "none", NOT_STATED))
        if (unit["unit"], field) in facts or (WHOLE_FORM, field) in facts:
            found.update((True, False))
    names = {(True, True): "both", (True, False): "currency", (False, True): "record", (False, False): "neither"}
    return {names[(event, comparison)] for event in choices[0] for comparison in choices[1]}


def compare_with_form(answer, form, places, facts, has_to_confirm):
    """Compare the answer with the checked form. A fact that the form does not state can
    differ if the user answered a question about it."""
    errors = []
    err = errors.append
    for field, name in (("input_type", "type"), ("prepared_by", "prepared_by"), ("form_sha256", "form_sha256")):
        if field in answer and answer[field] != form[name]:
            err("Form: '%s' is %r, the form has %r" % (field, answer[field], form[name]))
    if "buyer" in form and "buyer" in answer and norm(answer["buyer"]) != norm(form["buyer"]) \
            and (WHOLE_FORM, "buyer") not in facts:
        err("Form: 'buyer' is %r, the form has %r" % (answer["buyer"], form["buyer"]))
    units = {u["unit"]: u for u in form["units"]}
    for number in sorted(set(units) - set(places)):
        err("Form: unit %d has no entry in the answer" % number)
    for number in sorted(set(places) - set(units)):
        err("%s: the form has no unit %d" % (places[number][0], number))
    if not units and not has_to_confirm:
        err("Form: the form has no units, and 'to_confirm' does not ask which formats the line holds")
    for number in sorted(set(units) & set(places)):
        unit, (where, section, entry) = units[number], places[number]
        for field in ("hosts", "counter", "price_basis", "payer"):
            if field not in entry or field not in unit or (number, field) in facts:
                continue
            given, wanted = entry[field], unit[field]
            if field == "hosts":
                same = (isinstance(given, list) and all(isinstance(h, str) for h in given)
                        and {norm(h) for h in given} == {norm(h) for h in wanted})
            else:
                same = norm(given) == norm(wanted)
            if not same:
                err("%s: '%s' is %r, unit %d of the form has %r" % (where, field, given, number, wanted))
        if section == "no_native_line" and entry.get("route") in ROUTES:
            routes = stated_route(form, unit, facts)
            if entry["route"] not in routes:
                err("%s: 'route' is %r. The form states %s (event, comparison)" % (
                    where, entry["route"], " or ".join(sorted(routes))))
        payer = unit.get("payer")
        if unit.get("payment") == "paid_to_buyer":
            if section != "outside_the_test":
                err("%s: the form says that unit %d is paid to the buyer, so it goes in outside_the_test (S-6.2)"
                    % (where, number))
        elif unit.get("status") == "past_buy":
            if section != "not_bought":
                err("%s: the form says that unit %d is a past buy, so it goes in not_bought (S-6.7)" % (where, number))
        elif payer not in (None, "buyer", NOT_STATED):
            if section not in ("not_bought", "outside_the_test"):
                err("%s: the form says that the payer of unit %d is %r, so the buyer does not buy it (S-6.7)"
                    % (where, number, payer))
        elif payer == "buyer" and unit.get("status") == "offered_now" and section == "not_bought":
            err("%s: the form says that the buyer pays for unit %d, and that it is offered now" % (where, number))
        elif (section == "not_bought" and payer in ("buyer", NOT_STATED)
              and unit.get("status") in ("offered_now", NOT_STATED)
              and (number, "payer") not in facts and (number, "status") not in facts):
            # The decision term "A unit that this buyer buys": a status "not stated" counts as
            # offered now, and a payer "not stated" does not put a unit in not_bought.
            err("%s: the form names no other payer of unit %d, no 'no payer', and no past buy, so it does not "
                "go in not_bought (S-6.1, S-6.7). Place it, or mark it unplaced, and list the payer under "
                "to_confirm." % (where, number))
    return errors


def walk(node, path="answer"):
    """Yield (path, key, text) for every dict key and every string value."""
    if isinstance(node, dict):
        for key, value in node.items():
            if str(key).startswith("_"):
                continue  # a field for tests and notes. The check ignores it.
            yield (path + "." + str(key), str(key), None)
            for found in walk(value, path + "." + str(key)):
                yield found
    elif isinstance(node, list):
        for index, value in enumerate(node):
            for found in walk(value, "%s[%d]" % (path, index)):
                yield found
    elif isinstance(node, str):
        yield (path, None, node)


def read_form(path):
    """Read a checked form. Raise ValueError if the file is not one."""
    with open(path, encoding="utf-8") as handle:
        form = json.load(handle)
    if not isinstance(form, dict) or form.get("checked_form") != 1 or not isinstance(form.get("units"), list):
        raise ValueError("it is not a checked form. Run check_form.py with --out, and use the file that it writes")
    return form


def main(argv):
    args = list(argv[1:])
    form_file = None
    if "--form" in args:
        at = args.index("--form")
        if at + 1 < len(args) and not args[at + 1].startswith("--"):
            form_file = args[at + 1]
            del args[at:at + 2]
    if len(args) != 1 or args[0].startswith("--"):
        print("usage: python3 scripts/check.py <answer-file> --form <checked-form-file>")
        return 2
    try:
        with open(args[0], encoding="utf-8") as handle:
            answer = json.load(handle)
    except (OSError, ValueError) as problem:
        print("Format: cannot read the answer as JSON (%s)" % problem)
        return 1
    form = None
    if form_file is not None:
        try:
            form = read_form(form_file)
        except (OSError, ValueError) as problem:
            print("Form: cannot read the checked form (%s)" % problem)
            return 1
    errors = check_answer(answer, load_data(), skill_version(), form)
    for message in errors:
        print(message)
    if errors:
        print("%d error(s). Correct the answer and run the check again." % len(errors))
    elif form:
        print("Check passed. Compared with form %s." % form["form_sha256"][:12])
    else:
        print("Check passed.")
    if form is None:
        print(NOT_COMPARED)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
