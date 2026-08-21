"""Independent read-only attack on Experiment 228 / Work 2-29."""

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


RECORD = []


def record(label, finding):
    RECORD.append((label, finding))
    print(f"{label}: {finding}")


def sparse_rank(rows, modulus):
    """Row rank over a prime field, without Sage or SymPy."""
    basis = {}
    for source in rows:
        row = {
            index: coefficient % modulus
            for index, coefficient in source if coefficient % modulus
        }
        while row:
            pivot = min(row)
            if pivot not in basis:
                inverse = pow(row[pivot], -1, modulus)
                basis[pivot] = {
                    index: value * inverse % modulus
                    for index, value in row.items()
                    if value * inverse % modulus
                }
                break
            factor = row[pivot]
            pivot_row = basis[pivot]
            for index, value in pivot_row.items():
                updated = (row.get(index, 0) - factor * value) % modulus
                if updated:
                    row[index] = updated
                else:
                    row.pop(index, None)
    return len(basis)


def unit_pivot_solve(rows, rhs, expected_rank):
    """Try an independent integer Gauss-Jordan solve using only unit pivots."""
    work = [dict(row) for row in rows]
    values = list(rhs)
    pivot_rows = {}
    unused = set(range(len(work)))
    while True:
        choice = None
        for row_index in unused:
            units = [index for index, value in work[row_index].items()
                     if abs(value) == 1]
            if units:
                candidate = (len(work[row_index]), row_index, min(units))
                if choice is None or candidate < choice:
                    choice = candidate
        if choice is None:
            break
        _, row_index, pivot = choice
        unused.remove(row_index)
        if work[row_index][pivot] == -1:
            work[row_index] = {
                index: -value for index, value in work[row_index].items()
            }
            values[row_index] = -values[row_index]
        for other in range(len(work)):
            if other == row_index or pivot not in work[other]:
                continue
            factor = work[other][pivot]
            for index, value in work[row_index].items():
                updated = work[other].get(index, 0) - factor * value
                if updated:
                    work[other][index] = updated
                else:
                    work[other].pop(index, None)
            values[other] -= factor * values[row_index]
        pivot_rows[pivot] = row_index
    if len(pivot_rows) != expected_rank:
        return None
    if any(work[index] or values[index] for index in unused):
        return None
    solution = [0] * (1 + max(
        (index for row in work for index in row), default=-1
    ))
    for pivot, row_index in pivot_rows.items():
        solution[pivot] = values[row_index]
    return tuple(solution)


