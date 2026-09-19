#!/usr/bin/env python3
"""Exact integral relation module of the 780 native TL6 diamonds."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from fractions import Fraction

from theory204_k7_two_lift import (
    add_scaled,
    boundary,
    chain_vertex_boundary_zero,
    directed_tl_transitions,
    induced_cycles,
    operations_commute,
)
from theory205_common import ROOT, finalize_panel, seal, write_json


def modular_rank(columns, row_count, prime):
    """Sparse column rank over F_prime."""
    pivots = {}
    for column in columns:
        vector = {key: int(value) % prime for key, value in column.items()
                  if int(value) % prime}
        while vector:
            pivot = min(vector)
            if pivot not in pivots:
                inverse = pow(vector[pivot], -1, prime)
                pivots[pivot] = {key: value * inverse % prime
                                 for key, value in vector.items() if value * inverse % prime}
                break
            factor = vector[pivot]
            for key, value in pivots[pivot].items():
                updated = (vector.get(key, 0) - factor * value) % prime
                if updated:
                    vector[key] = updated
                else:
                    vector.pop(key, None)
    assert all(0 <= pivot < row_count for pivot in pivots)
    return len(pivots)


class IntegralEchelon:
    """Rational echelon form retaining integral dependency provenance."""

    def __init__(self):
        self.rows = {}
        self.selected = []
        self.raw_pivots = []

    def reduce(self, vector, provenance=None):
        vector = dict(vector)
        provenance = {} if provenance is None else dict(provenance)
        while vector:
            pivot = min(vector)
            if pivot not in self.rows:
                return vector, provenance
            row, relation = self.rows[pivot]
            factor = vector[pivot]
            add_scaled(vector, row, -factor)
            add_scaled(provenance, relation, -factor)
        return vector, provenance

    def add(self, vector, label):
        reduced, provenance = self.reduce(vector, {label: Fraction(1)})
        if not reduced:
            return False, provenance
        pivot = min(reduced)
        raw = reduced[pivot]
        scale = Fraction(1) / raw
        self.rows[pivot] = (
            {key: value * scale for key, value in reduced.items()},
            {key: value * scale for key, value in provenance.items()},
        )
        self.selected.append(label)
        self.raw_pivots.append(raw)
        return True, None


def serial_chain(chain):
    return {str(key): int(value) if value.denominator == 1
            else f"{value.numerator}/{value.denominator}"
            for key, value in sorted(chain.items()) if value}


def commuting_square_witnesses(cycle, transitions):
    """All operation-level diamond witnesses, in deterministic order."""
    witnesses = set()
    for offset in range(4):
        source = cycle[offset]
        first = cycle[(offset + 1) % 4]
        sink = cycle[(offset + 2) % 4]
        second = cycle[(offset + 3) % 4]
        for op_first in sorted(transitions.get((source, first), ())):
            for op_second in sorted(transitions.get((source, second), ())):
                if (operations_commute(op_first, op_second)
                        and op_second in transitions.get((first, sink), ())
                        and op_first in transitions.get((second, sink), ())):
                    witnesses.add((source, sink, op_first, op_second))
    return sorted(witnesses)


def build(write=False):
    packet = json.loads((ROOT / "theory204-native-k7-tl6-data.json").read_text())
    edges = [tuple(row) for row in packet["common_edges"] + packet["tl_only_edges"]]
    edge_index = {edge: index for index, edge in enumerate(edges)}
    transitions = directed_tl_transitions(packet)
    induced = induced_cycles(132, edges, (4,))
    diamonds = []
    for cycle in induced:
        witnesses = commuting_square_witnesses(cycle, transitions)
        if not witnesses:
            continue
        supports_mixed = any(left[0] != right[0]
                             for _source, _sink, left, right in witnesses)
        supports_same = any(left[0] == right[0]
                            for _source, _sink, left, right in witnesses)
        kind = ("mixed-and-same" if supports_mixed and supports_same else
                "mixed-only" if supports_mixed else "same-only")
        diamonds.append({"cycle": cycle, "witnesses": witnesses, "kind": kind,
                         "supports_mixed": supports_mixed,
                         "supports_same": supports_same})

    columns = [boundary(row["cycle"], edge_index) for row in diamonds]
    echelon = IntegralEchelon()
    syzygies = []
    for index, column in enumerate(columns):
        independent, relation = echelon.add(column, index)
        if not independent:
            syzygies.append(relation)

    def relation_boundary(relation):
        result = {}
        for diamond, coefficient in relation.items():
            add_scaled(result, columns[diamond], coefficient)
        return result

    mixed_columns = [column for column, row in zip(columns, diamonds)
                     if row["supports_mixed"]]
    same_columns = [column for column, row in zip(columns, diamonds)
                    if row["supports_same"]]
    primes = (2, 3, 5, 101, 1009)
    modular = {str(prime): modular_rank(columns, len(edges), prime) for prime in primes}
    mixed_modular = {str(prime): modular_rank(mixed_columns, len(edges), prime)
                     for prime in primes}
    same_modular = {str(prime): modular_rank(same_columns, len(edges), prime)
                    for prime in primes}

    coefficients = [value for relation in syzygies for value in relation.values()]
    supports = [len(relation) for relation in syzygies]
    kinds = Counter(row["kind"] for row in diamonds)
    unsigned_first = {index: abs(value) for index, value in columns[0].items()}
    deleted_rank = modular_rank(columns[:-1], len(edges), 101)
    all_square_columns = [boundary(cycle, edge_index) for cycle in induced]
    result = seal({
        "schema": "Theory205-TL6-diamond-syzygy-v1",
        "carrier": {"vertices": 132, "edges": len(edges),
                    "graph_cycle_rank": len(edges) - 132 + 1},
        "diamonds": [
            {"address": index, "vertices": row["cycle"], "kind": row["kind"],
             "witnesses": [{"source": source, "sink": sink,
                             "operations": [list(left), list(right)]}
                            for source, sink, left, right in row["witnesses"]],
             "boundary": serial_chain(columns[index])}
            for index, row in enumerate(diamonds)
        ],
        "diamond_count": len(diamonds),
        "diamond_types": dict(sorted(kinds.items())),
        "boundary_rank": len(echelon.rows),
        "pivot_diamonds": echelon.selected,
        "pivot_edges": sorted(echelon.rows),
        "unit_pivot_certificate": all(abs(value) == 1 for value in echelon.raw_pivots),
        "modular_ranks": modular,
        "mixed_side_ranks": {"count": len(mixed_columns), "modular": mixed_modular},
        "same_side_distant_ranks": {"count": len(same_columns), "modular": same_modular},
        "syzygy_rank": len(syzygies),
        "syzygies": [
            {"address": index, "support": serial_chain(relation)}
            for index, relation in enumerate(syzygies)
        ],
        "syzygy_profile": {
            "support_min": min(supports), "support_max": max(supports),
            "support_total": sum(supports),
            "support_histogram": {str(key): value for key, value in sorted(Counter(supports).items())},
            "coefficient_histogram": {str(key): value for key, value in sorted(Counter(coefficients).items())},
            "all_integral": all(value.denominator == 1 for value in coefficients),
            "coefficient_set": sorted({int(value) for value in coefficients}),
        },
        "integral_verdict": (
            "unit pivot minor and integral echelon data certify that native diamond boundaries "
            "span the saturated integral TL6 cycle lattice; the recorded 435 relations form an "
            "integral kernel basis"
        ),
        "hostiles": {
            "all_induced_squares": len(induced),
            "operation_erasure_spurious_squares": len(induced) - len(diamonds),
            "operation_erasure_kernel_rank": len(induced) - len(echelon.rows),
            "one_diamond_deleted_rank": deleted_rank,
            "one_diamond_deleted_kernel_rank": len(diamonds) - 1 - deleted_rank,
            "unsigned_first_boundary_is_cycle": chain_vertex_boundary_zero(unsigned_first, edges),
        },
        "authority": "exact integral reconstruction with independent finite-field rank checks",
    })
    checks = {
        "exactly_780_native_diamonds": len(diamonds) == 780,
        "diamond_boundaries_are_cycles": all(chain_vertex_boundary_zero(column, edges)
                                              for column in columns),
        "rational_rank_345": len(echelon.rows) == 345,
        "five_modular_ranks_345": set(modular.values()) == {345},
        "syzygy_rank_435": len(syzygies) == 435,
        "every_recorded_syzygy_closes": all(not relation_boundary(row) for row in syzygies),
        "integral_pm_one_kernel_basis": result["syzygy_profile"]["all_integral"] and
            result["syzygy_profile"]["coefficient_set"] == [-1, 1],
        "unit_pivot_saturation_certificate": result["unit_pivot_certificate"],
        "mixed_interchange_alone_spans_cycles": set(mixed_modular.values()) == {345},
        "same_side_family_is_incomplete": set(same_modular.values()) == {278},
        "deleted_diamond_reduces_nullity": result["hostiles"]["one_diamond_deleted_kernel_rank"] == 434,
        "unsigned_hostile_not_cycle": not result["hostiles"]["unsigned_first_boundary_is_cycle"],
        "operation_erasure_adds_84_spurious": result["hostiles"]["operation_erasure_spurious_squares"] == 84,
    }
    panel = finalize_panel({
        "schema": "Theory205-diamond-syzygy-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory205-diamond-syzygy.json", result)
        write_json(ROOT / "theory205-diamond-syzygy-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"], "checks": panel["checks"],
        "diamonds": result["diamond_count"], "rank": result["boundary_rank"],
        "syzygies": result["syzygy_rank"], "types": result["diamond_types"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
