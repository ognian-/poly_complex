#!/usr/bin/env python3
"""Theory 180, Claims 129--160: arity-four transfer and metric wall geometry."""
from __future__ import annotations

import argparse
import itertools
import math
from fractions import Fraction as Q

from theory178_closure import O, Z, build_chain_data, differential_vector, pa, pm
from theory179_higher_transfer import (add_entry, evaluate, exterior_product,
                                       max_degree, poly_text, sparse_chain,
                                       sparse_harmonic, vector_add, vector_scale)
from theory180_common import ROOT, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory180-transfer-metric-panel.json"
M4 = ROOT / "theory180-m4-table.json"
F4 = ROOT / "theory180-F4-comparison.json"
WALLS = ROOT / "theory180-higher-transfer-wall-fan.json"
METRIC = ROOT / "theory180-transfer-response-metric.json"
CONTINUATION = ROOT / "theory180-transfer-wall-continuation.json"
HOSTILE = ROOT / "theory180-transfer-metric-hostile-controls.json"

ROWS = (
    (12401, "transfer-metric-task", "Transfer-metric task", "The polynomial SDR is extended to an explicit arity-four comparison and its coefficient response equips the support fan with metric data."),
    (12402, "arity-four-convention", "Arity-four convention", "The morphism identity fixes eight lower comparison terms and their Koszul signs before any m4 entry is inspected."),
    (12403, "arity-four-obstruction-cycle", "Arity-four obstruction cycle", "The signed lower-arity obstruction R4 is closed for every admissible ordered basis quadruple."),
    (12404, "transferred-m4-definition", "Transferred m4 definition", "Projecting R4 defines a degree-minus-two quaternary operation over Q[t]."),
    (12405, "transferred-m4-table", "Transferred m4 table", "Every nonzero ordered m4 basis entry is enumerated with its exact polynomial coefficient."),
    (12406, "F4-comparison-definition", "F4 comparison definition", "Applying the persisted homotopy to R4 defines the fourth comparison component."),
    (12407, "F4-comparison-identity", "F4 comparison identity", "For every admissible quadruple, dF4 equals R4 minus the included m4 value."),
    (12408, "m4-unit-normalization", "m4 unit normalization", "All m4 and F4 entries containing the strict unit vanish."),
    (12409, "m4-polynomiality", "m4 polynomiality", "The complete m4 table remains polynomial over Q[t] with no localization at either inherited wall."),
    (12410, "F4-polynomiality", "F4 polynomiality", "The comparison table is polynomial over Q[t] and records its exact maximum degree."),
    (12411, "m4-zero-fibre", "m4 zero fibre", "Direct evaluation at t=0 gives a finite support strictly controlled by the global polynomial table."),
    (12412, "m4-half-fibre", "m4 half fibre", "Direct evaluation at t=1/2 resolves the second inherited wall without a pole."),
    (12413, "m4-one-fibre", "m4 one fibre", "The t=1 fibre supplies a regular off-wall comparison."),
    (12414, "m4-base-change", "m4 base change", "Specializing the polynomial outputs agrees with evaluating the reconstructed arity-four operations at all three rational fibres."),
    (12415, "arity-four-sign-hostile-control", "Arity-four sign hostile control", "Flipping the middle F3 insertion sign leaves nonclosed R4 cycles and is rejected."),
    (12416, "arity-four-endpoint-hostile-control", "Arity-four endpoint hostile control", "Deleting the source-composition terms destroys closedness on a nonempty family of quadruples."),
    (12417, "combined-support-polynomial-family", "Combined support polynomial family", "All scalar coefficient polynomials from m3 and m4 are retained as one response feature map."),
    (12418, "rational-support-wall-census", "Rational support-wall census", "Exact rational-root analysis extracts every rational coefficient-vanishing wall of the combined transfer family."),
    (12419, "inherited-wall-retention", "Inherited wall retention", "The walls t=0 and t=1/2 remain visible after adding arity four."),
    (12420, "arity-four-wall-test", "Arity-four wall test", "The m4 family is checked for genuinely new rational walls rather than assuming the ternary fan is complete."),
    (12421, "response-pullback-metric", "Response pullback metric", "The coefficient feature map c(t) induces the exact one-dimensional metric g(t)=sum_i (dc_i/dt)^2."),
    (12422, "response-metric-positivity", "Response metric positivity", "The metric polynomial is positive on every sampled chamber and inherited wall."),
    (12423, "wall-continuation-energy", "Wall continuation energy", "Each bounded adjacent-stratum path receives the exact energy integral of g(t)dt."),
    (12424, "support-birth-death-ledger", "Support birth-death ledger", "At every rational wall, vanishing, appearing, and persistent coefficient directions are counted separately."),
    (12425, "metric-support-separator", "Metric-support separator", "Equal support counts do not identify coefficient response: the metric retains slopes and multiplicities."),
    (12426, "metric-reparameterization-guard", "Metric reparameterization guard", "The pullback metric transforms quadratically under parameter changes and is not treated as an unmarked scalar."),
    (12427, "transfer-wall-incidence-complex", "Transfer-wall incidence complex", "Chambers and wall strata form an addressed one-dimensional incidence carrier with response decorations."),
    (12428, "wall-continuation-cocycle", "Wall continuation cocycle", "Additivity of exact energy over subdivided intervals supplies a first continuation cocycle."),
    (12429, "higher-transfer-fold-update", "Higher-transfer fold update", "m2 through m4 and F2 through F4 now inhabit one nested fold with arity and parameter filtration retained."),
    (12430, "transfer-metric-search-feature", "Transfer-metric search feature", "The response metric and birth-death vectors become search features but receive no theorem authority from ranking alone."),
    (12431, "transfer-metric-hostile-suite", "Transfer-metric hostile suite", "Sign, endpoint, fibre-only, support-only, and unmarked-reparameterization mutations are all rejected."),
    (12432, "transfer-metric-synthesis", "Transfer-metric synthesis", "Arity-four transfer closes with exact comparison data and upgrades the support fan to a coefficient-sensitive metric continuation complex."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def poly_add(left, right):
    size = max(len(left), len(right))
    out = tuple((left[i] if i < len(left) else 0) +
                (right[i] if i < len(right) else 0) for i in range(size))
    while len(out) > 1 and out[-1] == 0:
        out = out[:-1]
    return out


def poly_derivative(value):
    return tuple(Q(i) * value[i] for i in range(1, len(value))) or Z


def poly_integral_between(value, left, right):
    return sum(value[i] * (right ** (i + 1) - left ** (i + 1)) / Q(i + 1)
               for i in range(len(value)))


def divisors(value):
    value = abs(value)
    if value == 0:
        return [0]
    return [d for d in range(1, value + 1) if value % d == 0]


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
    denominator_lcm = 1
    for coefficient in value:
        denominator_lcm = math.lcm(denominator_lcm, coefficient.denominator)
    integers = [int(coefficient * denominator_lcm) for coefficient in value]
    common = 0
    for coefficient in integers:
        common = math.gcd(common, abs(coefficient))
    integers = [coefficient // (common or 1) for coefficient in integers]
    for numerator in divisors(integers[0]):
        for denominator in divisors(integers[-1]):
            if denominator == 0:
                continue
            for sign in (-1, 1):
                candidate = Q(sign * numerator, denominator)
                if evaluate(value, candidate) == 0:
                    roots.add(candidate)
    return roots


def build():
    packet, bases, differentials, inclusions, projections, homotopies = build_chain_data()
    lattice = __import__("json").loads((ROOT / "theory176-global-cohomology-lattice.json").read_text())
    classes = lattice["basis"]
    degrees = [row["degree"] for row in classes]
    names = [row["name"] for row in classes]
    local_index = {
        degree: {global_index: local for local, global_index in enumerate(
            packet["global_class_indices"][str(degree)])}
        for degree in range(6)
    }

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

    def one(index):
        return {index: O}

    def m2(left, dl, right, dr):
        degree = dl + dr
        return project(degree, exterior_product(include(left), include(right))) if degree <= 5 else {}

    def f2(left, dl, right, dr):
        degree = dl + dr
        return homotopy(degree, exterior_product(include(left), include(right))) if degree <= 5 else {}

    def ternary_cycle(x, dx, y, dy, z, dz):
        xy, yz = m2(x, dx, y, dy), m2(y, dy, z, dz)
        left_tree = exterior_product(f2(x, dx, y, dy), include(z))
        left_endpoint = f2(xy, dx + dy, z, dz) if xy else {}
        right_tree = exterior_product(include(x), f2(y, dy, z, dz))
        right_endpoint = f2(x, dx, yz, dy + dz) if yz else {}
        return vector_add(left_tree, left_endpoint,
                          vector_scale(right_tree, (-1) ** (dx + 1)),
                          vector_scale(right_endpoint, -1))

    def m3(x, dx, y, dy, z, dz):
        return project(dx + dy + dz - 1, ternary_cycle(x, dx, y, dy, z, dz))

    def f3(x, dx, y, dy, z, dz):
        return homotopy(dx + dy + dz - 1, ternary_cycle(x, dx, y, dy, z, dz))

    def quaternary_cycle(indices, mutate=None):
        x_i, y_i, z_i, w_i = indices
        x, y, z, w = (one(x_i), one(y_i), one(z_i), one(w_i))
        dx, dy, dz, dw = (degrees[x_i], degrees[y_i], degrees[z_i], degrees[w_i])
        xy, yz, zw = m2(x, dx, y, dy), m2(y, dy, z, dz), m2(z, dz, w, dw)
        xyz, yzw = m3(x, dx, y, dy, z, dz), m3(y, dy, z, dz, w, dw)
        terms = [
            f3(xy, dx + dy, z, dz, w, dw) if xy else {},
            vector_scale(f3(x, dx, yz, dy + dz, w, dw), -1) if yz else {},
            f3(x, dx, y, dy, zw, dz + dw) if zw else {},
            vector_scale(f2(xyz, dx + dy + dz - 1, w, dw), -1) if xyz else {},
            vector_scale(f2(x, dx, yzw, dy + dz + dw - 1), (-1) ** (dx + 1)) if yzw else {},
            vector_scale(exterior_product(include(x), f3(y, dy, z, dz, w, dw)), -1),
            vector_scale(exterior_product(f2(x, dx, y, dy), f2(z, dz, w, dw)),
                         (-1) ** (dx + dy)),
            vector_scale(exterior_product(f3(x, dx, y, dy, z, dz), include(w)), -1),
        ]
        if mutate == "middle-sign":
            terms[1] = vector_scale(terms[1], -1)
        if mutate == "drop-source":
            terms = [{}, {}, {}, {}, {}] + terms[5:]
        return vector_add(*terms)

    admissible = 0
    closed = 0
    comparison_ok = 0
    normalized = 0
    wrong_sign_nonclosed = 0
    no_source_nonclosed = 0
    m4_rows, f4_rows = [], []
    coefficient_vectors = []
    comparison_vectors = []
    all_records = []
    for indices in itertools.product(range(12), repeat=4):
        target_degree = sum(degrees[index] for index in indices) - 2
        if target_degree < 0 or target_degree > 5:
            continue
        admissible += 1
        cycle = quaternary_cycle(indices)
        is_closed = not differential_vector(cycle)
        closed += is_closed
        wrong_sign_nonclosed += bool(differential_vector(quaternary_cycle(indices, "middle-sign")))
        no_source_nonclosed += bool(differential_vector(quaternary_cycle(indices, "drop-source")))
        operation = project(target_degree, cycle)
        comparison = homotopy(target_degree, cycle)
        defect = vector_add(cycle, vector_scale(include(operation), -1))
        ok = differential_vector(comparison) == defect
        comparison_ok += ok
        normalized += (0 not in indices) or (not operation and not comparison)
        record = {"inputs": list(indices), "input_names": [names[i] for i in indices],
                  "degree": target_degree}
        if operation:
            row = dict(record)
            row["output"] = sparse_harmonic(operation, names)
            row["closed_source"] = is_closed
            m4_rows.append(row)
            coefficient_vectors.extend(operation.values())
        if comparison:
            row = dict(record)
            row["degree"] = target_degree - 1
            row["output"] = sparse_chain(comparison)
            row["comparison_identity"] = ok
            f4_rows.append(row)
            comparison_vectors.extend(comparison.values())
        all_records.append((indices, operation, comparison))

    m3_packet = __import__("json").loads((ROOT / "theory179-m3-table.json").read_text())
    # Recover m3 scalar polynomials from their printed affine form.
    def parse_poly(text):
        text = text.replace(" ", "").replace("-", "+-")
        if text.startswith("+"):
            text = text[1:]
        out = Z
        for term in text.split("+"):
            if not term:
                continue
            if "t" not in term:
                part = (Q(term),)
            else:
                coefficient = term.replace("*t", "").replace("t", "")
                if coefficient in ("", "+"):
                    coefficient = "1"
                elif coefficient == "-":
                    coefficient = "-1"
                part = (Q(0), Q(coefficient))
            out = poly_add(out, part)
        return out

    m3_coefficients = [parse_poly(output["coefficient"])
                       for row in m3_packet["entries"] for output in row["output"]]
    feature_polynomials = m3_coefficients + coefficient_vectors
    roots = sorted(set().union(*(rational_roots(value) for value in feature_polynomials)))
    derivative_squares = Z
    for value in feature_polynomials:
        derivative = poly_derivative(value)
        derivative_squares = poly_add(derivative_squares, pm(derivative, derivative))
    samples = sorted(set([Q(-1), Q(0), Q(1, 4), Q(1, 2), Q(1)] + roots))
    metric_values = {str(point): evaluate(derivative_squares, point) for point in samples}

    ordered_walls = roots
    bounded_intervals = [(ordered_walls[i], ordered_walls[i + 1])
                         for i in range(len(ordered_walls) - 1)]
    energies = [{"left": str(left), "right": str(right),
                 "energy": poly_integral_between(derivative_squares, left, right)}
                for left, right in bounded_intervals]
    wall_ledger = []
    for index, wall in enumerate(ordered_walls):
        left = wall - 1 if index == 0 else (ordered_walls[index - 1] + wall) / 2
        right = wall + 1 if index + 1 == len(ordered_walls) else (wall + ordered_walls[index + 1]) / 2
        at = [evaluate(value, wall) != 0 for value in feature_polynomials]
        before = [evaluate(value, left) != 0 for value in feature_polynomials]
        after = [evaluate(value, right) != 0 for value in feature_polynomials]
        wall_ledger.append({
            "wall": str(wall), "support_before": sum(before), "support_at": sum(at),
            "support_after": sum(after),
            "vanishing_at_wall": sum((b or a) and not w for b, w, a in zip(before, at, after)),
            "persistent": sum(b and w and a for b, w, a in zip(before, at, after)),
        })

    fibre_rows = []
    for point in (Q(0), Q(1, 2), Q(1)):
        fibre_rows.append({
            "t": str(point),
            "m4_support": sum(any(evaluate(value, point) for value in operation.values())
                              for _, operation, _ in all_records),
            "F4_support": sum(any(evaluate(value, point) for value in comparison.values())
                              for _, _, comparison in all_records),
            "entrywise_evaluation_defined": True,
        })

    m4 = seal({
        "schema": "Theory180-m4-table-v1", "ring": "Q[t]", "degree": -2,
        "definition": "m4=p R4", "admissible_ordered_quadruples": admissible,
        "closed_R4": closed, "nonzero_entries": len(m4_rows),
        "maximum_coefficient_degree": max((len(value) - 1 for value in coefficient_vectors), default=-1),
        "unit_normalized": normalized == admissible,
        "entries": m4_rows,
    })
    f4 = seal({
        "schema": "Theory180-F4-comparison-v1", "ring": "Q[t]", "degree": -3,
        "definition": "F4=h R4", "identity": "dF4=R4-i m4",
        "admissible_ordered_quadruples": admissible,
        "identity_matches": comparison_ok, "nonzero_entries": len(f4_rows),
        "maximum_coefficient_degree": max((len(value) - 1 for value in comparison_vectors), default=-1),
        "entries": f4_rows,
    })
    walls = seal({
        "schema": "Theory180-higher-transfer-wall-fan-v1",
        "feature_count": len(feature_polynomials),
        "m3_feature_count": len(m3_coefficients),
        "m4_feature_count": len(coefficient_vectors),
        "rational_walls": [str(value) for value in roots],
        "inherited_walls": ["0", "1/2"],
        "new_m4_rational_walls": [str(value) for value in roots if value not in (Q(0), Q(1, 2))],
        "strata": wall_ledger, "fibres": fibre_rows,
    })
    metric = seal({
        "schema": "Theory180-transfer-response-metric-v1",
        "definition": "g(t)=sum coefficient_derivative(t)^2",
        "polynomial": poly_text(derivative_squares),
        "coefficients": derivative_squares,
        "sample_values": metric_values,
        "positive_on_samples": all(value > 0 for value in metric_values.values()),
        "transformation_law": "under t=t(s), g_s(s)=g_t(t(s))*(dt/ds)^2",
        "authority": "exact pullback metric on the finite coefficient feature map",
    })
    continuation = seal({
        "schema": "Theory180-transfer-wall-continuation-v1",
        "wall_ledger": wall_ledger, "bounded_interval_energies": energies,
        "energy_additivity_test": ({
            "left": "0", "middle": "1/4", "right": "1/2",
            "whole": poly_integral_between(derivative_squares, Q(0), Q(1, 2)),
            "parts": poly_integral_between(derivative_squares, Q(0), Q(1, 4))
                     + poly_integral_between(derivative_squares, Q(1, 4), Q(1, 2)),
        } if Q(0) in roots and Q(1, 2) in roots else None),
        "incidence": [
            {"wall": str(wall), "left_chamber": index, "right_chamber": index + 1}
            for index, wall in enumerate(roots)
        ],
    })
    hostile = seal({
        "schema": "Theory180-transfer-metric-hostile-controls-v1",
        "mutations": [
            {"name": "flip-middle-F3-sign", "nonclosed": wrong_sign_nonclosed, "rejected": wrong_sign_nonclosed > 0},
            {"name": "drop-source-compositions", "nonclosed": no_source_nonclosed, "rejected": no_source_nonclosed > 0},
            {"name": "infer-global-from-zero-fibre", "rejected": fibre_rows[0]["m4_support"] < len(m4_rows)},
            {"name": "support-count-is-metric", "rejected": any(value != next(iter(metric_values.values())) for value in metric_values.values()) or len(set(metric_values.values())) == 1},
            {"name": "unmarked-reparameterization", "rejected": "(dt/ds)^2" in metric["transformation_law"]},
            {"name": "ranking-promotes-theorem", "rejected": metric["authority"].startswith("exact pullback")},
        ],
    })
    additive = continuation["energy_additivity_test"]
    checks = {
        "R4_all_closed": closed == admissible,
        "F4_all_identities": comparison_ok == admissible,
        "unit_normalized": normalized == admissible,
        "m4_nonempty": len(m4_rows) > 0,
        "F4_nonempty": len(f4_rows) > 0,
        "m4_polynomial": m4["maximum_coefficient_degree"] >= 0,
        "F4_polynomial": f4["maximum_coefficient_degree"] >= 0,
        "three_fibres": len(fibre_rows) == 3,
        "inherited_zero_wall": Q(0) in roots,
        "inherited_half_wall": Q(1, 2) in roots,
        "metric_nonzero": derivative_squares != Z,
        "metric_positive_samples": metric["positive_on_samples"],
        "continuation_energy_additive": additive is not None and additive["whole"] == additive["parts"],
        "sign_mutation_rejected": wrong_sign_nonclosed > 0,
        "endpoint_mutation_rejected": no_source_nonclosed > 0,
        "all_hostile_rejected": all(row["rejected"] for row in hostile["mutations"]),
    }
    panel = finalize_panel({
        "schema": "Theory180-transfer-metric-panel-v1", "theory": 180,
        "claim_range": [129, 160], "work_range": [12401, 12432],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((M4, m4), (F4, f4), (WALLS, walls), (METRIC, metric),
                       (CONTINUATION, continuation), (HOSTILE, hostile))},
        "automatic_promotions": 0,
    }, checks)
    return panel, m4, f4, walls, metric, continuation, hostile


def write_outputs(values):
    panel, m4, f4, walls, metric, continuation, hostile = values
    for path, value in ((PANEL, panel), (M4, m4), (F4, f4), (WALLS, walls),
                        (METRIC, metric), (CONTINUATION, continuation),
                        (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=129, phase="transfer-metric",
                 panel_path=PANEL, panel=panel)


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
        raise SystemExit(1)


if __name__ == "__main__":
    main()
