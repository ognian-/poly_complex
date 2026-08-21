"""Independent read-only attack on Experiment 229 / Work 2-30."""

from collections import Counter
import ast
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import phi_bounded_completion as bc
from apoly import phi_critical_coherence as crit
from apoly import phi_critical_complex as cc
from apoly import phi_move_coherence as coh


def check(label, condition, detail=""):
    if not condition:
        raise AssertionError(f"REVIEW FAILED: {label} {detail}")
    print(f"review ok - {label}{(' - ' + detail) if detail else ''}")


def _rank_mod(rows, prime):
    pivots = {}
    for sparse in rows:
        row = {index: value % prime for index, value in sparse
               if value % prime}
        while row:
            pivot = min(row)
            if pivot not in pivots:
                inverse = pow(row[pivot], prime - 2, prime)
                row = {index: value * inverse % prime
                       for index, value in row.items() if value % prime}
                pivots[pivot] = row
                break
            factor = row[pivot]
            basis = pivots[pivot]
            for index, value in basis.items():
                result = (row.get(index, 0) - factor * value) % prime
                if result:
                    row[index] = result
                else:
                    row.pop(index, None)
    return len(pivots)


def _graph_components(nodes, edges):
    adjacency = {node: set() for node in nodes}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    unseen = set(nodes)
    count = 0
    while unseen:
        count += 1
        stack = [unseen.pop()]
        while stack:
            current = stack.pop()
            fresh = adjacency[current] & unseen
            unseen -= fresh
            stack.extend(fresh)
    return count


def main():
    table = bc.bounded_completion_table()
    data = bc._completion_data()
    search = data.search
    base = data.base_complex
    completed = data.completed_complex

    # R1: regroup the 36 source pairs without trusting serialized orbit rows.
    orbit_keys = Counter()
    covered = set()
    for pair in search.input_pairs:
        images = []
        source = pair.source
        for automorphism in crit._transported_automorphisms(source):
            vertex_map = dict(zip(source.vertices, automorphism))
            image = tuple(sorted((
                tuple(coh.transport_step(pair.step_a, vertex_map)),
                tuple(coh.transport_step(pair.step_b, vertex_map)),
            ), key=crit._step_key))
            images.append(image)
        key = (pair.carrier_name, pair.policy,
               min(images, key=cc._sort_key))
        orbit_keys[key] += 1
        covered.add((pair.carrier_name, pair.policy,
                     tuple(pair.step_a), tuple(pair.step_b)))
    check("R1 independently regroups all misses into six 6-orbits",
          len(covered) == 36 and len(orbit_keys) == 6
          and set(orbit_keys.values()) == {6})

    # R2: rebuild minimal candidate intersections from the retained complete
    # branch outputs at the selected stratum.
    meetings = 0
    for row in search.orbit_completions:
        by_depth = Counter()
        for left, right in row.path_pairs:
            if left.endpoint != right.endpoint:
                raise AssertionError("a retained pair lost its endpoint")
            by_depth[(left.depth + right.depth,
                      max(left.depth, right.depth))] += 1
        if by_depth != Counter({(5, 3): 8}):
            raise AssertionError("a representative witness stratum moved")
        meetings += sum(by_depth.values())
    check("R2 independently recounts all first-depth witnesses",
          meetings == 48 and table["weighted_minimal_witnesses"] == 288)

    # R3: classify the sealed coefficient sets independently.
    stable = []
    varying = []
    fixed = []
    for relation, values in data.relation_values:
        if relation[0] == relation[1]:
            fixed.append((relation, values))
        elif len(values) == 1:
            stable.append((relation, values))
        else:
            varying.append((relation, values))
    check("R3 independently recovers the 0/36/0 descent split",
          not stable and len(varying) == 36 and not fixed
          and Counter(map(lambda row: len(row[1]), varying))
          == Counter({2: 12, 3: 24}))

    # R4: reconstruct the exact path graph Euler cycle rank and every signed
    # boundary directly, without using the module's graph profile.
    polygon_indices = tuple(index for index, kind
                            in enumerate(base.cell_kinds)
                            if kind == "long_relation")
    path_edges = tuple(base.cells[index] for index in polygon_indices)
    path_nodes = {path for edge in path_edges for path in edge}
    path_components = _graph_components(path_nodes, path_edges)
    cycle_rank = len(path_edges) - len(path_nodes) + path_components
    check("R4 path graph and direct incidence certify 649 small syzygies",
          cycle_rank == 649
          and len(data.polygon_cycle_rows) == cycle_rank
          and all(not bc._sparse_sum(base.boundary_2, row)
                  for row in data.polygon_cycle_rows)
          and len(data.kernel_completion_rows) == 756
          and all(not bc._sparse_sum(base.boundary_2, row)
                  for row in data.kernel_completion_rows))

    # R5: two independent finite fields attack both exact boundary ranks;
    # graph components independently recover rank d1.
    ranks = tuple((
        _rank_mod(completed.boundary_2, prime),
        _rank_mod(completed.boundary_3, prime),
    ) for prime in (1000003, 1000033))
    graph_components = _graph_components(
        completed.nodes,
        tuple((edge[0], edge[1]) for edge in completed.edges),
    )
    check("R5 prime ranks and graph rank reproduce exact algebra",
          ranks == ((1387, 760), (1387, 760))
          and len(completed.nodes) - graph_components == 967
          and table["betti_0_to_3"] == (2, 141, 0, 0))

    # R6: attack higher-cell closure, the zero-class verdict, source
    # boundaries, and a semantic re-seal.
    closure = tuple(
        sum(coefficient * completed.obstruction[index]
            for index, coefficient in row)
        for row in completed.boundary_3
    )
    forged = dict(table)
    forged["new_stable_relation_orbits"] = 1
    forged["digest"] = cc._digest(tuple(sorted(
        (key, value) for key, value in forged.items() if key != "digest"
    )))
    source_path = os.path.join(
        os.path.dirname(__file__), "..", "apoly",
        "phi_bounded_completion.py",
    )
    source = open(source_path, encoding="utf-8").read()
    tree = ast.parse(source)
    search_source = ast.get_source_segment(
        source, next(node for node in tree.body
                     if isinstance(node, ast.FunctionDef)
                     and node.name == "_minimal_path_pairs"),
    )
    check("R6 closure, exact verdict, forgery, and source boundary pass",
          not any(closure)
          and table["obstruction_integral_coboundary"]
          and not bc.verifies_bounded_completion_table(forged)
          and "anomaly" not in search_source
          and "coefficient" not in search_source)

    print("independent review passed: 6 findings")


if __name__ == "__main__":
    main()
