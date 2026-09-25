"""Independent reconstruction of root-owned incidence and routing mechanisms.

No Theory259 blind deck/key, benchmark packet, or corpus material is imported.
"""
from copy import deepcopy
from itertools import combinations, product
import unittest
from unittest.mock import patch

from theory258_lowering import QuestionLowerer
from theory259_incidence import construct
from theory259_routing import FusedSearch, ReceiverRouter, digest, fuse


def mm(a, b, rows, inner, cols):
    return [[sum(a[i][k]*b[k][j] for k in range(inner)) for j in range(cols)] for i in range(rows)]


def partitions(n):
    if n == 0:
        return [[]]
    return [list(q) for q in product(range(n), repeat=n)
            if q[0] == 0 and all(q[i] <= 1+max(q[:i]) for i in range(1, n))]


class IndependentIncidenceTests(unittest.TestCase):
    def test_huge_invalid_block_label_is_rejected_before_range_allocation(self):
        result = construct("incidence_fold", {"order": [[1]], "partition": [10**100]})
        self.assertEqual(result["status"], "rejected")

    def test_dpo_output_can_be_sum_of_two_bounded_inputs(self):
        empty = {"vertices": 0, "edges": []}
        p = {"interface": empty, "left": empty,
             "right": {"vertices": 128, "edges": [[0, 0]]*512},
             "host": {"vertices": 128, "edges": [[0, 0]]*512},
             "interface_to_left": {"vertices": [], "edges": []},
             "interface_to_right": {"vertices": [], "edges": []},
             "match": {"vertices": [], "edges": []}, "boundary": []}
        result = construct("monic_graph_dpo", p)
        self.assertEqual(result["status"], "constructed")
        self.assertEqual(result["result"]["vertices"], 256)
        self.assertEqual(len(result["result"]["edges"]), 1024)

    def test_all_upper_triangular_four_element_posets_and_partitions(self):
        n = 4
        pairs = list(combinations(range(n), 2))
        count = 0
        for values in product((0, 1), repeat=len(pairs)):
            relation = [[int(i == j) for j in range(n)] for i in range(n)]
            for (i, j), bit in zip(pairs, values):
                relation[i][j] = bit
            if any(relation[i][j] and relation[j][k] and not relation[i][k]
                   for i, j, k in product(range(n), repeat=3)):
                continue
            for partition in partitions(n):
                blocks = [[i for i in range(n) if partition[i] == b] for b in range(max(partition)+1)]
                constant = all(len({sum(relation[x][y] for x in source) for y in target}) == 1
                               for source in blocks for target in blocks)
                result = construct("incidence_fold", {"order": relation, "partition": partition})
                count += 1
                self.assertEqual(result["status"], "constructed" if constant else "obstructed")
                if not constant:
                    obstruction = result["obstruction"]
                    source = blocks[obstruction["source_block"]]
                    self.assertEqual(obstruction["downset_counts"],
                                     [sum(relation[x][y] for x in source) for y in obstruction["targets"]])
                    continue
                k = len(blocks)
                z, inc, b, bi = (result[key] for key in ("zeta", "indicator", "restricted_zeta", "restricted_moebius"))
                self.assertEqual(mm(z, inc, n, n, k), mm(inc, b, n, k, k))
                self.assertEqual(mm(b, bi, k, k, k), [[int(i == j) for j in range(k)] for i in range(k)])
                self.assertEqual(mm(result["moebius"], inc, n, n, k), mm(inc, bi, n, k, k))
        self.assertEqual(count, 600)

    def test_all_two_state_three_label_partial_map_assignments(self):
        maps = list(product((None, 0, 1), repeat=2))
        pair_indices = list(combinations(range(3), 2))
        for actions in product(maps, repeat=3):
            def apply(a, state):
                return None if state is None else actions[a][state]
            commutes = all(apply(b, apply(a, s)) == apply(a, apply(b, s))
                           for a, b in pair_indices for s in range(2))
            p = {"states": 2, "actions": [list(a) for a in actions],
                 "independent": [list(pair) for pair in pair_indices], "max_cells": 32}
            result = construct("partial_trace_chains", p)
            self.assertEqual(result["status"], "constructed" if commutes else "obstructed")
            if not commutes:
                continue
            basis = result["basis"]
            for degree in range(1, len(basis)):
                lower = {(c["state"], tuple(c["labels"])) for c in basis[degree-1]}
                for cell in basis[degree]:
                    labels, state = cell["labels"], cell["state"]
                    for i, a in enumerate(labels):
                        rest = tuple(labels[:i]+labels[i+1:])
                        self.assertIn((state, rest), lower)
                        self.assertIn((actions[a][state], rest), lower)
            ranks, ds = result["chain"]["ranks"], result["chain"]["boundaries"]
            for degree in range(1, len(ds)):
                self.assertEqual(mm(ds[degree-1], ds[degree], ranks[degree-1], ranks[degree], ranks[degree+1]),
                                 [[0]*ranks[degree+1] for _ in range(ranks[degree-1])])

    def test_endpoint_mismatch_and_domain_mismatch_are_distinct(self):
        endpoint = construct("partial_trace_chains", {"states": 2, "actions": [[0, 0], [1, 1]],
                            "independent": [[0, 1]], "max_cells": 32})
        domain = construct("partial_trace_chains", {"states": 2, "actions": [[0, None], [1, None]],
                          "independent": [[0, 1]], "max_cells": 32})
        self.assertEqual(endpoint["obstruction"]["kind"], "endpoint-mismatch")
        self.assertEqual(domain["obstruction"]["kind"], "domain-mismatch")

    def test_dpo_pushout_sets_and_actual_maps_with_relabelled_interface(self):
        p = {"interface": {"vertices": 2, "edges": [[1, 0]]},
             "left": {"vertices": 3, "edges": [[2, 0], [0, 1], [1, 2]]},
             "right": {"vertices": 3, "edges": [[0, 2], [2, 1], [1, 0], [1, 0]]},
             "host": {"vertices": 4, "edges": [[1, 3], [3, 0], [0, 1], [2, 2]]},
             "interface_to_left": {"vertices": [0, 2], "edges": [0]},
             "interface_to_right": {"vertices": [2, 0], "edges": [0]},
             "match": {"vertices": [3, 0, 1], "edges": [0, 1, 2]}, "boundary": [2, 3]}
        result = construct("monic_graph_dpo", p)
        self.assertEqual(result["status"], "constructed")
        # A square of injections is a set pushout when images cover and the
        # image intersection equals exactly the common interface image.
        def pushout(component, left_size, right_size, result_size, kleft, kright, left_map, right_map):
            self.assertEqual({left_map[x] for x in range(left_size)} | {right_map[x] for x in range(right_size)}, set(range(result_size)))
            self.assertEqual(set(left_map) & set(right_map), {left_map[x] for x in kleft})
            self.assertEqual([left_map[x] for x in kleft], [right_map[x] for x in kright])
        for component in ("vertices", "edges"):
            size = lambda graph: graph["vertices"] if component == "vertices" else len(graph["edges"])
            pushout(component, size(p["left"]), size(result["complement"]), size(p["host"]),
                    p["interface_to_left"][component], result["interface_to_complement"][component],
                    p["match"][component], result["complement_to_host"][component])
            pushout(component, size(p["right"]), size(result["complement"]), size(result["result"]),
                    p["interface_to_right"][component], result["interface_to_complement"][component],
                    result["right_to_result"][component], result["complement_to_result"][component])
        for graph, mapping in ((p["right"], result["right_to_result"]),
                               (result["complement"], result["complement_to_result"])):
            for i, (u, v) in enumerate(graph["edges"]):
                self.assertEqual(result["result"]["edges"][mapping["edges"][i]],
                                 [mapping["vertices"][u], mapping["vertices"][v]])
        self.assertEqual(result["result_boundary"], [1, 2])


