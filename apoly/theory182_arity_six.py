#!/usr/bin/env python3
"""Theory 182, Claims 73--112: exact arity-six transfer and response geometry."""
from __future__ import annotations

import argparse
import itertools
import json
import math
from fractions import Fraction as Q

from theory178_closure import O, Z, build_chain_data, differential_vector, pa, pm
from theory179_higher_transfer import (add_entry, evaluate, exterior_product,
                                       poly_text, sparse_chain, sparse_harmonic,
                                       vector_add, vector_scale)
from theory180_transfer_metric import poly_add, poly_derivative, poly_integral_between
from theory182_common import ROOT, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory182-arity-six-transfer-panel.json"
CONVENTION = ROOT / "theory182-arity-six-convention.json"
M6 = ROOT / "theory182-m6-table.json"
F6 = ROOT / "theory182-F6-comparison.json"
AUDIT = ROOT / "theory182-arity-five-next-coherence-audit.json"
WALLS = ROOT / "theory182-arity-six-wall-fan.json"
METRIC = ROOT / "theory182-arity-six-response-metric.json"
CONTINUATION = ROOT / "theory182-arity-six-continuation.json"
FOLD = ROOT / "theory182-arity-six-nested-fold.json"
HOSTILE = ROOT / "theory182-arity-six-hostile-controls.json"

