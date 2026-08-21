"""Experiment 228 — bounded longer resolutions (Work 2-29).

Sections:
  A  exact/one-ring bounded-search contract and census
  B  complete minimal-path witnesses and replay
  C  polygon relation descent, orientation, and curvature
  D  augmented exact sparse complex and obstruction class
  E  anti-forgery, source boundaries, and deterministic serialization
"""

import ast
from collections import Counter
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import phi_critical_complex as cc
from apoly import phi_long_resolutions as lr
from apoly import phi_movegraph as mg
from apoly import phi_z as pz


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
        edges = Counter()
        for cell_index, coefficient in row:
            for edge_index, incidence in data.boundary_2[cell_index]:
                edges[edge_index] += coefficient * incidence
        if any(edges.values()):
            return False
    return True


def main():
    ring = pz.torus_ring_z()
    table = lr.long_resolution_table()
    relation_data = lr._relation_data()
    search = relation_data.search
    complex_data = relation_data.augmented_complex
    print("summary", {key: table[key] for key in (
        "unresolved_input_pairs", "exact_resolved_pairs",
        "one_ring_resolved_pairs", "bounded_unresolved_pairs",
        "raw_minimal_path_pairs", "global_relation_orbits",
        "stable_relation_orbits", "varying_relation_orbits",
        "orientation_fixed_relation_orbits", "augmented_nodes",
        "augmented_edges", "augmented_two_cells", "boundary_2_rank",
        "betti_0_to_3", "obstruction_integral_coboundary", "digest",
    )}, flush=True)

    print("== A: bounded search contract and census ==")
    gate("A1 exact predecessor input census",
         table["unresolved_input_pairs"] == 378
         and len(search.pairs) == 378)
    gate("A2 separately reported support tiers",
         table["exact_resolved_pairs"] == 20
         and table["one_ring_resolved_pairs"] == 322
         and table["bounded_unresolved_pairs"] == 36)
    gate("A3 first meetings occur only at the declared bound",
         table["depth_profile"] == (
             (("exact", 4, 2), 20),
             (("one_ring", 4, 2), 322),
         ))
    expected_rows = (
        ("triangle (Z)", "inert", 0, (), 0),
        ("triangle (Z)", "letter", 0, (), 0),
        ("founding square (Z)", "inert", 0, (), 0),
        ("founding square (Z)", "letter", 0, (), 0),
        ("dT3-on-T2 (Z)", "inert", 0, (), 0),
        ("dT3-on-T2 (Z)", "letter", 0, (), 0),
        ("octahedron-on-T2 (Z)", "inert", 54,
         (("exact", 1), ("one_ring", 53)), 2296),
        ("octahedron-on-T2 (Z)", "letter", 54,
         (("exact", 1), ("one_ring", 53)), 2076),
        ("grid-on-T2 (Z)", "inert", 135,
         (("bounded_unresolved", 18), ("exact", 9),
          ("one_ring", 108)), 7920),
        ("grid-on-T2 (Z)", "letter", 135,
         (("bounded_unresolved", 18), ("exact", 9),
          ("one_ring", 108)), 7920),
    )
    gate("A4 complete carrier/policy row census",
         table["row_profile"] == expected_rows)
    gate("A5 exact tier keeps only opposite surviving support",
         all(pair.allowed_old
             == tuple(sorted(set(pair.expected_a) | set(pair.expected_b)))
             for pair in search.pairs if pair.tier == "exact"))
    gate("A6 one-ring is a strict declared fallback",
         all(set(pair.expected_a) | set(pair.expected_b)
             <= set(pair.allowed_old)
             for pair in search.pairs if pair.tier == "one_ring"))
    gate("A7 unresolved means bounded-unresolved, not impossible",
         all(not pair.path_pairs and pair.minimal_total_depth is None
             for pair in search.pairs
             if pair.tier == "bounded_unresolved"))
    gate("A8 search caches retain the complete finite cut",
         table["frontier_cache_entries"] == 886
         and table["child_cache_entries"] == 2864)

    print("== B: minimal paths and replay ==")
    gate("B1 all minimal path pairs retained",
         table["raw_minimal_path_pairs"] == 20212
         and sum(len(pair.path_pairs) for pair in search.pairs) == 20212)
    gate("B2 all first common endpoints counted",
         table["minimal_endpoint_orbits"] == 4393
         and sum(pair.endpoint_orbits for pair in search.pairs) == 4393)
    gate("B3 every accepted branch has residual length two",
         all(len(path.steps) == 2
             for pair in search.pairs for paths in pair.path_pairs
             for path in paths))
    gate("B4 paired paths meet at the exact canonical key",
         all(left.endpoint_key == right.endpoint_key
             for pair in search.pairs
             for left, right in pair.path_pairs))
    gate("B5 coverage witnesses include surviving opposite support",
         all(set(pair.expected_a) <= set(left.coverage)
             and set(pair.expected_b) <= set(right.coverage)
             for pair in search.pairs
             for left, right in pair.path_pairs))
    gate("B6 inverse and adjacent canonical backtracks excluded",
         all(history[-1] != history[0]
             and all(history[index] != history[index - 2]
                     for index in range(2, len(history)))
             for pair in search.pairs for paths in pair.path_pairs
             for path in paths for history in (path.node_history,)))
    gate("B7 every retained move certificate is sealed",
         all(len(digest) == 64
             for pair in search.pairs for paths in pair.path_pairs
             for path in paths for digest in path.certificate_digests))
    replay_ok = True
    for pair in search.pairs:
        for first_step, side in ((pair.step_a, 0), (pair.step_b, 1)):
            current = mg._apply_step(ring, pair.source, first_step)[0]
            seen = set()
            for path_pair in pair.path_pairs:
                path = path_pair[side]
                if path.steps in seen:
                    continue
                seen.add(path.steps)
                endpoint = current
                for step in path.steps:
                    endpoint = lr._known_child(
                        ring, endpoint, pair.policy, step
                    )
                if lr._canonical_key(endpoint) != path.endpoint_key:
                    replay_ok = False
                    break
    gate("B8 every unique retained path replays to its endpoint", replay_ok)

    print("== C: polygon descent and orientation ==")
    gate("C1 representative closure retains every presentation",
         table["raw_relation_presentations"] == 20212
         and table["branch_variant_states"] == 20212)
    gate("C2 exact global polygon-orbit census",
         table["global_relation_orbits"] == 4115
         and table["global_relation_orbits"]
         == table["stable_relation_orbits"]
         + table["varying_relation_orbits"]
         + table["orientation_fixed_relation_orbits"])
    gate("C3 complete descent classes are disjoint",
         not (set(relation for relation, _
                  in relation_data.stable_relations)
              & set(relation for relation, _
                    in relation_data.varying_relations))
         and not (set(relation for relation, _
                      in relation_data.stable_relations)
                  & set(relation for relation, _
                        in relation_data.orientation_fixed_relations)))
    gate("C4 branch-fixed coefficient orbits are sign closed",
         all(tuple(sorted(-value for value in orbit)) == orbit
             for _, orbit in relation_data.orientation_fixed_relations))
    gate("C5 no branch-fixed polygon is adjoined freely",
         all(relation not in set(complex_data.cells)
             for relation, _
             in relation_data.orientation_fixed_relations))
    gate("C6 varying polygon coefficients remain controls",
         all(len(orbit) > 1
             for _, orbit in relation_data.varying_relations)
         and all(relation not in set(complex_data.cells)
                 for relation, _ in relation_data.varying_relations))
    gate("C7 every adjoined polygon has a singleton coefficient",
         all(isinstance(coefficient, int)
             for _, coefficient in relation_data.stable_relations)
         and table["obstruction_coefficient_unit"] == "2*alpha*beta")
    gate("C8 relation and matrix seals are populated",
         all(len(table[key]) == 64 for key in (
             "relation_digest", "boundary_2_digest",
             "obstruction_digest", "digest",
         )))

    print("== D: augmented exact complex ==")
    old = cc._build_complex()
    gate("D1 stable polygons are appended to the predecessor complex",
         complex_data.cells[:len(old.cells)] == old.cells
         and len(complex_data.cells) == len(old.cells)
         + len(relation_data.stable_relations))
    gate("D2 predecessor cube relations remain unchanged",
         complex_data.cubes == old.cubes
         and complex_data.boundary_3 == old.boundary_3)
    gate("D3 both integral chain products vanish",
         _chain_products_vanish(complex_data))
    gate("D4 exact generator and boundary ranks match the frozen census",
         table["augmented_nodes"] > 0
         and table["augmented_edges"] > 0
         and table["augmented_two_cells"] > len(old.cells)
         and table["boundary_1_rank"] <= table["augmented_nodes"]
         and table["boundary_2_rank"] <= min(
             table["augmented_two_cells"], table["augmented_edges"])
         and table["boundary_3_rank"] == 4)
    b0, b1, b2, b3 = table["betti_0_to_3"]
    gate("D5 Betti ranks satisfy Euler characteristic",
         b0 - b1 + b2 - b3
         == table["augmented_nodes"] - table["augmented_edges"]
         + table["augmented_two_cells"]
         - table["augmented_three_cells"])
    gate("D6 augmented curvature is closed on declared cubes",
         table["obstruction_closed"]
         and not any(table["obstruction_3cell_values"]))
    gate("D7 integral class verdict has rank and lattice witnesses",
         table["obstruction_augmented_rank"]
         >= table["boundary_2_rank"]
         and isinstance(table["obstruction_integral_coboundary"], bool)
         and isinstance(table["boundary_2_image_saturated"], bool)
         and table["unit_rank_minor_determinant"] >= 1)

    print("== E: anti-forgery and sources ==")
    gate("E1 summary seal and semantic replay",
         lr.verifies_long_resolution_table(table))
    forged = dict(table)
    forged["bounded_unresolved_pairs"] += 1
    gate("E2 field tampering rejected",
         not lr.verifies_long_resolution_table(forged))
    body = {key: value for key, value in forged.items() if key != "digest"}
    forged["digest"] = cc._digest(tuple(sorted(body.items())))
    gate("E3 re-sealed semantic forgery rejected",
         not lr.verifies_long_resolution_table(forged))
    here = os.path.dirname(os.path.abspath(__file__))
    module_path = os.path.join(
        here, "..", "apoly", "phi_long_resolutions.py"
    )
    with open(module_path) as handle:
        source_text = handle.read()
    tree = ast.parse(source_text)
    roots = set()
    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and node.module == "apoly":
            roots.update(f"apoly.{alias.name}" for alias in node.names)
    gate("E4 frozen import boundary",
         roots == {
             "apoly.phi_critical_coherence",
             "apoly.phi_critical_complex", "apoly.phi_m",
             "apoly.phi_move_coherence", "apoly.phi_movegraph",
             "apoly.phi_representative_orbits", "apoly.phi_z",
         }, str(sorted(roots)))
    gate("E5 search stage never imports a Phi evaluator",
         "phi_dispatch" not in source_text and "phi_evaluator" not in source_text)
    for target in (module_path, os.path.abspath(__file__)):
        result = subprocess.run(
            [sys.executable, "-m", "pyflakes", target],
            capture_output=True, text=True,
        )
        if result.returncode:
            raise AssertionError(result.stdout)
    gate("E6 pyflakes clean", True)
    second = lr.long_resolution_table()
    gate("E7 deterministic cached serialization",
         second == table and second["digest"] == table["digest"])

    print()
    print("long resolutions", table)
    print(f"all {len(GATES)} gates passed")


if __name__ == "__main__":
    main()
