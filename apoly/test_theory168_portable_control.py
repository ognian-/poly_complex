import unittest
import theory168_portable_control as lane


class PortableControlTests(unittest.TestCase):
    def test_without_atlas_probe(self):
        panel,ledger=lane.build_panel(False);self.assertEqual(panel["failures"],1)  # common driver deliberately skipped
        self.assertEqual(ledger["state_count"],3820);self.assertEqual(ledger["observation_edge_count"],14670)
        self.assertTrue(all(row["unpaid_accesses"]==0 for arm in panel["evaluation"].values() for row in arm["rows"]))
        self.assertEqual(set(panel["comparison"]),set(lane.SELECTORS))


if __name__=="__main__":unittest.main()