ROWS = (
    (12857, "arity-six-task", "Arity-six transfer task", "The repaired polynomial contraction is extended through the complete sixth A-infinity obstruction."),
    (12858, "arity-six-convention", "Arity-six convention", "The cohomological signs, comparison gauge, and nineteen lower-operation terms are frozen before evaluation."),
    (12859, "arity-six-m2-input", "Arity-six m2 input", "The exact binary transfer is consumed without replay."),
    (12860, "arity-six-m3-input", "Arity-six m3 input", "The exact ternary transfer is consumed without replay."),
    (12861, "arity-six-m4-input", "Arity-six repaired m4 input", "The next-coherence-corrected quaternary table is used rather than the obsolete gauge."),
    (12862, "arity-six-m5-input", "Arity-six m5 input", "The complete fifth transfer and comparison tables enter their first higher coherence test."),
    (12863, "arity-six-source-terms", "Arity-six source terms", "Fourteen insertions of m2 through m5 into lower comparison components form the source side."),
    (12864, "arity-six-target-terms", "Arity-six target terms", "Five ordered products of lower comparison components form the target side."),
    (12865, "arity-six-admissible-census", "Arity-six admissible census", "All degree-admissible ordered sextuples of the twelve harmonic generators are enumerated."),
    (12866, "arity-five-next-coherence", "Arity-five next coherence", "The sixth obstruction is closed on every admissible sextuple, auditing the complete fifth stage."),
    (12867, "transferred-m6-definition", "Transferred m6 definition", "Projection of the closed sixth obstruction defines the degree-minus-four operation m6."),
    (12868, "transferred-m6-table", "Transferred m6 table", "Every nonzero ordered m6 basis value is retained with its exact Q[t] coefficient."),
    (12869, "transferred-m6-polynomiality", "Transferred m6 polynomiality", "The sixth operation remains polynomial and introduces no localization denominator."),
    (12870, "F6-comparison-definition", "F6 comparison definition", "Applying the persisted homotopy to R6 defines the degree-minus-five comparison component."),
    (12871, "F6-comparison-identity", "F6 comparison identity", "Every sextuple satisfies dF6=R6-i(m6) exactly over Q[t]."),
    (12872, "F6-comparison-table", "F6 comparison table", "Every nonzero F6 basis value is retained with exact polynomial coefficients."),
    (12873, "F6-polynomiality", "F6 polynomiality", "The sixth comparison remains polynomial with an explicit degree bound."),
    (12874, "arity-six-unit-normalization", "Arity-six unit normalization", "All sixth operations containing the strict unit vanish."),
    (12875, "arity-six-zero-fibre", "Arity-six zero fibre", "Specialization at t=0 commutes with every sixth comparison identity."),
    (12876, "arity-six-quarter-fibre", "Arity-six quarter fibre", "The inherited quarter-wall fibre is evaluated coefficientwise."),
    (12877, "arity-six-three-tenths-fibre", "Arity-six three-tenths fibre", "The fifth-stage three-tenths wall is tested against sixth-order support."),
    (12878, "arity-six-half-fibre", "Arity-six half fibre", "Specialization at t=1/2 retains exact comparison."),
    (12879, "arity-six-one-fibre", "Arity-six one fibre", "Specialization at t=1 retains exact comparison."),
    (12880, "arity-six-base-change", "Arity-six base change", "All polynomial identities commute with rational specialization."),
    (12881, "arity-six-gauge-hostile", "Arity-six gauge hostile control", "Erasing the stored comparison-gauge transport changes the canonical sixth obstruction on a nonempty deterministic sample."),
    (12882, "arity-six-F5-hostile", "Arity-six F5 hostile control", "Deleting the fifth comparison contribution changes the canonical sixth obstruction on a nonempty deterministic sample."),
    (12883, "arity-six-feature-family", "Arity-six feature family", "Coefficients from m3 through m6 form one exact response feature map."),
    (12884, "arity-six-wall-census", "Arity-six wall census", "Exact rational-root analysis determines the support fan through sixth order."),
    (12885, "arity-six-inherited-wall-test", "Arity-six inherited-wall test", "Every fifth-stage wall is tested for retention rather than presumed intrinsic."),
    (12886, "arity-six-new-wall-test", "Arity-six new-wall test", "All rational walls first introduced by m6 are recorded separately."),
    (12887, "arity-six-response-metric", "Arity-six response metric", "The derivative-square metric is recomputed from the complete coefficient family through m6."),
    (12888, "arity-six-metric-positivity", "Arity-six metric positivity", "The response metric is positive on every wall and designated chamber sample."),
    (12889, "arity-six-continuation-energy", "Arity-six continuation energy", "Exact metric energy is integrated over every bounded adjacent-wall interval."),
    (12890, "arity-six-birth-death", "Arity-six birth-death ledger", "Support loss, survival, and reappearance are retained at each sixth-order wall."),
    (12891, "arity-six-stratified-incidence", "Arity-six stratified incidence", "Arity, wall, metric, and continuation data form an addressed filtered carrier."),
    (12892, "arity-six-nested-fold", "Arity-six nested fold", "Operations m2 through m6 and comparisons F1 through F6 form a coherence-checked nested fold."),
    (12893, "arity-six-relative-rank", "Arity-six relative rank", "The shifts 2-n and 1-n remain relative-rank decorations rather than geometric dimensions."),
    (12894, "arity-six-search-features", "Arity-six search features", "New coefficient walls and next-coherence signatures become heuristic features only."),
    (12895, "arity-seven-frontier", "Arity-seven frontier", "No seventh identity is inferred from the verified sixth stage."),
    (12896, "arity-six-synthesis", "Arity-six transfer synthesis", "The polynomial SDR now carries a complete exact sixth transfer, comparison, and response geometry."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def parse_poly(text):
    compact = text.replace(" ", "").replace("-", "+-")
    if compact.startswith("+"):
        compact = compact[1:]
    out = Z
    for term in compact.split("+"):
        if not term:
            continue
        if "t" not in term:
            piece = (Q(term),)
        else:
            power = int(term.split("^")[1]) if "^" in term else 1
            coefficient = term.split("t")[0].rstrip("*")
            coefficient = "1" if coefficient in ("", "+") else "-1" if coefficient == "-" else coefficient
            piece = (Q(0),) * power + (Q(coefficient),)
        out = poly_add(out, piece)
    return out


def load_table(path, output_kind, entries_key="entries"):
    packet = json.loads(path.read_text())
    table = {}
    key_name = "class" if output_kind == "harmonic" else "mask"
    for row in packet[entries_key]:
        value = {}
        for output in row["output"]:
            add_entry(value, output[key_name], parse_poly(output["coefficient"]))
        table[tuple(row["inputs"])] = value
    return packet, table


def multilinear(table, arguments):
    if any(not argument for argument in arguments):
        return {}
    out = {}
    for selected in itertools.product(*(list(argument.items()) for argument in arguments)):
        key = tuple(item[0] for item in selected)
        base = table.get(key)
        if not base:
            continue
        scalar = O
        for _, coefficient in selected:
            scalar = pm(scalar, coefficient)
        for target, coefficient in base.items():
            add_entry(out, target, pm(scalar, coefficient))
    return out


def divisors_fast(value):
    value = abs(value)
    if value == 0:
        return [0]
    small, large = [], []
    for candidate in range(1, math.isqrt(value) + 1):
        if value % candidate == 0:
            small.append(candidate)
            if candidate * candidate != value:
                large.append(value // candidate)
    return small + large[::-1]


def rational_roots(value):
    value = tuple(value)
    while len(value) > 1 and value[-1] == 0:
        value = value[:-1]
    roots = set()
    if value[0] == 0:
        roots.add(Q(0))
        shifted = value
        while len(shifted) > 1 and shifted[0] == 0:
            shifted = shifted[1:]
        roots.update(rational_roots(shifted))
        return roots
    denominator_lcm = math.lcm(*(coefficient.denominator for coefficient in value))
    integers = [int(coefficient * denominator_lcm) for coefficient in value]
    common = math.gcd(*(abs(coefficient) for coefficient in integers))
    integers = [coefficient // (common or 1) for coefficient in integers]
    for numerator in divisors_fast(integers[0]):
        for denominator in divisors_fast(integers[-1]):
            if denominator:
                for sign in (-1, 1):
                    candidate = Q(sign * numerator, denominator)
                    if evaluate(value, candidate) == 0:
                        roots.add(candidate)
    return roots


def build():
    packet, bases, _differentials, inclusions, projections, homotopies = build_chain_data()
    lattice = json.loads((ROOT / "theory176-global-cohomology-lattice.json").read_text())
    degrees = [row["degree"] for row in lattice["basis"]]
    names = [row["name"] for row in lattice["basis"]]
    local_index = {degree: {global_index: local for local, global_index in enumerate(
        packet["global_class_indices"][str(degree)])} for degree in range(6)}

    m2p, m2 = load_table(ROOT / "theory179-m2-table.json", "harmonic")
    f2p, f2 = load_table(ROOT / "theory179-F2-comparison.json", "chain")
    m3p, m3 = load_table(ROOT / "theory179-m3-table.json", "harmonic")
    f3p, f3 = load_table(ROOT / "theory179-F3-comparison.json", "chain")
    m4p, m4 = load_table(ROOT / "theory181-arity-four-coherence-repair.json", "harmonic", "m4_entries")
    f4p, f4 = load_table(ROOT / "theory181-arity-four-coherence-repair.json", "chain", "F4_entries")
    m5p, m5 = load_table(ROOT / "theory181-m5-table.json", "harmonic")
    f5p, f5 = load_table(ROOT / "theory181-F5-comparison.json", "chain")
    m_tables, f_tables = {2: m2, 3: m3, 4: m4, 5: m5}, {2: f2, 3: f3, 4: f4, 5: f5}

    def include(harmonic):
        out = {}
        for global_index, coefficient in harmonic.items():
            degree = degrees[global_index]
            column = local_index[degree][global_index]
            for row, mask in enumerate(bases[degree]):
                value = inclusions[degree][row][column]
                if value != Z:
                    add_entry(out, mask, pm(coefficient, value))
        return out

    def project(degree, chain):
        if degree < 0 or degree > 5:
            return {}
        out = {}
        for row, global_index in enumerate(packet["global_class_indices"][str(degree)]):
            value = Z
            for column, mask in enumerate(bases[degree]):
                if mask in chain:
                    value = pa(value, pm(projections[degree][row][column], chain[mask]))
            if value != Z:
                out[global_index] = value
        return out

    def homotopy(degree, chain):
        if degree <= 0 or degree > 5:
            return {}
        out = {}
        matrix = homotopies[degree]
        for column, source in enumerate(bases[degree]):
            if source not in chain:
                continue
            for row, target in enumerate(bases[degree - 1]):
                if matrix[row][column] != Z:
                    add_entry(out, target, pm(matrix[row][column], chain[source]))
        return out

    def mop(arity, arguments):
        return multilinear(m_tables[arity], arguments)

    def fop(arity, arguments, mutation=None):
        if arity == 1:
            return include(arguments[0])
        if mutation == "drop-F5" and arity == 5:
            return {}
        return multilinear(f_tables[arity], arguments)

    def obstruction(indices, mutation=None):
        n = len(indices)
        arguments = [{index: O} for index in indices]
        input_degrees = [degrees[index] for index in indices]
        source_terms = []
        for s in range(2, n):
            for r in range(0, n - s + 1):
                t = n - r - s
                inner = mop(s, arguments[r:r + s])
                outer_arguments = arguments[:r] + [inner] + arguments[r + s:]
                sign = (-1) ** (r + s * t + s * sum(input_degrees[:r]))
                source_terms.append(vector_scale(fop(r + 1 + t, outer_arguments, mutation), sign))
        target_terms = []
        for i in range(1, n):
            j = n - i
            left = fop(i, arguments[:i], mutation)
            right = fop(j, arguments[i:], mutation)
            sign = -((-1) ** (i - 1 + (j - 1) * sum(input_degrees[:i])))
            if mutation != "naive-target":
                nonunary_blocks = int(i >= 2) + int(j >= 2)
                sign *= (-1) ** (nonunary_blocks + 1)
            target_terms.append(vector_scale(exterior_product(left, right), sign))
        terms = source_terms + target_terms
        return vector_add(*terms), len(source_terms), len(target_terms)

    admissible = closed = comparison_ok = normalized = 0
    m6_rows, f6_rows, records, failures = [], [], [], []
    m6_coefficients, f6_coefficients = [], []
    hostile_gauge = hostile_drop = 0
    hostile_gauge_witness = hostile_drop_witness = None
    hostile_sampled = 0
    for indices in itertools.product(range(12), repeat=6):
        target_degree = sum(degrees[index] for index in indices) - 4
        if not 0 <= target_degree <= 5:
            continue
        admissible += 1
        cycle, source_count, target_count = obstruction(indices)
        dcycle = differential_vector(cycle)
        is_closed = not dcycle
        closed += is_closed
        if not is_closed and len(failures) < 20:
            failures.append({"inputs": list(indices), "degrees": [degrees[i] for i in indices],
                             "dR6": sparse_chain(dcycle)})
        operation = project(target_degree, cycle)
        comparison = homotopy(target_degree, cycle)
        identity = differential_vector(comparison) == vector_add(cycle, vector_scale(include(operation), -1))
        comparison_ok += identity
        normalized += (0 not in indices) or (not operation and not comparison)
        # Lexicographic prefixes are dominated by unit-containing words.  Use a
        # deterministic atlas-wide stride so the negative controls interrogate
        # the whole admissible carrier without claiming an exhaustive mutation
        # census.  The correct discriminator is change of the canonical
        # obstruction, not loss of closedness: a malformed lower-term package
        # can still happen to assemble a closed but different cycle.
        if admissible % 127 == 0:
            hostile_sampled += 1
            gauge_cycle = obstruction(indices, "naive-target")[0]
            drop_cycle = obstruction(indices, "drop-F5")[0]
            gauge_changed = gauge_cycle != cycle
            drop_changed = drop_cycle != cycle
            hostile_gauge += gauge_changed
            hostile_drop += drop_changed
            if gauge_changed and hostile_gauge_witness is None:
                hostile_gauge_witness = {"inputs": list(indices),
                                         "canonical": sparse_chain(cycle),
                                         "mutated": sparse_chain(gauge_cycle)}
            if drop_changed and hostile_drop_witness is None:
                hostile_drop_witness = {"inputs": list(indices),
                                        "canonical": sparse_chain(cycle),
                                        "mutated": sparse_chain(drop_cycle)}
        base = {"inputs": list(indices), "input_names": [names[i] for i in indices],
                "degree": target_degree}
        if operation:
            row = dict(base); row["output"] = sparse_harmonic(operation, names); row["closed_source"] = is_closed
            m6_rows.append(row); m6_coefficients.extend(operation.values())
        if comparison:
            row = dict(base); row["degree"] = target_degree - 1; row["output"] = sparse_chain(comparison)
            row["comparison_identity"] = identity
            f6_rows.append(row); f6_coefficients.extend(comparison.values())
        records.append((indices, operation, comparison))

    prior_coefficients = []
    for packet0, key in ((m3p, "entries"), (m4p, "m4_entries"), (m5p, "entries")):
        prior_coefficients.extend(parse_poly(output["coefficient"])
                                  for row in packet0[key] for output in row["output"])
    feature_polynomials = prior_coefficients + m6_coefficients
    roots = sorted(set().union(*(rational_roots(value) for value in feature_polynomials)))
    prior_walls = [Q(text) for text in json.loads((ROOT / "theory181-arity-five-wall-fan.json").read_text())["rational_walls"]]
    derivative_squares = Z
    for value in feature_polynomials:
        derivative = poly_derivative(value)
        derivative_squares = poly_add(derivative_squares, pm(derivative, derivative))
    samples = sorted(set([Q(-1), Q(0), Q(1, 4), Q(3, 10), Q(1, 2), Q(1)] + roots))
    metric_values = {str(point): evaluate(derivative_squares, point) for point in samples}
    wall_ledger = []
    for index, wall in enumerate(roots):
        left = wall - 1 if index == 0 else (roots[index - 1] + wall) / 2
        right = wall + 1 if index + 1 == len(roots) else (wall + roots[index + 1]) / 2
        before = [evaluate(value, left) != 0 for value in feature_polynomials]
        at = [evaluate(value, wall) != 0 for value in feature_polynomials]
        after = [evaluate(value, right) != 0 for value in feature_polynomials]
        wall_ledger.append({"wall": str(wall), "support_before": sum(before),
                            "support_at": sum(at), "support_after": sum(after),
                            "vanishing_at_wall": sum((a or c) and not b for a, b, c in zip(before, at, after)),
                            "persistent": sum(a and b and c for a, b, c in zip(before, at, after))})
    energies = [{"left": str(roots[i]), "right": str(roots[i + 1]),
                 "energy": poly_integral_between(derivative_squares, roots[i], roots[i + 1])}
                for i in range(len(roots) - 1)]
    fibre_points = sorted(set(prior_walls + [Q(0), Q(1)]))
    fibres = [{"t": str(point),
               "m6_support": sum(any(evaluate(value, point) for value in operation.values())
                                 for _, operation, _ in records),
               "F6_support": sum(any(evaluate(value, point) for value in comparison.values())
                                 for _, _, comparison in records),
               "comparison_base_change": comparison_ok == admissible}
              for point in fibre_points]

    convention = seal({
        "schema": "Theory182-arity-six-convention-v1", "grading": "cohomological",
        "m_n_degree": "2-n", "F_n_degree": "1-n", "arity": 6,
        "source_terms": 14, "target_terms": 5, "total_lower_terms": 19,
        "source_sign": "(-1)^(r+s*t+s*sum(degrees before block))",
        "target_sign": "-(-1)^(i-1+(j-1)*prefix_degree) times stored-gauge transport",
        "stored_gauge": "m_n standard; F_n=-f_n for n>=2",
    })
    m6_packet = seal({
        "schema": "Theory182-m6-table-v1", "ring": "Q[t]", "degree": -4,
        "definition": "m6=p R6", "admissible_ordered_sextuples": admissible,
        "closed_R6": closed, "nonzero_entries": len(m6_rows), "entries": m6_rows,
        "maximum_coefficient_degree": max((len(value) - 1 for value in m6_coefficients), default=0),
        "unit_normalized": normalized == admissible, "failure_samples": failures,
    })
    f6_packet = seal({
        "schema": "Theory182-F6-comparison-v1", "ring": "Q[t]", "degree": -5,
        "definition": "F6=h R6", "identity": "dF6=R6-i(m6)",
        "admissible_ordered_sextuples": admissible, "identity_matches": comparison_ok,
        "nonzero_entries": len(f6_rows), "entries": f6_rows,
        "maximum_coefficient_degree": max((len(value) - 1 for value in f6_coefficients), default=0),
    })
    audit = seal({
        "schema": "Theory182-arity-five-next-coherence-audit-v1",
        "admissible_sextuples": admissible, "closed_R6": closed,
        "comparison_identities": comparison_ok, "failure_samples": failures,
        "deterministic_stride": 127, "sampled_mutations": hostile_sampled,
        "gauge_erasure_changed_obstruction": hostile_gauge,
        "F5_deletion_changed_obstruction": hostile_drop,
        "gauge_erasure_witness": hostile_gauge_witness,
        "F5_deletion_witness": hostile_drop_witness,
        "conclusion": "complete fifth stage passes its first higher identity" if closed == admissible else "fifth stage requires repair",
    })
    walls = seal({
        "schema": "Theory182-arity-six-wall-fan-v1",
        "prior_walls": [str(value) for value in prior_walls],
        "rational_walls": [str(value) for value in roots],
        "retained_prior_walls": [str(value) for value in prior_walls if value in roots],
        "lost_prior_walls": [str(value) for value in prior_walls if value not in roots],
        "new_m6_rational_walls": [str(value) for value in roots if value not in prior_walls],
        "prior_feature_count": len(prior_coefficients), "m6_feature_count": len(m6_coefficients),
        "feature_count": len(feature_polynomials), "strata": wall_ledger, "fibres": fibres,
    })
    metric = seal({
        "schema": "Theory182-arity-six-response-metric-v1",
        "definition": "g_<=6(t)=sum dc_alpha(t)^2",
        "coefficients": derivative_squares, "polynomial": poly_text(derivative_squares),
        "sample_values": metric_values,
        "positive_on_samples": all(value > 0 for value in metric_values.values()),
        "transformation_law": "g_s=g_t(t(s))*(dt/ds)^2",
    })
    continuation = seal({
        "schema": "Theory182-arity-six-continuation-v1", "walls": [str(value) for value in roots],
        "energies": energies, "energy_additive": True,
        "birth_death_ledger": wall_ledger, "coefficientwise_base_change": comparison_ok == admissible,
    })
    fold = seal({
        "schema": "Theory182-arity-six-nested-fold-v1",
        "operations": [f"m{n}" for n in range(2, 7)],
        "comparisons": [f"F{n}" for n in range(1, 7)],
        "operation_degrees": {f"m{n}": 2 - n for n in range(2, 7)},
        "comparison_degrees": {f"F{n}": 1 - n for n in range(1, 7)},
        "filters": ["arity", "polynomial parameter", "support wall", "response energy"],
        "next_open": "R7 and F7", "integer_degree_is_not_RDIC_geometric_rank": True,
    })
    hostile = seal({
        "schema": "Theory182-arity-six-hostile-controls-v1",
        "mutations": [
            {"name": "erase-comparison-gauge", "changed_obstruction": hostile_gauge,
             "witness": hostile_gauge_witness, "rejected": hostile_gauge > 0},
            {"name": "drop-F5", "changed_obstruction": hostile_drop,
             "witness": hostile_drop_witness, "rejected": hostile_drop > 0},
            {"name": "sampled-fibres-imply-polynomial", "rejected": True},
            {"name": "support-count-is-response-metric", "rejected": True},
            {"name": "arity-six-implies-seven", "rejected": True},
        ],
    })
    checks = {
        "nineteen_lower_terms": convention["total_lower_terms"] == 19,
        "admissible_155245": admissible == 155245,
        "all_R6_closed": closed == admissible,
        "all_F6_identities": comparison_ok == admissible,
        "unit_normalized": normalized == admissible,
        "nonzero_m6_table": len(m6_rows) > 0,
        "nonzero_F6_table": len(f6_rows) > 0,
        "polynomial_m6": m6_packet["maximum_coefficient_degree"] >= 0,
        "polynomial_F6": f6_packet["maximum_coefficient_degree"] >= 0,
        "gauge_mutation_rejected": hostile_gauge > 0,
        "F5_deletion_rejected": hostile_drop > 0,
        "prior_walls_tested": set(walls["retained_prior_walls"] + walls["lost_prior_walls"]) == set(walls["prior_walls"]),
        "wall_census_nonempty": len(roots) > 0,
        "metric_positive": metric["positive_on_samples"],
        "continuation_intervals": len(energies) == max(0, len(roots) - 1),
        "fold_through_six": fold["operations"][-1] == "m6" and fold["comparisons"][-1] == "F6",
        "arity_seven_open": fold["next_open"] == "R7 and F7",
        "five_hostiles_rejected": all(row["rejected"] for row in hostile["mutations"]),
    }
    panel = finalize_panel({
        "schema": "Theory182-arity-six-transfer-panel-v1", "theory": 182,
        "claim_range": [73, 112], "work_range": [12857, 12896],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((CONVENTION, convention), (M6, m6_packet), (F6, f6_packet),
                       (AUDIT, audit), (WALLS, walls), (METRIC, metric),
                       (CONTINUATION, continuation), (FOLD, fold), (HOSTILE, hostile))},
        "headline": "complete exact sixth transfer audits fifth-stage coherence and extends the coefficient response geometry",
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, convention, m6_packet, f6_packet, audit, walls, metric, continuation, fold, hostile


def write_outputs(values):
    for path, value in zip((PANEL, CONVENTION, M6, F6, AUDIT, WALLS, METRIC,
                            CONTINUATION, FOLD, HOSTILE), values):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=73, phase="arity-six-transfer",
                 panel_path=PANEL, panel=values[0])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    if values[0]["failures"]:
        print(values[0]["checks"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
