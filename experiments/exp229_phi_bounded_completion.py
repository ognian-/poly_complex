"""Experiment 229 — depth-three and polygon-syzygy completion (Work 2-30).

Sections:
  A  automorphism-quotiented depth-three search
  B  representative descent and orientation controls
  C  polygon-cycle and small-prism higher relations
  D  exact completed complex and obstruction class
  E  anti-forgery, source boundaries, and deterministic serialization
"""

import ast
from collections import Counter
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import phi_bounded_completion as bc
from apoly import phi_critical_complex as cc


GATES = []


def gate(label, condition, detail=""):
    if not condition:
        raise AssertionError(f"GATE FAILED: {label} {detail}")
    GATES.append(label)
    print(f"gate ok ({len(GATES):02d}) - {label}"
          f"{(' - ' + detail) if detail else ''}")


def _chain_products_vanish(data):
    for row in data.boundary_2:
        nodes = Counter()
        for edge_index, coefficient in row:
            edge = data.edges[edge_index]
            nodes[edge[0]] -= coefficient
            nodes[edge[1]] += coefficient
        if any(nodes.values()):
            return False
    for row in data.boundary_3:
        if bc._sparse_sum(data.boundary_2, row):
            return False
    return True


def main():
    table = bc.bounded_completion_table()
    data = bc._completion_data()
    search = data.search
    base = data.base_complex
    completed = data.completed_complex
    print("summary", {key: table[key] for key in (
        "predecessor_bounded_misses", "root_pair_orbits",
        "resolved_input_pairs", "orbit_representative_minimal_witnesses",
        "new_global_relation_orbits", "new_stable_relation_orbits",
        "polygon_cycle_relations", "kernel_completion_relations",
        "small_two_polygon_three_square_prisms",
        "completed_two_cells", "completed_three_cells", "boundary_3_rank",
        "betti_0_to_3", "obstruction_integral_coboundary", "digest",
    )}, flush=True)

    print("== A: automorphism-quotiented depth-three search ==")
    gate("A1 exact predecessor miss census",
         table["predecessor_bounded_misses"] == 36
         and len(search.input_pairs) == 36)
    gate("A2 one-ring already exhausts every grid source",
         table["closed_one_ring_exhausts_source_pairs"] == 36
         and table["declared_two_ring_additional_vertices"] == 0)
    gate("A3 complete source-automorphism quotient",
         table["root_pair_orbits"] == 6
         and table["root_pair_orbit_size_profile"] == ((6, 6),)
         and sum(row.multiplicity
                 for row in search.orbit_completions) == 36)
    gate("A4 all six orbit representatives resolve",
         table["resolved_pair_orbits"] == 6
         and table["resolved_input_pairs"] == 36
         and table["remaining_bounded_misses"] == 0)
    gate("A5 first bidirectional stratum is residual 2+3",
         table["minimal_depth_profile"] == (((5, 3), 6),)
         and all({left.depth, right.depth} == {2, 3}
                 for row in search.orbit_completions
                 for left, right in row.path_pairs))
    gate("A6 every first-depth witness is retained",
         table["orbit_witness_multiplicity_profile"] == ((8, 6),)
         and table["orbit_representative_minimal_witnesses"] == 48
         and table["weighted_minimal_witnesses"] == 288)
    gate("A7 paired quotient paths meet exactly",
         all(left.endpoint == right.endpoint
             for row in search.orbit_completions
             for left, right in row.path_pairs))
    gate("A8 path and certificate shapes match their depths",
         all(len(path.edges) == path.depth
             and len(path.certificate_digests) == path.depth
             and all(len(digest) == 64
                     for digest in path.certificate_digests)
             for row in search.orbit_completions
             for pair in row.path_pairs for path in pair))
    gate("A9 quotient-edge paths are directed and anti-backtracking",
         all(all(path.edges[index - 1][1] == path.edges[index][0]
                 and path.edges[index][1] != path.edges[index - 1][0]
                 for index in range(1, len(path.edges)))
             for row in search.orbit_completions
             for pair in row.path_pairs for path in pair))
    gate("A10 finite quotient caches were populated",
         table["base_menu_entries"] > 4000
         and table["subset_orbit_entries"] > 4000)

    print("== B: relation descent and orientation ==")
    gate("B1 exact new global relation census",
         table["new_global_relation_orbits"] == 36
         and len(data.relation_values) == 36)
    gate("B2 no representative-dependent coefficient is chosen",
         table["new_stable_relation_orbits"] == 0
         and table["new_varying_relation_orbits"] == 36
         and table["new_orientation_fixed_relation_orbits"] == 0)
    gate("B3 complete varying-orbit sizes",
         table["new_varying_orbit_sizes"] == ((2, 12), (3, 24)))
    gate("B4 varying cells remain outside the free complex",
         all(relation not in set(base.cells)
             for relation, _ in data.varying_relations))
    gate("B5 branch orientation remains explicit",
         all(left != right for (left, right), _ in data.varying_relations)
         and not data.orientation_fixed_relations)
    gate("B6 weighted presentation closure is complete",
         table["new_weighted_relation_presentations"] == 288)
    gate("B7 coefficient unit remains integral and even-kernel",
         table["obstruction_coefficient_unit"] == "2*alpha*beta"
         and all(all(isinstance(value, int) for value in orbit)
                 for _, orbit in data.varying_relations))
    gate("B8 Work-2-29 free complex is unchanged at C2",
         table["base_nodes"] == 969
         and table["base_edges"] == 2495
         and table["base_two_cells"] == 2147
         and table["precompletion_three_cells"] == 4)

    print("== C: higher polygon coherence ==")
    graph = dict(data.polygon_graph_profile)
    gate("C1 all stable long polygons enter the path graph",
         graph["polygon_edges"] == 1869)
    gate("C2 spanning-forest cycle rank is exact",
         graph["cycle_rank"] == 649
         and graph["cycle_rank"]
         == graph["polygon_edges"] - graph["path_vertices"]
         + graph["components"])
    gate("C3 every fundamental cycle is a nonempty integral relation",
         len(data.polygon_cycle_rows) == 649
         and all(row and all(abs(value) == 1 for _, value in row)
                 for row in data.polygon_cycle_rows))
    gate("C4 every polygon cycle cancels exact edge incidence",
         all(not bc._sparse_sum(base.boundary_2, row)
             for row in data.polygon_cycle_rows))
    gate("C5 fundamental cycles are distinct and primitive",
         len(set(data.polygon_cycle_rows)) == 649
         and all(any(abs(value) == 1 for _, value in row)
                 for row in data.polygon_cycle_rows))
    gate("C6 smallest overlapping fillings are enumerated",
         graph["parallel_two_cycles"] >= 0
         and graph["triangle_cycles"] >= 0
         and sum(count for _, count in graph["basis_support_profile"])
         == 649)
    gate("C7 small polygon-square prisms are exact controls",
         all(len(row) == 5
             and sum(base.cell_kinds[index] == "long_relation"
                     for index, _ in row) == 2
             and sum(base.cell_kinds[index] == "square"
                     for index, _ in row) == 3
             and not bc._sparse_sum(base.boundary_2, row)
             for row in data.prism_rows))
    gate("C8 unit-pivot completion is the full integral kernel",
         table["integral_kernel_boundary_rank"] == 1387
         and table["integral_kernel_rank"] == 760
         and table["kernel_completion_relations"] == 756
         and table["kernel_completion_max_abs"] == 2
         and table["kernel_completion_all_touch_polygon"]
         and all(not bc._sparse_sum(base.boundary_2, row)
                 for row in data.kernel_completion_rows))
    gate("C9 higher relations append without changing C0-C2",
         completed.nodes == base.nodes and completed.edges == base.edges
         and completed.cells == base.cells
         and completed.boundary_2 == base.boundary_2
         and completed.boundary_3[:4] == base.boundary_3)

    print("== D: exact completed complex ==")
    gate("D1 both integral chain products vanish",
         _chain_products_vanish(completed))
    gate("D2 exact generator and boundary ranks",
         table["completed_nodes"] == 969
         and table["completed_edges"] == 2495
         and table["completed_two_cells"] == 2147
         and table["completed_three_cells"] == 760
         and table["boundary_1_rank"] == 967
         and table["boundary_2_rank"] == 1387
         and table["boundary_3_rank"] == 760)
    gate("D3 polygon completion kills the measured b2",
         table["betti_0_to_3"] == (2, 141, 0, 0))
    gate("D4 obstruction is closed on every new relation",
         table["obstruction_closed"]
         and not any(table["obstruction_3cell_values"]))
    gate("D5 exact rational membership and Smith saturation",
         table["obstruction_augmented_rank"]
         == table["boundary_2_rank"]
         and table["boundary_2_image_saturated"]
         and table["smith_nonunit_diagonal"] == ())
    gate("D6 determinant-one minor gives an integral primitive",
         table["unit_rank_minor_determinant"] == 1
         and table["obstruction_integral_coboundary"])

    print("== E: anti-forgery and source boundaries ==")
    gate("E1 verifier accepts the sealed table",
         bc.verifies_bounded_completion_table(table))
    forged = dict(table)
    forged["remaining_bounded_misses"] = 1
    gate("E2 field tampering is rejected",
         not bc.verifies_bounded_completion_table(forged))
    forged["digest"] = cc._digest(tuple(sorted(
        (key, value) for key, value in forged.items() if key != "digest"
    )))
    gate("E3 re-sealed semantic forgery is rejected",
         not bc.verifies_bounded_completion_table(forged))
    source_path = os.path.join(
        os.path.dirname(__file__), "..", "apoly",
        "phi_bounded_completion.py",
    )
    source = open(source_path, encoding="utf-8").read()
    tree = ast.parse(source)
    frontier = next(node for node in tree.body
                    if isinstance(node, ast.FunctionDef)
                    and node.name == "_branch_frontier")
    frontier_source = ast.get_source_segment(source, frontier)
    gate("E4 endpoint matching does not inspect curvature units",
         "_curvature_unit" not in frontier_source
         and "coefficient" not in frontier_source)
    gate("E5 no random or network dependency",
         "import random" not in source
         and "requests" not in source
         and "urllib" not in source)
    pyflakes = os.path.join(os.path.dirname(sys.executable), "pyflakes")
    lint = subprocess.run(
        [pyflakes, source_path], check=False,
        capture_output=True, text=True,
    )
    gate("E6 module passes pyflakes", lint.returncode == 0,
         lint.stdout + lint.stderr)
    gate("E7 all semantic seals are populated",
         all(len(table[key]) == 64 for key in (
             "relation_digest", "polygon_cycle_digest",
             "kernel_completion_digest", "prism_digest",
             "boundary_2_digest", "boundary_3_digest",
             "obstruction_digest", "digest",
         )))
    gate("E8 deterministic serialization",
         table == bc.bounded_completion_table())

    print(f"all {len(GATES)} gates passed")


if __name__ == "__main__":
    main()
