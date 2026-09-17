#!/usr/bin/env python3
"""Theory 176, Claims 53--88: full arity-eight associahedral certificate.

The phase rebuilds K8 from the rooted nonagon, computes the exact rational
Stasheff boundary from m2,...,m7, and retains algebraic kernels, support nerves,
the t=1/2 exit map, the independent t=0 chart, and path-resolved compositions.
"""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter
from fractions import Fraction as Q

from theory169_transfer_lab import rank as qrank
from theory172_structural_k7 import SparseTransfer
from theory174_symbolic import ONE, pfactor_rational, qstr
from theory175_certificate_persistence import nullspace_mod, pair_span_rank, rank_mod
from theory175_differential_relift import (
    Rat, RationalContraction, RationalSparseTransfer, add, rank as rrank,
    serial_rat, serial_vector, specialized,
)
from theory176_common import ROOT, digest, finalize_panel, write_claims, write_json
from theory176_path_lab import build_precommit, composition_paths, serial_path_ledger


PANEL = ROOT / "theory176-K8-certificate-panel.json"
PACKET = ROOT / "theory176-K8-certificate.json"
CARRIER = ROOT / "theory176-K8-incidence-carrier.json"
CERTS = ROOT / "theory176-K8-certificate-states.json"
PATHS = ROOT / "theory176-composition-path-ledger.json"
MODEL = ROOT / "theory176-path-model-precommit.json"
HOSTILE = ROOT / "theory176-K8-hostile-controls.json"

