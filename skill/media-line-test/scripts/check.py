#!/usr/bin/env python3
"""Check one answer from the Media Line Test skill.

Usage: python3 scripts/check.py <answer-file> --input <input-file>

The input file holds the text that the user submitted, with nothing added or
removed. Without --input, the script skips the checks that need the text, and
says that the split was not checked.

Standard library only. No network. Python 3.9 or later.
Prints one line per error. Exit code 0 if there are none, 1 if there are any.
The check finds format errors. It does not show that an answer is right.

The split checks compare the answer with the input. They do not find the parts.
They do not show that:
- the granularity of the split is right. A merged item passes if its quotes are
  in the text;
- a quote supports the item that it is attached to;
- every part is listed. A sentence is covered when one quote touches it, so a
  part that shares a sentence with another part can be missing;
- the reason of a not_a_part entry is right.
These stay judgment calls for a reader.

A field whose name starts with "_" is ignored.
"""
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.dirname(HERE)
DATA_FILE = os.path.join(SKILL_DIR, "data", "mapping.yaml")
SKILL_FILE = os.path.join(SKILL_DIR, "SKILL.md")

INPUT_TYPES = ("offer", "proposed_line")
RESULTS = ("Placed", "Not a boundary", "A boundary on paper")
ROUTES = ("currency", "record", "neither")

# The terms that decide a result. An entry that cites one of these IDs, or that is
# placed in performance, must say who the hosts are, who counts, and what the price
# counts. See reading note N-10.
HOST_CITES = {"N-3", "N-5", "N-9", "N-10", "C-3.1", "M-18"}
PRICE_BASIS_CITES = {"N-9", "SR-price-basis"}
NOT_STATED = "not stated"

# The buyer, the parts it does not buy, and the fact round (N-12, S-6.7).
BUYER_SOURCES = ("input", "user", "assumed")
REPORTED_COUNTS = ("yes", "no", "not stated")
FACTS = ("buyer", "payer", "parts", "format", "price_basis", "counter", "host",
         "reward_grantor", "reward_branding", "comparison", "inputs")

# The split: the sections that hold the parts, and the text that is not a part.
SECTIONS = ("items", "no_native_line", "outside_the_test", "not_bought")
NOT_A_PART_REASONS = ("claim", "term", "context", "instruction")
MIN_QUOTE = 4
SENTENCE_SHOWN = 120
NOT_CHECKED = "The split was not checked against the input."


def norm(text):
    """Names are compared exactly, after trimming spaces and ignoring case."""
    return str(text).strip().lower()


# Markdown markers at the start of a line: quote, heading, bullet, or number.
LINE_MARKERS = re.compile(r"^\s*(?:(?:>|(?:#{1,6}|[-*+•]|\d{1,3}[.)])(?=\s|$))\s*)*")
STRAIGHT_QUOTES = str.maketrans("\u2018\u2019\u201a\u201b\u201c\u201d\u201e\u201f", "''''\"\"\"\"")


def norm_text(text):
    """The input and each quote are compared after the same changes: markdown
    markers at the start of a line are removed, curly quotation marks and
    apostrophes become straight, each run of white space becomes one space, and
    case is ignored."""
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


def split_input(raw):
    """Return the normalised input and the (start, end) of each sentence in it.

    A sentence ends at a blank line, before a list item, and at '.', '?', or '!'
    followed by white space or the end of the text. A heading line is in the text,
    so it can be quoted, but it is not a sentence. A piece with no letter is not
    a sentence."""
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
        ends = [m.end() for m in re.compile(r"[.?!](?=\s|$)").finditer(text, first, last)]
        for end in ends + [last]:
            piece = text[start:end]
            if any(c.isalpha() for c in piece):
                sentences.append((end - len(piece.lstrip()), end))
            start = end
    return text, sentences


