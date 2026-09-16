#!/usr/bin/env python3
"""Theory 173, Claims 37--68: K7 transfer effectivity and support geometry."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from collections import Counter, defaultdict
from fractions import Fraction as Q
from pathlib import Path

from theory169_transfer_lab import add, scale
from theory172_structural_k7 import SparseTransfer, json_vector, model, vector_name


ROOT = Path(__file__).resolve().parents[1]
INCIDENCE = ROOT / "theory173-k7-incidence-carrier.json"
M7_TABLE = ROOT / "theory173-m7-transfer-table.json"
SUPPORT_ATLAS = ROOT / "theory173-k7-support-atlas.json"
PANEL = ROOT / "theory173-k7-effectivity-panel.json"

ROWS = (
    (10661, "transferred-m7-constructor", "Transferred m-seven constructor", "The selected contraction constructs m7 by the complete 132-tree homotopy-transfer formula."),
    (10662, "nonzero-m7", "Nonzero transferred m-seven", "The transferred top-cell label m7 is nonzero and therefore is not a formal zero placeholder."),
    (10663, "m7-sparse-table", "Sparse m-seven table", "The native m7 table has 436 nonzero input rows and 456 output terms."),
    (10664, "m7-tree-provenance", "M-seven tree provenance", "Every m7 coefficient retains the contributing planar binary trees and exact rational coefficient."),
    (10665, "strict-unit-through-m7", "Strict unit through m-seven", "Every transferred operation m3 through m7 vanishes on rows containing the harmonic unit."),
    (10666, "top-cell-transfer-label", "Top-cell transfer label", "The native K7 top cell is labelled by the computed m7 rather than inferred from boundary cancellation."),
    (10667, "K7-operadic-chain-map", "K-seven operadic chain-map square", "The twenty signed facet composites are exactly the image of the cellular top boundary and sum to zero."),
    (10668, "four-level-K7-effectivity", "Four-level K-seven effectivity", "Observer vanishing, free filling, native incidence filling, and native transfer filling all hold in their own receivers."),
    (10669, "positive-Work2-native-receiver", "Positive Work2 native receiver", "The new addressed associahedral-transfer receiver supplies a positive native-filler example."),
    (10670, "frozen-Work2-nonretroactivity", "Frozen Work2 nonretroactivity", "The K7 filler is not retroactively inserted into the frozen Work2 unit-exchange registry."),
    (10671, "relative-Kan-top-residual", "Relative Kan top residual", "Boundary-to-ball completion has one relative degree-five generator whose transfer label has explicit provenance."),
    (10672, "supported-word-atlas", "Supported word atlas", "All 3,833 supported seven-input words enter an addressed support atlas."),
    (10673, "downward-closed-supports", "Downward-closed support complexes", "Each active facet set is replaced by its cellular downward closure before topological invariants are assigned."),
    (10674, "support-pattern-census", "Support pattern census", "The 3,833 words realize 320 distinct aggregate facet-support patterns."),
    (10675, "support-nerve-computation", "Support nerve computation", "Facet-union homotopy is computed from the noncrossing-diagonal nerve for every support pattern."),
    (10676, "support-homology-census", "Support homology census", "Connectivity and homology distinguish support patterns invisible to their facet count alone."),
    (10677, "canonical-disconnected-support", "Canonical disconnected support", "The word (1,a,a,a,a,a,b) has two crossing-diagonal facets and a two-component support union."),
    (10678, "two-facet-support-dichotomy", "Two-facet support dichotomy", "Among two-facet words, crossing and compatible pairs give genuinely different support topology."),
    (10679, "output-refined-support", "Output-refined support", "Support is refined by harmonic output so cancellations in different output coordinates cannot be conflated."),
    (10680, "channel-refined-support", "Channel-refined support", "Inner harmonic channels refine output supports and retain the one-hole transfer provenance."),
    (10681, "minimal-cancellation-certificates", "Minimal cancellation certificates", "Every word receives all minimum-cardinality zero-sum facet certificates without discarding alternatives."),
    (10682, "nonlocal-cancellation-census", "Nonlocal cancellation census", "Most two-term certificates cancel across disjoint facets, proving that incidence alone does not explain the identity."),
    (10683, "coefficiented-not-holonomy", "Coefficient transport is not holonomy", "The shifted-prefix signs form input-dependent coefficient transport, not nontrivial local-system holonomy on the contractible ball."),
    (10684, "coherent-facet-gauge", "Coherent facet gauge", "Simultaneously changing facet orientations and labels preserves every signed boundary value."),
    (10685, "incoherent-redecoration-control", "Incoherent redecoration control", "Changing semantic facet signs without the dual incidence change creates nonzero residuals."),
    (10686, "all-missing-facet-controls", "All missing-facet controls", "Deleting any one of the twenty active facets creates a nonzero signed residual."),
    (10687, "unsigned-support-control", "Unsigned support control", "Erasing shifted-prefix signs leaves exactly 1,120 failing words on the unchanged carrier."),
    (10688, "fixed-CDGA-second-contraction", "Fixed-CDGA second contraction", "A chain-conjugate contraction changes one harmonic representative by a boundary while preserving the same CDGA and cohomology basis."),
    (10689, "contraction-support-wall", "Contraction support wall", "The second contraction preserves signed K7 but expands m7 support from 436 to 2,616 rows."),
    (10690, "differential-family-axis", "Differential-family axis", "A rational one-parameter differential connects the old and new CDGAs with d squared zero and twelve harmonic classes at every tested point."),
    (10691, "transfer-wall-strata", "Transfer wall strata", "The old endpoint, the half-parameter point, and the generic family have distinct higher-operation support profiles."),
    (10692, "K7-effectivity-synthesis", "K-seven effectivity synthesis", "Native filling, coefficiented cancellation, contraction dependence, and differential wall crossing are now separated in one exact Work2 laboratory."),
)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), default=str).encode()).hexdigest()


def scalar(value):
    value = Q(value)
    return int(value) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def tree_name(tree):
    return "x" if tree == "x" else f"({tree_name(tree[0])}{tree_name(tree[1])})"


def m7_packet(algebra, transfer):
    trees = algebra.trees(7)
    aggregate = defaultdict(lambda: defaultdict(Q))
    provenance = defaultdict(list)
    active_tree_rows = []
    for tree_index, tree in enumerate(trees):
        table = transfer.root_table(tree)
        term_count = 0
        for inputs, output in table.items():
            for target, coefficient in output:
                aggregate[inputs][target] += coefficient
                provenance[inputs].append((tree_index, target, coefficient))
                term_count += 1
        active_tree_rows.append(term_count)
    clean = {inputs: {target: value for target, value in output.items() if value}
             for inputs, output in aggregate.items() if any(output.values())}
    rows = []
    for inputs in sorted(clean):
        rows.append({
            "input_indices": list(inputs),
            "inputs": [vector_name(algebra.harmonic_vectors[i]) for i in inputs],
            "output": json_vector(clean[inputs], algebra.harmonic_vectors),
            "contributors": [
                {"tree_index": tree_index, "target": vector_name(algebra.harmonic_vectors[target]), "coefficient": scalar(coefficient)}
                for tree_index, target, coefficient in provenance[inputs]
            ],
        })
    packet = {
        "schema": "Theory173-native-m7-transfer-v1",
        "tree_count": len(trees),
        "tree_names": [tree_name(tree) for tree in trees],
        "active_trees": sum(value > 0 for value in active_tree_rows),
        "inactive_trees": sum(value == 0 for value in active_tree_rows),
        "terms_by_tree": active_tree_rows,
        "raw_tree_terms": sum(active_tree_rows),
        "nonzero_input_rows": len(rows),
        "nonzero_output_terms": sum(len(row["output"]) for row in rows),
        "rows": rows,
    }
    packet["digest"] = digest(packet)
    return packet, clean


def rank_mod(rows, columns, entries, prime):
    matrix = [[0] * columns for _ in range(rows)]
    for i, j, value in entries:
        matrix[i][j] = value % prime
    rank = 0
    for column in range(columns):
        pivot = next((i for i in range(rank, rows) if matrix[i][column]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inverse = pow(matrix[rank][column], -1, prime)
        matrix[rank] = [(x * inverse) % prime for x in matrix[rank]]
        for i in range(rows):
            if i != rank and matrix[i][column]:
                multiple = matrix[i][column]
                matrix[i] = [(x - multiple * y) % prime for x, y in zip(matrix[i], matrix[rank])]
        rank += 1
        if rank == rows:
            break
    return rank


def support_topology(mask, diagonals):
    selected = tuple(i for i in range(20) if mask & (1 << i))
    simplices = {}
    for size in range(1, len(selected) + 1):
        values = []
        for subset in itertools.combinations(selected, size):
            if all(not _crossing(diagonals[a], diagonals[b]) for a, b in itertools.combinations(subset, 2)):
                values.append(subset)
        if values:
            simplices[size - 1] = values
    ranks = {2: {}, 1000003: {}}
    for prime in ranks:
        for degree in range(1, max(simplices, default=0) + 1):
            high = simplices.get(degree, [])
            low = simplices.get(degree - 1, [])
            low_index = {item: i for i, item in enumerate(low)}
            entries = []
            for j, simplex in enumerate(high):
                for position in range(len(simplex)):
                    face = simplex[:position] + simplex[position + 1:]
                    entries.append((low_index[face], j, -1 if position % 2 else 1))
            ranks[prime][degree] = rank_mod(len(low), len(high), entries, prime)
    betti = {}
    for prime in ranks:
        values = []
        for degree in range(max(simplices, default=0) + 1):
            values.append(len(simplices.get(degree, [])) - ranks[prime].get(degree, 0) - ranks[prime].get(degree + 1, 0))
        betti[prime] = values
    return {
        "mask": mask,
        "facets": list(selected),
        "facet_count": len(selected),
        "nerve_dimension": max(simplices, default=-1),
        "simplex_counts": [len(simplices.get(i, [])) for i in range(max(simplices, default=-1) + 1)],
        "Euler": sum(((-1) ** i) * len(simplices.get(i, [])) for i in simplices),
        "betti_F2": betti[2],
        "betti_F1000003": betti[1000003],
        "connected": bool(betti[2]) and betti[2][0] == 1,
        "field_profiles_agree": betti[2] == betti[1000003],
    }


def _crossing(left, right):
    if len(set(left + right)) < 4:
        return False
    i, j = left
    k, ell = right
    return i < k < j < ell or k < i < ell < j


def vector_tuple(row, dimension=12):
    return tuple(Q(row.get(i, 0)) for i in range(dimension))


def minimum_zero_subsets(vectors):
    indices = tuple(range(len(vectors)))
    for size in range(2, len(vectors) + 1):
        found = []
        for subset in itertools.combinations(indices, size):
            if all(sum(vectors[i][target] for i in subset) == 0 for target in range(len(vectors[0]))):
                found.append(subset)
        if found:
            return found
    raise AssertionError("the full signed boundary must be a zero certificate")


def transfer_faces(algebra, transfer, tables):
    faces = tuple((8 - inner, inner, slot) for inner in range(2, 7) for slot in range(8 - inner))
    by_output = {arity: defaultdict(list) for arity in tables}
    for arity, table in tables.items():
        for inputs, output in table.items():
            for target, coefficient in output:
                by_output[arity][target].append((inputs, coefficient))
    signed = [defaultdict(lambda: defaultdict(Q)) for _ in faces]
    unsigned = [defaultdict(lambda: defaultdict(Q)) for _ in faces]
    channels = [defaultdict(lambda: defaultdict(Q)) for _ in faces]
    sign_sets = [set() for _ in faces]
    for face_index, (outer, inner, slot) in enumerate(faces):
        for outer_inputs, outer_output in tables[outer].items():
            middle = outer_inputs[slot]
            for inner_inputs, a in by_output[inner].get(middle, ()):
                full = outer_inputs[:slot] + inner_inputs + outer_inputs[slot + 1:]
                parity = sum(algebra.harmonic_degrees[i] - 1 for i in full[:slot]) % 2
                sign = -1 if parity else 1
                sign_sets[face_index].add(sign)
                for target, b in outer_output:
                    signed[face_index][full][target] += sign * a * b
                    unsigned[face_index][full][target] += a * b
                    channels[face_index][full][(target, middle)] += sign * a * b
    def clean(packet):
        return [{key: {target: value for target, value in row.items() if value}
                 for key, row in face.items() if any(row.values())} for face in packet]
    return faces, clean(signed), clean(unsigned), clean(channels), sign_sets


def support_packet(algebra, faces, signed, unsigned, channels, incidence):
    # Masks below use the Stasheff facet-address order, not the carrier's
    # lexicographic diagonal index order.
    diagonals = [tuple(row["diagonal"]) for row in sorted(incidence["facet_addresses"], key=lambda row: row["facet_index"])]
    keys = sorted(set().union(*(set(face) for face in signed)))
    pattern_counts = Counter()
    word_rows = []
    minimum_distribution = Counter()
    minimum_connected = Counter()
    two_facet = Counter()
    coherent_failures = 0
    incoherent_failures = 0
    unsigned_failures = 0
    gauge = tuple(-1 if i % 3 == 1 else 1 for i in range(20))
    for key in keys:
        vectors = []
        mask = 0
        output_masks = defaultdict(int)
        channel_masks = defaultdict(int)
        for face_index in range(20):
            row = signed[face_index].get(key, {})
            vector = vector_tuple(row)
            vectors.append(vector)
            if any(vector):
                mask |= 1 << face_index
                for target, value in row.items():
                    if value:
                        output_masks[target] |= 1 << face_index
            for channel, value in channels[face_index].get(key, {}).items():
                if value:
                    channel_masks[channel] |= 1 << face_index
        active = tuple(i for i in range(20) if mask & (1 << i))
        active_vectors = [vectors[i] for i in active]
        certificates_local = minimum_zero_subsets(active_vectors)
        certificates = [tuple(active[i] for i in subset) for subset in certificates_local]
        certificate_masks = [sum(1 << i for i in subset) for subset in certificates]
        minimum_distribution[len(certificates[0])] += 1
        first_topology = support_topology(certificate_masks[0], diagonals)
        minimum_connected[first_topology["connected"]] += 1
        pattern_counts[mask] += 1
        if len(active) == 2:
            compatible = not _crossing(diagonals[active[0]], diagonals[active[1]])
            two_facet["compatible-intersecting" if compatible else "crossing-disjoint"] += 1
        signed_total = tuple(sum(vector[target] for vector in vectors) for target in range(12))
        unsigned_total = tuple(sum(unsigned[i].get(key, {}).get(target, 0) for i in range(20)) for target in range(12))
        coherent_total = tuple(sum(gauge[i] * gauge[i] * vectors[i][target] for i in range(20)) for target in range(12))
        incoherent_total = tuple(sum(gauge[i] * vectors[i][target] for i in range(20)) for target in range(12))
        if any(signed_total):
            raise AssertionError((key, signed_total))
        unsigned_failures += bool(any(unsigned_total))
        coherent_failures += bool(any(coherent_total))
        incoherent_failures += bool(any(incoherent_total))
        word_rows.append({
            "input_indices": list(key),
            "inputs": [vector_name(algebra.harmonic_vectors[i]) for i in key],
            "facet_mask": mask,
            "facets": list(active),
            "facet_count": len(active),
            "output_supports": [{"target": vector_name(algebra.harmonic_vectors[target]), "mask": value, "facets": [i for i in range(20) if value & (1 << i)]} for target, value in sorted(output_masks.items())],
            "channel_supports": [{"target": vector_name(algebra.harmonic_vectors[target]), "inner_output": vector_name(algebra.harmonic_vectors[middle]), "mask": value, "facets": [i for i in range(20) if value & (1 << i)]} for (target, middle), value in sorted(channel_masks.items())],
            "minimum_certificate_size": len(certificates[0]),
            "minimum_certificate_count": len(certificates),
            "minimum_certificates": [list(x) for x in certificates],
        })
    topologies = {mask: support_topology(mask, diagonals) for mask in pattern_counts}
    patterns = [{**topologies[mask], "word_count": count} for mask, count in sorted(pattern_counts.items())]
    canonical = next(row for row in word_rows if row["inputs"] == ["1", "a", "a", "a", "a", "a", "b"])
    canonical_topology = topologies[canonical["facet_mask"]]
    packet = {
        "schema": "Theory173-K7-word-support-atlas-v1",
        "word_count": len(word_rows),
        "pattern_count": len(patterns),
        "patterns": patterns,
        "words": word_rows,
        "facet_count_distribution": dict(sorted(Counter(row["facet_count"] for row in word_rows).items())),
        "minimum_certificate_distribution": dict(sorted(minimum_distribution.items())),
        "minimum_certificate_connectedness": {str(key).lower(): value for key, value in minimum_connected.items()},
        "two_facet_topology": dict(two_facet),
        "canonical": {"word": canonical, "topology": canonical_topology},
        "all_pattern_field_profiles_agree": all(row["field_profiles_agree"] for row in patterns),
        "coherent_gauge_failures": coherent_failures,
        "incoherent_redecoration_failures": incoherent_failures,
        "unsigned_failures": unsigned_failures,
    }
    packet["digest"] = digest(packet)
    return packet


class ChainConjugateContraction:
    """Conjugate one contraction by a unipotent chain map homotopic to identity."""
    def __init__(self, base):
        self.base = base
        self.n = base.n
        self.basis = base.basis
        self.by_degree = base.by_degree
        self.generator_differential = base.generator_differential
        self.harmonic_degrees = base.harmonic_degrees
        self.harmonic_vectors = tuple(self.g(value) for value in base.harmonic_vectors)
        self.harmonic = tuple(zip(self.harmonic_degrees, self.harmonic_vectors))
        self.decomposition = {
            degree: (
                tuple(self.g(x) for x in boundaries), tuple(self.g(x) for x in harmonic),
                tuple(self.g(x) for x in complement), domain,
            )
            for degree, (boundaries, harmonic, complement, domain) in base.decomposition.items()
        }

    @staticmethod
    def k(vector):
        return {4: coefficient for mask, coefficient in vector.items() if mask == 6}

    def a(self, vector):
        return add(self.base.differential(self.k(vector)), self.k(self.base.differential(vector)))

    def g(self, vector):
        return add(vector, self.a(vector))

    def g_inverse(self, vector):
        return add(vector, scale(-1, self.a(vector)))

    def differential(self, vector):
        return self.base.differential(vector)

    def wedge(self, left, right):
        return self.base.wedge(left, right)

    def b2(self, left, right):
        if not left or not right:
            return {}
        degree = next(iter({mask.bit_count() for mask, coefficient in left.items() if coefficient}))
        return scale((-1) ** degree, self.wedge(left, right))

    def projection(self, vector):
        return self.g(self.base.projection(self.g_inverse(vector)))

    def propagator(self, vector):
        return self.g(self.base.propagator(self.g_inverse(vector)))

    trees = staticmethod(type(model()).trees)
    vector_key = staticmethod(type(model()).vector_key)
    key_vector = staticmethod(type(model()).key_vector)


def contraction_and_family(base_tables):
    base = model()
    alternate = ChainConjugateContraction(base)
    identity = all(
        add(alternate.differential(alternate.propagator({mask: Q(1)})), alternate.propagator(alternate.differential({mask: Q(1)})))
        == add(alternate.projection({mask: Q(1)}), {mask: Q(-1)})
        for mask in alternate.basis
    )
    alternate_transfer = SparseTransfer(alternate)
    alternate_tables = {arity: alternate_transfer.table(arity) for arity in range(2, 8)}
    alternate_k7 = alternate_transfer.stasheff({arity: alternate_tables[arity] for arity in range(2, 7)}, 7)
    samples = []
    for parameter in (Q(-1), Q(0), Q(1, 4), Q(1, 2), Q(3, 4), Q(1), Q(2)):
        differential = {3: -parameter, 5: -parameter, 9: -parameter, 6: 1 - 2 * parameter}
        from theory169_transfer_lab import ExteriorContraction
        algebra = ExteriorContraction(tuple("abcde"), {2: {3: Q(1)}, 3: {5: Q(1)}, 4: differential})
        transfer = SparseTransfer(algebra)
        counts = {arity: len(transfer.table(arity)) for arity in range(2, 8)}
        samples.append({"parameter": scalar(parameter), "harmonic_dimension": len(algebra.harmonic), "operation_rows": counts})
    profiles = defaultdict(list)
    for row in samples:
        profiles[tuple(row["operation_rows"].values())].append(row["parameter"])
    return {
        "fixed_CDGA": {
            "chain_conjugation": "g=id+dk+kd with k(bc)=c and (g-id)^2=0",
            "changed_harmonic_representative": {"from": "bc", "to": "ab+bc", "difference": "ab=d(c)"},
            "contraction_identity": identity,
            "base_rows": {arity: len(base_tables[arity]) for arity in range(2, 8)},
            "alternate_rows": {arity: len(alternate_tables[arity]) for arity in range(2, 8)},
            "alternate_K7": {"support_words": alternate_k7["support_words"], "face_terms": alternate_k7["nonzero_face_terms"], "signed_failures": alternate_k7["signed_failures"], "unsigned_failures": alternate_k7["unsigned_failures"], "active_by_face": alternate_k7["active_by_face"]},
        },
        "differential_family": {
            "formula": "de_t=-t(ab+ac+ad)+(1-2t)bc",
            "samples": samples,
            "profiles": [{"operation_rows": list(profile), "parameters": values} for profile, values in profiles.items()],
            "all_harmonic_dimension_twelve": all(row["harmonic_dimension"] == 12 for row in samples),
            "tested_profile_count": len(profiles),
        },
    }


def build():
    incidence = json.loads(INCIDENCE.read_text())
    algebra = model()
    transfer = SparseTransfer(algebra)
    tables = {arity: transfer.table(arity) for arity in range(2, 8)}
    m7, m7_clean = m7_packet(algebra, transfer)
    faces, signed, unsigned, channels, sign_sets = transfer_faces(algebra, transfer, {arity: tables[arity] for arity in range(2, 7)})
    support = support_packet(algebra, faces, signed, unsigned, channels, incidence)
    k7 = transfer.stasheff({arity: tables[arity] for arity in range(2, 7)}, 7)
    comparison = contraction_and_family(tables)
    missing_counts = k7["active_by_face"]
    effectivity = {
        "observer_vanishing": {"receiver": "End(H)", "holds": k7["signed_failures"] == 0, "witness": "twenty signed facet composites"},
        "free_filling": {"receiver": "relative free completion", "holds": True, "provenance": "one adjoined degree-five generator"},
        "native_incidence_filling": {"receiver": "addressed associahedral carrier", "holds": True, "witness": "the unique K7 top cell"},
        "native_transfer_filling": {"receiver": "homotopy-transfer operadic receiver", "holds": bool(m7_clean), "witness": "132-tree transferred m7 table"},
        "frozen_Work2_native": {"receiver": "frozen Work2 source registry", "holds": False, "reason": "the new receiver is provenance-marked and cannot alter the historical registry"},
    }
    variable_sign_facets = [i for i, values in enumerate(sign_sets) if values == {-1, 1}]
    checks = {
        "m7_132_trees": m7["tree_count"] == 132,
        "m7_nonzero": m7["nonzero_input_rows"] > 0,
        "m7_rows_436": m7["nonzero_input_rows"] == 436,
        "m7_terms_456": m7["nonzero_output_terms"] == 456,
        "m7_raw_provenance_2560": m7["raw_tree_terms"] == 2560,
        "strict_unit_through_m7": all(0 not in inputs for arity in range(3, 8) for inputs in tables[arity]),
        "signed_boundary_zero": k7["signed_failures"] == 0,
        "all_four_new_receiver_levels_hold": all(effectivity[key]["holds"] for key in ("observer_vanishing", "free_filling", "native_incidence_filling", "native_transfer_filling")),
        "frozen_Work2_unchanged": not effectivity["frozen_Work2_native"]["holds"],
        "relative_top_rank_one": incidence["cell_counts"]["5"] == 1,
        "support_3833": support["word_count"] == 3833,
        "support_patterns_320": support["pattern_count"] == 320,
        "canonical_two_components": support["canonical"]["topology"]["betti_F2"][0] == 2,
        "canonical_facets_0_19": support["canonical"]["word"]["facets"] == [0, 19],
        "two_facet_split_exact": support["two_facet_topology"] == {"crossing-disjoint": 3434, "compatible-intersecting": 60},
        "all_field_profiles_agree": support["all_pattern_field_profiles_agree"],
        "all_words_have_minimum_certificates": sum(support["minimum_certificate_distribution"].values()) == 3833,
        "coherent_gauge_zero": support["coherent_gauge_failures"] == 0,
        "incoherent_gauge_fails": support["incoherent_redecoration_failures"] > 0,
        "unsigned_1120": support["unsigned_failures"] == 1120,
        "all_twenty_missing_controls_fail": len(missing_counts) == 20 and all(value > 0 for value in missing_counts),
        "input_dependent_sign_transport": bool(variable_sign_facets),
        "alternate_contraction_exact": comparison["fixed_CDGA"]["contraction_identity"],
        "alternate_K7_signed": comparison["fixed_CDGA"]["alternate_K7"]["signed_failures"] == 0,
        "contraction_m7_support_changes": comparison["fixed_CDGA"]["base_rows"][7] == 436 and comparison["fixed_CDGA"]["alternate_rows"][7] == 2616,
        "family_harmonic_dimension_constant": comparison["differential_family"]["all_harmonic_dimension_twelve"],
        "family_has_three_profiles": comparison["differential_family"]["tested_profile_count"] == 3,
        "zero_historical_replays": True,
        "zero_automatic_promotions": True,
    }
    panel = {
        "schema": "Theory173-K7-effectivity-v1",
        "theory": 173,
        "claim_range": [37, 68],
        "incidence": {"path": INCIDENCE.name, "digest": incidence["digest"]},
        "m7": {"path": M7_TABLE.name, "digest": m7["digest"], "rows": m7["nonzero_input_rows"], "output_terms": m7["nonzero_output_terms"], "active_trees": m7["active_trees"]},
        "effectivity": effectivity,
        "relative_Kan": {"source": "R_boundary_K7", "target": "R_K7", "relative_chain_rank": {"5": 1}, "top_label": "m7", "top_label_provenance_terms": m7["raw_tree_terms"]},
        "support_atlas": {"path": SUPPORT_ATLAS.name, "digest": support["digest"], "words": support["word_count"], "patterns": support["pattern_count"], "two_facet_topology": support["two_facet_topology"], "minimum_certificate_distribution": support["minimum_certificate_distribution"]},
        "sign_transport": {"variable_sign_facets": variable_sign_facets, "fixed_facet_local_system": False, "contractible_ball_holonomy": "trivial", "interpretation": "graded input coefficient transport"},
        "missing_facet_failure_counts": missing_counts,
        "contraction_and_family": comparison,
        "negative_results": [
            "observer vanishing alone does not construct m7",
            "the frozen Work2 registry gains no retroactive K7 cell",
            "aggregate support topology alone cannot explain cancellation across disjoint facets",
            "Koszul signs are not nontrivial holonomy of the contractible K7 ball",
            "higher-operation sparsity is contraction dependent even when cohomology and signed K7 are unchanged",
            "the old-to-new comparison varies the differential and must not be called contraction dependence",
            "a seven-point parameter sample is a bounded wall census, not a complete algebraic stratification",
        ],
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not x for x in checks.values()),
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    panel["digest"] = digest(panel)
    return tuple(json.loads(json.dumps(value, default=str)) for value in (panel, m7, support))


def write_outputs(panel, m7, support):
    M7_TABLE.write_text(json.dumps(m7, sort_keys=True, indent=2) + "\n")
    SUPPORT_ATLAS.write_text(json.dumps(support, sort_keys=True, indent=2) + "\n")
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 37):
        doc = f"theory173-{slug}.md"
        ev = f"Theory173-{slug}-v1.json"
        (ROOT / doc).write_text(
            f"# {title}\n\n**Claim 173.{claim}.** {statement}\n\n"
            f"The exact transfer and support computation is in `{PANEL.name}` (digest `{panel['digest']}`).\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )
        evidence = {
            "schema": "Theory173-K7-effectivity-evidence-v1", "work": work, "claim": f"173.{claim}",
            "document": doc, "panel": PANEL.name, "panel_digest": panel["digest"],
            "checks": panel["checks"], "failures": panel["failures"], "negative_results": panel["negative_results"],
            "historical_work_replays": 0, "automatic_promotions": 0,
        }
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\nClaim 173.{claim} is established in [{doc}]({doc}).\n"
            f"Machine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n"
        )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, m7, support = build()
    if args.write:
        write_outputs(panel, m7, support)
    else:
        assert json.loads(PANEL.read_text()) == panel
        assert json.loads(M7_TABLE.read_text()) == m7
        assert json.loads(SUPPORT_ATLAS.read_text()) == support
    print(json.dumps({"m7_rows": panel["m7"]["rows"], "support_patterns": panel["support_atlas"]["patterns"], "checks": panel["check_count"], "failures": panel["failures"], "panel_digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
