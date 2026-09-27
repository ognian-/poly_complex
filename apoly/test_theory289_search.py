"""Exact finite companions and independent witness checks, not native H proofs."""
from copy import deepcopy
from fractions import Fraction
import json
from pathlib import Path
import unittest

try:
    from . import theory289_search as sq
except ImportError:
    import theory289_search as sq

ROOT = Path(__file__).resolve().parents[1]
DESIGN = json.loads((ROOT / "theory289-search-design.json").read_text())


def request(name="noncentral-nonsplit-algebra", arm="regular-left"):
    job = next(j for j in DESIGN["jobs"] if j["id"] == name)
    choice = next(a for a in DESIGN["arms"] if a["id"] == arm)
    return sq._request(DESIGN, job, choice)


def receipt(name="noncentral-nonsplit-algebra", arm="regular-left"):
    return sq.check_square_zero_extension(request(name, arm))


def decoded(x):
    return tuple(Fraction(*a) for a in x)


class SquareZeroTests(unittest.TestCase):
    def test_cubic_nonsplit_with_explicit_dual_obstruction(self):
        r = receipt("cubic-algebra-section")
        self.assertEqual(r["algebra_splitting"]["status"], "nonsplit-algebra")
        s = r["algebra_splitting"]
        y, b = decoded(s["dual_obstruction"]), decoded(s["rhs"])
        a = [decoded(row) for row in s["coefficient_matrix"]]
        self.assertTrue(all(sum(y[i] * a[i][j] for i in range(len(y))) == 0 for j in range(s["variables"])))
        self.assertEqual(sum(v * w for v, w in zip(y, b)), 1)
        # Independent multiplication table of Q[t]/t^3, ordered 1,t,t^2.
        t = r["extension_multiplication"]
        for i in range(3):
            for j in range(3):
                self.assertEqual(decoded(t[i][j]), tuple(Fraction(k == i + j and i + j < 3) for k in range(3)))

    def test_noncentral_and_nonsplit_coexist(self):
        r = receipt()
        self.assertTrue(r["noncentral_bimodule"])
        self.assertEqual(r["algebra_splitting"]["status"], "nonsplit-algebra")
        self.assertEqual(r["status"], "nonzero-witness")
        self.assertEqual(r["dimensions"], {"algebra": 3, "ideal": 2, "extension": 5})

    def test_nonzero_coboundary_splits_triangle(self):
        r = receipt("triangle-coboundary")
        s = r["algebra_splitting"]
        self.assertEqual(s["status"], "split-algebra")
        inp = request("triangle-coboundary")["receiver"]
        # Independently supplied h=-g: h(u)=-e0, h(e0)=h(e1)=0.
        h = [Fraction(0)] * 9
        h[6] = Fraction(-1)
        for row, rhs in zip(s["coefficient_matrix"], s["rhs"]):
            self.assertEqual(sum(v * w for v, w in zip(decoded(row), h)), Fraction(*rhs))
        self.assertTrue(any(any(any(Fraction(*x) for x in z) for z in y) for y in inp["cocycle"]))

    def test_algebra_split_not_regular_B_module_split(self):
        for name in ("central-ideal-middle", "noncentral-ideal-middle", "triangle-coboundary"):
            r = receipt(name)
            self.assertEqual(r["algebra_splitting"]["status"], "split-algebra")
            self.assertEqual(r["regular_module_extension"]["status"], "nonsplit-left-and-right-B-modules")

    def test_constituents_erase_ideal_but_not_coordinates(self):
        for j in DESIGN["jobs"][:5]:
            middle, constituents = receipt(j["id"]), receipt(j["id"], "constituents-left")
            self.assertEqual(middle["status"], "nonzero-witness")
            self.assertEqual(constituents["status"], "partial-constituent-observer")
            self.assertFalse(constituents["element_zero"])
            self.assertEqual(constituents["sparse_operator"], [])
            self.assertEqual(middle["element"], constituents["element"])

    def test_both_variances_detect_unit(self):
        for arm in ("regular-left", "regular-right"):
            r = receipt("noncentral-ideal-middle", arm)
            mat = {(i, j): Fraction(*v) for i, j, v in r["sparse_operator"]}
            unit = decoded(r["extension_unit"])
            image = tuple(sum(mat.get((i, j), 0) * unit[j] for j in range(3)) for i in range(3))
            self.assertEqual(image, decoded(r["element"]))
        self.assertNotEqual(receipt("noncentral-ideal-middle")["sparse_operator"], receipt("noncentral-ideal-middle", "regular-right")["sparse_operator"])

    def test_wrong_variance_hard_reject(self):
        with self.assertRaisesRegex(ValueError, "right-variance"):
            receipt("noncentral-ideal-middle", "wrong-right-order")

    def test_nonclosed_normalized_cocycle_not_quotiented(self):
        with self.assertRaisesRegex(ValueError, "cocycle-closure"):
            receipt("noncocycle-rejection")

    def test_mixed_module_law_not_omitted(self):
        with self.assertRaisesRegex(ValueError, "module-mixed"):
            receipt("noncommuting-module-rejection")

    def test_nonassociative_base_not_quotiented(self):
        with self.assertRaisesRegex(ValueError, "base-associativity"):
            receipt("nonassociative-base-rejection")

    def test_wrong_unit_reject(self):
        with self.assertRaisesRegex(ValueError, "base-left-unit"):
            receipt("bad-unit-rejection")

    def test_cocycle_normalization_guard(self):
        p = request("central-ideal-middle")
        p["receiver"]["cocycle"][0][0][0] = [1, 1]
        with self.assertRaisesRegex(ValueError, "cocycle-left-normalization"):
            sq.check_square_zero_extension(p)

    def test_exact_zero_and_nonideal_constituent_detection(self):
        p = request("central-ideal-middle")
        p["element"] = [[0, 1], [0, 1]]
        self.assertEqual(sq.check_square_zero_extension(p)["status"], "exact-zero")
        p["element"] = [[1, 1], [0, 1]]
        p["observer"] = "constituents"
        self.assertEqual(sq.check_square_zero_extension(p)["status"], "nonzero-witness")

    def test_strict_coefficients_scalars_fields_and_shapes(self):
        for pair in ([True, 1], [1.0, 1], [1, 0], [129, 1], [1, 33], [2, 2]):
            p = request(); p["element"][0] = pair
            with self.assertRaises(ValueError): sq.check_square_zero_extension(p)
        for key, value in (("coefficient", "C"), ("side", []), ("observer", True)):
            p = request(); p[key] = value
            with self.assertRaises(ValueError): sq.check_square_zero_extension(p)
        p = request(); p["source_claim"] = "native H ring"
        with self.assertRaises(ValueError): sq.check_square_zero_extension(p)
        p = request(); p["receiver"]["cocycle"].pop()
        with self.assertRaises(ValueError): sq.check_square_zero_extension(p)

    def test_module_unit_and_right_associativity_guards(self):
        p = request("central-ideal-middle")
        p["receiver"]["bimodule"]["left"][0][0][0] = [0, 1]
        with self.assertRaisesRegex(ValueError, "module-left-unit"):
            sq.check_square_zero_extension(p)
        p = request("cubic-algebra-section")
        p["receiver"]["bimodule"]["right"][0][1][0] = [1, 1]
        with self.assertRaisesRegex(ValueError, "module-right-associativity"):
            sq.check_square_zero_extension(p)

    def test_pure_deterministic_and_native_debt(self):
        p = request("noncentral-ideal-middle")
        original = deepcopy(p)
        r = sq.check_square_zero_extension(p)
        self.assertEqual(p, original)
        self.assertEqual(r, sq.check_square_zero_extension(p))
        self.assertIn("native H", r["native_realization_debt"])
        self.assertEqual(r["automatic_promotions"], 0)

    def test_frozen_equal_budget_feedback(self):
        r = sq.run_workload(DESIGN)
        self.assertEqual(r["checker_calls"], 39)
        self.assertEqual([a["checker_calls"] for a in r["arms"]], [9] * 4)
        self.assertEqual(r["arms"][0]["status_counts"], {"nonzero-witness": 5, "rejected-input": 4})
        self.assertEqual(r["arms"][1]["status_counts"], {"partial-constituent-observer": 5, "rejected-input": 4})
        self.assertEqual(r["arms"][2]["status_counts"], r["arms"][0]["status_counts"])
        self.assertEqual(r["arms"][3]["status_counts"], {"rejected-input": 9})
        self.assertEqual([(x["before"]["status"], x["after"]["status"]) for x in r["feedback"]],
                         [("partial-constituent-observer", "nonzero-witness"),
                          ("rejected-input", "nonzero-witness"), ("rejected-input", "rejected-input")])


if __name__ == "__main__":
    unittest.main()