def check_split(answer, input_text):
    """The errors of the split. input_text is None when no input file was given.
    For a proposed line, only the sources that are present and the repeated item
    texts are checked."""
    errors = []
    err = errors.append
    offer = answer.get("input_type") == "offer"
    text, sentences = split_input(input_text) if input_text is not None else (None, [])
    covered = []

    def quote_spans(where, name, value):
        """Check one quote. Return where it is in the input, or an empty list."""
        quote = norm_text(value)
        if len(quote) < MIN_QUOTE:
            err("%s: %s is shorter than four characters: %r" % (where, name, value))
            return []
        if text is None:
            return []
        spans = find_quote(text, quote)
        if not spans:
            err("%s: %s is not in the input: %r" % (where, name, value))
        return spans

    entries = []
    for section in SECTIONS:
        values = answer.get(section)
        if isinstance(values, list):
            entries += [("%s[%d]" % (section, index), entry)
                        for index, entry in enumerate(values, 1)]
    if offer and not entries:
        err("Split: an offer has no entry in %s" % ", ".join(SECTIONS))

    seen = {}
    for where, entry in entries:
        if not isinstance(entry, dict):
            continue
        item = entry.get("item")
        if isinstance(item, str) and norm(item):
            if norm(item) in seen:
                err("%s: the same item text is also at %s" % (where, seen[norm(item)]))
            seen.setdefault(norm(item), where)
        if "source" not in entry:
            if offer:
                err("%s: required field 'source' is missing" % where)
            continue
        source = entry["source"]
        if (not isinstance(source, list) or not source
                or not all(isinstance(q, str) for q in source)):
            err("%s: 'source' must be a non-empty list of strings" % where)
            continue
        for quote in source:
            covered += quote_spans(where, "source quote", quote)

    if not offer:
        return errors

    others = answer.get("not_a_part")
    if "not_a_part" not in answer:
        err("Split: required field 'not_a_part' is missing")
        others = []
    elif not isinstance(others, list):
        err("Format: 'not_a_part' must be a list")
        others = []
    for index, entry in enumerate(others, 1):
        where = "not_a_part[%d]" % index
        if not isinstance(entry, dict):
            err("%s: must be an object with 'from' and 'reason'" % where)
            continue
        if entry.get("reason") not in NOT_A_PART_REASONS:
            err("%s: 'reason' must be one of %s" % (where, ", ".join(NOT_A_PART_REASONS)))
        first = entry.get("from")
        if not isinstance(first, str) or not first.strip():
            err("%s: field 'from' is missing" % where)
            continue
        starts = quote_spans(where, "'from'", first)
        if "to" not in entry:
            covered += starts
            continue
        last = entry["to"]
        if not isinstance(last, str) or not last.strip():
            err("%s: 'to' must be a non-empty string" % where)
            continue
        ends = quote_spans(where, "'to'", last)
        if not starts or not ends:
            continue
        # If the quotes occur more than once, the shortest range counts.
        ranges = [(a, d) for a, b in starts for c, d in ends if c >= b]
        if not ranges:
            err("%s: 'to' does not come after 'from' in the input" % where)
            continue
        covered.append(min(ranges, key=lambda r: (r[1] - r[0], r[0])))

    for start, end in sentences:
        if not any(a < end and start < b for a, b in covered):
            err("Coverage: no 'source' or 'not_a_part' covers this sentence of the input: %s"
                % text[start:end][:SENTENCE_SHOWN])
    return errors


def is_input_quote(path, offer):
    """True for a field that quotes the input. A quote can hold a seller's price."""
    if re.match(r"^answer\.(?:%s)\[\d+\]\.source\[\d+\]$" % "|".join(SECTIONS), path):
        return True
    return offer and re.match(r"^answer\.not_a_part\[\d+\]\.(?:from|to)$", path) is not None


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


