"""Independent interval, signed-lift, all-route, pentagon and budget attacks.

The separate Theory340 test helpers implement AW/cone/parity and target-grid
lift enumeration independently of production code; they are reused as a
necessary checker dependency, not rerun as an unrelated trust ritual.
"""
from copy import deepcopy
from functools import lru_cache
from itertools import product
import json
import unittest

import theory334_overlap as torus
import theory341_overlap as native
import test_theory340_overlap as independent


def trees(i, j):
    if j == i+1:
        return [{"interval": [i, j], "stage": i}]
    return [{"interval": [i, j], "split": k, "left": left, "right": right}
            for k in range(i+1, j) for left in trees(i, k) for right in trees(k, j)]


def join(left, right):
    return {"interval": [left["interval"][0], right["interval"][1]],
            "split": left["interval"][1], "left": left, "right": right}


def rotations(tree):
    if "stage" in tree:
        return []
    left, right = tree["left"], tree["right"]
    result = []
    if "split" in left:
        result.append(join(left["left"], join(left["right"], right)))
    if "split" in right:
        result.append(join(join(left, right["left"]), right["right"]))
    result += [join(entered, right) for entered in rotations(left)]
    result += [join(left, entered) for entered in rotations(right)]
    return result


def tree_size(tree):
    return 1 if "stage" in tree else 1+tree_size(tree["left"])+tree_size(tree["right"])


def zero(model):
    return {cell: {} for level in torus.cells(model) for cell in level}


@lru_cache(None)
def independent_chart(width=3, height=4, stages=native.DEFAULT_STAGES):
    geometry = native.interval_geometry(width, height, stages)
    cover, n = geometry["covers"], len(stages)
    L = {key: independent.L(g) for key, g in cover.items()}
    weighted, R, J, F = {}, {}, {}, {}
    for length in range(n+1):
        for i in range(n-length+1):
            j = i+length
            terms = [(independent.A(independent.B(L[r, r+1], cover[r+1, j]), cover[i, r]), 1)
                     for r in range(i, j)]
            weighted[i, j] = independent.sum_columns(*terms) if terms else zero(cover[i, j]["target"])
            R[i, j] = independent.sum_columns((L[i, j], 1), (weighted[i, j], -1))
            values = []
            for k in range(i+1, j):
                pair_R = independent.sum_columns((L[i, j], 1), (independent.A(L[k, j], cover[i, k]), -1),
                                                   (independent.B(L[i, k], cover[k, j]), -1))
                J[i, k, j] = {cell: independent.cone(column, cell[0], 0) if len(cell) == 3 else {}
                             for cell, column in pair_R.items()}
                assert independent.hom_boundary(J[i, k, j], 2) == pair_R
                values.append(independent.sum_columns((J[i, k, j], 1),
                               (independent.A(F[k, j], cover[i, k]), 1),
                               (independent.B(F[i, k], cover[k, j]), 1)))
            F[i, j] = values[0] if values else zero(cover[i, j]["target"])
            assert all(value == F[i, j] for value in values)
            assert independent.hom_boundary(F[i, j], 2) == R[i, j]
    return {"geometry": geometry, "L": L, "R": R, "J": J, "F": F}


def reconstruct(tree, chart):
    i, j = tree["interval"]
    if j == i+1:
        return zero(chart["geometry"]["models"][i])
    k = tree["split"]
    cover = chart["geometry"]["covers"]
    return independent.sum_columns((chart["J"][i, k, j], 1),
           (independent.A(reconstruct(tree["right"], chart), cover[i, k]), 1),
           (independent.B(reconstruct(tree["left"], chart), cover[k, j]), 1))