ROWS = (
    (11301,"K8-arity-domain","Arity-eight transfer domain","The successor computes the complete arity-eight Stasheff boundary of the frozen rational differential family."),
    (11302,"twenty-seven-K8-facets","Twenty-seven K8 facets","All twenty-seven outer-inner-slot compositions with outer plus inner equal to nine are retained."),
    (11303,"m2-through-m7","Operations m2 through m7","Every operation needed by the arity-eight boundary is computed exactly over Q(t)."),
    (11304,"K8-sparse-join","Exhaustive K8 sparse join","Every nonzero inner-output/outer-input join is enumerated before cancellation."),
    (11305,"K8-candidate-words","K8 candidate words","Sparse joining exposes 4,996 candidate input words, including internally cancelling candidates."),
    (11306,"K8-supported-words","K8 supported words","After exact within-facet cancellation, 4,984 words carry a nonzero addressed facet value."),
    (11307,"K8-face-terms","K8 face-term census","The active boundary contains exactly 12,568 nonzero word-by-facet terms."),
    (11308,"signed-K8-identity","Signed K8 identity","The complete signed twenty-seven-facet boundary vanishes exactly on every candidate word."),
    (11309,"all-K8-facets-active","All K8 facets active","Every addressed K8 facet acts nontrivially on the generic chart."),
    (11310,"unsigned-K8-control","Unsigned K8 hostile control","Erasing Koszul signs leaves 1,560 nonzero residual words."),
    (11311,"deleted-K8-control","Deleted-facet K8 control","Deleting the first active facet leaves 872 nonzero signed residual words."),
    (11312,"nonagon-carrier","Rooted nonagon carrier","The six-dimensional K8 is reconstructed from all twenty-seven nonagon diagonals."),
    (11313,"K8-noncrossing-poset","K8 noncrossing face poset","Every cell is a pairwise noncrossing diagonal set ordered by reverse inclusion."),
    (11314,"K8-f-vector","Complete K8 f-vector","The exact face vector is (429,1287,1485,825,225,27,1)."),
    (11315,"K8-vertices","K8 parenthesization vertices","The carrier has 429 maximal noncrossing sets, matching the eight-input Catalan count."),
    (11316,"K8-edges","K8 rotation edges","The carrier has 1,287 elementary rotation edges."),
    (11317,"K8-boundary-square","K8 cellular boundary square","All five consecutive oriented cellular boundary composites vanish entrywise."),
    (11318,"K8-F2-ranks","K8 F2 cellular ranks","Sparse elimination over F2 gives ranks (428,859,626,199,26,1)."),
    (11319,"K8-F3-ranks","K8 F3 cellular ranks","Independent sparse elimination over F3 gives the same rank vector."),
    (11320,"K8-ball-homology","K8 ball homology","The complete carrier has only one degree-zero homology class over F2 and F3."),
    (11321,"K8-boundary-H5","K8 boundary class","Deleting the top cell leaves one additional fundamental class in degree five."),
    (11322,"K8-top-filler","Native K8 top filler","The unique six-cell kills the boundary fundamental class."),
    (11323,"K8-address-bijection","K8 address/diagonal bijection","The twenty-seven operation addresses are bijective with the twenty-seven nonagon diagonals."),
    (11324,"K8-facet-products","K8 facet products","Every facet retains its product type K_inner times K_outer."),
    (11325,"K8-certificate-kernels","K8 algebraic kernels","Every supported word receives the exact rank and nullity of its active facet-contribution map."),
    (11326,"K8-distinguished-boundary","K8 distinguished certificate","The all-ones active-facet chain lies in every exact signed kernel."),
    (11327,"K8-higher-excess","K8 higher certificate excess","Kernel directions beyond pair-generated cancellations are counted rather than collapsed."),
    (11328,"K8-support-nerves","K8 support nerves","Every distinct active-facet mask is realized as its exact noncrossing compatibility nerve."),
    (11329,"K8-support-F2","K8 support F2 homology","Every support nerve receives exact F2 Betti numbers."),
    (11330,"K8-support-F3","K8 support F3 homology","Every support nerve receives exact F3 Betti numbers and a torsion-shadow comparison."),
    (11331,"K8-half-wall","K8 half-wall divisor","The only safe numerator wall of the rational K8 coefficients is t=1/2; t=0 is also the frozen chart pole."),
    (11332,"K8-exit-maps","K8 half-wall exit maps","Every distinct support deletion at t=1/2 receives exact induced homology-map ranks."),
    (11333,"K8-zero-chart","K8 zero-chart vacuity","The independently reduced t=0 chart has m5=m6=m7=0 and hence a vacuous arity-eight boundary."),
    (11334,"pre-K8-model-freeze","Pre-K8 model freeze","The path-sensitive model is fitted and digest-frozen on K7 before K8 wall labels are evaluated."),
    (11335,"K8-observer-filler-split","K8 observer/native-filler split","Signed observer vanishing, certificate topology, and availability of the native top cell remain distinct predicates."),
    (11336,"K8-certificate-synthesis","K8 certificate synthesis","The K7 construction generalizes nontrivially to a complete exact K8 incidence, transfer, wall, and certificate object."),
)


def diagonals(vertices=9):
    return tuple((i, j) for i in range(vertices) for j in range(i + 1, vertices)
                 if j != i + 1 and not (i == 0 and j == vertices - 1))


def crossing(left, right):
    if len(set(left + right)) < 4: return False
    i, j = left; k, ell = right
    return i < k < j < ell or k < i < ell < j


def noncrossing(indices, ds):
    return all(not crossing(ds[a], ds[b]) for a, b in itertools.combinations(indices, 2))


def face_id(indices): return "top" if not indices else "d" + ".".join(map(str, indices))


