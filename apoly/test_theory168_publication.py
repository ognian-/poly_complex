#!/usr/bin/env python3
import unittest

from theory168_publication import hostile_state, grammar_rows, atlas_additions


class Theory168PublicationTests(unittest.TestCase):
    def test_hostile_and_append_payloads(self):
        self.assertEqual(hostile_state()["failures"], 0)
        self.assertEqual(sum(row["lane"] == "theory168-receipt" for row in grammar_rows()), 160)
        additions = atlas_additions()
        self.assertEqual(sum(row["lineage"] == "theory168-work" for row in additions["nodes"]), 160)
        self.assertGreaterEqual(len(additions["residual_signatures"]), 8)


if __name__ == "__main__": unittest.main()
