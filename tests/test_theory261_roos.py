"""Independent finite replay and hostile tests for the corrected Roos maps."""
from copy import deepcopy
from pathlib import Path
import random
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))

from theory261_roos import construct, identity_payload


INTERVAL_LOOP = {"vertices": 2, "edges": [[0, 1], [0, 0]]}
MIXING = {"degree0": [[0, 1], [-1, 2]], "degree1": [[1, 1], [0, 1]]}


def dot(matrix, vector):
    return [sum(x*y for x, y in zip(row, vector)) for row in matrix]


def plus(a, b):
    return [x+y for x, y in zip(a, b)]


def minus(a, b):
    return [x-y for x, y in zip(a, b)]


def multiply(a, b, output_columns=None):
    """Independent ordinary integer multiplication, including empty matrices."""
    cols = len(b[0]) if b else output_columns
    return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(cols)] for i in range(len(a))]


def add_matrix(a, b):
    return [plus(x, y) for x, y in zip(a, b)]


def neg_matrix(a):
    return [[-x for x in row] for row in a]


def split(prefix=3, bond=None):
    return construct("graph_roos_split", {"coefficient": "Z",
                     "graphs": [deepcopy(INTERVAL_LOOP) for _ in range(prefix)],
                     "bonds": [deepcopy(MIXING if bond is None else bond) for _ in range(prefix-1)]})


def perturbed_identity(tower, homotopies):
    """Build u=id+d*a+a*d and h=a_n*f-g*a_(n+1) without receiver arithmetic."""
    payload = identity_payload(tower)
    for n, (stage, a) in enumerate(zip(tower["stages"], homotopies)):
        d = stage["differential"]
        payload["maps"][n]["degree0"] = add_matrix(payload["maps"][n]["degree0"], multiply(a, d))
        payload["maps"][n]["degree1"] = add_matrix(payload["maps"][n]["degree1"], multiply(d, a))
    payload["homotopies"] = [add_matrix(multiply(homotopies[n], f["degree1"]),
                                        neg_matrix(multiply(f["degree0"], homotopies[n+1])))
                              for n, f in enumerate(tower["bonds"])]
    return payload


