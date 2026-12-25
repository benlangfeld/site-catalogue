#!/usr/bin/env python3
"""Tests for the committed OpenCaves source and its merge records."""

import os
import sys
import unittest

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)

import src_opencaves  # noqa: E402


class OpenCavesTest(unittest.TestCase):
    def test_committed_rows_keep_source_names_and_provenance(self):
        rows = src_opencaves.load()
        self.assertEqual(len(rows), 11)
        self.assertEqual(rows[1]["name"], "Chac Àaktun Ja")
        self.assertTrue(rows[0]["source_ref"].startswith("https://opencaves.org/"))
        self.assertEqual({row["id"][:10] for row in rows}, {"opencaves_"})

    def test_records_keep_open_cave_details_and_source(self):
        formed, dropped = src_opencaves.records()
        self.assertFalse(dropped)
        record = next(
            item for item in formed
            if item["id"] == "opencaves_mexico_chan_aktun_ha"
        )
        self.assertEqual(record["source"], "opencaves")
        self.assertEqual(
            record["source_ref"],
            "https://opencaves.org/caves/-KPZkVG2jMULZ3flAnne",
        )
        self.assertEqual(record["types"], ["cenote", "cave"])
        self.assertEqual(record["entry_type"], "shore")
        self.assertEqual(record["country_hint"], "MX")
        self.assertEqual(record["difficulty"], "technical")

    def test_invalid_prefix_is_rejected(self):
        rows = src_opencaves.load()
        rows[0] = dict(rows[0], id="curated_mexico_caracol")
        with self.assertRaisesRegex(ValueError, "opencaves_"):
            src_opencaves.load(_write_rows(rows))


def _write_rows(rows):
    import json
    import tempfile
    from pathlib import Path

    file = tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False)
    json.dump(rows, file)
    file.close()
    return Path(file.name)


if __name__ == "__main__":
    unittest.main()
