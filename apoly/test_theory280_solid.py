"""Tests for finite Theory280 scalar-algebra companions, not native objects."""

from __future__ import annotations

import tempfile
from pathlib import Path
import unittest

import theory280_solid as author


class Theory280SolidTests(unittest.TestCase):
    def test_resolution_variance(self):
        for n in range(1, 13):
            row = author.resolution_packet(n)
            self.assertTrue(row["inclusion_chain"])
            self.assertTrue(row["dual_reduction_chain"])
            self.assertTrue(row["wrong_variance_rejected"])

    def test_finite_quotient_algebras(self):
        for n in range(1, 7):
            for length in range(1, 9):
                row = author.quotient_packet(n, length)
                for key in ("multiplication_reduces", "associative", "t_truncation_reduces"):
                    self.assertTrue(row[key])

    def test_formal_inverse(self):
        for length in range(1, 13):
            row = author.unit_packet(length)
            self.assertTrue(row["finite_geometric_identity"])
            self.assertEqual(row["symbolic_coefficient_rank"], length)

    def test_order_separator(self):
        lowest = []
        for n in range(1, 13):
            row = author.negative_tail_packet(n)
            self.assertTrue(row["compatible_reduction"])
            self.assertTrue(row["telescoping_identity"])
            lowest.append(row["lowest_nonzero_t_degree"])
            self.assertEqual(row["finite_reciprocal_coefficient_valuations"], list(range(0, -n, -1)))
        self.assertEqual(lowest, list(range(0, -12, -1)))

    def test_jet_algebra_and_filtration(self):
        for r in range(1, 9):
            row = author.jet_packet(r)
            for key, value in row.items():
                if key != "r":
                    self.assertTrue(value, (r, key))

    def test_literal_guards(self):
        for value in (True, False, 1.0, "2", None):
            with self.assertRaises(TypeError):
                author.literal_positive(value)
        for value in (0, -1):
            with self.assertRaises(ValueError):
                author.literal_positive(value)
        with self.assertRaises(ValueError):
            author.truncated_product((), (), 2)
        with self.assertRaises(ValueError):
            author.truncated_product((1,), (1, 2), 2)

    def test_append_only_writer(self):
        with tempfile.TemporaryDirectory(prefix="theory280-solid-test-") as directory:
            path = Path(directory) / "receipt.json"
            author.write_once(path, {"value": 1})
            before = path.read_bytes()
            with self.assertRaises(FileExistsError):
                author.write_once(path, {"value": 2})
            self.assertEqual(before, path.read_bytes())


if __name__ == "__main__":
    unittest.main()