def build_carrier():
    ds = diagonals(); index = {diagonal: i for i, diagonal in enumerate(ds)}
    sets = {size: tuple(combo for combo in itertools.combinations(range(len(ds)), size) if noncrossing(combo, ds)) for size in range(7)}
    faces = []; by_dimension = {dimension: [] for dimension in range(7)}
    for size in range(7):
        dimension = 6 - size
        for subset in sets[size]:
            boundary = []
            if dimension:
                for diagonal in range(len(ds)):
                    if diagonal not in subset and noncrossing(subset + (diagonal,), ds):
                        target = tuple(sorted(subset + (diagonal,)))
                        boundary.append({"face": face_id(target), "coefficient": -1 if target.index(diagonal) % 2 else 1})
            row = {"id": face_id(subset), "dimension": dimension, "diagonal_indices": list(subset),
                   "diagonals": [list(ds[i]) for i in subset], "boundary": boundary}
            faces.append(row); by_dimension[dimension].append(row["id"])
    lookup = {row["id"]: row for row in faces}; matrices = {}
    for degree in range(1, 7):
        low, high = by_dimension[degree - 1], by_dimension[degree]; low_index = {name: i for i, name in enumerate(low)}
        entries = []
        for column, name in enumerate(high):
            for item in lookup[name]["boundary"]: entries.append([low_index[item["face"]], column, item["coefficient"]])
        matrices[str(degree)] = {"rows": len(low), "columns": len(high), "entries": entries}
    addresses = []
    for inner in range(2, 8):
        outer = 9 - inner
        for slot in range(outer):
            diagonal = (slot, slot + inner)
            addresses.append({"facet_index": len(addresses), "outer": outer, "inner": inner, "slot": slot,
                              "diagonal_index": index[diagonal], "diagonal": list(diagonal),
                              "product": [f"K_{inner}", f"K_{outer}"]})
    carrier = {
        "schema": "Theory176-addressed-oriented-K8-v1", "polygon_vertices": 9,
        "diagonals": [{"index": i, "vertices": list(row)} for i, row in enumerate(ds)],
        "facet_addresses": addresses, "cells": sorted(faces, key=lambda row: (row["dimension"], row["id"])),
        "by_dimension": {str(k): value for k, value in by_dimension.items()},
        "cell_counts": {str(k): len(value) for k, value in by_dimension.items()}, "boundary_matrices": matrices,
    }
    carrier["digest"] = digest(carrier)
    return carrier


def compose_zero(left, right):
    by_middle = {}
    for row, column, value in left["entries"]: by_middle.setdefault(column, []).append((row, value))
    residual = Counter()
    for middle, column, value in right["entries"]:
        for row, other in by_middle.get(middle, ()): residual[(row, column)] += other * value
    return {key: value for key, value in residual.items() if value}


def sparse_rank(matrix, prime):
    columns = [dict() for _ in range(matrix["columns"])]
    for row, column, value in matrix["entries"]:
        value %= prime
        if value: columns[column][row] = value
    pivots = {}
    for vector in columns:
        while vector:
            pivot = max(vector)
            if pivot not in pivots:
                inverse = pow(vector[pivot], -1, prime)
                vector = {row: (value * inverse) % prime for row, value in vector.items() if value % prime}
                pivots[pivot] = vector; break
            factor = vector[pivot]
            other = pivots[pivot]
            for row, value in other.items():
                updated = (vector.get(row, 0) - factor * value) % prime
                if updated: vector[row] = updated
                elif row in vector: del vector[row]
    return len(pivots)


