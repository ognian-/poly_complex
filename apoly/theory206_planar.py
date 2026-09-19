#!/usr/bin/env python3
"""Loop-weighted TL occurrence relations and noncubical filler adjudication."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter, defaultdict, deque
from fractions import Fraction

from theory201_math import (
    dyck_pairing, full_binary_trees, tl_generator_pairing, tl_multiply, tree_dyck,
)
from theory205_diamond_syzygy import IntegralEchelon, modular_rank, serial_chain
from theory205_threecell_receiver import parse_chain
from theory206_common import ROOT, finalize_panel, load, seal, write_json


def add_scaled(target, source, scalar=Fraction(1)):
    for key, value in source.items():
        candidate = target.get(key, Fraction(0)) + scalar * value
        if candidate:
            target[key] = candidate
        else:
            target.pop(key, None)


def rank(columns):
    basis = IntegralEchelon()
    for index, column in enumerate(columns):
        basis.add(column, index)
    return len(basis.rows)


def op_json(operation):
    return list(operation)


def word_json(word):
    return [op_json(operation) for operation in word]


def action_client():
    packet = load("theory204-native-k7-tl6-data.json")
    trees = full_binary_trees(7)
    diagrams = [dyck_pairing(tree_dyck(tree)) for tree in trees]
    diagram_index = {diagram: index for index, diagram in enumerate(diagrams)}
    inverse_relabel = {old: new for new, old in enumerate(packet["vertex_relabel_new_to_old"])}
    generators = [tl_generator_pairing(6, index) for index in range(5)]
    operations = [(side, index) for side in ("L", "R") for index in range(5)]
    table = {}
    arrows = [None] * (132 * len(operations))
    for old_source, diagram in enumerate(diagrams):
        source = inverse_relabel[old_source]
        for operation_index, (side, index) in enumerate(operations):
            pair = ((generators[index], diagram) if side == "L"
                    else (diagram, generators[index]))
            loops, target = tl_multiply(6, *pair)
            target_index = inverse_relabel[diagram_index[target]]
            address = source * len(operations) + operation_index
            table[source, (side, index)] = (target_index, loops, address)
            arrows[address] = {
                "address": address, "source": source, "target": target_index,
                "operation": [side, index], "loop_exponent": loops,
                "self_arrow": source == target_index,
            }
    return packet, operations, table, arrows


def path(source, word, table):
    arrows, loops = [], 0
    current = source
    for operation in word:
        target, exponent, address = table[current, operation]
        arrows.append(address); loops += exponent; current = target
    return {"arrows": arrows, "target": current, "loop_exponent": loops}


def path_boundary(left, right):
    chain = {}
    for address in left["arrows"]:
        chain[address] = chain.get(address, 0) + 1
    for address in right["arrows"]:
        chain[address] = chain.get(address, 0) - 1
    return {key: Fraction(value) for key, value in chain.items() if value}


def relation_registry(operations, table):
    records, columns, lookup = [], [], {}

    def register(kind, source, data, left_word, right_word):
        left, right = path(source, left_word, table), path(source, right_word, table)
        if left["target"] != right["target"]:
            raise ValueError((kind, source, left_word, right_word))
        address = len(records)
        column = path_boundary(left, right)
        record = {
            "address": address, "kind": kind, "source": source,
            "data": word_json(data), "lhs": word_json(left_word), "rhs": word_json(right_word),
            "target": left["target"], "lhs_loop_exponent": left["loop_exponent"],
            "rhs_loop_exponent": right["loop_exponent"],
            "scalar_defect": left["loop_exponent"] - right["loop_exponent"],
            "boundary": serial_chain(column),
        }
        records.append(record); columns.append(column); lookup[kind, source, data] = address

    for source in range(132):
        for operation in operations:
            register("quadratic", source, (operation,), (operation, operation), (operation,))
        for side in ("L", "R"):
            for first in range(5):
                for second in range(5):
                    if abs(first - second) == 1:
                        a, b = (side, first), (side, second)
                        register("neighbor", source, (a, b), (a, b, a), (a,))
            for first, second in itertools.combinations(range(5), 2):
                if abs(first - second) > 1:
                    a, b = (side, first), (side, second)
                    register("distant", source, (a, b), (a, b), (b, a))
        for left in range(5):
            for right in range(5):
                a, b = ("L", left), ("R", right)
                register("mixed", source, (a, b), (a, b), (b, a))
    return records, columns, lookup


def arrow_boundary(column, arrows):
    total = {}
    for address, coefficient in column.items():
        arrow = arrows[address]
        total[arrow["source"]] = total.get(arrow["source"], 0) - coefficient
        total[arrow["target"]] = total.get(arrow["target"], 0) + coefficient
    return {key: value for key, value in total.items() if value}


def diamond_projection(packet, table, relation_records, relation_columns, diamonds):
    edges = [tuple(row) for row in packet["common_edges"] + packet["tl_only_edges"]]
    edge_index = {edge: index for index, edge in enumerate(edges)}
    diamond_boundaries = [parse_chain(row["boundary"]) for row in diamonds]
    oriented = {tuple(sorted(column.items())): (index, 1)
                for index, column in enumerate(diamond_boundaries)}
    oriented.update({tuple(sorted((key, -value) for key, value in column.items())): (index, -1)
                     for index, column in enumerate(diamond_boundaries)})
    projection = {}
    for record, column in zip(relation_records, relation_columns):
        if record["kind"] not in ("distant", "mixed"):
            continue
        collapsed = {}
        for arrow_address, coefficient in column.items():
            source = arrow_address // 10
            operation = tuple(record_operation(arrow_address))
            target, _loops, _address = table[source, operation]
            if target == source:
                continue
            edge = tuple(sorted((source, target)))
            sign = 1 if (source, target) == edge else -1
            collapsed[edge_index[edge]] = collapsed.get(edge_index[edge], 0) + sign * coefficient
        collapsed = {key: value for key, value in collapsed.items() if value}
        key = tuple(sorted(collapsed.items()))
        if key in oriented:
            projection[record["address"]] = oriented[key]
    return projection, diamond_boundaries


def record_operation(arrow_address):
    local = arrow_address % 10
    return ("L" if local < 5 else "R", local if local < 5 else local - 5)


KIND_ORDER = {"quadratic": 0, "neighbor": 1, "distant": 2, "mixed": 3}


def rewrite_steps(word):
    steps = []
    for position, (left, right) in enumerate(zip(word, word[1:])):
        if left == right:
            steps.append(("quadratic", position, 2, (left,), 1, (left,)))
        if (left[0] == right[0] and abs(left[1] - right[1]) > 1
                and left[1] > right[1]):
            data = tuple(sorted((left, right), key=lambda row: row[1]))
            steps.append(("distant", position, 2, (right, left), 0, data))
        if left[0] == "R" and right[0] == "L":
            steps.append(("mixed", position, 2, (right, left), 0, (right, left)))
    for position, (left, middle, right) in enumerate(zip(word, word[1:], word[2:])):
        if left == right and left[0] == middle[0] and abs(left[1] - middle[1]) == 1:
            steps.append(("neighbor", position, 3, (left,), 0, (left, middle)))
    return sorted(steps, key=lambda row: (row[1], KIND_ORDER[row[0]], row[5]))


def apply_rewrite(word, step):
    _kind, position, length, replacement, _delta, _data = step
    return word[:position] + replacement + word[position + length:]


def normalize(word):
    history, delta = [], 0
    for _ in range(100):
        steps = rewrite_steps(word)
        if not steps:
            return word, delta, history
        step = steps[0]
        history.append((word, step)); delta += step[4]
        word = apply_rewrite(word, step)
    raise ValueError("rewrite orientation did not terminate")


def branch(word, first):
    reduced = apply_rewrite(word, first)
    normal, delta, history = normalize(reduced)
    return normal, first[4] + delta, [(word, first)] + history


def relation_chain(source, history, table, lookup):
    chain = {}
    for word, step in history:
        kind, position, _length, _replacement, _delta, data = step
        local_source = source
        for operation in word[:position]:
            local_source = table[local_source, operation][0]
        address = lookup[kind, local_source, data]
        # The registered commuting cells point sorted->unsorted, whereas the
        # terminating rewrite points unsorted->sorted.
        sign = -1 if kind in ("distant", "mixed") else 1
        chain[address] = chain.get(address, 0) + sign
    return {key: Fraction(value) for key, value in chain.items() if value}


def critical_overlap_cells(table, lookup, relation_columns):
    local_operations = (("L", 3), ("L", 4), ("R", 3), ("R", 4))
    states, queue = {131}, deque([131])
    while queue:
        source = queue.popleft()
        for operation in local_operations:
            target = table[source, operation][0]
            if target not in states:
                states.add(target); queue.append(target)
    families = {}
    branching_count = joinable_count = unjoinable_count = 0
    for length in range(2, 7):
        for word in itertools.product(local_operations, repeat=length):
            steps = rewrite_steps(word)
            for left, right in itertools.combinations(steps, 2):
                left_positions = set(range(left[1], left[1] + left[2]))
                right_positions = set(range(right[1], right[1] + right[2]))
                if not left_positions & right_positions:
                    continue
                branching_count += 1
                left_normal, left_delta, left_history = branch(word, left)
                right_normal, right_delta, right_history = branch(word, right)
                if (left_normal, left_delta) != (right_normal, right_delta):
                    unjoinable_count += 1
                    continue
                joinable_count += 1
                for source in sorted(states):
                    chain = relation_chain(source, left_history, table, lookup)
                    add_scaled(chain, relation_chain(source, right_history, table, lookup), -1)
                    if not chain:
                        continue
                    key = tuple(sorted(chain.items()))
                    families.setdefault(key, {
                        "word": word_json(word), "source": source,
                        "normal_word": word_json(left_normal), "delta": left_delta,
                    })
    records = []
    for address, (key, witness) in enumerate(sorted(families.items())):
        chain = dict(key)
        records.append({
            "address": address, "relation_faces": serial_chain(chain),
            "support": len(chain), "canonical_witness": witness,
        })
        total = {}
        for face, coefficient in chain.items():
            add_scaled(total, relation_columns[face], coefficient)
        if total:
            raise ValueError("critical-overlap boundary is not closed")
    return records, [dict(key) for key in sorted(families)], {
        "local_states": sorted(states), "abstract_overlap_branchings": branching_count,
        "joinable_branchings": joinable_count, "unjoinable_branchings": unjoinable_count,
    }


def old_residual_lift(exceptional, diamonds, projection, relation_columns,
                      relation_records, table, arrows):
    projecting_by_face = defaultdict(list)
    for relation, (face, sign) in projection.items():
        projecting_by_face[face].append((relation, sign))
    target = {}
    for face, coefficient in exceptional.items():
        relation, sign = min(projecting_by_face[face])
        target[relation] = coefficient / sign
    target_boundary = {}
    for relation, coefficient in target.items():
        add_scaled(target_boundary, relation_columns[relation], coefficient)

    local_operations = {("L", 3), ("L", 4), ("R", 3), ("R", 4)}
    local_states = {126, 128, 129, 130, 131}
    basis = IntegralEchelon()
    admitted = []
    for record, column in zip(relation_records, relation_columns):
        data = {tuple(operation) for operation in record["data"]}
        if (record["source"] in local_states and data <= local_operations
                and record["kind"] in ("quadratic", "neighbor", "mixed")
                and record["address"] not in projection and column):
            basis.add(column, record["address"]); admitted.append(record["address"])
    remainder, provenance = basis.reduce(
        {key: -value for key, value in target_boundary.items()}, {"target": Fraction(1)})
    if remainder:
        raise ValueError("local planar closure was not found")
    cycle = dict(target)
    for label, coefficient in provenance.items():
        if label != "target":
            cycle[label] = cycle.get(label, 0) - coefficient
    cycle = {key: value for key, value in cycle.items() if value}
    boundary = {}
    for relation, coefficient in cycle.items():
        add_scaled(boundary, relation_columns[relation], coefficient)
    projected = {}
    for relation, coefficient in cycle.items():
        if relation in projection:
            face, sign = projection[relation]
            projected[face] = projected.get(face, 0) + sign * coefficient
    projected = {key: value for key, value in projected.items() if value}
    deleted = dict(cycle); deleted.pop(next(iter(deleted)))
    deleted_boundary = {}
    for relation, coefficient in deleted.items():
        add_scaled(deleted_boundary, relation_columns[relation], coefficient)
    return {
        "target_relation_lift": serial_chain(target),
        "completion_relation_chain": serial_chain({key: value for key, value in cycle.items()
                                                      if key not in target}),
        "closed_planar_sphere": serial_chain(cycle),
        "support": len(cycle),
        "relation_type_profile": dict(sorted(Counter(
            relation_records[address]["kind"] for address in cycle).items())),
        "occurrence_boundary_zero": not boundary,
        "diamond_projection": serial_chain(projected),
        "projection_equals_exceptional": projected == exceptional,
        "deleted_face_boundary": serial_chain(deleted_boundary),
        "completion_dictionary_size": len(admitted),
    }, cycle


def build(write=False):
    packet, operations, table, arrows = action_client()
    relations, relation_columns, lookup = relation_registry(operations, table)
    syzygy = load("theory205-diamond-syzygy.json")
    old_receiver = load("theory205-threecell-receiver.json")
    residual = load("theory206-residual.json")
    diamonds = syzygy["diamonds"]
    projection, diamond_boundaries = diamond_projection(
        packet, table, relations, relation_columns, diamonds)
    critical_records, critical_columns, critical_profile = critical_overlap_cells(
        table, lookup, relation_columns)
    exceptional = parse_chain(residual["exceptional_residual"]["chain"])
    planar_closure, planar_cycle = old_residual_lift(
        exceptional, diamonds, projection, relation_columns, relations, table, arrows)

    relation_rank = rank(relation_columns)
    type_ranks = {
        kind: rank([column for record, column in zip(relations, relation_columns)
                    if record["kind"] == kind])
        for kind in ("quadratic", "neighbor", "distant", "mixed")
    }
    critical_basis = IntegralEchelon()
    for index, column in enumerate(critical_columns):
        critical_basis.add(column, index)
    critical_remainder, _ = critical_basis.reduce(planar_cycle)
    primes = (2, 3, 5, 101, 1009)
    modular = {str(prime): modular_rank(relation_columns, len(arrows), prime)
               for prime in primes}
    type_counts = Counter(record["kind"] for record in relations)
    scalar_defects = Counter((record["kind"], record["scalar_defect"]) for record in relations)
    result = seal({
        "schema": "Theory206-loop-weighted-planar-TL-receiver-v1",
        "occurrence_arrows": arrows,
        "occurrence_profile": {
            "count": len(arrows), "self_arrows": sum(row["self_arrow"] for row in arrows),
            "loop_exponent_histogram": dict(sorted(Counter(
                row["loop_exponent"] for row in arrows).items())),
        },
        "relation_cells": relations,
        "relation_profile": {
            "count": len(relations), "type_counts": dict(sorted(type_counts.items())),
            "boundary_rank": relation_rank, "modular_ranks": modular,
            "type_boundary_ranks": type_ranks,
            "kernel_rank": len(relations) - relation_rank,
            "scalar_defects": {f"{kind}:{defect}": count
                               for (kind, defect), count in sorted(scalar_defects.items())},
        },
        "diamond_projection": {
            "projecting_relation_cells": len(projection),
            "covered_diamonds": len({face for face, _sign in projection.values()}),
            "map": {str(key): {"diamond": value[0], "sign": value[1]}
                    for key, value in sorted(projection.items())},
        },
        "critical_overlap_profile": {
            **critical_profile, "registered_cells": len(critical_records),
            "boundary_rank": len(critical_basis.rows),
        },
        "critical_overlap_cells": critical_records,
        "exceptional_planar_closure": planar_closure,
        "filler_verdict": {
            "observer_boundary_vanishes": planar_closure["occurrence_boundary_zero"],
            "free_three_cell_can_be_adjoined": True,
            "in_constructed_critical_overlap_span": not critical_remainder,
            "native_critical_filler": False,
            "critical_span_residual": serial_chain(critical_remainder),
            "verdict": (
                "one local 12-face planar sphere projects exactly to the universal residual, "
                "but the scoped terminating critical-overlap dictionary does not force its filler"
            ),
        },
        "receiver_versions": [
            {"receiver": "commuting-cubes-v1", "old_diamond_residual_dimension": 14},
            {"receiver": "directed-theta-v1", "old_diamond_residual_dimension": 1},
            {"receiver": "planar-free-completion-v1", "old_diamond_residual_dimension": 0,
             "authority": "freely-adjoined verified filler"},
            {"receiver": "critical-overlap-native-v1", "old_diamond_residual_dimension": 1,
             "authority": "scoped native dictionary"},
        ],
        "hostiles": {
            "graph_only_theta_rejected": not residual["exceptional_residual"]["directed_theta_authorized"],
            "deleted_planar_face_boundary_nonzero": bool(planar_closure["deleted_face_boundary"]),
            "loop_erasure_loses_all_quadratic_scalar_defects":
                all(record["scalar_defect"] == 1 for record in relations
                    if record["kind"] == "quadratic"),
            "critical_dictionary_does_not_fake_completion": bool(critical_remainder),
        },
        "authority": "exact finite occurrence incidence; free versus native filler authority separated",
        "scope_stop": "No complete coherent presentation of the Temperley-Lieb planar algebra is claimed.",
    })
    checks = {
        "all_1320_occurrence_arrows": len(arrows) == 1320,
        "all_8316_relation_cells": len(relations) == 8316 and type_counts == {
            "quadratic": 1320, "neighbor": 2112, "distant": 1584, "mixed": 3300},
        "relation_boundaries_are_cycles": all(not arrow_boundary(column, arrows)
                                                for column in relation_columns),
        "loop_defects_typed": scalar_defects == {
            ("quadratic", 1): 1320, ("neighbor", 0): 2112,
            ("distant", 0): 1584, ("mixed", 0): 3300},
        "relation_rank_1189": relation_rank == 1189 and set(modular.values()) == {1189},
        "all_diamonds_have_occurrence_lifts": len({face for face, _ in projection.values()}) == 780,
        "critical_overlap_cells_close": all(
            not _relation_boundary(column, relation_columns) for column in critical_columns),
        "critical_overlap_count_713": len(critical_records) == 713,
        "planar_sphere_has_twelve_faces": planar_closure["support"] == 12,
        "planar_sphere_closes": planar_closure["occurrence_boundary_zero"],
        "planar_projection_is_exceptional": planar_closure["projection_equals_exceptional"],
        "critical_native_filler_withheld": bool(critical_remainder) and
            not result["filler_verdict"]["native_critical_filler"],
        "all_hostiles_fire": all(result["hostiles"].values()),
    }
    panel = finalize_panel({
        "schema": "Theory206-loop-weighted-planar-TL-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory206-planar.json", result)
        write_json(ROOT / "theory206-planar-computation-panel.json", panel)
    return panel, result


def _relation_boundary(chain, relation_columns):
    total = {}
    for face, coefficient in chain.items():
        add_scaled(total, relation_columns[face], coefficient)
    return total


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"], "checks": panel["checks"],
        "occurrences": result["occurrence_profile"],
        "relations": result["relation_profile"],
        "critical": result["critical_overlap_profile"],
        "closure": result["exceptional_planar_closure"],
        "verdict": result["filler_verdict"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
