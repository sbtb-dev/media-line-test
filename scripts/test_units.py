#!/usr/bin/env python3
"""Tests of the unit list checks in build.py. Standard library only. No network."""
import copy
import importlib.util
import json
import os
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("build", os.path.join(HERE, "build.py"))
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)

check = build.load_check_module()
DATA = check.load_data(build.path("data/mapping.yaml"))
UNITS = check.load_data(build.path("data/units.yaml"))
SCHEMA = json.loads(build.read("schema/answer.schema.draft.json"))


class Units(unittest.TestCase):
    def problems(self, change):
        units = copy.deepcopy(UNITS)
        change(units)
        return " | ".join(build.validate_units(units, DATA))

    def test_the_files_agree(self):
        self.assertEqual(build.validate_units(UNITS, DATA), [])
        self.assertEqual(build.validate_schema_ids(UNITS, SCHEMA), [])

    def test_an_unknown_mapping_row(self):
        self.assertIn("M-99", self.problems(lambda u: u["others"][0]["mapping_rows"].append("M-99")))

    def test_an_unknown_row_that_can_carry_any_format(self):
        self.assertIn("M-99", self.problems(lambda u: u.update(any_format_rows=["M-18", "M-99"])))

    def test_a_mapping_row_with_no_format(self):
        self.assertIn("M-04", self.problems(
            lambda u: [e.update(mapping_rows=["M-03"]) for e in u["others"] if e["id"] == "U-03"]))

    def test_a_duplicate_id(self):
        self.assertIn("duplicate ID U-01", self.problems(lambda u: u["others"].append(dict(u["others"][0]))))

    def test_a_label_with_an_unknown_format(self):
        self.assertIn("U-99", self.problems(lambda u: u["rows"][0]["formats"].append("U-99")))

    def test_the_schema_must_list_the_same_ids(self):
        schema = copy.deepcopy(SCHEMA)
        schema["$defs"]["formatId"]["enum"].remove("U-05")
        self.assertIn("formatId", " ".join(build.validate_schema_ids(UNITS, schema)))

    def test_a_cited_unit_id_that_does_not_exist_is_found(self):
        self.assertEqual(build.ID_TOKEN.findall("U-99 and P-01"), ["U-99", "P-01"])


class Lines(unittest.TestCase):
    """The list 'lines' of data/mapping.yaml and the rows must agree."""
    def problems(self, change):
        data = copy.deepcopy(DATA)
        change(data)
        return " | ".join(build.validate_lines(data))

    def row(self, data, ident):
        return [r for r in data["rows"] if r["id"] == ident][0]

    def test_the_file_agrees(self):
        self.assertEqual(build.validate_lines(DATA), [])
        self.assertEqual(len(DATA["lines"]), 17)

    def test_a_row_with_a_line_that_is_not_in_the_list(self):
        self.assertIn("row M-04: 'radio'", self.problems(lambda d: self.row(d, "M-04").update(line="Radio")))

    def test_each_part_of_a_choice_must_be_in_the_list(self):
        self.assertIn("row M-19: 'search'", self.problems(lambda d: d["lines"].remove("Search")))

    def test_a_line_that_no_row_has(self):
        self.assertIn("no active row has the line 'radio'", self.problems(lambda d: d["lines"].append("Radio")))

    def test_a_missing_list(self):
        self.assertIn("'lines' is missing", self.problems(lambda d: d.pop("lines")))


if __name__ == "__main__":
    unittest.main()