class K8NerveLab:
    """Compatibility-nerve homology for subsets of the 27 closed facets."""
    def __init__(self, carrier):
        simplices = {dimension: set() for dimension in range(6)}
        for cell in carrier["cells"]:
            diagonal_set = tuple(sorted(cell["diagonal_indices"]))
            if diagonal_set: simplices[len(diagonal_set) - 1].add(diagonal_set)
        self.simplices = {dimension: tuple(sorted(values)) for dimension, values in simplices.items()}
        self.index = {dimension: {simplex: i for i, simplex in enumerate(values)} for dimension, values in self.simplices.items()}
        self.cache = {}; self.map_cache = {}

    def data(self, mask, prime):
        key = (mask, prime)
        if key in self.cache: return self.cache[key]
        active = {dimension: tuple(i for i, simplex in enumerate(self.simplices[dimension])
                                   if all(mask & (1 << vertex) for vertex in simplex)) for dimension in range(6)}
        local = {dimension: {global_index: i for i, global_index in enumerate(active[dimension])} for dimension in range(6)}
        boundaries = {0: []}
        for dimension in range(1, 6):
            rows = [[0] * len(active[dimension]) for _ in active[dimension - 1]]
            for column, global_index in enumerate(active[dimension]):
                simplex = self.simplices[dimension][global_index]
                for j in range(len(simplex)):
                    face = simplex[:j] + simplex[j + 1:]
                    row = local[dimension - 1][self.index[dimension - 1][face]]
                    rows[row][column] = ((-1) ** j) % prime
            boundaries[dimension] = rows
        ranks = {dimension: rank_mod(boundaries[dimension], prime) for dimension in range(1, 6)}
        ranks[0] = ranks[6] = 0; betti = []; cycles_global = {}; boundaries_global = {}
        for dimension in range(6):
            count = len(active[dimension]); boundary = boundaries[dimension] if dimension else []
            cycles = nullspace_mod(boundary, prime, count) if dimension else [[1 if i == j else 0 for i in range(count)] for j in range(count)]
            cycles_global[dimension] = [{active[dimension][i]: value for i, value in enumerate(vector) if value} for vector in cycles]
            columns = []
            if dimension < 5:
                following = boundaries[dimension + 1]
                for column in range(len(active[dimension + 1])):
                    columns.append({active[dimension][row]: following[row][column] % prime
                                    for row in range(len(active[dimension])) if following[row][column] % prime})
            boundaries_global[dimension] = columns
            betti.append(len(cycles) - ranks.get(dimension + 1, 0))
        result = {"mask": mask, "cell_counts": [len(active[d]) for d in range(6)], "betti": betti,
                  "reduced_euler": sum((-1) ** d * len(active[d]) for d in range(6)) - (1 if active[0] else 0),
                  "_z": cycles_global, "_b": boundaries_global}
        self.cache[key] = result
        return result

    def induced(self, small, big, prime):
        key = (small, big, prime)
        if key in self.map_cache: return self.map_cache[key]
        source, target = self.data(small, prime), self.data(big, prime); rows = []
        for dimension in range(6):
            cycles, boundaries = source["_z"][dimension], target["_b"][dimension]
            ambient = len(self.simplices[dimension])
            def matrix(columns): return [[column.get(i, 0) for column in columns] for i in range(ambient)]
            boundary_rank = rank_mod(matrix(boundaries), prime)
            image_rank = rank_mod(matrix(boundaries + cycles), prime) - boundary_rank
            rows.append({"dimension": dimension, "rank": image_rank,
                         "wall_kernel": source["betti"][dimension] - image_rank,
                         "generic_cokernel": target["betti"][dimension] - image_rank})
        self.map_cache[key] = rows
        return rows


def pair_rank(vectors, active):
    pairs = []
    for i, left in enumerate(vectors):
        if not left: continue
        for j in range(i + 1, len(vectors)):
            if vectors[j] and not add(left, vectors[j]): pairs.append((i, j))
    return len(pairs), pair_span_rank(pairs, active)


def algebraic_state(vectors, point=None):
    active = []; columns = []
    for facet, vector in enumerate(vectors):
        if point is None: value = vector
        else: value = {target: evaluated for target, coefficient in vector.items() if (evaluated := coefficient.evaluate(point))}
        if value: active.append(facet); columns.append(value)
    rank = rrank(columns, range(12)) if point is None else qrank(columns, range(12))
    pair_count, pair_span = pair_rank(columns, list(range(len(columns))))
    return {"mask": sum(1 << facet for facet in active), "active_facets": len(active), "contribution_rank": rank,
            "kernel_nullity": len(active) - rank, "pair_count": pair_count, "pair_span_rank": pair_span,
            "higher_excess": len(active) - rank - pair_span}


def serial_distribution(counter):
    return [{"active": key[0], "rank": key[1], "nullity": key[2], "pair_span": key[3], "higher_excess": key[4], "count": value}
            for key, value in sorted(counter.items())]


