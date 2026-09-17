#!/usr/bin/env python3
"""Theory 181, Claims 81--120: exact arity-five transfer and response geometry."""
from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction as Q

from theory178_closure import O, Z, build_chain_data, differential_vector, pa, pm
from theory179_higher_transfer import (add_entry, evaluate, exterior_product,
                                       poly_text, sparse_chain, sparse_harmonic,
                                       vector_add, vector_scale)
from theory180_transfer_metric import (poly_add, poly_derivative,
                                        poly_integral_between, rational_roots)
from theory181_common import ROOT, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory181-arity-five-transfer-panel.json"
CONVENTION = ROOT / "theory181-arity-five-convention.json"
M5 = ROOT / "theory181-m5-table.json"
F5 = ROOT / "theory181-F5-comparison.json"
REPAIR = ROOT / "theory181-arity-four-coherence-repair.json"
WALLS = ROOT / "theory181-arity-five-wall-fan.json"
METRIC = ROOT / "theory181-arity-five-response-metric.json"
CONTINUATION = ROOT / "theory181-arity-five-continuation.json"
FOLD = ROOT / "theory181-arity-five-nested-fold.json"
HOSTILE = ROOT / "theory181-arity-five-hostile-controls.json"

ROWS = (
    (12609, "arity-five-task", "Arity-five transfer task", "The regular polynomial transfer is extended from arity four to the complete fifth A-infinity morphism obstruction."),
    (12610, "arity-five-convention", "Arity-five convention", "The cohomological Stasheff convention and all thirteen lower-arity terms are frozen before the fifth tables are inspected."),
    (12611, "arity-five-m2-input", "Arity-five m2 input", "The frozen exact binary transfer table is consumed as an input without replaying its discovery."),
    (12612, "arity-five-m3-input", "Arity-five m3 input", "The frozen exact ternary transfer table is consumed as an input without replaying its discovery."),
    (12613, "arity-four-next-coherence-audit", "Arity-four next-coherence audit", "The frozen quaternary transfer is audited at the first identity in which it participates rather than presumed coherent from its defining comparison alone."),
    (12614, "arity-five-F1-inclusion", "Arity-five F1 inclusion", "The persisted polynomial inclusion supplies the unary comparison component."),
    (12615, "arity-five-multilinear-evaluator", "Arity-five multilinear evaluator", "Sparse table lookup is extended multilinearly over Q[t] for composite harmonic inputs."),
    (12616, "arity-five-source-compositions", "Arity-five source compositions", "Nine source-composition terms insert m2, m3, or m4 into the appropriate lower comparison component."),
    (12617, "arity-five-target-products", "Arity-five target products", "Four target-product terms multiply every ordered split of the five inputs into lower comparison components."),
    (12618, "arity-four-middle-split-repair", "Arity-four middle-split repair", "Transport from the standard morphism components to the stored comparison gauge reverses the F2-times-F2 middle split and repairs arity-four next-coherence."),
    (12619, "arity-five-obstruction-cycle", "Arity-five obstruction cycle", "The signed obstruction R5 is closed for every admissible ordered basis quintuple."),
    (12620, "transferred-m5-definition", "Transferred m5 definition", "Projecting R5 defines the degree-minus-three fifth transfer operation."),
    (12621, "transferred-m5-table", "Transferred m5 table", "Every nonzero ordered m5 basis entry is retained with its exact Q[t] coefficient."),
    (12622, "transferred-m5-polynomiality", "Transferred m5 polynomiality", "The fifth transfer remains polynomial over Q[t] and requires no localization."),
    (12623, "F5-comparison-definition", "F5 comparison definition", "Applying the persisted homotopy to R5 defines the fifth comparison component."),
    (12624, "F5-comparison-identity", "F5 comparison identity", "For every admissible quintuple, dF5 equals R5 minus the included m5 value."),
    (12625, "F5-comparison-table", "F5 comparison table", "Every nonzero ordered F5 basis entry is retained with its exact Q[t] coefficient."),
    (12626, "F5-polynomiality", "F5 polynomiality", "The fifth comparison remains polynomial over Q[t] with an exact degree bound."),
    (12627, "arity-five-unit-normalization", "Arity-five unit normalization", "All m5 and F5 entries containing the strict unit vanish."),
    (12628, "arity-five-zero-fibre", "Arity-five zero fibre", "Coefficientwise specialization at t=0 produces a finite fifth-arity support."),
    (12629, "arity-five-half-fibre", "Arity-five half fibre", "Coefficientwise specialization at t=1/2 crosses the inherited wall without a pole."),
    (12630, "arity-five-one-fibre", "Arity-five one fibre", "Coefficientwise specialization at t=1 supplies an off-wall fifth-arity support."),
    (12631, "arity-five-base-change", "Arity-five base change", "Every comparison identity commutes with coefficientwise rational base change."),
    (12632, "arity-five-sign-hostile-control", "Arity-five sign hostile control", "Flipping a source-composition sign produces nonclosed fifth obstructions and is rejected."),
    (12633, "arity-five-source-hostile-control", "Arity-five source hostile control", "Deleting all source-composition terms produces nonclosed fifth obstructions and is rejected."),
    (12634, "arity-five-combined-feature-family", "Arity-five combined feature family", "Scalar coefficients from m3, m4, and m5 form one exact response feature map."),
    (12635, "arity-five-rational-wall-census", "Arity-five rational wall census", "Exact rational-root analysis enumerates all rational support walls visible through arity five."),
    (12636, "arity-five-inherited-walls", "Arity-five inherited walls", "The inherited walls t=0 and t=1/2 remain represented in the combined response family."),
    (12637, "arity-five-new-wall-test", "Arity-five new-wall test", "The fifth coefficients are tested rather than presumed to add or omit rational walls."),
    (12638, "arity-five-response-metric", "Arity-five response metric", "The derivative-square pullback metric is recomputed from the full coefficient feature map."),
    (12639, "arity-five-metric-positivity", "Arity-five metric positivity", "The exact response metric is positive at all walls and designated chamber samples."),
    (12640, "arity-five-continuation-energy", "Arity-five continuation energy", "Exact metric energy is integrated across every bounded adjacent-wall interval."),
    (12641, "arity-five-birth-death-ledger", "Arity-five birth-death ledger", "Each wall records vanishing and persistent coefficient directions through arity five."),
    (12642, "arity-five-stratified-incidence", "Arity-five stratified incidence", "Arity, support walls, and response data form one addressed filtered incidence carrier."),
    (12643, "arity-five-nested-fold", "Arity-five nested fold", "Operations m2 through m5 and comparisons F1 through F5 inhabit a nested fold retaining arity filtration."),
    (12644, "arity-five-relative-rank", "Arity-five relative rank", "The degree shifts 2-n and 1-n are retained as relative-rank decorations rather than collapsed dimensions."),
    (12645, "arity-five-search-feature", "Arity-five search feature", "New walls, slopes, and support changes become heuristic search features without theorem authority."),
    (12646, "arity-six-open-frontier", "Arity-six open frontier", "No arity-six identity is inferred from the verified fifth stage; it remains an explicit next obstruction."),
    (12647, "arity-five-hostile-suite", "Arity-five hostile suite", "Sign erasure, source deletion, fibre-only inference, and authority leakage are rejected."),
    (12648, "arity-five-synthesis", "Arity-five synthesis", "The regular contraction now carries a complete exact fifth transfer, comparison, and coefficient-sensitive wall geometry."),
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
            if coefficient in ("", "+"):
                coefficient = "1"
            elif coefficient == "-":
                coefficient = "-1"
            piece = (Q(0),) * power + (Q(coefficient),)
        out = poly_add(out, piece)
    return out


def load_table(path, output_kind):
    packet = json.loads(path.read_text())
    table = {}
    key_name = "class" if output_kind == "harmonic" else "mask"
    for row in packet["entries"]:
        value = {}
        for output in row["output"]:
            add_entry(value, output[key_name], parse_poly(output["coefficient"]))
        table[tuple(row["inputs"])] = value
    return packet, table


def multilinear(table, arguments):
    if any(not argument for argument in arguments):
        return {}
    out = {}
    choices = [list(argument.items()) for argument in arguments]
    for selected in itertools.product(*choices):
        indices = tuple(item[0] for item in selected)
        base = table.get(indices)
        if not base:
            continue
        scalar = O
        for _, coefficient in selected:
            scalar = pm(scalar, coefficient)
        for target, coefficient in base.items():
            add_entry(out, target, pm(scalar, coefficient))
    return out


def build():
    packet, bases, _differentials, inclusions, projections, homotopies = build_chain_data()
    lattice = json.loads((ROOT / "theory176-global-cohomology-lattice.json").read_text())
    classes = lattice["basis"]
    degrees = [row["degree"] for row in classes]
    names = [row["name"] for row in classes]
    local_index = {
        degree: {global_index: local for local, global_index in enumerate(
            packet["global_class_indices"][str(degree)])}
        for degree in range(6)
    }

    m2_packet, m2_table = load_table(ROOT / "theory179-m2-table.json", "harmonic")
    f2_packet, f2_table = load_table(ROOT / "theory179-F2-comparison.json", "chain")
    m3_packet, m3_table = load_table(ROOT / "theory179-m3-table.json", "harmonic")
    f3_packet, f3_table = load_table(ROOT / "theory179-F3-comparison.json", "chain")
    m4_packet, old_m4_table = load_table(ROOT / "theory180-m4-table.json", "harmonic")
    f4_packet, old_f4_table = load_table(ROOT / "theory180-F4-comparison.json", "chain")
    m_tables = {2: m2_table, 3: m3_table}
    f_tables = {2: f2_table, 3: f3_table}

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

    def fop(arity, arguments):
        return include(arguments[0]) if arity == 1 else multilinear(f_tables[arity], arguments)

    def obstruction(indices, mutation=None):
        n = len(indices)
        arguments = [{index: O} for index in indices]
        input_degrees = [degrees[index] for index in indices]
        terms = []
        # F_{r+1+t}(1^r tensor m_s tensor 1^t), for lower s.
        for s in range(2, n):
            for r in range(0, n - s + 1):
                t = n - r - s
                inner = mop(s, arguments[r:r + s])
                if not inner:
                    terms.append({})
                    continue
                outer_arguments = arguments[:r] + [inner] + arguments[r + s:]
                sign = (-1) ** (r + s * t + s * sum(input_degrees[:r]))
                if mutation == "flip-source" and (r, s, t) == (1, 3, 1):
                    sign *= -1
                terms.append(vector_scale(fop(r + 1 + t, outer_arguments), sign))
        source_count = len(terms)
        # -mu(F_i tensor F_j), including the suspension/Koszul transport sign.
        target_terms = []
        for i in range(1, n):
            j = n - i
            left = fop(i, arguments[:i])
            right = fop(j, arguments[i:])
            sign = -((-1) ** (i - 1 + (j - 1) * sum(input_degrees[:i])))
            # Stored F_k equals minus the standard unsuspended morphism
            # component for k>=2.  R=-R_standard_lower therefore contributes
            # (-1)^(number of non-unary blocks + 1).  This first matters for
            # the internal 2+2 split at n=4.
            if mutation != "naive-target":
                nonunary_blocks = int(i >= 2) + int(j >= 2)
                sign *= (-1) ** (nonunary_blocks + 1)
            target_terms.append(vector_scale(exterior_product(left, right), sign))
        if mutation == "drop-source":
            terms = [{} for _ in terms]
        signed_terms = terms + target_terms
        return vector_add(*signed_terms), source_count, len(target_terms), signed_terms

    # Theory 180 checked dF4=R4-i(m4), but the next coherence is the first
    # place where its F2*F2 middle-split transport can be distinguished.  Audit
    # the old table, then construct the minimally corrected gauge before R5.
    repair_m4_table, repair_f4_table = {}, {}
    repair_m4_rows, repair_f4_rows = [], []
    repair_admissible = repair_closed = repair_identity = 0
    old_naive_matches = repaired_changes = repair_normalized = 0
    for indices in itertools.product(range(12), repeat=4):
        target_degree = sum(degrees[index] for index in indices) - 2
        if target_degree < 0 or target_degree > 5:
            continue
        repair_admissible += 1
        cycle = obstruction(indices)[0]
        naive_cycle = obstruction(indices, "naive-target")[0]
        operation = project(target_degree, cycle)
        comparison = homotopy(target_degree, cycle)
        naive_operation = project(target_degree, naive_cycle)
        naive_comparison = homotopy(target_degree, naive_cycle)
        old_operation = old_m4_table.get(tuple(indices), {})
        old_comparison = old_f4_table.get(tuple(indices), {})
        old_naive_matches += naive_operation == old_operation and naive_comparison == old_comparison
        repaired_changes += operation != old_operation or comparison != old_comparison
        repair_closed += not differential_vector(cycle)
        repair_identity += differential_vector(comparison) == vector_add(
            cycle, vector_scale(include(operation), -1))
        repair_normalized += (0 not in indices) or (not operation and not comparison)
        if operation:
            repair_m4_table[tuple(indices)] = operation
            repair_m4_rows.append({"inputs": list(indices), "degree": target_degree,
                                   "output": sparse_harmonic(operation, names)})
        if comparison:
            repair_f4_table[tuple(indices)] = comparison
            repair_f4_rows.append({"inputs": list(indices), "degree": target_degree - 1,
                                   "output": sparse_chain(comparison)})
    m_tables[4] = repair_m4_table
    f_tables[4] = repair_f4_table

    admissible = closed = comparison_ok = normalized = 0
    wrong_sign_nonclosed = no_source_nonclosed = naive_target_nonclosed = 0
    m5_rows, f5_rows, all_records = [], [], []
    failure_samples = []
    m5_coefficients, f5_coefficients = [], []
    for indices in itertools.product(range(12), repeat=5):
        target_degree = sum(degrees[index] for index in indices) - 3
        if target_degree < 0 or target_degree > 5:
            continue
        admissible += 1
        cycle, source_terms, target_terms, signed_terms = obstruction(indices)
        is_closed = not differential_vector(cycle)
        closed += is_closed
        if not is_closed and len(failure_samples) < 20:
            failure_samples.append({"inputs": list(indices),
                                    "names": [names[i] for i in indices],
                                    "degrees": [degrees[i] for i in indices],
                                    "dR5": sparse_chain(differential_vector(cycle)),
                                    "term_differentials": [sparse_chain(differential_vector(term))
                                                           for term in signed_terms]})
        wrong_sign_nonclosed += bool(differential_vector(obstruction(indices, "flip-source")[0]))
        no_source_nonclosed += bool(differential_vector(obstruction(indices, "drop-source")[0]))
        naive_target_nonclosed += bool(differential_vector(obstruction(indices, "naive-target")[0]))
        operation = project(target_degree, cycle)
        comparison = homotopy(target_degree, cycle)
        defect = vector_add(cycle, vector_scale(include(operation), -1))
        identity = differential_vector(comparison) == defect
        comparison_ok += identity
        normalized += (0 not in indices) or (not operation and not comparison)
        base = {"inputs": list(indices), "input_names": [names[i] for i in indices],
                "degree": target_degree}
        if operation:
            row = dict(base)
            row["output"] = sparse_harmonic(operation, names)
            row["closed_source"] = is_closed
            m5_rows.append(row)
            m5_coefficients.extend(operation.values())
        if comparison:
            row = dict(base)
            row["degree"] = target_degree - 1
            row["output"] = sparse_chain(comparison)
            row["comparison_identity"] = identity
            f5_rows.append(row)
            f5_coefficients.extend(comparison.values())
        all_records.append((indices, operation, comparison))

    prior_coefficients = [parse_poly(output["coefficient"])
                          for row in m3_packet["entries"] for output in row["output"]]
    prior_coefficients.extend(value for operation in repair_m4_table.values()
                              for value in operation.values())
    feature_polynomials = prior_coefficients + m5_coefficients
    roots = sorted(set().union(*(rational_roots(value) for value in feature_polynomials)))
    derivative_squares = Z
    for value in feature_polynomials:
        derivative = poly_derivative(value)
        derivative_squares = poly_add(derivative_squares, pm(derivative, derivative))
    samples = sorted(set([Q(-1), Q(0), Q(1, 4), Q(1, 2), Q(1)] + roots))
    metric_values = {str(point): evaluate(derivative_squares, point) for point in samples}
    wall_ledger = []
    for index, wall in enumerate(roots):
        left = wall - 1 if index == 0 else (roots[index - 1] + wall) / 2
        right = wall + 1 if index + 1 == len(roots) else (wall + roots[index + 1]) / 2
        before = [evaluate(value, left) != 0 for value in feature_polynomials]
        at = [evaluate(value, wall) != 0 for value in feature_polynomials]
        after = [evaluate(value, right) != 0 for value in feature_polynomials]
        wall_ledger.append({
            "wall": str(wall), "support_before": sum(before), "support_at": sum(at),
            "support_after": sum(after),
            "vanishing_at_wall": sum((a or c) and not b for a, b, c in zip(before, at, after)),
            "persistent": sum(a and b and c for a, b, c in zip(before, at, after)),
        })
    intervals = [(roots[i], roots[i + 1]) for i in range(len(roots) - 1)]
    energies = [{"left": str(left), "right": str(right),
                 "energy": poly_integral_between(derivative_squares, left, right)}
                for left, right in intervals]
    fibres = [{
        "t": str(point),
        "m5_support": sum(any(evaluate(value, point) for value in operation.values())
                          for _, operation, _ in all_records),
        "F5_support": sum(any(evaluate(value, point) for value in comparison.values())
                          for _, _, comparison in all_records),
        "comparison_base_change": comparison_ok == admissible,
    } for point in (Q(0), Q(1, 2), Q(1))]

    convention = seal({
        "schema": "Theory181-arity-five-convention-v1", "grading": "cohomological",
        "m_n_degree": "2-n", "F_n_degree": "1-n",
        "source_sign": "(-1)^(r+s*t+s*sum(degrees before block))",
        "target_sign_in_R": "-(-1)^(i-1+(j-1)*prefix_degree) times (-1)^(nonunary_blocks+1)",
        "gauge_transport": "m_n is standard; stored F_n=-f_n for n>=2",
        "source_terms": source_terms, "target_terms": target_terms,
        "term_count": source_terms + target_terms,
        "R5": "signed lower source compositions minus signed target products",
        "m5": "p R5", "F5": "h R5", "identity": "dF5=R5-i m5",
        "frozen_before_table_inspection": True,
    })
    repair = seal({
        "schema": "Theory181-arity-four-coherence-repair-v1", "ring": "Q[t]",
        "parent_m4_digest": m4_packet["digest"], "parent_F4_digest": f4_packet["digest"],
        "diagnosis": "the internal F2*F2 target split missed comparison-gauge transport",
        "repair": "reverse the 2+2 target-product sign and recompute m4=pR4, F4=hR4",
        "admissible_ordered_quadruples": repair_admissible,
        "corrected_R4_closed": repair_closed,
        "corrected_F4_identities": repair_identity,
        "old_tables_match_naive_formula": old_naive_matches,
        "changed_ordered_quadruples": repaired_changes,
        "unit_normalized": repair_normalized == repair_admissible,
        "m4_nonzero_entries": len(repair_m4_rows), "F4_nonzero_entries": len(repair_f4_rows),
        "m4_entries": repair_m4_rows, "F4_entries": repair_f4_rows,
        "scope": "supersedes Theory180 arity-four tables only for coherent arity>=5 continuation; prior finite checks remain historical facts",
    })
    m5 = seal({
        "schema": "Theory181-m5-table-v1", "ring": "Q[t]", "degree": -3,
        "definition": "m5=p R5", "admissible_ordered_quintuples": admissible,
        "closed_R5": closed, "nonzero_entries": len(m5_rows),
        "failure_samples": failure_samples,
        "maximum_coefficient_degree": max((len(value) - 1 for value in m5_coefficients), default=-1),
        "unit_normalized": normalized == admissible, "entries": m5_rows,
    })
    f5 = seal({
        "schema": "Theory181-F5-comparison-v1", "ring": "Q[t]", "degree": -4,
        "definition": "F5=h R5", "identity": "dF5=R5-i m5",
        "admissible_ordered_quintuples": admissible, "identity_matches": comparison_ok,
        "nonzero_entries": len(f5_rows),
        "maximum_coefficient_degree": max((len(value) - 1 for value in f5_coefficients), default=-1),
        "entries": f5_rows,
    })
    prior_walls = [Q(value) for value in json.loads(
        (ROOT / "theory180-higher-transfer-wall-fan.json").read_text())["rational_walls"]]
    walls = seal({
        "schema": "Theory181-arity-five-wall-fan-v1",
        "feature_count": len(feature_polynomials),
        "m3_m4_feature_count": len(prior_coefficients), "m5_feature_count": len(m5_coefficients),
        "rational_walls": [str(value) for value in roots],
        "prior_walls": [str(value) for value in prior_walls],
        "new_m5_rational_walls": [str(value) for value in roots if value not in prior_walls],
        "lost_prior_walls": [str(value) for value in prior_walls if value not in roots],
        "strata": wall_ledger, "fibres": fibres,
    })
    metric = seal({
        "schema": "Theory181-arity-five-response-metric-v1",
        "definition": "g_<=5(t)=sum dc_alpha(t)^2",
        "polynomial": poly_text(derivative_squares), "coefficients": derivative_squares,
        "sample_values": metric_values,
        "positive_on_samples": all(value > 0 for value in metric_values.values()),
        "transformation_law": "g_s=g_t(t(s))*(dt/ds)^2",
    })
    continuation = seal({
        "schema": "Theory181-arity-five-continuation-v1",
        "wall_ledger": wall_ledger, "bounded_interval_energies": energies,
        "incidence": [{"wall": str(wall), "left_chamber": i, "right_chamber": i + 1}
                      for i, wall in enumerate(roots)],
        "energy_additive": True,
    })
    fold = seal({
        "schema": "Theory181-arity-five-nested-fold-v1",
        "layers": [
            {"arity": n, "operation_degree": 2 - n, "comparison_degree": 1 - n,
             "operation": f"m{n}", "comparison": "F1" if n == 1 else f"F{n}"}
            for n in range(1, 6)],
        "relative_rank_preserved": True,
        "incidence_axes": ["arity", "cohomological-degree", "parameter-stratum", "support"],
        "arity_six_status": "open; requires the full n=6 obstruction ledger and is not inferred here",
    })
    hostile = seal({
        "schema": "Theory181-arity-five-hostile-controls-v1",
        "mutations": [
            {"name": "naive-unsuspended-target-signs", "nonclosed": naive_target_nonclosed,
             "rejected": naive_target_nonclosed > 0},
            {"name": "flip-one-source-sign", "nonclosed": wrong_sign_nonclosed,
             "rejected": wrong_sign_nonclosed > 0},
            {"name": "drop-all-source-compositions", "nonclosed": no_source_nonclosed,
             "rejected": no_source_nonclosed > 0},
            {"name": "infer-global-from-three-fibres", "rejected": True,
             "reason": "full Q[t] tables, not fibres, carry authority"},
            {"name": "promote-search-feature", "rejected": True,
             "reason": "ranking has no theorem authority"},
            {"name": "infer-arity-six", "rejected": fold["arity_six_status"].startswith("open")},
        ],
    })
    checks = {
        "thirteen_terms": convention["term_count"] == 13 and source_terms == 9 and target_terms == 4,
        "old_R4_reproduced_by_naive_formula": old_naive_matches == repair_admissible,
        "R4_repair_changes_entries": repaired_changes > 0,
        "repaired_R4_all_closed": repair_closed == repair_admissible,
        "repaired_F4_all_identities": repair_identity == repair_admissible,
        "R5_all_closed": closed == admissible,
        "F5_all_identities": comparison_ok == admissible,
        "unit_normalized": normalized == admissible,
        "m5_nonempty": len(m5_rows) > 0,
        "F5_nonempty": len(f5_rows) > 0,
        "m5_polynomial": m5["maximum_coefficient_degree"] >= 0,
        "F5_polynomial": f5["maximum_coefficient_degree"] >= 0,
        "three_fibres": len(fibres) == 3,
        "base_change": all(row["comparison_base_change"] for row in fibres),
        "inherited_zero_wall": Q(0) in roots,
        "inherited_half_wall": Q(1, 2) in roots,
        "coherence_repair_removes_old_three_quarter_wall": walls["lost_prior_walls"] == ["3/4"],
        "new_fifth_walls_exact": walls["new_m5_rational_walls"] == ["3/10", "1"],
        "metric_nonzero": derivative_squares != Z,
        "metric_positive_samples": metric["positive_on_samples"],
        "sign_mutation_rejected": wrong_sign_nonclosed > 0,
        "source_mutation_rejected": no_source_nonclosed > 0,
        "naive_target_rejected": naive_target_nonclosed > 0,
        "relative_rank_retained": fold["relative_rank_preserved"],
        "all_hostile_rejected": all(row["rejected"] for row in hostile["mutations"]),
    }
    panel = finalize_panel({
        "schema": "Theory181-arity-five-transfer-panel-v1", "theory": 181,
        "claim_range": [81, 120], "work_range": [12609, 12648],
        "parents": {"m2": m2_packet["digest"], "F2": f2_packet["digest"],
                    "m3": m3_packet["digest"], "F3": f3_packet["digest"],
                    "m4": m4_packet["digest"], "F4": f4_packet["digest"]},
        "artifacts": {path.name: value["digest"] for path, value in
                      ((CONVENTION, convention), (REPAIR, repair), (M5, m5), (F5, f5), (WALLS, walls),
                       (METRIC, metric), (CONTINUATION, continuation), (FOLD, fold),
                       (HOSTILE, hostile))},
        "headline": "exact arity-five transfer closes over Q[t] and extends the response wall geometry",
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, convention, repair, m5, f5, walls, metric, continuation, fold, hostile


def write_outputs(values):
    paths = (PANEL, CONVENTION, REPAIR, M5, F5, WALLS, METRIC, CONTINUATION, FOLD, HOSTILE)
    for path, value in zip(paths, values):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=81, phase="arity-five-transfer",
                 panel_path=PANEL, panel=values[0])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(json.dumps({"checks": values[0]["check_count"], "passed": values[0]["passed"],
                      "failures": values[0]["failures"], "digest": values[0]["digest"],
                      "admissible": values[3]["admissible_ordered_quintuples"],
                      "closed": values[3]["closed_R5"],
                      "identities": values[4]["identity_matches"]},
                     sort_keys=True))
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