def check_answer(answer, data, version, input_text=None):
    errors = []
    statuses = id_status(data)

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
        """Hosts, counter, price basis, and exposed population (changes D and E)."""
        cites = entry.get("cite")
        cites = set(cites) if isinstance(cites, list) and all(isinstance(c, str) for c in cites) else set()
        line = entry.get("line") if isinstance(entry.get("line"), str) else ""
        performance = "performance" in line.lower()
        route = entry.get("route")
        need_who = bool(cites & HOST_CITES) or performance or (nnl and route == "currency")
        need_basis = bool(cites & PRICE_BASIS_CITES) or performance
        need_population = nnl and route == "record"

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
            by_host = norm(counter) in host_names
            if performance and by_host:
                err("%s: placed in performance on a count by a host (N-5, N-10)." % where)
            if nnl and route == "currency" and by_host:
                err("%s: currency route on a count by a host (C-3.1, N-10)." % where)
        if performance and isinstance(counter, str) and norm(counter) == NOT_STATED:
            err("%s: placed in performance with no stated counter. "
                "Mark the item unplaced or confirm the counter." % where)

    if not isinstance(answer, dict):
        return ["Format: the answer must be a JSON object"]

    # Format and version
    for field in ("version", "input_type", "items", "to_confirm", "judgment_calls",
                  "clarifications"):
        if field not in answer:
            err("Format: required field '%s' is missing" % field)
    if "version" in answer and answer["version"] != version:
        err("Version: the answer says %r, the skill is %r" % (answer["version"], version))
    input_type = answer.get("input_type")
    if "input_type" in answer and input_type not in INPUT_TYPES:
        err("Input type: %r is not 'offer' or 'proposed_line'" % (input_type,))

    # The buyer and the parts it does not buy (N-12, S-6.7). Required for an offer.
    to_confirm = answer.get("to_confirm")
    has_to_confirm = isinstance(to_confirm, list) and bool(to_confirm)
    if input_type == "offer":
        for field in ("buyer", "buyer_source", "not_bought"):
            if field not in answer:
                err("Buyer: required field '%s' is missing (N-12)" % field)
    buyer = answer.get("buyer")
    if "buyer" in answer and (not isinstance(buyer, str) or not buyer.strip()):
        err("Buyer: 'buyer' must be a non-empty string, or \"not stated\"")
    source = answer.get("buyer_source")
    if "buyer_source" in answer and source not in BUYER_SOURCES:
        err("Buyer: 'buyer_source' must be one of %s" % ", ".join(BUYER_SOURCES))
    if (source == "assumed" or (isinstance(buyer, str) and norm(buyer) == NOT_STATED)) \
            and not has_to_confirm:
        err("Buyer: the buyer is assumed or not stated, and 'to_confirm' is empty (N-12)")
    not_bought = answer.get("not_bought", [])
    if not isinstance(not_bought, list):
        err("Format: 'not_bought' must be a list")
        not_bought = []
    for index, entry in enumerate(not_bought, 1):
        where = "not_bought[%d]" % index
        if not isinstance(entry, dict):
            err("%s: must be an object with 'item', 'payer', "
                "'produces_reported_counts', and 'cite'" % where)
            continue
        for field in ("item", "payer"):
            if not isinstance(entry.get(field), str) or not entry.get(field).strip():
                err("%s: field '%s' is missing" % (where, field))
        if entry.get("produces_reported_counts") not in REPORTED_COUNTS:
            err("%s: 'produces_reported_counts' must be one of %s" % (
                where, ", ".join(REPORTED_COUNTS)))
        check_cites(where, entry.get("cite"), True)
        cites = entry.get("cite")
        if isinstance(cites, list) and "S-6.7" not in cites:
            err("%s: a part not bought must cite S-6.7" % where)

    # Items: placements and unplaced items
    items = answer.get("items")
    if "items" in answer and not isinstance(items, list):
        err("Format: 'items' must be a list")
        items = []
    placed = []  # (where, entry) for each placed item and each no_native_line entry
    for index, item in enumerate(items or [], 1):
        where = "items[%d]" % index
        if not isinstance(item, dict):
            err("%s: must be an object" % where)
            continue
        if not item.get("item"):
            err("%s: field 'item' is missing" % where)
        check_terms(where, item, False)
        if item.get("line") and item.get("unplaced") is not True:
            placed.append((where, item))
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
    for index, entry in enumerate(answer.get("no_native_line", []), 1):
        where = "no_native_line[%d]" % index
        if not isinstance(entry, dict):
            err("%s: must be an object" % where)
            continue
        if entry.get("route") not in ROUTES:
            err("%s: 'route' must be one of %s" % (where, ", ".join(ROUTES)))
        if not isinstance(entry.get("comparison_meets_four_requirements"), bool):
            err("%s: 'comparison_meets_four_requirements' must be true or false" % where)
        check_cites(where, entry.get("cite"), True)
        check_terms(where, entry, True)
        placed.append((where, entry))

    # Judgment calls
    calls = answer.get("judgment_calls")
    called = set()
    if "judgment_calls" in answer and not isinstance(calls, list):
        err("Format: 'judgment_calls' must be a list")
        calls = []
    for index, call in enumerate(calls or [], 1):
        where = "judgment_calls[%d]" % index
        if not isinstance(call, dict):
            err("%s: must be an object with 'item', 'gap', 'reading', and 'cite'" % where)
            continue
        for field in ("item", "gap", "reading"):
            if not isinstance(call.get(field), str) or not call.get(field).strip():
                err("%s: field '%s' is missing" % (where, field))
        if isinstance(call.get("item"), str):
            called.add(norm(call["item"]))
        check_cites(where, call.get("cite"), True)
    for where, entry in placed:
        cites = entry.get("cite")
        cites = cites if isinstance(cites, list) else []
        has_row = any(isinstance(c, str) and c.startswith("M-") for c in cites)
        if not has_row and norm(entry.get("item", "")) not in called:
            err("%s: placed with no mapping row and no judgment call." % where)

    # Items outside the test
    for index, entry in enumerate(answer.get("outside_the_test", []), 1):
        where = "outside_the_test[%d]" % index
        if not isinstance(entry, dict):
            err("%s: must be an object" % where)
            continue
        check_cites(where, entry.get("cite"), True)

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

    # The fact round: every question and answer
    clarifications = answer.get("clarifications")
    if "clarifications" in answer and not isinstance(clarifications, list):
        err("Format: 'clarifications' must be a list")
        clarifications = []
    for index, entry in enumerate(clarifications or [], 1):
        where = "clarifications[%d]" % index
        if not isinstance(entry, dict):
            err("%s: must be an object with 'fact', 'question', 'answer', and 'source'" % where)
            continue
        if entry.get("fact") not in FACTS:
            err("%s: 'fact' must be one of %s" % (where, ", ".join(FACTS)))
        for field in ("question", "answer"):
            if not isinstance(entry.get(field), str) or not entry.get(field).strip():
                err("%s: field '%s' is missing" % (where, field))
        if entry.get("source") != "user":
            err("%s: 'source' must be 'user'" % where)

    # The split, and its source in the input
    errors.extend(check_split(answer, input_text))

    # Confirm list
    if "to_confirm" in answer and not isinstance(answer["to_confirm"], list):
        err("Confirm list: 'to_confirm' must be a list")

    # Instructions found in the input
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

    # No prices
    for path, key, text in walk(answer):
        if path.endswith(".instruction"):
            continue  # a quote of the input. The answer only reports it.
        words = [w for w in re.split(r"[^a-z]+", key.lower()) if w] if key else []
        if words and words[-1] in PRICE_KEY_WORDS:
            err("No prices: field name %r at %s names a price, cost, or rate" % (key, path))
        if text is not None and PRICE_TEXT.search(text) \
                and not is_input_quote(path, input_type == "offer"):
            err("No prices: a currency amount appears at %s" % path)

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


