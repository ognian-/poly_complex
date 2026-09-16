#!/usr/bin/env python3
import unittest

from theory164_isotypic import isotypic_kernel_chart, isotypic_kernel_data, s2xs2_data, s3_data
from theory164_isotypic_phase import compute


class IsotypicTests(unittest.TestCase):
    def test_s3(self):
        group, irreps = s3_data()
        data = isotypic_kernel_data((3,), group, irreps)
        self.assertTrue(data["equivariant"])
        self.assertTrue(data["projector_laws"])
        self.assertEqual(data["rows"][0]["standard"]["kernel_dimension"], 4)
        self.assertEqual(data["rows"][1]["sign"]["homology_dimension"], 1)
        self.assertFalse(isotypic_kernel_chart("S3-test", data).boundary_square_failures())

    def test_bicolour(self):
        group, irreps = s2xs2_data()
        data = isotypic_kernel_data((2,2), group, irreps)
        homology = {name: sum(data["rows"][d][name]["homology_dimension"] for d in data["rows"])
                    for name in ("chi00","chi01","chi10","chi11")}
        self.assertEqual(homology, {"chi00":0,"chi01":0,"chi10":0,"chi11":1})
        self.assertFalse(isotypic_kernel_chart("b-test", data).boundary_square_failures())

    def test_panel(self):
        panel = compute()
        self.assertTrue(panel["S3"]["standard_boundary_isomorphism"])
        self.assertTrue(panel["quotient_comparison"]["twelve_eighteen_prime_weighted_separate"])
        self.assertFalse(panel["coefficient_guard"]["modular_semisimplicity_claimed"])


if __name__ == "__main__": unittest.main()
