#!/usr/bin/env python3
"""Reconstruct K7 two-faces and adjudicate their common-spine TL lifts."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory204_common import ROOT, finalize_panel, seal, write_json
from theory201_math import dyck_pairing, full_binary_trees, tl_generator_pairing, tl_multiply, tree_dyck


def canonical_cycle(cycle):
    cycle = tuple(cycle); n = len(cycle)
    variants = []
    for oriented in (cycle, tuple(reversed(cycle))):
        variants += [oriented[i:] + oriented[:i] for i in range(n)]
    return min(variants)


def induced_cycles(vertex_count, edges, lengths):
    adjacency = [set() for _ in range(vertex_count)]
    for left, right in edges:
        adjacency[left].add(right); adjacency[right].add(left)
    found = set()
    for length in lengths:
        for start in range(vertex_count):
            def visit(path):
                current = path[-1]
                if len(path) == length:
                    if start not in adjacency[current]:
                        return
                    cycle = canonical_cycle(path)
                    edge_count = sum(cycle[j] in adjacency[cycle[i]]
                                     for i in range(length) for j in range(i+1, length))
                    if edge_count == length:
                        found.add(cycle)
                    return
                for target in adjacency[current]:
                    if target < start or target in path:
                        continue
                    visit(path + [target])
            visit([start])
    return sorted(found, key=lambda cycle: (len(cycle), cycle))


def boundary(cycle, edge_index):
    vector = {}
    for left, right in zip(cycle, cycle[1:] + cycle[:1]):
        edge = tuple(sorted((left, right)))
        index = edge_index[edge]
        coefficient = 1 if (left, right) == edge else -1
        vector[index] = vector.get(index, 0) + coefficient
    return {key: Fraction(value) for key, value in vector.items() if value}


def add_scaled(target, source, scalar):
    for key, value in source.items():
        candidate = target.get(key, Fraction(0)) + scalar * value
        if candidate:
            target[key] = candidate
        elif key in target:
            del target[key]


class SparseBasis:
    def __init__(self):
        self.rows = {}

    def reduce(self, vector, combination=None):
        vector = dict(vector); combination = {} if combination is None else dict(combination)
        while vector:
            pivot = min(vector)
            if pivot not in self.rows:
                return vector, combination
            row, row_combination = self.rows[pivot]
            factor = vector[pivot]
            add_scaled(vector, row, -factor)
            add_scaled(combination, row_combination, -factor)
        return vector, combination

    def insert(self, vector, label):
        reduced, combination = self.reduce(vector, {label: Fraction(1)})
        if not reduced:
            return False
        pivot = min(reduced); scale = Fraction(1, 1) / reduced[pivot]
        reduced = {key: value * scale for key, value in reduced.items()}
        combination = {key: value * scale for key, value in combination.items()}
        self.rows[pivot] = (reduced, combination)
        return True


def serial_fraction(value):
    return int(value) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def vertex_boundary_zero(cycle, edges):
    totals = {}
    for left, right in zip(cycle, cycle[1:] + cycle[:1]):
        edge = tuple(sorted((left, right)))
        sign = 1 if (left, right) == edge else -1
        source, target = edges[edge]
        totals[source] = totals.get(source, 0) - sign
        totals[target] = totals.get(target, 0) + sign
    return all(value == 0 for value in totals.values())


def chain_vertex_boundary_zero(chain, ordered_edges):
    totals = {}
    for index, coefficient in chain.items():
        source, target = ordered_edges[index]
        totals[source] = totals.get(source, 0) - coefficient
        totals[target] = totals.get(target, 0) + coefficient
    return all(value == 0 for value in totals.values())


def directed_tl_transitions(packet):
    trees = full_binary_trees(7)
    diagrams = [dyck_pairing(tree_dyck(tree)) for tree in trees]
    diagram_index = {diagram: index for index, diagram in enumerate(diagrams)}
    generators = [tl_generator_pairing(6, index) for index in range(5)]
    inverse_relabel = {old: new for new, old in enumerate(packet["vertex_relabel_new_to_old"])}
    transitions = {}
    for old_source, diagram in enumerate(diagrams):
        for generator_index, generator in enumerate(generators):
            for side, pair in (("L", (generator, diagram)), ("R", (diagram, generator))):
                loops, target = tl_multiply(6, *pair)
                if loops == 0 and target in diagram_index and diagram_index[target] != old_source:
                    source = inverse_relabel[old_source]
                    target_index = inverse_relabel[diagram_index[target]]
                    transitions.setdefault((source, target_index), set()).add((side, generator_index))
    return transitions


def operations_commute(left, right):
    return left[0] != right[0] or abs(left[1] - right[1]) > 1


def commuting_square_witness(cycle, transitions):
    if len(cycle) != 4:
        return None
    for offset in range(4):
        source = cycle[offset]
        first = cycle[(offset+1) % 4]
        sink = cycle[(offset+2) % 4]
        second = cycle[(offset+3) % 4]
        for op_first in transitions.get((source, first), ()):
            for op_second in transitions.get((source, second), ()):
                if (operations_commute(op_first, op_second) and
                        op_second in transitions.get((first, sink), ()) and
                        op_first in transitions.get((second, sink), ())):
                    return {"source": source, "sink": sink,
                            "operations": [list(op_first), list(op_second)]}
    return None


def build(write=False):
    packet = json.loads((ROOT / "theory204-native-k7-tl6-data.json").read_text())
    common = [tuple(row) for row in packet["common_edges"]]
    rotation_only = [tuple(row) for row in packet["rotation_only_edges"]]
    tl_only = [tuple(row) for row in packet["tl_only_edges"]]
    k7_edges, tl_edges = common + rotation_only, common + tl_only
    k7_index = {edge: i for i, edge in enumerate(k7_edges)}
    tl_index = {edge: i for i, edge in enumerate(tl_edges)}
    k7_faces = induced_cycles(132, k7_edges, (4, 5))
    tl_tubes = induced_cycles(132, tl_edges, (3, 4, 5, 6))
    transitions = directed_tl_transitions(packet)
    square_witnesses = {tuple(cycle): commuting_square_witness(cycle, transitions)
                        for cycle in tl_tubes if len(cycle) == 4}
    native_squares = {cycle for cycle, witness in square_witnesses.items() if witness is not None}
    # Candidate dictionary uses induced short cycles.  The stricter native
    # dictionary contains only diamonds certified by commuting TL operations.
    basis = SparseBasis(); square_basis = SparseBasis(); native_square_basis = SparseBasis()
    tube_boundaries = []
    for index, cycle in enumerate(tl_tubes):
        chain = boundary(cycle, tl_index)
        tube_boundaries.append(chain)
        basis.insert(chain, index)
        if len(cycle) == 4:
            square_basis.insert(chain, index)
            if tuple(cycle) in native_squares:
                native_square_basis.insert(chain, index)
    paths = [{int(edge): Fraction(1) for edge in path} for path in packet["root_paths"]]

    def transfer(source_chain):
        target = {}
        for edge_index, coefficient in source_chain.items():
            if edge_index < len(common):
                target[edge_index] = target.get(edge_index, 0) + coefficient
            else:
                left, right = rotation_only[edge_index-len(common)]
                add_scaled(target, paths[right], coefficient)
                add_scaled(target, paths[left], -coefficient)
        return {key: value for key, value in target.items() if value}

    verdicts, lifted, square_lifted, native_lifted = [], 0, 0, 0
    for face_index, cycle in enumerate(k7_faces):
        source = boundary(cycle, k7_index)
        target = transfer(source)
        residual, combination = basis.reduce(target)
        square_residual, _square_combination = square_basis.reduce(target)
        native_residual, native_combination = native_square_basis.reduce(target)
        if not residual:
            lifted += 1
        if not square_residual:
            square_lifted += 1
        if not native_residual:
            native_lifted += 1
        verdicts.append({"face": face_index, "length": len(cycle),
            "vertices": cycle, "source_support": len(source), "transferred_support": len(target),
            "lifted": not residual,
            "square_lifted": not square_residual,
            "native_commuting_square_lifted": not native_residual,
            "native_tube_support": {str(key): serial_fraction(value)
                for key, value in sorted(native_combination.items()) if value}
                if not native_residual else {},
            "tube_support": {str(key): serial_fraction(value) for key, value in sorted(combination.items()) if value}
                if not residual else {},
            "residual": {str(key): serial_fraction(value) for key, value in sorted(residual.items())}})
    # Hostiles: one deleted source edge is no longer a cycle; unsigned face
    # boundaries have nonzero vertex boundary.
    witness = k7_faces[0]
    witness_chain = boundary(witness, k7_index)
    deleted_chain = dict(witness_chain); del deleted_chain[next(iter(deleted_chain))]
    unsigned_chain = {edge: abs(coefficient) for edge, coefficient in witness_chain.items()}
    deleted_nonzero = not chain_vertex_boundary_zero(deleted_chain, k7_edges)
    unsigned_nonzero = not chain_vertex_boundary_zero(unsigned_chain, k7_edges)
    face_counts = {str(length): sum(len(face) == length for face in k7_faces) for length in (4, 5)}
    tube_counts = {str(length): sum(len(face) == length for face in tl_tubes) for length in (3, 4, 5, 6)}
    native_support_sizes = [len(row["native_tube_support"]) for row in verdicts]
    native_coefficients = [value for row in verdicts for value in row["native_tube_support"].values()]
    result = seal({"schema": "Theory204-K7-two-cell-TL-tube-lift-v1",
        "source": {"faces": len(k7_faces), "counts_by_length": face_counts,
                   "edges": len(k7_edges), "boundary_square_zero": all(vertex_boundary_zero(face, {edge: edge for edge in k7_edges}) for face in k7_faces)},
        "receiver": {"candidate_tubes": len(tl_tubes), "counts_by_length": tube_counts,
                     "square_boundary_span_rank": len(square_basis.rows),
                     "native_commuting_squares": len(native_squares),
                     "native_square_span_rank": len(native_square_basis.rows),
                     "short_boundary_span_rank": len(basis.rows), "edges": len(tl_edges)},
        "transfer": "common edge identity; rotation-only edge replaced by root-path(target)-root-path(source)",
        "lifted_faces": lifted, "square_lifted_faces": square_lifted,
        "native_commuting_square_lifted_faces": native_lifted,
        "native_lift_support": {"total": sum(native_support_sizes),
          "maximum": max(native_support_sizes),
          "mean": f"{sum(native_support_sizes)}/{len(native_support_sizes)}",
          "coefficients": sorted(set(native_coefficients), key=str)},
        "obstructed_faces": len(k7_faces)-lifted,
        "verdicts": verdicts,
        "hostiles": {"deleted_face_boundary_nonzero": deleted_nonzero,
                     "unsigned_face_boundary_nonzero": unsigned_nonzero},
        "authority": "exact rational reconstruction; generic lift semantics are separately kernel checked"})
    checks = {"three_hundred_K7_two_faces": len(k7_faces) == 300,
        "only_squares_and_pentagons": set(map(len, k7_faces)) == {4, 5},
        "source_boundary_square_zero": result["source"]["boundary_square_zero"],
        "receiver_has_tubes": len(tl_tubes) > 0, "lift_partition_complete": lifted + result["obstructed_faces"] == 300,
        "at_least_one_candidate_lift": lifted > 0,
        "native_diamonds_registered": len(native_squares) > 0,
        "all_native_lifts_integral": all(isinstance(value, int) for value in native_coefficients),
        "deleted_face_hostile": deleted_nonzero,
        "unsigned_hostile": unsigned_nonzero}
    panel = finalize_panel({"schema": "Theory204-K7-two-cell-lift-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory204-k7-two-cell-lift.json", result)
        write_json(ROOT / "theory204-k7-two-cell-lift-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"],
        "faces": result["source"]["counts_by_length"], "tubes": result["receiver"]["counts_by_length"],
        "lifted": result["lifted_faces"], "square_lifted": result["square_lifted_faces"],
        "native_lifted": result["native_commuting_square_lifted_faces"],
        "obstructed": result["obstructed_faces"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))

if __name__ == "__main__": main()