def main(argv):
    args = list(argv[1:])
    input_file = None
    if "--input" in args:
        at = args.index("--input")
        if at + 1 < len(args):
            input_file = args[at + 1]
            del args[at:at + 2]
    if len(args) != 1 or args[0].startswith("--"):
        print("usage: python3 scripts/check.py <answer-file> --input <input-file>")
        return 2
    try:
        with open(args[0], encoding="utf-8") as handle:
            answer = json.load(handle)
    except (OSError, ValueError) as problem:
        print("Format: cannot read the answer as JSON (%s)" % problem)
        return 1
    input_text = digest = None
    if input_file is not None:
        try:
            with open(input_file, "rb") as handle:
                raw = handle.read()
            input_text = raw.decode("utf-8-sig")
        except (OSError, ValueError) as problem:
            print("Input: cannot read the input file as UTF-8 text (%s)" % problem)
            return 1
        digest = hashlib.sha256(raw).hexdigest()[:12]
    errors = check_answer(answer, load_data(), skill_version(), input_text)
    for message in errors:
        print(message)
    if errors:
        print("%d error(s). Correct the answer and run the check again." % len(errors))
    elif digest:
        print("Check passed. Split checked against input %s." % digest)
    else:
        print("Check passed.")
    if input_file is None:
        print(NOT_CHECKED)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