class LocalParent:
    """No atlas database needed to test wrapper-level packet contracts."""
    def __init__(self):
        self.lowerer = QuestionLowerer()

    def query(self, question, limit):
        arm = {"portfolio": [{"id": "synthetic-record-"+str(i)} for i in range(6)],
               "before_cap": 6, "lost_to_cap": 0}
        return {"metadata": deepcopy(arm), "reviewed_roles": deepcopy(arm),
                "interpretations": self.lowerer.propose(question, limit),
                "global_coverage": {}, "review_registry": {}}


def local_engine():
    engine = FusedSearch.__new__(FusedSearch)
    engine.parent, engine.router = LocalParent(), ReceiverRouter()
    engine.pins = deepcopy(engine.router.pins)
    return engine


class IndependentRoutingTests(unittest.TestCase):
    question = "rational affine linear matrix equation fibre over Q"
    payload = {"source_rank": 1, "target_rank": 1, "matrix": [[2]], "offset": [0], "rhs": [1], "coefficient": "Q"}

    def test_baseline_packet_is_native_at_its_displayed_four_card_cap(self):
        engine = local_engine()
        result = engine.query(self.question)
        engine.parent.lowerer.verify_packet(result["baseline"]["interpretations"])
        self.assertEqual(result["baseline"]["interpretations"]["review_cap"], 4)
        self.assertEqual(len(result["fused"]["portfolio"]), 4)

    def test_actual_constructor_budget_and_excluded_card_boundary(self):
        engine = local_engine()
        result = engine.query(self.question)
        native = next(row["card"] for row in result["fused"]["portfolio"]
                      if row["card"].get("native_kind") == "rational_affine_fibre")
        adjudicated = engine.instantiate_fused(result, native["id"], self.payload,
                         reviewer="independent supplied-data check", evidence="2*x=1 over Q")
        self.assertEqual(adjudicated["adjudication"]["result"]["origin"], ["1/2"])
        self.assertEqual(adjudicated["feedback"]["state"]["budgets"]["manual_review_cards"], 4)
        self.assertEqual(adjudicated["actual_constructor_calls"], 1)
        self.assertFalse(adjudicated["feedback"]["original_question_discharged"])
        self.assertEqual(adjudicated["feedback"]["state"]["guards"], {})
        with self.assertRaises(ValueError):
            engine.instantiate_fused(result, native["id"], self.payload, reviewer="repeat", evidence="forbidden second probe")
        selected_ids = {row["card"]["id"] for row in result["fused"]["portfolio"]}
        outside = next((c for c in result["receiver_plans"]["portfolio"] if c["id"] not in selected_ids), None)
        if outside is not None:
            with self.assertRaises(ValueError):
                engine.instantiate_fused(result, outside["id"], {}, reviewer="outside", evidence="not selected")

    def test_source_pin_output_has_no_mutable_engine_alias(self):
        engine = local_engine()
        result = engine.query(self.question)
        before = deepcopy(engine.pins)
        key = next(iter(result["source_versions"]))
        result["source_versions"][key] = "forged"
        self.assertEqual(engine.pins, before)
        result.pop("digest")
        result["digest"] = digest(result)
        candidate = next(row["card"]["id"] for row in result["fused"]["portfolio"]
                         if row["card"].get("native_kind") == "rational_affine_fibre")
        with self.assertRaises(ValueError):
            engine.instantiate_fused(result, candidate, self.payload, reviewer="forged", evidence="invalid pins")

    def test_unavailable_feedback_cannot_cross_question_boundary(self):
        router = ReceiverRouter()
        packet = router.propose("integer linear matrix equation over Z", 16)
        card = next(c for c in packet["portfolio"] if c["native_kind"] == "integral_affine_lift")
        with patch("theory259_receivers.construct", return_value={"status": "dependency-unavailable"}):
            issued = router.instantiate(packet, card["id"], {}, reviewer="test", evidence="simulated backend outage")
        self.assertEqual(router.feedback(packet, issued)["outcome"], "inconclusive")
        other = router.propose("graph modular homology forest", 16)
        with self.assertRaises(ValueError):
            router.feedback(other, issued)

    def test_rankings_never_call_a_constructor(self):
        engine = local_engine()
        with patch("theory259_receivers.construct", side_effect=AssertionError("ranking invoked a checker")), \
             patch("theory259_incidence.construct", side_effect=AssertionError("ranking invoked a checker")), \
             patch("theory258_constructors.construct", side_effect=AssertionError("ranking invoked a checker")):
            result = engine.query(self.question)
        self.assertEqual(result["ranking_constructor_calls"], 0)
        self.assertEqual(result["automatic_promotions"], 0)

    def test_ambiguous_family_mapping_preserves_record_contact(self):
        plans = {"portfolio": [{"id": "p1", "descriptor_id": "p1", "family": "f1", "atlas_ids": ["record"], "cue_score": 1},
                                {"id": "p2", "descriptor_id": "p2", "family": "f2", "atlas_ids": ["record"], "cue_score": 1}],
                 "alternatives": []}
        result = fuse({"metadata": {"portfolio": [{"id": "record"}]}}, plans)
        self.assertEqual({row["family"] for row in result["portfolio"]}, {"f1", "f2", "record:record"})


if __name__ == "__main__":
    unittest.main()
