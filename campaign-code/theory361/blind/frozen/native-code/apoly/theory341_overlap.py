"""Recoverable finite rectangular-cover proof charts with retained primary debt.

Every interval cover is constructed independently.  The compact forest keeps
every binary split; optional route enumeration has a separate strict budget.
The all-parameter theorem is in theory341-overlap.md, not inferred from counts.
"""
from argparse import ArgumentParser
from copy import deepcopy
from functools import lru_cache
from math import comb
import json

import theory334_overlap as torus
import theory337_overlap as signed
import theory338_overlap as covers
import theory339_overlap as primary
import theory340_overlap as secondary

BASELINE = "949c1e310c211fb4120f48e9f986957bacd9cf43"
FOUNDATION = "09ab15092bd5e9c9113a065f8a4c69dc8ab4f84f"
PROSPECTIVE = "c7541211500596cfca1eb9b73a27578d8de203ce"
BLIND_SHA256 = "76e2661fdcc6c31b07c3353d58eb8da7eac00d851e0cb423ab41934da4b52f81"
SCHEMA = "NativeCoverChartInput"
OUTPUT_INTERFACE = "NativeCoverProofChart"
MODES = ("interval-chart", "pentagon", "fold-reconstruction")
DEFAULT_STAGES = ((2, 1), (1, 2), (2, 1), (1, 2))
digest = signed.digest


def catalan(index):
    if type(index) is not int or index < 0:
        raise ValueError("nonnegative literal Catalan index required")
    return comb(2*index, index)//(index+1)


def _stage_tuple(stages, bounded=False):
    if type(stages) not in (list, tuple) or not stages:
        raise ValueError("nonempty finite literal ordered stage list required")
    values = []
    degree = 1
    for stage in stages:
        if type(stage) not in (list, tuple) or len(stage) != 2 or any(type(v) is not int or v < 1 for v in stage):
            raise ValueError("each stage requires two literal positive sheet integers")
        if bounded and any(v > 2 for v in stage):
            raise ValueError("literal stage axes are one or two")
        values.append(tuple(stage))
        degree *= stage[0]*stage[1]
    if bounded and (len(values) > 6 or degree > 16):
        raise ValueError("literal chain has at most six stages and total sheet degree at most sixteen")
    return tuple(values)


