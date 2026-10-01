"""Distinguish registry fit from the unchanged execution literal envelope."""
import unittest
import theory342_compact as compact
from theory316_services import literal


class ActualLiteralEnvelope(unittest.TestCase):
    def test_default_fit_does_not_claim_every_native_fixture_is_operational(self):
        for mode in compact.MODES:
            literal(compact.fixture(mode))
        maximum = compact.fixture('graded-transfer', axes=(4,4,4),
                                  stages=((1,1,2),(1,1,1),(1,2,1),(2,1,1)))
        self.assertEqual(len(maximum['cochain_b']), 6144)
        with self.assertRaisesRegex(ValueError, 'literal list budget exceeded'):
            literal(maximum)


if __name__ == '__main__':
    unittest.main()