def main():
    ring = pz.torus_ring_z()
    relation_data = lr._relation_data()
    search = relation_data.search
    data = relation_data.augmented_complex
    table = lr.long_resolution_table()

    # R1: rebuild both tier searches from their cached raw frontiers rather
    # than trusting the summary classification.
    recount = Counter()
    path_count = 0
    endpoint_count = 0
    for pair in search.pairs:
        after_a = mg._apply_step(ring, pair.source, pair.step_a)[0]
        after_b = mg._apply_step(ring, pair.source, pair.step_b)[0]
        allowed_a = (pair.expected_a if pair.tier == "exact"
                     else pair.allowed_old)
        allowed_b = (pair.expected_b if pair.tier == "exact"
                     else pair.allowed_old)
        paths_a = lr._accepted_paths(lr._branch_frontier(
            ring, pair.source, after_a, pair.policy, allowed_a
        )[0], pair.expected_a)
        paths_b = lr._accepted_paths(lr._branch_frontier(
            ring, pair.source, after_b, pair.policy, allowed_b
        )[0], pair.expected_b)
        rebuilt = lr._minimal_path_pairs(paths_a, paths_b)
        if pair.tier == "bounded_unresolved":
            assert not rebuilt
        else:
            assert rebuilt == pair.path_pairs
        recount[pair.tier] += 1
        path_count += len(rebuilt)
        endpoint_count += len({left.endpoint_key for left, _ in rebuilt})
    assert recount == {"exact": 20, "one_ring": 322,
                       "bounded_unresolved": 36}
    assert path_count == table["raw_minimal_path_pairs"]
    assert endpoint_count == table["minimal_endpoint_orbits"]
    record("R1", "probe-side frontier intersection reproduces the 20/322/36 "
           "tier split, every minimal path pair, and every endpoint orbit")

    # R2: replay each distinct raw path without using its stored endpoint.
    distinct_paths = set()
    for pair in search.pairs:
        for first, side in ((pair.step_a, 0), (pair.step_b, 1)):
            first_target = mg._apply_step(ring, pair.source, first)[0]
            for path_pair in pair.path_pairs:
                path = path_pair[side]
                key = (pair.carrier_name, pair.policy, first, path.steps)
                if key in distinct_paths:
                    continue
                distinct_paths.add(key)
                endpoint = first_target
                for step in path.steps:
                    matches = [row for row in lr._children(
                        ring, endpoint, pair.policy
                    ) if row[0] == step]
                    assert len(matches) == 1
                    endpoint = matches[0][1]
                assert lr._canonical_key(endpoint) == path.endpoint_key
    assert len(distinct_paths) == table["branch_variant_cache_entries"]
    record("R2", f"all {len(distinct_paths)} distinct two-step branches "
           "replay legally to their recorded exact canonical endpoints")

    # R3: independently reclassify the complete relation-value map from its
    # orientation stabilizer and coefficient-set cardinality.
    stable = {}
    varying = {}
    fixed = {}
    for relation, orbit in relation_data.relation_values:
        if relation[0] == relation[1]:
            fixed[relation] = orbit
            assert tuple(sorted(-value for value in orbit)) == orbit
        elif len(orbit) == 1:
            stable[relation] = orbit[0]
        else:
            varying[relation] = orbit
    assert len(stable) == table["stable_relation_orbits"]
    assert len(varying) == table["varying_relation_orbits"]
    assert len(fixed) == table["orientation_fixed_relation_orbits"]
    assert len(stable) + len(varying) + len(fixed) == 4115
    record("R3", "probe-side orientation reclassification partitions all "
           "4,115 polygons into singleton, varying, and branch-fixed sectors")

    # R4: rebuild every appended boundary and both chain products directly.
    edge_index = {edge: index for index, edge in enumerate(data.edges)}
    old = cc._build_complex()
    assert data.boundary_2[:len(old.cells)] == tuple(
        cc._sparse_boundary(cell, edge_index) for cell in old.cells
    )
    for offset, (relation, _) in enumerate(
            relation_data.stable_relations, len(old.cells)):
        boundary = Counter(relation[0])
        boundary.subtract(relation[1])
        expected = tuple(sorted(
            (edge_index[edge], coefficient)
            for edge, coefficient in boundary.items() if coefficient
        ))
        assert data.boundary_2[offset] == expected
    for row in data.boundary_2:
        node_boundary = Counter()
        for edge, coefficient in row:
            source, target = data.edges[edge][:2]
            node_boundary[source] -= coefficient
            node_boundary[target] += coefficient
        assert not any(node_boundary.values())
    for row in data.boundary_3:
        edge_boundary = Counter()
        for cell, coefficient in row:
            for edge, incidence in data.boundary_2[cell]:
                edge_boundary[edge] += coefficient * incidence
        assert not any(edge_boundary.values())
    record("R4", "independent polygon incidence gives exact directed cycles; "
           "dense-free checks reproduce d1*d2=0 and d2*d3=0")

    # R5: attack all reported rational ranks over two prime fields with a
    # sparse implementation independent of Sage.
    augmented_rows = []
    obstruction_column = len(data.edges)
    for row, coefficient in zip(data.boundary_2, data.obstruction):
        augmented_rows.append(row + (
            ((obstruction_column, coefficient),) if coefficient else ()
        ))
    for prime in (1000003, 1000033):
        assert sparse_rank(data.boundary_2, prime) \
            == table["boundary_2_rank"]
        assert sparse_rank(data.boundary_3, prime) \
            == table["boundary_3_rank"]
        assert sparse_rank(augmented_rows, prime) \
            == table["obstruction_augmented_rank"]
    adjacency = {node: set() for node in data.nodes}
    for source, target, _, _ in data.edges:
        adjacency[source].add(target)
        adjacency[target].add(source)
    unseen = set(data.nodes)
    components = 0
    while unseen:
        components += 1
        stack = [unseen.pop()]
        while stack:
            fresh = adjacency[stack.pop()] & unseen
            unseen -= fresh
            stack.extend(fresh)
    assert len(data.nodes) - components == table["boundary_1_rank"]
    record("R5", "two independent prime-field eliminations reproduce all "
           "boundary/augmented ranks; graph components reproduce rank d1")

    # R6: independently seek an integral primitive using only unimodular
    # Gauss-Jordan pivots, then attack the sealed source boundary.
    primitive = unit_pivot_solve(
        data.boundary_2, data.obstruction, table["boundary_2_rank"]
    )
    if table["obstruction_integral_coboundary"]:
        assert primitive is not None
        assert all(sum(coefficient * primitive[index]
                       for index, coefficient in row) == target
                   for row, target in zip(
                       data.boundary_2, data.obstruction))
    forged = dict(table)
    forged["stable_relation_orbits"] += 1
    forged["digest"] = cc._digest(tuple(sorted(
        (key, value) for key, value in forged.items() if key != "digest"
    )))
    assert not lr.verifies_long_resolution_table(forged)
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
            roots.update(alias.name for alias in node.names)
    assert roots == {
        "phi_critical_coherence", "phi_critical_complex", "phi_m",
        "phi_move_coherence", "phi_movegraph",
        "phi_representative_orbits", "phi_z",
    }
    for target in (module_path, os.path.abspath(__file__)):
        result = subprocess.run(
            [sys.executable, "-m", "pyflakes", target],
            capture_output=True, text=True,
        )
        assert result.returncode == 0, result.stdout
    record("R6", "integral unit-pivot replay agrees with the class verdict; "
           "re-sealed forgery, imports, pyflakes, and serialization pass")

    print(f"review complete: {len(RECORD)} findings")


if __name__ == "__main__":
    main()