class NativeCoverProofChart(unittest.TestCase):
    def test_independent_integer_lifts_on_every_interval_and_signed_composition(self):
        geometry = native.interval_geometry()
        for key, cover in geometry["covers"].items():
            for degree, level in enumerate(torus.cells(cover["target"])):
                indices = {cell: i for i, cell in enumerate(torus.cells(cover["source"])[degree])}
                expected = [sorted([indices[cell], coefficient] for cell, coefficient in independent.actual_lifts(cover, tau))
                            for tau in level]
                self.assertEqual(expected, cover["transfer_columns"][degree], key)
        self.assertEqual(len(geometry["covers"]), 15)
        self.assertEqual(geometry["dimensions"], [(3, 4), (6, 4), (6, 8), (12, 8), (12, 16)])

    def test_full_independent_AW_chart_and_each_binary_split_recurrence(self):
        check = independent_chart()
        actual = native.native_chart(check["geometry"])
        self.assertEqual(actual["L"], check["L"])
        self.assertEqual(actual["primary_residual"], check["R"])
        self.assertEqual(actual["secondary"], check["F"])
        splits = 0
        for (i, j), records in actual["splits"].items():
            for record in records:
                splits += 1
                self.assertEqual(record["J"], check["J"][i, record["split"], j])
                self.assertEqual(record["value"], check["F"][i, j])
                self.assertEqual(independent.hom_boundary(record["value"], 2), check["R"][i, j])
        self.assertEqual(splits, 10)

    def test_complete_forest_recovers_exactly_all_five_distinct_default_routes(self):
        forest = native.proof_forest(4)
        obtained = native.enumerate_routes(forest, 5)
        expected = trees(0, 4)
        self.assertEqual(obtained, expected)
        self.assertEqual(len({json.dumps(tree, sort_keys=True) for tree in obtained}), 5)
        check = independent_chart()
        actual = native.native_chart(check["geometry"])
        for tree in expected:
            rebuilt = reconstruct(tree, check)
            self.assertEqual(rebuilt, check["F"][0, 4])
            self.assertEqual(rebuilt, native.evaluate_route(tree, actual))

    def test_pentagon_is_five_actual_binary_rotations_with_correct_outer_actions(self):
        check = independent_chart()
        chart = native.native_chart(check["geometry"])
        pentagon = native.pentagon(chart)
        routes = [receipt["tree"] for receipt in pentagon["routes"]]
        self.assertEqual({json.dumps(t, sort_keys=True) for t in routes},
                         {json.dumps(t, sort_keys=True) for t in trees(0, 4)})
        self.assertEqual(len(pentagon["rotation_edges"]), 5)
        for index, tree in enumerate(routes):
            self.assertIn(routes[(index+1) % 5], rotations(tree))
        cover = check["geometry"]["covers"]
        for receipt in pentagon["rotation_edges"]:
            (i, a), (_, b), (_, j) = receipt["three_segments"]
            local = independent.sum_columns((check["J"][i, a, j], 1),
                    (independent.A(check["J"][a, b, j], cover[i, a]), 1),
                    (check["J"][i, b, j], -1),
                    (independent.B(check["J"][i, a, b], cover[b, j]), -1))
            outer = independent.A(independent.B(local, cover[j, 4]), cover[0, i])
            self.assertFalse(any(outer.values()))
            self.assertEqual(receipt["outer_A"], [0, i])
            self.assertEqual(receipt["outer_B"], [j, 4])

    def test_primary_residual_is_retained_after_folding_equal_routes(self):
        check = independent_chart()
        F, R = check["F"][0, 4], check["R"][0, 4]
        self.assertTrue(any(R.values()))
        self.assertEqual(independent.hom_boundary(F, 2), R)
        self.assertNotEqual(independent.hom_boundary(F, 2), zero(check["geometry"]["models"][0]))
        result = native.analyze(native.fixture("fold-reconstruction"))["analysis"]["result"]
        self.assertFalse(result["primary_residual"]["primary_strict"])
        self.assertTrue(any(result["primary_residual"]["values"]))
        self.assertEqual(len(result["route_reconstruction"]["routes"]), 5)
        self.assertEqual(len({r["secondary_sha256"] for r in result["route_reconstruction"]["routes"]}), 1)

    def test_wrong_outer_B_and_missing_outer_A_do_not_reconstruct_native_receiver(self):
        check = independent_chart()
        cover, k = check["geometry"]["covers"], 2
        self.assertTrue(any(check["F"][0, k].values()))
        right_action = independent.B(check["F"][0, k], cover[k, 4])
        wrong_B = independent.B(check["F"][0, k], cover[k, 3])
        self.assertNotEqual(wrong_B, right_action)
        wrong_value = independent.sum_columns((check["J"][0, k, 4], 1),
                      (independent.A(check["F"][k, 4], cover[0, k]), 1), (wrong_B, 1))
        self.assertNotEqual(wrong_value, check["F"][0, 4])
        self.assertNotEqual(independent.hom_boundary(wrong_value, 2), check["R"][0, 4])
        # Omitting A does not even give the same left carrier.  It cannot be
        # repaired by identifying raw vertex indices from different meshes.
        self.assertNotEqual(check["F"][k, 4], independent.A(check["F"][k, 4], cover[0, k]))

    def test_actual_common_full_lift_support_not_global_higher_coherence(self):
        check = independent_chart()
        for (i, j), F in check["F"].items():
            direct = check["geometry"]["covers"][i, j]
            for tau, column in F.items():
                lifts = {sigma for sigma, _ in independent.actual_lifts(direct, tau)}
                for left, right in column:
                    self.assertEqual(len(tau), 3)
                    self.assertEqual(left, tau)
                    self.assertIn(right, lifts)
        result = native.analyze(native.fixture())["analysis"]["result"]
        self.assertFalse(result["arbitrary_cover_or_higher_dimensional_coherence"])
        self.assertFalse(result["standing_hard_gate_discharged"])

    def test_counts_identity_stages_and_exponential_AST_cost_not_quadratic_runtime(self):
        for n, count in ((1, 1), (2, 1), (3, 2), (4, 5), (5, 14), (6, 42)):
            packet = native.fixture(stages=[(1, 1)]*n)
            result = native.analyze(packet)["analysis"]["result"]
            complexity = result["complexity"]
            self.assertEqual(complexity["interval_objects_including_identities"], (n+1)*(n+2)//2)
            self.assertEqual(complexity["binary_split_comparisons"], sum((n-length+1)*(length-1) for length in range(2, n+1)))
            self.assertEqual(result["route_reconstruction"]["total_routes"], count)
            self.assertEqual(sum(tree_size(r["tree"]) for r in result["route_reconstruction"]["routes"]), (2*n-1)*count)
            self.assertFalse(complexity["quadratic_total_runtime_claimed"])
            self.assertEqual(result["primary_residual"]["signed_entries"], 0)
            self.assertEqual(result["secondary"]["signed_entries"], 0)
        # Identity stages preserve their positions and all proof routes.
        mixed = [(1, 1), (2, 1), (1, 1), (1, 2), (1, 1)]
        result = native.analyze(native.fixture(stages=mixed))["analysis"]["result"]
        self.assertEqual(result["stage_count"], 5)
        self.assertEqual(result["route_reconstruction"]["total_routes"], 14)

    def test_zero_budget_retains_complete_forest_but_requested_expansion_rejects(self):
        packet = native.fixture()
        packet["materialization_budget"] = 0
        result = native.analyze(packet)["analysis"]["result"]
        self.assertEqual(result["route_reconstruction"]["materialized_routes"], 0)
        self.assertEqual(result["proof_forest"], native.proof_forest(4))
        self.assertEqual(len(native.enumerate_routes(result["proof_forest"], 5)), 5)
        for mode in ("pentagon", "fold-reconstruction"):
            packet = native.fixture(mode)
            packet["materialization_budget"] = 4
            with self.assertRaises(ValueError):
                native.analyze(packet)

    def test_all_nine_cochain_degrees_and_nonstrict_primary_pairing_signs(self):
        check = independent_chart()
        base, source = check["geometry"]["models"][0], check["geometry"]["models"][-1]
        for p, q in product(range(3), repeat=2):
            packet = native.fixture()
            packet["p"], packet["q"] = p, q
            a = packet["cochain_a"] = [i % 7-3 for i in range(len(torus.cells(base)[p]))]
            b = packet["cochain_b"] = [i % 9-4 for i in range(len(torus.cells(source)[q]))]
            result = native.analyze(packet)["analysis"]["result"]
            S = independent.pair(check["F"][0, 4], base, p, a, q, b, source, 2)
            E = independent.pair(check["R"][0, 4], base, p, a, q, b, source, 1)
            self.assertEqual(result["secondary"]["values"], S)
            self.assertEqual(result["primary_residual"]["values"], E)
            first = independent.pair(check["F"][0, 4], base, p+1, independent.coboundary(base, p, a), q, b, source, 2)
            second = independent.pair(check["F"][0, 4], base, p, a, q+1, independent.coboundary(source, q, b), source, 2)
            dS = independent.coboundary(base, p+q-2, S) if p+q-2 in (0, 1, 2) else [0]*len(E)
            self.assertEqual([u+(-1)**p*v-w for u, v, w in zip(first, second, dS)], E)

    def test_literal_malformed_cells_deleted_route_false_complexity_and_bool_guards(self):
        for field, value in (("p", True), ("q", 2.0), ("coefficient", "Q"), ("automatic_promotions", 1),
                             ("complexity_rule", "quadratic-total-runtime"), ("recurrence_rule", "erase-primary-R"),
                             ("materialization_budget", True), ("all_global_coherence", 1)):
            packet = native.fixture()
            packet[field] = value
            with self.assertRaises(ValueError):
                native.analyze(packet)
        for mutate in (lambda p: p["carrier_models"][2]["triangles"][0].__setitem__("orientation", -1),
                       lambda p: p["carrier_models"][3]["edges"][0]["winding"].__setitem__(0, 7),
                       lambda p: p["proof_forest"]["nodes"][-1]["splits"].pop(),
                       lambda p: p["proof_forest"].__setitem__("route_count", 4),
                       lambda p: p["cochain_a"].__setitem__(0, 65)):
            packet = native.fixture()
            mutate(packet)
            with self.assertRaises(ValueError):
                native.analyze(packet)
        for stages in ([], [(True, 1)], [(2, 1)]*5, [(1, 1)]*7, [(0, 1)], [(1.0, 1)]):
            with self.assertRaises(ValueError):
                native.fixture(stages=stages)
        with self.assertRaises(ValueError):
            native.fixture("pentagon", stages=[(1, 1)]*3)
        malformed = trees(0, 4)[0]
        malformed["left"] = []
        with self.assertRaises(ValueError):
            native.evaluate_route(malformed, native.native_chart(independent_chart()["geometry"]))

    def test_JSON_aliases_literal_modes_reconstruction_and_compact_certificate(self):
        for mode in native.MODES:
            packet = native.fixture(mode)
            before = deepcopy(packet)
            result = native.receive_packet(json.loads(json.dumps(packet)))
            result["analysis"]["input"]["carrier_models"][0]["vertices_grid"][0][0] += 1
            result["analysis"]["result"]["proof_forest"]["nodes"][-1]["splits"].pop()
            self.assertEqual(packet, before)
            self.assertEqual(native.fixture(mode), before)
        certificate = native.certificate()
        self.assertEqual(set(certificate["mode_summaries"]), set(native.MODES))
        self.assertEqual(certificate["automatic_promotions"], 0)
        self.assertLess(len(json.dumps(certificate)), 95000)


if __name__ == "__main__":
    unittest.main()
