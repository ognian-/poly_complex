import unittest

from theory253_source_mechanisms import receipt


class SourceMechanismTests(unittest.TestCase):
    def test_two_distinct_mechanisms_per_paper_and_changed_need(self):
        row = receipt()
        self.assertEqual(row["source_receipt"]["papers"], 2)
        self.assertEqual(row["source_receipt"]["mechanisms"], 4)
        self.assertEqual(row["event_rescan"]["scanned_needs"], 1)
        self.assertEqual(row["event_rescan"]["scanned_mechanisms"], 4)
        self.assertEqual(len(row["event_rescan"]["contacts"]), 1)
        self.assertEqual(row["event_rescan"]["contacts"][0]["kind"], "source-theorem")
        self.assertEqual(row["automatic_promotions"], 0)


if __name__ == "__main__":
    unittest.main()