class RoosTests(unittest.TestCase):
    def assert_sdr_by_vectors(self, out):
        """Replay on every basis vector, without any receiver matrix operations."""
        self.assertEqual(out["status"], "constructed")
        sr, tr = out["source_roos"]["ranks"], out["target_roos"]["ranks"]
        sd, td = out["source_roos"]["differentials"], out["target_roos"]["differentials"]
        inc, proj, hom = out["inclusion"], out["projection"], out["homotopy"]
        for q in range(3):
            for j in range(tr[q]):
                v = [int(i == j) for i in range(tr[q])]
                self.assertEqual(dot(proj[q], dot(inc[q], v)), v)
                if q < 2:
                    self.assertEqual(dot(sd[q], dot(inc[q], v)), dot(inc[q+1], dot(td[q], v)))
            for j in range(sr[q]):
                v = [int(i == j) for i in range(sr[q])]
                left = minus(v, dot(inc[q], dot(proj[q], v)))
                right = [0]*sr[q]
                if q > 0:
                    right = plus(right, dot(sd[q-1], dot(hom[q-1], v)))
                if q < 2:
                    right = plus(right, dot(hom[q], dot(sd[q], v)))
                    self.assertEqual(dot(td[q], dot(proj[q], v)), dot(proj[q+1], dot(sd[q], v)))
                self.assertEqual(left, right)

    def test_both_uncorrected_maps_fail_but_corrected_sdr_replays(self):
        out = split()
        self.assertFalse(out["uncorrected_maps"]["inclusion"]["chain_map"])
        self.assertFalse(out["uncorrected_maps"]["projection"]["chain_map"])
        self.assert_sdr_by_vectors(out)
        self.assertFalse(out["countable_extension_certified"])
        self.assertFalse(out["ordinary_inverse_limit_comparison_claim"])

    def test_explicit_omission_hostile_on_one_h1_class(self):
        out = split(2)
        self.assertEqual(out["inclusion_payload"]["homotopies"], [[[0], [-1]]])
        self.assertEqual(out["projection_payload"]["homotopies"], [[[1, 0]]])
        # In the adapted (root value, endpoint difference) coordinates,
        # d(a,t)=(t,0), F0(a,t)=(a+t,t), F1(x,y)=(x+y,y).
        # A loop cocycle at stage 1 contributes an unwanted -1 tree edge
        # at stage 0 under the uncorrected inclusion. The -s*F*i correction
        # contributes the opposite differential.
        self.assertTrue(any(x for row in out["uncorrected_maps"]["inclusion"]["defects"][1] for x in row))

    def test_old_ordinary_limit_hostile_has_corrected_derived_prefix(self):
        old_bond = {"degree0": [[1, 0], [-2, 3]], "degree1": [[3, 1], [0, 1]]}
        out = split(4, old_bond)
        self.assert_sdr_by_vectors(out)
        self.assertFalse(out["ordinary_inverse_limit_comparison_claim"])

    def test_one_stage_reduces_to_ordinary_graph_sdr(self):
        out = split(1)
        self.assertEqual(out["source_roos"]["ranks"], [2, 2, 0])
        self.assertEqual(out["inclusion_payload"]["homotopies"], [])
        self.assert_sdr_by_vectors(out)

    def test_zero_graphs_and_zero_width_matrices(self):
        out = construct("graph_roos_split", {"coefficient": "Z", "graphs": [
            {"vertices": 0, "edges": []}, {"vertices": 0, "edges": []}],
            "bonds": [{"degree0": [], "degree1": []}]})
        self.assert_sdr_by_vectors(out)
        self.assertEqual(out["source_roos"]["ranks"], [0, 0, 0])

    def test_graph_changing_tower(self):
        out = construct("graph_roos_split", {"coefficient": "Z",
            "graphs": [{"vertices": 2, "edges": [[0, 1]]}, {"vertices": 1, "edges": []}],
            "bonds": [{"degree0": [[1], [1]], "degree1": [[]]}]})
        self.assert_sdr_by_vectors(out)
        self.assertEqual(out["target_roos"]["ranks"], [2, 1, 0])

    def test_strict_compatible_case_corrections_zero(self):
        out = split(3, {"degree0": [[1, 0], [0, 1]], "degree1": [[1, 0], [0, 1]]})
        self.assert_sdr_by_vectors(out)
        self.assertTrue(out["uncorrected_maps"]["inclusion"]["chain_map"])
        self.assertTrue(out["uncorrected_maps"]["projection"]["chain_map"])
        self.assertTrue(all(x == 0 for h in out["inclusion_payload"]["homotopies"] for row in h for x in row))

    def test_independently_generated_integral_bond_family(self):
        rng = random.Random(26131)
        d = [[-1, 1], [0, 0]]
        # F=i*A*p+d*K+K*d is a cochain map for arbitrary integral K.
        for _ in range(16):
            bonds = []
            for _ in range(2):
                a, b = rng.randrange(-3, 4), rng.randrange(-3, 4)
                k = [[rng.randrange(-3, 4) for _ in range(2)] for _ in range(2)]
                f0 = add_matrix([[a, 0], [a, 0]], multiply(k, d))
                f1 = add_matrix([[0, 0], [0, b]], multiply(d, k))
                bonds.append({"degree0": f0, "degree1": f1})
            out = construct("graph_roos_split", {"coefficient": "Z",
                            "graphs": [deepcopy(INTERVAL_LOOP) for _ in range(3)], "bonds": bonds})
            self.assert_sdr_by_vectors(out)

    def test_composition_has_mixed_homotopy_term(self):
        tower = split(3)["projection_payload"]["source"]
        a = perturbed_identity(tower, [[[1, 0], [0, -1]], [[2, 1], [-1, 0]], [[0, 2], [1, 1]]])
        b = perturbed_identity(tower, [[[0, 2], [2, 0]], [[-1, 0], [1, 3]], [[2, 1], [0, -1]]])
        out = construct("homotopy_roos_composition", {"first": a, "second": b})
        self.assertEqual(out["status"], "constructed")
        ar, br = construct("homotopy_roos_map", a), construct("homotopy_roos_map", b)
        for q in range(3):
            self.assertEqual(out["maps"][q], multiply(br["maps"][q], ar["maps"][q]))
        for n in range(2):
            expected = add_matrix(multiply(b["maps"][n]["degree0"], a["homotopies"][n]),
                                  multiply(b["homotopies"][n], a["maps"][n+1]["degree1"]))
            self.assertEqual(out["composite_payload"]["homotopies"][n], expected)

    def test_threefold_composition_is_strictly_associative(self):
        tower = split(2)["projection_payload"]["source"]
        packets = [perturbed_identity(tower, [[[j, 1], [0, j+1]], [[1, -j], [j, 2]]]) for j in range(3)]
        ab = construct("homotopy_roos_composition", {"first": packets[0], "second": packets[1]})["composite_payload"]
        bc = construct("homotopy_roos_composition", {"first": packets[1], "second": packets[2]})["composite_payload"]
        left = construct("homotopy_roos_composition", {"first": ab, "second": packets[2]})
        right = construct("homotopy_roos_composition", {"first": packets[0], "second": bc})
        self.assertEqual(left["composite_payload"], right["composite_payload"])
        self.assertEqual(left["maps"], right["maps"])

    def test_stage_homotopy_with_edge_coherence(self):
        tower = split(3)["projection_payload"]["source"]
        stage_h = [[[1, 2], [-1, 0]], [[0, 1], [1, 3]], [[2, 0], [0, 1]]]
        out = construct("homotopy_roos_coherence", {
            "first": identity_payload(tower), "second": perturbed_identity(tower, stage_h),
            "stage_homotopies": stage_h})
        self.assertEqual(out["status"], "constructed")
        self.assertTrue(out["homotopy_identity_verified"])

    def test_stagewise_homotopy_does_not_erase_edge_coherence(self):
        tower = split(2)["projection_payload"]["source"]
        first = identity_payload(tower)
        second = deepcopy(first)
        # This is closed: d*h=0 and h*d=0, so both edge homotopies are valid.
        second["homotopies"][0] = [[0, 1], [0, 1]]
        self.assertEqual(construct("homotopy_roos_map", second)["status"], "constructed")
        out = construct("homotopy_roos_coherence", {"first": first, "second": second,
                        "stage_homotopies": [[[0, 0], [0, 0]], [[0, 0], [0, 0]]]})
        self.assertEqual(out["status"], "obstructed")
        self.assertEqual(out["obstruction"]["kind"], "edge-coherence-law-fails")

    def test_identity_maps_with_distinct_edge_homotopies_are_distinct_roos_maps(self):
        tower = {"stages": [{"name": str(n), "ranks": [1, 1], "differential": [[0]]} for n in range(3)],
                 "bonds": [{"degree0": [[3]], "degree1": [[1]]} for _ in range(2)]}
        first = identity_payload(tower)
        second = deepcopy(first)
        second["homotopies"] = [[[1]], [[1]]]
        a, b = construct("homotopy_roos_map", first), construct("homotopy_roos_map", second)
        self.assertEqual(a["status"], b["status"])
        self.assertNotEqual(a["maps"][1], b["maps"][1])
        self.assertFalse(b["countable_extension_certified"])

    def test_finite_prefix_coherence_can_fail_to_extend_infinitely(self):
        for stages in range(1, 7):
            tower = {"stages": [{"name": str(n), "ranks": [1, 1], "differential": [[0]]}
                                for n in range(stages)],
                     "bonds": [{"degree0": [[3]], "degree1": [[1]]} for _ in range(stages-1)]}
            first, second = identity_payload(tower), identity_payload(tower)
            second["homotopies"] = [[[1]] for _ in range(stages-1)]
            h = [0]*stages
            for n in range(stages-2, -1, -1):
                h[n] = 1+3*h[n+1]
            self.assertEqual(h[0], (3**(stages-1)-1)//2)
            out = construct("homotopy_roos_coherence", {"first": first, "second": second,
                             "stage_homotopies": [[[a]] for a in h]})
            self.assertEqual(out["status"], "constructed")
            self.assertFalse(out["countable_extension_certified"])

    def test_failed_bond_and_stage_map_return_exact_obstructions(self):
        raw = {"coefficient": "Z", "graphs": [deepcopy(INTERVAL_LOOP)]*2,
               "bonds": [{"degree0": [[1, 0], [0, 1]], "degree1": [[2, 0], [0, 1]]}]}
        out = construct("graph_roos_split", raw)
        self.assertEqual(out["obstruction"]["kind"], "bond-is-not-a-cochain-map")
        tower = split(2)["projection_payload"]["source"]
        payload = identity_payload(tower)
        payload["maps"][0]["degree0"][0][0] += 1
        out = construct("homotopy_roos_map", payload)
        self.assertEqual(out["obstruction"]["kind"], "stage-is-not-a-cochain-map")

    def test_wrong_sign_in_edge_homotopy_is_detected(self):
        payload = split(2)["inclusion_payload"]
        payload["homotopies"] = [neg_matrix(h) for h in payload["homotopies"]]
        out = construct("homotopy_roos_map", payload)
        self.assertEqual(out["status"], "obstructed")
        self.assertEqual(out["obstruction"]["kind"], "bond-homotopy-equation-fails")

    def test_omitted_terminal_equation_is_intentional(self):
        tower = {"stages": [{"name": str(n), "ranks": [1, 0], "differential": []} for n in range(3)],
                 "bonds": [{"degree0": [[2]], "degree1": []} for _ in range(2)]}
        out = construct("homotopy_roos_map", identity_payload(tower))
        self.assertEqual(out["source_roos"]["ranks"], [3, 2, 0])
        self.assertEqual(out["source_roos"]["differentials"][0], [[1, -2, 0], [0, 1, -2]])

    def test_exact_middle_object_names_are_preserved(self):
        tower = split(2)["projection_payload"]["source"]
        first, second = identity_payload(tower), identity_payload(tower)
        second["source"]["stages"][0]["name"] = "a-different-occurrence"
        out = construct("homotopy_roos_composition", {"first": first, "second": second})
        self.assertEqual(out["status"], "rejected")
        self.assertIn("exact supplied middle", out["reason"])

    def test_shape_coefficient_and_mutation_guards(self):
        base = {"coefficient": "Z", "graphs": [deepcopy(INTERVAL_LOOP)]*2, "bonds": [deepcopy(MIXING)]}
        before = deepcopy(base)
        out = construct("graph_roos_split", base)
        self.assertEqual(base, before)
        base["bonds"][0]["degree0"][0][0] = 999
        self.assertEqual(out["projection_payload"]["source"]["bonds"][0]["degree0"][0][0], 0)
        bads = []
        for coefficient in ("Q", "Z/2"):
            bad = deepcopy(before)
            bad["coefficient"] = coefficient
            bads.append(bad)
        for value in (1.0, True, "1"):
            bad = deepcopy(before)
            bad["bonds"][0]["degree0"][0][0] = value
            bads.append(bad)
        bad = deepcopy(before)
        bad["bonds"] = []
        bads.append(bad)
        bad = deepcopy(before)
        bad["graphs"][0]["vertices"] = 33
        bads.append(bad)
        for bad in bads:
            self.assertEqual(construct("graph_roos_split", bad)["status"], "rejected")


if __name__ == "__main__":
    unittest.main()
