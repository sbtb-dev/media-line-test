#!/usr/bin/env python3
"""Run skill/media-line-test/scripts/check.py on every fixture in tests/check_fixtures/.

Pass fixtures must exit 0. Fail fixtures must exit 1 and print the message in their
field "_expect_error". A fixture can set "version" to "@VERSION". The runner then
writes the current version from the VERSION file into a temporary copy. If a fixture
has the field "_input" (a string), the runner writes it to a temporary file and
passes it with --input. The field "_reading" (the rows of a proposed reading) goes
to a second file and is passed with --reading.

A fail fixture whose name starts with "fail_reading_" must print one error only.

A pass fixture with "_reading" must report that the answer was compared with it. A
pass fixture without it must report that the answer was not compared.

A pass fixture with "_input" must report that the split was checked. A pass fixture
without it must report that the split was not checked.
Run: python3 -B tests/run_check_tests.py
Standard library only. No network."""
import glob
import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECK = os.path.join(ROOT, "skill", "media-line-test", "scripts", "check.py")
FIXTURES = os.path.join(ROOT, "tests", "check_fixtures")


def run_fixture(file, version):
    with open(file, encoding="utf-8") as handle:
        answer = json.load(handle)
    if isinstance(answer, dict) and answer.get("version") == "@VERSION":
        answer["version"] = version
    with tempfile.TemporaryDirectory() as folder:
        copy = os.path.join(folder, "answer.json")
        with open(copy, "w", encoding="utf-8") as handle:
            json.dump(answer, handle)
        command = [sys.executable, "-B", CHECK, copy]
        if isinstance(answer, dict) and isinstance(answer.get("_input"), str):
            source = os.path.join(folder, "input.md")
            with open(source, "w", encoding="utf-8", newline="") as handle:
                handle.write(answer["_input"])
            command += ["--input", source]
        if isinstance(answer, dict) and "_reading" in answer:
            reading = os.path.join(folder, "reading.json")
            with open(reading, "w", encoding="utf-8") as handle:
                json.dump(answer["_reading"], handle)
            command += ["--reading", reading]
        result = subprocess.run(command, capture_output=True, text=True)
    return answer, result


def main():
    with open(os.path.join(ROOT, "VERSION"), encoding="utf-8") as handle:
        version = handle.read().strip()
    failures = []
    count = 0
    for kind, expected_code in (("pass", 0), ("fail", 1)):
        for file in sorted(glob.glob(os.path.join(FIXTURES, kind, "*.json"))):
            count += 1
            name = "%s/%s" % (kind, os.path.basename(file))
            answer, result = run_fixture(file, version)
            if result.returncode != expected_code:
                failures.append("%s: exit code %d, expected %d\n%s" % (
                    name, result.returncode, expected_code, result.stdout))
            elif kind == "pass":
                expect = "Split checked against input" if "_input" in answer \
                    else "The split was not checked against the input."
                if expect not in result.stdout:
                    failures.append("%s: expected %r in output:\n%s" % (name, expect, result.stdout))
                compared = "Compared with proposed reading" if "_reading" in answer \
                    else "The answer was not compared with a proposed reading."
                if compared not in result.stdout:
                    failures.append("%s: expected %r in output:\n%s" % (name, compared, result.stdout))
            elif kind == "fail":
                expect = answer.get("_expect_error") if isinstance(answer, dict) else None
                if not expect:
                    failures.append("%s: a fail fixture needs '_expect_error'" % name)
                elif expect not in result.stdout:
                    failures.append("%s: expected message %r not in output:\n%s" % (
                        name, expect, result.stdout))
                elif os.path.basename(file).startswith("fail_reading_") \
                        and "\n1 error(s)." not in result.stdout:
                    failures.append("%s: must fail for its own reason only:\n%s" % (
                        name, result.stdout))
    if count == 0:
        failures.append("no fixtures found in %s" % FIXTURES)
    for failure in failures:
        print("FAIL " + failure)
    print("%d fixture(s), %d failure(s)." % (count, len(failures)))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
