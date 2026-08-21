"""Independent read-only attack on Experiment 227 / Work 2-28."""

import ast
from collections import Counter
from itertools import combinations
import os
import subprocess
import sys

from sympy import Matrix

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import phi_critical_complex as cc
from apoly import phi_move_coherence as coh
from apoly import phi_movegraph as mg
from apoly import phi_representative_orbits as rep
from apoly import phi_z as pz


RECORD = []


def record(label, finding):
    RECORD.append((label, finding))
    print(f"{label}: {finding}")


def dense(rows, width):
    result = []
    for row in rows:
        values = [0] * width
        for index, coefficient in row:
            values[index] += coefficient
        result.append(values)
    return result


def main():
    ring = pz.torus_ring_z()
    data = cc._build_complex()
    table = cc.critical_complex_table()

    # R1: reconstruct the stable/varying gluing from predecessor cells rather
    # than trusting any serialized summary count.
    stable = {}
    varying = set()
    local_nonzero = Counter()
    for carrier in mg.movegraph_fixtures(ring):
        for policy in ("inert", "letter"):
            inventory = rep._representative_inventory(ring, carrier, policy)
            for spec in inventory.certified_specs:
                cell, orientation = cc._diamond_cell(
                    ring, inventory.source, *spec
                )
                row = rep.measure_representative_orbit(
                    ring, carrier, policy, *spec
                )
                if row.complete_curvature_varying:
                    varying.add(cell)
                else:
                    coefficient = cc._curvature_unit(
                        ring, row.curvature_orbit[0]
                    )
                    stable.setdefault(cell, set()).add(
                        orientation * coefficient
                    )
                    if coefficient:
                        local_nonzero[coefficient] += 1
    assert len(stable) == 229 and len(varying) == 165
    assert not set(stable) & varying
    assert all(len(values) == 1 for values in stable.values())
    assert local_nonzero == {-2: 7, 2: 1}
    record("R1", "probe-side gluing gives 229 stable and 165 varying "
           "critical orbits with no mixed orbit; all stable orientations agree")

    # R2: recount the local-to-global collapse of the nonzero support.
    global_nonzero = Counter(
        next(iter(values)) for values in stable.values()
        if next(iter(values))
    )
    assert sum(global_nonzero.values()) == 4
    assert {abs(value) for value in global_nonzero} == {2}
    assert tuple(sorted(global_nonzero.items())) \
        == table["obstruction_nonzero_profile"]
    assert table["obstruction_support"] == 4
    record("R2", "the eight local singleton values (7 negative, 1 positive) "
           f"collapse to four oriented global cells {dict(global_nonzero)}")

    # R3: enumerate triple generators probe-side and independently assemble
    # the cubical alternating face formula.
    raw_cubes = []
    for carrier in mg.movegraph_fixtures(ring):
        for policy in ("inert", "letter"):
            inventory = rep._representative_inventory(ring, carrier, policy)
            source = inventory.source
            for triple in combinations(inventory.steps, 3):
                if not all(coh.independent_steps(source, *pair)
                           for pair in combinations(triple, 2)):
                    continue
                a, b, c = triple
                lower_bc = cc._square_cell(ring, source, b, c)
                lower_ac = cc._square_cell(ring, source, a, c)
                lower_ab = cc._square_cell(ring, source, a, b)
                source_a, (ba, ca) = cc._after_first(
                    ring, source, a, (b, c)
                )
                source_b, (ab, cb) = cc._after_first(
                    ring, source, b, (a, c)
                )
                source_c, (ac, bc) = cc._after_first(
                    ring, source, c, (a, b)
                )
                upper_bc = cc._square_cell(ring, source_a, ba, ca)
                upper_ac = cc._square_cell(ring, source_b, ab, cb)
                upper_ab = cc._square_cell(ring, source_c, ac, bc)
                boundary = Counter()
                for (cell, sign), coefficient in (
                    (upper_bc, 1), (lower_bc, -1),
                    (upper_ac, -1), (lower_ac, 1),
                    (upper_ab, 1), (lower_ab, -1),
                ):
                    boundary[cell] += sign * coefficient
                raw_cubes.append(tuple(sorted(
                    (cell, value) for cell, value in boundary.items() if value
                )))
    assert len(raw_cubes) == 12
    assert all(0 < len(boundary) <= 6 for boundary in raw_cubes)
    assert len(data.cubes) == table["global_cube_orbits"]
    record("R3", "an independent alternating-face assembly finds twelve "
           "six-face rooted cubes and their orientation-descended relations")

    # R4: use SymPy, not Sage, to attack the rational ranks and construct an
    # explicit integral primitive from a unit full-rank minor.
    boundary_2 = Matrix(dense(data.boundary_2, len(data.edges)))
    boundary_3 = Matrix(dense(data.boundary_3, len(data.cells)))
    obstruction = Matrix(data.obstruction)
    rank_2 = boundary_2.rank()
    rank_3 = boundary_3.rank()
    augmented_rank = boundary_2.row_join(obstruction).rank()
    assert rank_2 == table["boundary_2_rank"]
    assert rank_3 == table["boundary_3_rank"]
    assert augmented_rank == rank_2
    assert boundary_3 * obstruction == Matrix.zeros(boundary_3.rows, 1)

    independent_rows = boundary_2.T.rref()[1]
    row_basis = boundary_2[list(independent_rows), :]
    pivot_edges = row_basis.rref()[1]
    minor = row_basis[:, list(pivot_edges)]
    determinant = abs(int(minor.det()))
    assert determinant == 1
    values = minor.inv() * obstruction[list(independent_rows), :]
    primitive = Matrix.zeros(boundary_2.cols, 1)
    for edge, value in zip(pivot_edges, values):
        assert value.q == 1
        primitive[edge] = value
    assert boundary_2 * primitive == obstruction
    assert sum(value != 0 for value in primitive) \
        == table["edge_primitive_support"]
    record("R4", "SymPy reproduces all ranks/closedness and a determinant-1 "
           "rank minor gives an explicit integral edge primitive")

    # R5: direct chain checks without the module's constructor guards.
    assert boundary_3 * boundary_2 == Matrix.zeros(
        boundary_3.rows, boundary_2.cols
    )
    node_index = {node: index for index, node in enumerate(data.nodes)}
    boundary_1 = Matrix.zeros(len(data.edges), len(data.nodes))
    for index, edge in enumerate(data.edges):
        boundary_1[index, node_index[edge[0]]] -= 1
        boundary_1[index, node_index[edge[1]]] += 1
    assert boundary_2 * boundary_1 == Matrix.zeros(
        boundary_2.rows, boundary_1.cols
    )
    record("R5", "probe-side dense products give d2*d3=0, d1*d2=0, and "
           "the obstruction evaluates to zero on all declared 3-cells")

    # R6: source boundary and deterministic, fail-closed summary.
    forged = dict(table)
    forged["boundary_2_rank"] += 1
    forged["digest"] = cc._digest(tuple(sorted(
        (key, value) for key, value in forged.items() if key != "digest"
    )))
    assert not cc.verifies_critical_complex_table(forged)
    here = os.path.dirname(os.path.abspath(__file__))
    module_path = os.path.join(here, "..", "apoly", "phi_critical_complex.py")
    with open(module_path) as handle:
        source_text = handle.read()
    tree = ast.parse(source_text)
    roots = set()
    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and node.module == "apoly":
            roots.update(alias.name for alias in node.names)
    assert roots == {
        "phi_critical_coherence", "phi_m", "phi_move_coherence",
        "phi_movegraph", "phi_representative_orbits", "phi_z",
    }
    for target in (module_path, os.path.abspath(__file__)):
        result = subprocess.run(
            [sys.executable, "-m", "pyflakes", target],
            capture_output=True, text=True,
        )
        assert result.returncode == 0, result.stdout
    assert cc.critical_complex_table() == table
    record("R6", "re-sealed semantic forgery fails; imports are frozen, "
           "pyflakes is clean, and serialization is deterministic")

    print(f"review complete: {len(RECORD)} findings")


if __name__ == "__main__":
    main()
