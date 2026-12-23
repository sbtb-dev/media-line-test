#!/usr/bin/env python3
"""Run skill/media-line-test/scripts/check.py on every fixture in tests/check_fixtures/.

Pass fixtures must exit 0. Fail fixtures must exit 1 and print the message in their
field "_expect_error". A fixture can set "version" to "@VERSION". The runner then
writes the current version from the VERSION file into a temporary copy.

The field "_form" gives the form of the answer:
- a list: the lines of a plain-text form;
- a string: the path of a form file, from the root of the repository;
- an object: a file that is passed as it is, without the form check.
The runner checks a list or a file with scripts/check_form.py, and passes the checked form
with --form. A fixture can set "form_sha256" to "@FORM" for the hash of that form.

A fail fixture with "_form" must print one error only. A pass fixture with "_form" must
report that the answer was compared with it. One without it must report that it was not.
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
CHECK_FORM = os.path.join(ROOT, "scripts", "check_form.py")
FIXTURES = os.path.join(ROOT, "tests", "check_fixtures")


def checked_form(source, folder):
    """Write the checked form of a fixture. Return its path and its hash."""
    out = os.path.join(folder, "checked.json")
    if isinstance(source, dict):
        with open(out, "w", encoding="utf-8") as handle:
            json.dump(source, handle)
        return out, None
    if isinstance(source, list):
        path = os.path.join(folder, "form.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("\n".join(source) + "\n")
    else:
        path = os.path.join(ROOT, *source.split("/"))
    result = subprocess.run([sys.executable, "-B", CHECK_FORM, path, "--out", out],
                            capture_output=True, text=True)
    if result.returncode != 0:
        raise ValueError("the form of the fixture is bad:\n" + result.stdout + result.stderr)
    with open(out, encoding="utf-8") as handle:
        return out, json.load(handle)["form_sha256"]


def run_fixture(file, version):
    with open(file, encoding="utf-8") as handle:
        answer = json.load(handle)
    if answer.get("version") == "@VERSION":
        answer["version"] = version
    with tempfile.TemporaryDirectory() as folder:
        command = [sys.executable, "-B", CHECK, os.path.join(folder, "answer.json")]
        if "_form" in answer:
            form, sha = checked_form(answer["_form"], folder)
            command += ["--form", form]
            if answer.get("form_sha256") == "@FORM":
                answer["form_sha256"] = sha
        with open(command[3], "w", encoding="utf-8") as handle:
            json.dump(answer, handle)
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
                    name, result.returncode, expected_code, result.stdout + result.stderr))
            elif kind == "pass":
                expect = "Compared with form" if "_form" in answer \
                    else "The answer was not compared with a form."
                if expect not in result.stdout:
                    failures.append("%s: expected %r in output:\n%s" % (name, expect, result.stdout + result.stderr))
            elif kind == "fail":
                expect = answer.get("_expect_error")
                if not expect:
                    failures.append("%s: a fail fixture needs '_expect_error'" % name)
                elif expect not in result.stdout:
                    failures.append("%s: expected message %r not in output:\n%s" % (
                        name, expect, result.stdout + result.stderr))
                elif isinstance(answer.get("_form"), (list, str)) and "\n1 error(s)." not in result.stdout:
                    failures.append("%s: must fail for its own reason only:\n%s" % (name, result.stdout))
    if count == 0:
        failures.append("no fixtures found in %s" % FIXTURES)
    for failure in failures:
        print("FAIL " + failure)
    print("%d fixture(s), %d failure(s)." % (count, len(failures)))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