def interval_geometry(width=3, height=4, stages=DEFAULT_STAGES):
    """Unrestricted finite guarded geometry; no widened arbitrary-cover receiver."""
    if any(type(v) is not int or v < 3 for v in (width, height)):
        raise ValueError("actual literal mesh axes at least three required")
    stages = _stage_tuple(stages)
    dimensions = [(width, height)]
    for x, y in stages:
        w, h = dimensions[-1]
        dimensions.append((w*x, h*y))
    n = len(stages)
    intervals = {}
    for length in range(n+1):
        for i in range(n-length+1):
            j = i+length
            wi, hi = dimensions[i]
            wj, hj = dimensions[j]
            intervals[i, j] = covers.rectangular_cover(wi, hi, wj//wi, hj//hi)
    for i in range(n+1):
        for j in range(i+2, n+1):
            for k in range(i+1, j):
                left, right, direct = intervals[i, k], intervals[k, j], intervals[i, j]
                if left["source"] != right["target"] or right["source"] != direct["source"]:
                    raise ArithmeticError("interval cover carriers do not match")
                for degree in range(3):
                    if signed.compose_columns(left["projection_columns"][degree], right["projection_columns"][degree]) != direct["projection_columns"][degree]:
                        raise ArithmeticError("interval signed projection composition failed")
                    if signed.compose_columns(right["transfer_columns"][degree], left["transfer_columns"][degree]) != direct["transfer_columns"][degree]:
                        raise ArithmeticError("interval signed sheet composition failed")
    models = [intervals[i, i]["target"] for i in range(n+1)]
    return {"stage_count": n, "stages": stages, "dimensions": dimensions,
            "covers": intervals, "models": models}


def proof_forest(stage_count):
    """Polynomial DAG with ALL splits, recovering all Catalan proof routes."""
    if type(stage_count) is not int or stage_count < 1:
        raise ValueError("positive finite stage count required")
    nodes = []
    for length in range(1, stage_count+1):
        for i in range(stage_count-length+1):
            j = i+length
            nodes.append({"interval": [i, j], "rule": "atomic-stage" if length == 1 else "all-binary-splits",
                          "route_count": catalan(length-1),
                          "splits": [{"split": k, "left": [i, k], "right": [k, j],
                                      "secondary_pair": [[i, k], [k, j]],
                                      "left_child_action": ["B", k, j], "right_child_action": ["A", i, k]}
                                     for k in range(i+1, j)]})
    return {"schema": "NativeCoverBinaryProofForest-v1", "stage_count": stage_count,
            "root": [0, stage_count], "nodes": nodes, "all_routes_retained": 1,
            "route_count": catalan(stage_count-1)}


def enumerate_routes(forest, budget):
    """Materialize only after complete-forest and exact count/budget checks."""
    n = forest.get("stage_count") if type(forest) is dict else None
    if forest != proof_forest(n):
        raise ValueError("complete canonical proof forest required; no deleted routes")
    torus.integer(budget, 0, 64)
    if forest["route_count"] > budget:
        raise ValueError("Catalan route materialization exceeds the declared budget")
    table = {tuple(node["interval"]): node for node in forest["nodes"]}
    @lru_cache(None)
    def build(i, j):
        if j == i+1:
            return ({"interval": [i, j], "stage": i},)
        return tuple({"interval": [i, j], "split": split["split"], "left": left, "right": right}
                     for split in table[i, j]["splits"]
                     for left in build(*split["left"]) for right in build(*split["right"]))
    return deepcopy(list(build(0, n)))


def _zero(model):
    return {cell: {} for level in torus.cells(model) for cell in level}


def _pair(left, right, direct, left_L, right_L, direct_L):
    R = secondary.combine_columns((direct_L, 1), (secondary.action_left(right_L, left), -1),
                                  (secondary.action_right(left_L, right), -1))
    J = {cell: primary.tensor_cone(column, cell[0], 0) if len(cell) == 3 else {}
         for cell, column in R.items()}
    if any(R[cell] for cell in R if len(cell) < 3):
        raise ArithmeticError("chosen primary edge law failed inside interval chart")
    if secondary.hom_boundary(J, 2) != R or any(secondary.hom_boundary(R, 1).values()):
        raise ArithmeticError("pairwise interval secondary Hom equation failed")
    secondary._carrier_check(R, direct, 1)
    secondary._carrier_check(J, direct, 2)
    return R, J


def native_chart(geometry):
    n, intervals = geometry["stage_count"], geometry["covers"]
    L = {interval: primary.cover_homotopy(cover)["columns"] for interval, cover in intervals.items()}
    weighted, residual, filled, split_records = {}, {}, {}, {}
    for length in range(n+1):
        for i in range(n-length+1):
            j = i+length
            direct = intervals[i, j]
            terms = []
            for r in range(i, j):
                # Include actual identity covers at either endpoint.  A and
                # B commute only because both structural maps have degree0.
                stage = secondary.action_right(L[r, r+1], intervals[r+1, j])
                terms.append((secondary.action_left(stage, intervals[i, r]), 1))
            weighted[i, j] = secondary.combine_columns(*terms) if terms else _zero(direct["target"])
            residual[i, j] = secondary.combine_columns((L[i, j], 1), (weighted[i, j], -1))
            records = []
            for k in range(i+1, j):
                R, J = _pair(intervals[i, k], intervals[k, j], direct, L[i, k], L[k, j], L[i, j])
                value = secondary.combine_columns((J, 1),
                          (secondary.action_left(filled[k, j], intervals[i, k]), 1),
                          (secondary.action_right(filled[i, k], intervals[k, j]), 1))
                if secondary.hom_boundary(value, 2) != residual[i, j]:
                    raise ArithmeticError("split recurrence erased primary residual or outer transport")
                secondary._carrier_check(value, direct, 2)
                if records and value != records[0]["value"]:
                    raise ArithmeticError("different interval splits give different chosen secondary maps")
                records.append({"split": k, "R": R, "J": J, "value": value})
            split_records[i, j] = records
            filled[i, j] = records[0]["value"] if records else _zero(direct["target"])
            if secondary.hom_boundary(filled[i, j], 2) != residual[i, j]:
                raise ArithmeticError("interval fill does not retain its actual primary residual")
    return {"geometry": geometry, "L": L, "weighted": weighted, "primary_residual": residual,
            "secondary": filled, "splits": split_records, "forest": proof_forest(n)}


def evaluate_route(tree, chart):
    """Reconstruct a literal binary route by its actual pairwise/outer actions."""
    if type(tree) is not dict or type(tree.get("interval")) is not list or len(tree["interval"]) != 2:
        raise ValueError("literal full binary interval tree required")
    i, j = tree["interval"]
    n = chart["geometry"]["stage_count"]
    if any(type(v) is not int for v in (i, j)) or not 0 <= i < j <= n:
        raise ValueError("actual nonempty interval required")
    if j == i+1:
        if set(tree) != {"interval", "stage"} or type(tree["stage"]) is not int or tree["stage"] != i:
            raise ValueError("actual atomic stage leaf required")
        return _zero(chart["geometry"]["models"][i])
    k = tree.get("split")
    if set(tree) != {"interval", "split", "left", "right"} or type(k) is not int or not i < k < j:
        raise ValueError("actual interior split and both children required")
    if type(tree["left"]) is not dict or type(tree["right"]) is not dict:
        raise ValueError("both binary route children must be actual interval trees")
    if tree["left"].get("interval") != [i, k] or tree["right"].get("interval") != [k, j]:
        raise ValueError("binary route child intervals do not match its split")
    left, right = evaluate_route(tree["left"], chart), evaluate_route(tree["right"], chart)
    cover = chart["geometry"]["covers"]
    J = next(record["J"] for record in chart["splits"][i, j] if record["split"] == k)
    result = secondary.combine_columns((J, 1), (secondary.action_left(right, cover[i, k]), 1),
                                       (secondary.action_right(left, cover[k, j]), 1))
    if result != chart["secondary"][i, j]:
        raise ArithmeticError("reconstructed route differs from its interval chart")
    return result


def pentagon(chart):
    if chart["geometry"]["stage_count"] != 4:
        raise ValueError("native pentagon requires exactly four stages")
    leaf = lambda i: {"interval": [i, i+1], "stage": i}
    join = lambda left, right: {"interval": [left["interval"][0], right["interval"][1]],
                               "split": left["interval"][1], "left": left, "right": right}
    a, b, c, d = (leaf(i) for i in range(4))
    trees = [join(join(join(a, b), c), d), join(join(a, join(b, c)), d),
             join(a, join(join(b, c), d)), join(a, join(b, join(c, d))), join(join(a, b), join(c, d))]
    routes = [{"route_id": digest(tree), "tree": tree,
               "secondary": primary.map_summary(evaluate_route(tree, chart))} for tree in trees]
    intervals = chart["geometry"]["covers"]
    rotations = []
    for edge, (i, a_cut, b_cut, j) in enumerate(((0, 1, 2, 3), (0, 1, 3, 4),
                                               (1, 2, 3, 4), (0, 1, 2, 4), (0, 2, 3, 4))):
        get_J = lambda x, k, y: next(record["J"] for record in chart["splits"][x, y] if record["split"] == k)
        omega = secondary.combine_columns((get_J(i, a_cut, j), 1),
                 (secondary.action_left(get_J(a_cut, b_cut, j), intervals[i, a_cut]), 1),
                 (get_J(i, b_cut, j), -1),
                 (secondary.action_right(get_J(i, a_cut, b_cut), intervals[b_cut, j]), -1))
        # Whisker a rotation inside the whole four-stage interval, including
        # literal identity outer covers for the root-level rotations.
        outer = secondary.action_left(secondary.action_right(omega, intervals[j, 4]), intervals[0, i])
        if any(outer.values()):
            raise ArithmeticError("native transported pentagon rotation is nonzero")
        rotations.append({"edge": [edge, (edge+1) % 5], "local_interval": [i, j],
                          "three_segments": [[i, a_cut], [a_cut, b_cut], [b_cut, j]],
                          "outer_A": [0, i], "outer_B": [j, 4],
                          "rotation_sign": 1 if edge < 3 else -1,
                          "transported_residual": primary.map_summary(outer)})
    if len({route["route_id"] for route in routes}) != 5:
        raise ArithmeticError("pentagon proof routes were collapsed")
    return {"routes": routes, "rotation_edges": rotations, "five_distinct_routes_retained": True,
            "all_secondary_maps_equal": True, "every_rotation_residual_zero": True}


@lru_cache(None)
def _cached_chart(width, height, stages):
    return native_chart(interval_geometry(width, height, stages))


def fixture(mode="interval-chart", width=3, height=4, stages=None):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("unknown literal cover chart mode")
    for value in (width, height):
        torus.integer(value, 3, 4)
    stages = _stage_tuple(DEFAULT_STAGES if stages is None else stages, bounded=True)
    if mode == "pentagon" and len(stages) != 4:
        raise ValueError("pentagon mode requires exactly four actual stages")
    geometry = _cached_chart(width, height, stages)["geometry"]
    base, source = geometry["models"][0], geometry["models"][-1]
    return {"schema": SCHEMA, "baseline": BASELINE, "foundation": FOUNDATION,
            "receiver": OUTPUT_INTERFACE, "mode": mode, "width": width, "height": height,
            "stages": [list(stage) for stage in stages], "coefficient": "Z", "p": 1, "q": 2,
            "carrier_models": deepcopy(geometry["models"]), "proof_forest": proof_forest(len(stages)),
            "cochain_a": [(7*i+3) % 13-6 for i in range(len(torus.cells(base)[1]))],
            "cochain_b": [(5*i+2) % 11-5 for i in range(len(torus.cells(source)[2]))],
            "materialization_budget": 64,
            "orientation": "every-native-carrier-dx-wedge-dy",
            "cover_rule": "independent-actual-interval-lattice-covers-with-signed-unique-simplex-lifts",
            "secondary_rule": "chosen-Theory340-J-cocycle-with-actual-outer-A-and-B-actions",
            "recurrence_rule": "F_ij=J_ik_kj+A_ikF_kj+B_kjF_ik-retain-L_ij-minus-weighted-stages",
            "forest_rule": "retain-every-binary-split-and-all-child-combinations-no-route-quotient",
            "complexity_rule": "quadratic-intervals-cubic-splits-map-size-factors-Catalan-enumeration",
            "authority": "all-parameter-native-written-proof-and-bounded-exact-chart-companion",
            "automatic_promotions": 0}


def analyze(packet):
    torus.literal(packet)
    if type(packet) is not dict:
        raise ValueError("literal finite cover chart packet required")
    expected = fixture(packet.get("mode"), packet.get("width"), packet.get("height"), packet.get("stages"))
    variable = {"p", "q", "cochain_a", "cochain_b", "materialization_budget"}
    if set(packet) != set(expected) or any(packet[name] != value for name, value in expected.items() if name not in variable):
        raise ValueError("changed actual signed geometry, proof route, convention or authority")
    packet = deepcopy(packet)
    p, q = (torus.integer(packet[name], 0, 2) for name in ("p", "q"))
    budget = torus.integer(packet["materialization_budget"], 0, 64)
    for name, model, degree in (("cochain_a", packet["carrier_models"][0], p),
                                ("cochain_b", packet["carrier_models"][-1], q)):
        if type(packet[name]) is not list or len(packet[name]) != len(torus.cells(model)[degree]):
            raise ValueError("one literal bounded integral cochain value per actual cell required")
        for value in packet[name]:
            torus.integer(value, -64, 64)
    stages = tuple(tuple(stage) for stage in packet["stages"])
    chart = _cached_chart(packet["width"], packet["height"], stages)
    geometry, forest = chart["geometry"], chart["forest"]
    n = len(stages)
    if packet["mode"] != "interval-chart" and forest["route_count"] > budget:
        raise ValueError("requested full route reconstruction exceeds exact materialization budget")
    routes = enumerate_routes(forest, budget) if forest["route_count"] <= budget else []
    route_receipts = [{"route_id": digest(tree), "tree": tree,
                       "secondary_sha256": primary.map_summary(evaluate_route(tree, chart))["sha256"]}
                      for tree in routes]
    root_R, root_F = chart["primary_residual"][0, n], chart["secondary"][0, n]
    base, source = geometry["models"][0], geometry["models"][-1]
    pair = lambda columns, shift: primary.cochain_pair(columns, base, p, packet["cochain_a"], q,
                               packet["cochain_b"], source, shift)
    records = []
    for interval, cover in geometry["covers"].items():
        records.append({"interval": list(interval), "cover_degree": cover["degree"],
                        "projection_sha256": digest(cover["projection_columns"]),
                        "transfer_sha256": digest(cover["transfer_columns"]),
                        "signed_sheets_sha256": digest(cover["sheet_receipts"]),
                        "L": primary.map_summary(chart["L"][interval]),
                        "primary_residual": primary.map_summary(chart["primary_residual"][interval]),
                        "secondary": primary.map_summary(chart["secondary"][interval]),
                        "splits": [{"split": record["split"], "J": primary.map_summary(record["J"]),
                                    "pair_R_sha256": primary.map_summary(record["R"])["sha256"],
                                    "recurrence_sha256": primary.map_summary(record["value"])["sha256"]}
                                   for record in chart["splits"][interval]]})
    result = {"interface": OUTPUT_INTERFACE, "profile": packet["mode"],
              "actual_carrier_dimensions": [list(d) for d in geometry["dimensions"]],
              "stage_count": n, "total_cover_degree": geometry["covers"][0, n]["degree"],
              "interval_chart": records, "proof_forest": deepcopy(forest), "proof_forest_sha256": digest(forest),
              "route_reconstruction": {"total_routes": forest["route_count"], "budget": budget,
                   "materialized_routes": len(route_receipts), "routes": route_receipts,
                   "complete_compact_forest_retained": True,
                   "unmaterialized_reason": "budget-bounded-not-mathematical-no-path" if not routes else "none"},
              "primary_residual": {**primary.map_summary(root_R), "values": pair(root_R, 1),
                   "primary_strict": not any(root_R.values())},
              "secondary": {**primary.map_summary(root_F), "values": pair(root_F, 2),
                   "dF_minus_Fd_equals_primary_residual": True, "all_splits_and_routes_equal": True},
              "complexity": {"interval_objects_including_identities": (n+1)*(n+2)//2,
                   "nonempty_forest_intervals": n*(n+1)//2, "binary_split_comparisons": comb(n+1, 3),
                   "complete_forest_split_edges": comb(n+1, 3),
                   "complete_forest_structural_storage": "O(n^2) nodes plus O(n^3) explicit split backpointers",
                   "interval_object_order": "O(n^2)", "all_split_comparison_order": "O(n^3)",
                   "signed_sparse_map_size_factors_excluded_from_counts": True,
                   "route_enumeration_order": "Catalan(n-1) routes; Theta(n*Catalan(n-1)) AST output",
                   "quadratic_total_runtime_claimed": False},
              "pentagon": pentagon(chart) if packet["mode"] == "pentagon" else {},
              "authority": "all-parameter native written theorem; bounded exact chart and independent reconstructions separate",
              "formally_verified": False, "arbitrary_cover_or_higher_dimensional_coherence": False,
              "standing_hard_gate_discharged": False, "automatic_promotions": 0}
    return {"accepted": True, "analysis": {"input": packet, "result": result},
            "standing_hard_gate_discharged": False, "automatic_promotions": 0}


receive_packet = analyze
execute = analyze


def certificate():
    controls = []
    for stages in (((2, 1),), ((2, 1), (1, 2)), ((2, 1), (1, 2), (2, 1)),
                   DEFAULT_STAGES, ((1, 1), (2, 1), (1, 1), (1, 2), (1, 1)),
                   ((1, 1),)*6):
        result = analyze(fixture("fold-reconstruction", stages=stages))["analysis"]["result"]
        controls.append({"stages": [list(stage) for stage in stages], "complexity": result["complexity"],
                         "primary_residual": result["primary_residual"], "secondary": result["secondary"],
                         "route_count": result["route_reconstruction"]["total_routes"],
                         "proof_forest_sha256": result["proof_forest_sha256"]})
    return {"schema": "Theory341NativeCoverChartEvidence-v1", "baseline": BASELINE,
            "foundation": FOUNDATION, "prospective": PROSPECTIVE, "blind_sha256": BLIND_SHA256,
            "mode_summaries": {mode: analyze(fixture(mode))["analysis"]["result"] for mode in MODES},
            "chain_controls": controls,
            "literal_bounds": {"base_axes": [3, 4], "stage_count": [1, 6], "each_stage_sheet_axis": [1, 2],
                 "total_cover_degree_at_most": 16, "source_vertices_at_most": 256,
                 "input_degrees": [0, 2], "input_values": [-64, 64], "route_materialization_budget": [0, 64]},
            "all_tree_authority": "direct Theory340 cocycle corollary; new native recoverable chart client, not independent theorem family",
            "automatic_promotions": 0}


_certificate = certificate


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=MODES)
    args = parser.parse_args()
    print(json.dumps(analyze(fixture(args.mode)) if args.mode else certificate(), sort_keys=True))


if __name__ == "__main__":
    main()
