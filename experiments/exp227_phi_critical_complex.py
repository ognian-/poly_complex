"""Experiment 227 — global sparse critical complex (Work 2-28).

Sections:
  A  canonical node/edge/cell gluing and descent controls
  B  orientation law and obstruction assignment
  C  independently generated cubical 3-cell boundaries
  D  exact chain ranks, Smith saturation, and cohomology verdict
  E  anti-forgery, source boundaries, and deterministic serialization
"""

import ast
from itertools import combinations
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import phi_critical_complex as cc
from apoly import phi_move_coherence as coh
from apoly import phi_movegraph as mg
from apoly import phi_representative_orbits as rep
from apoly import phi_z as pz


GATES = []


def gate(label, condition, detail=""):
    if not condition:
        raise AssertionError(f"GATE FAILED: {label} {detail}")
    GATES.append(label)
    print(f"gate ok ({len(GATES):02d}) - {label}"
          f"{(' - ' + detail) if detail else ''}")


def _dense(rows, width):
    result = []
    for row in rows:
        values = [0] * width
        for index, coefficient in row:
            values[index] += coefficient
        result.append(values)
    return result


def main():
    ring = pz.torus_ring_z()
    table = cc.critical_complex_table()
    data = cc._build_complex()
    print("summary", {key: table[key] for key in (
        "nodes", "edges", "two_cells", "three_cells",
        "global_orientation_fixed_stable_orbits",
        "rooted_orientation_fixed_critical", "flat_square_two_cells",
        "boundary_1_rank", "boundary_2_rank", "boundary_3_rank",
        "betti_0_to_3", "obstruction_nonzero_profile",
        "unit_rank_minor_determinant", "edge_primitive_support",
        "edge_primitive_max_abs", "edge_primitive_l1", "digest",
    )}, flush=True)

    print("== A: global gluing and descent ==")
    gate("A1 complete rooted critical census",
         table["rooted_critical_presentations"] == 1878
         and table["rooted_stable_presentations"] == 1053
         and table["rooted_varying_presentations"] == 825)
    gate("A2 exact global critical-orbit split",
         table["global_critical_orbits"] == 394
         and table["global_stable_critical_orbits"] == 229
         and table["global_varying_critical_orbits"] == 165)
    gate("A3 no quotient cell mixes descent classes",
         not ((set(cell for cell, _ in data.critical_orbits)
               | set(data.orientation_fixed_stable_orbits))
              & set(data.varying_orbits)))
    gate("A4 every stable glued coefficient agrees",
         sum(count * multiplicity
             for multiplicity, count in table["critical_multiplicities"])
         == 1053)
    gate("A5 every varying presentation retained as a control",
         sum(count * multiplicity
             for multiplicity, count in table["varying_multiplicities"])
         == 825)
    gate("A6 all rooted flat squares retained",
         table["rooted_square_presentations"] == 206
         and table["rooted_square_orbits"] == 54)
    gate("A7 exact canonical node and edge identity",
         len(set(data.nodes)) == table["nodes"] == 297
         and len(set(data.edges)) == table["edges"] == 584)
    gate("A8 all three guarded move kinds occur globally",
         set(dict(table["edge_kinds"])) == {"1-3", "2-2", "3-1"})

    print("== B: orientation and obstruction ==")
    gate("B1 branch swap is orientation reversing",
         all(cc._oriented_cell(
             cc.EdgeOrbit(*cell[2]), cc.EdgeOrbit(*cell[3]),
             cc.EdgeOrbit(*cell[0]), cc.EdgeOrbit(*cell[1]),
         ) == (cell, -1) for cell, _ in data.critical_orbits))
    gate("B2 branch-fixed cells are isolated as descent controls",
         table["global_orientation_fixed_stable_orbits"] >= 1
         and table["rooted_orientation_fixed_critical"] >= 1
         and all(cell == (cell[2], cell[3], cell[0], cell[1])
                 for cell in data.orientation_fixed_stable_orbits))
    gate("B3 obstruction uses the declared even generator",
         table["obstruction_coefficient_unit"] == "2*alpha*beta")
    gate("B4 eight local survivors glue to four oriented cells",
         table["obstruction_support"] == 4
         and sum(count for _, count
                 in table["obstruction_nonzero_profile"]) == 4
         and {abs(value) for value, _
              in table["obstruction_nonzero_profile"]} == {2})
    gate("B5 zero critical and flat-square controls stay zero",
         sum(count for value, count
                 in table["obstruction_coefficient_profile"] if value == 0)
         == table["two_cells"] - 4)
    gate("B6 oriented boundary rows have integral signed incidence",
         all(sum(abs(value) for _, value in row) <= 4
             and all(value in (-2, -1, 1, 2) for _, value in row)
             for row in data.boundary_2))
    gate("B7 matrix and cochain seals are populated",
         all(len(table[key]) == 64 for key in (
             "boundary_2_digest", "boundary_3_digest",
             "obstruction_digest", "digest",
         )))

    print("== C: cubical three-cells ==")
    fixtures = mg.movegraph_fixtures(ring)
    triple_profile = []
    for carrier in fixtures:
        for policy in ("inert", "letter"):
            inventory = rep._representative_inventory(ring, carrier, policy)
            count = sum(
                all(coh.independent_steps(inventory.source, *pair)
                    for pair in combinations(triple, 2))
                for triple in combinations(inventory.steps, 3)
            )
            triple_profile.append(count)
    gate("C1 smallest declared 3-cell generators enumerated",
         triple_profile == [0, 0, 0, 0, 0, 0, 0, 0, 6, 6])
    gate("C2 all twelve rooted cubes retained",
         table["rooted_cube_presentations"] == 12
         and table["global_cube_orbits"] == 4
         and table["adjoined_cube_face_square_orbits"] == 12
         and table["flat_square_two_cells"] == 66)
    gate("C3 cube faces are flat square cells",
         all(data.cell_kinds[index] == "square"
             for row in data.boundary_3 for index, _ in row))
    gate("C4 descended cubical boundaries have signed flat faces",
         all(0 < len(row) <= 6 and {abs(value) for _, value in row} == {1}
             for row in data.boundary_3))
    dense_2 = _dense(data.boundary_2, len(data.edges))
    for row in data.boundary_3:
        boundary = [0] * len(data.edges)
        for cell_index, coefficient in row:
            for edge_index, incidence in enumerate(dense_2[cell_index]):
                boundary[edge_index] += coefficient * incidence
        if any(boundary):
            raise AssertionError("probe-side d2*d3 failure")
    gate("C5 every cubical boundary is an exact 2-cycle", True)
    gate("C6 obstruction evaluates to zero on every cube",
         all(sum(coefficient * data.obstruction[index]
                 for index, coefficient in row) == 0
             for row in data.boundary_3))

    print("== D: exact algebra verdict ==")
    gate("D1 full chain ranks are nonnegative and bounded",
         table["boundary_1_rank"] == 294
         and table["boundary_2_rank"] == 274
         and table["boundary_3_rank"] == 4)
    b0, b1, b2, b3 = table["betti_0_to_3"]
    gate("D2 reported Betti ranks satisfy Euler characteristic",
         (b0, b1, b2, b3) == (3, 16, 0, 0)
         and b0 - b1 + b2 - b3
         == table["nodes"] - table["edges"]
         + table["two_cells"] - table["three_cells"])
    gate("D3 obstruction is a 2-cocycle",
         table["obstruction_closed"]
         and not any(table["obstruction_3cell_values"]))
    gate("D4 obstruction lies in the rational edge-coboundary image",
         table["obstruction_augmented_rank"]
         == table["boundary_2_rank"])
    gate("D5 integral boundary image is saturated",
         table["boundary_2_image_saturated"]
         and not table["smith_nonunit_diagonal"]
         and len(table["smith_nonzero_diagonal"])
         == table["boundary_2_rank"]
         and table["unit_rank_minor_determinant"] == 1)
    gate("D6 global obstruction is an integral coboundary",
         table["obstruction_integral_coboundary"]
         and table["edge_primitive_support"] == 4
         and table["edge_primitive_max_abs"] == 2
         and table["edge_primitive_l1"] == 8)
    gate("D7 no nontrivial cohomology obstruction is promoted",
         table["obstruction_integral_coboundary"]
         and table["obstruction_support"] == 4)

    print("== E: anti-forgery and sources ==")
    gate("E1 summary seal and semantic replay",
         cc.verifies_critical_complex_table(table))
    forged = dict(table)
    forged["obstruction_integral_coboundary"] = False
    gate("E2 field-tampered verdict rejected",
         not cc.verifies_critical_complex_table(forged))
    body = {key: value for key, value in forged.items() if key != "digest"}
    forged["digest"] = cc._digest(tuple(sorted(body.items())))
    gate("E3 re-sealed semantic forgery rejected",
         not cc.verifies_critical_complex_table(forged))

    here = os.path.dirname(os.path.abspath(__file__))
    module_path = os.path.join(here, "..", "apoly", "phi_critical_complex.py")
    with open(module_path) as handle:
        source_text = handle.read()
    tree = ast.parse(source_text)
    roots = set()
    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and node.module == "apoly":
            roots.update(f"apoly.{alias.name}" for alias in node.names)
    gate("E4 frozen import boundary",
         roots == {
             "apoly.phi_critical_coherence", "apoly.phi_m",
             "apoly.phi_move_coherence", "apoly.phi_movegraph",
             "apoly.phi_representative_orbits", "apoly.phi_z",
         }, str(sorted(roots)))
    gate("E5 Sage is lazy and no SymPy enters the constructor",
         "from sage.all" in source_text and "sympy" not in source_text)
    for target in (module_path, os.path.abspath(__file__)):
        result = subprocess.run(
            [sys.executable, "-m", "pyflakes", target,
            ], capture_output=True, text=True,
        )
        if result.returncode:
            raise AssertionError(result.stdout)
    gate("E6 pyflakes clean", True)
    second = cc.critical_complex_table()
    gate("E7 deterministic cached serialization",
         second == table and second["digest"] == table["digest"]
         and table["digest"]
         == "72a257ec8a20dd53a870f686ed820e3fe34568387d134e8fd8bc55841113f500")

    print()
    print("complex", {
        key: table[key] for key in (
            "nodes", "edges", "two_cells", "three_cells",
            "boundary_1_rank", "boundary_2_rank", "boundary_3_rank",
            "betti_0_to_3", "obstruction_support",
            "obstruction_nonzero_profile",
            "obstruction_integral_coboundary",
            "edge_primitive_support", "edge_primitive_max_abs",
            "edge_primitive_l1", "digest",
        )
    })
    print(f"all {len(GATES)} gates passed")


if __name__ == "__main__":
    main()