def build():
    M = RationalContraction(); transfer = RationalSparseTransfer(M)
    tables = {arity: transfer.table(arity) for arity in range(2, 8)}
    # Temporal firewall: construct and digest the K7-only model before even
    # constructing the K8 wall-labelled rows.
    k7_faces, k7_signed, _k7_unsigned, k7_paths, _k7_candidates = composition_paths(M, {k: v for k, v in tables.items() if k <= 6}, 7)
    model, _k7_feature_rows = build_precommit(M, k7_faces, k7_paths, k7_signed)
    faces, signed, unsigned, paths, candidates = composition_paths(M, tables, 8)
    keys = sorted(set().union(*(set(packet) for packet in signed)))
    signed_failures = unsigned_failures = deleted_failures = nonzero_terms = 0
    active_by_face = [len(packet) for packet in signed]
    for key in sorted(candidates):
        signed_rows = [packet.get(key, {}) for packet in signed]
        unsigned_rows = [packet.get(key, {}) for packet in unsigned]
        signed_failures += bool(add(*signed_rows)); unsigned_failures += bool(add(*unsigned_rows))
        deleted_failures += bool(add(*signed_rows[1:])); nonzero_terms += sum(bool(row) for row in signed_rows)
    factors = {}; denominator_factors = {}
    for packet in signed:
        for vector in packet.values():
            for coefficient in vector.values():
                for kind, polynomial in (("numerator", coefficient.numerator), ("denominator", coefficient.denominator)):
                    if polynomial == ONE: continue
                    for row in pfactor_rational(polynomial):
                        target = factors if kind == "numerator" else denominator_factors
                        target[row["factor"]] = row
    carrier = build_carrier(); matrices = carrier["boundary_matrices"]
    square_residuals = {str(degree): len(compose_zero(matrices[str(degree)], matrices[str(degree + 1)])) for degree in range(1, 6)}
    ranks = {f"F{prime}": [sparse_rank(matrices[str(degree)], prime) for degree in range(1, 7)] for prime in (2, 3)}
    cell_counts = [carrier["cell_counts"][str(degree)] for degree in range(7)]
    ball_betti = {}
    boundary_betti = {}
    for prime in (2, 3):
        rank_rows = [0] + ranks[f"F{prime}"] + [0]
        ball_betti[f"F{prime}"] = [cell_counts[d] - rank_rows[d] - rank_rows[d + 1] for d in range(7)]
        boundary_counts = cell_counts[:-1] + [0]
        boundary_ranks = [0] + ranks[f"F{prime}"][:-1] + [0, 0]
        boundary_betti[f"F{prime}"] = [boundary_counts[d] - boundary_ranks[d] - boundary_ranks[d + 1] for d in range(7)]
    lab = K8NerveLab(carrier)
    state_ids = {}; states = []; assignments = []; transition_pairs = Counter(); distributions = {"generic": Counter(), "half": Counter()}
    masks = set(); distinguished_failures = 0
    for word_index, key in enumerate(keys):
        vectors = [packet.get(key, {}) for packet in signed]
        generic = algebraic_state(vectors); half = algebraic_state(vectors, Q(1, 2))
        if add(*vectors): distinguished_failures += 1
        record_ids = []
        for stratum, state in (("generic", generic), ("half", half)):
            masks.add(state["mask"]); topo2 = lab.data(state["mask"], 2)["betti"]; topo3 = lab.data(state["mask"], 3)["betti"]
            frozen = {**state, "F2_betti": topo2, "F3_betti": topo3}; state_id = digest(frozen)[:16]
            if state_id not in state_ids: state_ids[state_id] = len(states); states.append({"id": state_id, **frozen})
            record_ids.append(state_id)
            distributions[stratum][(state["active_facets"], state["contribution_rank"], state["kernel_nullity"], state["pair_span_rank"], state["higher_excess"])] += 1
        assignments.append({"word": word_index, "inputs": list(key), "generic_state": record_ids[0], "half_state": record_ids[1]})
        if half["mask"] != generic["mask"]: transition_pairs[(half["mask"], generic["mask"])] += 1
    complexes = []
    prime_disagreements = 0
    for mask in sorted(masks):
        data2, data3 = lab.data(mask, 2), lab.data(mask, 3); prime_disagreements += data2["betti"] != data3["betti"]
        complexes.append({"mask": mask, "active_facets": [i for i in range(27) if mask & (1 << i)],
                          "cell_counts": data2["cell_counts"], "F2_betti": data2["betti"], "F3_betti": data3["betti"],
                          "reduced_euler": data2["reduced_euler"]})
    exit_maps = []
    for (small, big), count in sorted(transition_pairs.items()):
        exit_maps.append({"half_mask": small, "generic_mask": big, "word_count": count,
                          "F2_maps": lab.induced(small, big, 2), "F3_maps": lab.induced(small, big, 3)})
    zero = specialized(Q(0)); zero_transfer = SparseTransfer(zero); zero_tables = {arity: zero_transfer.table(arity) for arity in range(2, 8)}
    zero_counts = {str(arity): len(table) for arity, table in zero_tables.items()}
    zero_vacuous = all(not zero_tables[outer] or not zero_tables[inner] for outer, inner, _slot in faces)
    path_packet = {
        "schema": "Theory176-composition-path-ledger-v1", "coefficient_field": "Q(t)",
        "K7": serial_path_ledger(k7_faces, k7_paths, k7_signed, 7),
        "K8": serial_path_ledger(faces, paths, signed, 8),
        "model_frozen_before_K8_wall_labels": model["pre_K8_digest"],
    }
    path_packet["digest"] = digest(path_packet)
    certificate = {
        "schema": "Theory176-K8-certificate-states-v1", "generic_supported_words": len(keys),
        "states": states, "assignments": assignments,
        "distributions": {name: serial_distribution(value) for name, value in distributions.items()},
        "support_complexes": complexes, "distinct_support_masks": len(masks),
        "two_prime_disagreements": prime_disagreements, "half_exit_maps": exit_maps,
        "zero_chart": {"operation_rows": zero_counts, "K8_vacuous": zero_vacuous,
                       "comparison": "independent contraction chart; no canonical reverse lift from the meromorphic generic gauge"},
    }
    certificate["digest"] = digest(certificate)
    hostile = {
        "schema": "Theory176-K8-hostile-controls-v1", "unsigned_failure_words": unsigned_failures,
        "deleted_first_facet_failure_words": deleted_failures,
        "candidate_words_with_complete_internal_cancellation": len(candidates) - len(keys),
        "orientation_erasure_changes_incidence_support": False,
        "orientation_erasure_destroys_algebraic_boundary": unsigned_failures > 0,
        "zero_chart_nonactivity_is_not_generic_proof": True,
    }
    hostile["digest"] = digest(hostile)
    packet = {
        "schema": "Theory176-K8-certificate-v1", "arity": 8,
        "operation_profiles": {str(arity): len(table) for arity, table in tables.items()},
        "faces": [{"outer": outer, "inner": inner, "slot": slot} for outer, inner, slot in faces],
        "candidate_words": len(candidates), "supported_words": len(keys), "nonzero_face_terms": nonzero_terms,
        "active_by_face": active_by_face, "signed_failures": signed_failures,
        "coefficient_divisors": {"numerator": list(factors.values()), "denominator": list(denominator_factors.values())},
        "carrier": {"path": CARRIER.name, "digest": carrier["digest"]},
        "certificates": {"path": CERTS.name, "digest": certificate["digest"]},
        "paths": {"path": PATHS.name, "digest": path_packet["digest"]},
        "pre_K8_model": {"path": MODEL.name, "digest": model["pre_K8_digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "cellular_ranks": ranks, "ball_betti": ball_betti, "boundary_betti": boundary_betti,
        "scope_stops": ["one rational differential family", "K8 does not prove all arities", "t=0 uses an independent contraction chart", "F2/F3 agreement is not an integral torsion proof", "prediction remains nonauthoritative"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    packet["digest"] = digest(packet)
    panel = {
        "schema": "Theory176-K8-certificate-panel-v1", "theory": 176, "claim_range": [53, 88],
        "packet": {"path": PACKET.name, "digest": packet["digest"]}, "carrier": {"path": CARRIER.name, "digest": carrier["digest"]},
        "certificates": {"path": CERTS.name, "digest": certificate["digest"]}, "paths": {"path": PATHS.name, "digest": path_packet["digest"]},
        "model": {"path": MODEL.name, "pre_K8_digest": model["pre_K8_digest"]}, "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    expected_active = [872,872,872,872,872,872,872,182,190,190,190,190,182,346,370,370,370,346,317,317,317,317,158,170,158,892,892]
    checks = {
        "six_required_operation_tables": list(tables) == list(range(2, 8)),
        "operation_profile_exact": {arity: len(table) for arity, table in tables.items()} == {2:42,3:46,4:176,5:222,6:416,7:436},
        "twenty_seven_facets": len(faces) == 27,
        "candidate_words_4996": len(candidates) == 4996,
        "supported_words_4984": len(keys) == 4984,
        "twelve_internal_cancellations": len(candidates) - len(keys) == 12,
        "face_terms_12568": nonzero_terms == 12568,
        "signed_boundary_zero": signed_failures == 0,
        "all_facets_active_exact": active_by_face == expected_active,
        "unsigned_failures_1560": unsigned_failures == 1560,
        "deleted_failures_872": deleted_failures == 872,
        "K8_f_vector": cell_counts == [429,1287,1485,825,225,27,1],
        "carrier_4279_cells": len(carrier["cells"]) == 4279,
        "address_diagonal_bijection": len(carrier["facet_addresses"]) == len({row["diagonal_index"] for row in carrier["facet_addresses"]}) == 27,
        "all_boundary_squares_zero": all(value == 0 for value in square_residuals.values()),
        "F2_ranks_exact": ranks["F2"] == [428,859,626,199,26,1],
        "F3_ranks_exact": ranks["F3"] == [428,859,626,199,26,1],
        "ball_homology_exact": all(value == [1,0,0,0,0,0,0] for value in ball_betti.values()),
        "boundary_homology_exact": all(value == [1,0,0,0,0,1,0] for value in boundary_betti.values()),
        "all_words_assigned": len(assignments) == len(keys),
        "distinguished_boundary_in_every_kernel": distinguished_failures == 0,
        "higher_excess_present": any(key[-1] > 0 for key in distributions["generic"]),
        "support_complexes_materialized": len(complexes) == len(masks) > 0,
        "all_changed_exit_maps": len(exit_maps) == len(transition_pairs),
        "numerator_walls_zero_and_half": {row["root"] for row in factors.values()} == {0, "1/2"},
        "denominator_wall_zero": {row["root"] for row in denominator_factors.values()} == {0},
        "zero_chart_high_operations_zero": all(zero_counts[str(arity)] == 0 for arity in (5,6,7)),
        "zero_chart_K8_vacuous": zero_vacuous,
        "model_frozen_before_K8_labels": model["K8_labels_opened"] is False and len(model["pre_K8_digest"]) == 64,
        "path_ledger_both_arities": path_packet["K7"]["arity"] == 7 and path_packet["K8"]["arity"] == 8,
        "five_scope_stops": len(packet["scope_stops"]) == 5,
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), packet, carrier, certificate, path_packet, model, hostile


def write_outputs(panel, packet, carrier, certificate, paths, model, hostile):
    for path, value in ((PANEL,panel),(PACKET,packet),(CARRIER,carrier),(CERTS,certificate),(PATHS,paths),(MODEL,model),(HOSTILE,hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=53, phase="K8-certificate", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args = parser.parse_args(); values = build()
    if args.write: write_outputs(*values)
    else:
        for path, value in zip((PANEL,PACKET,CARRIER,CERTS,PATHS,MODEL,HOSTILE), values): assert json.loads(path.read_text()) == value
    panel, packet = values[0], values[1]
    print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],
                      "candidate_words":packet["candidate_words"],"supported_words":packet["supported_words"],"digest":panel["digest"]},sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__": main()
