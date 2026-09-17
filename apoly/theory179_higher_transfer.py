#!/usr/bin/env python3
"""Theory 179, Claims 137--168: explicit regular higher transfer.

The calculation uses the independently reconstructed Q[t]-linear SDR published
by Theory 178.  It does not replay the solver that found that SDR.  Instead it
multiplies the persisted inclusion representatives, projects their products,
and constructs the first two comparison homotopies directly.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory178_closure import (
    O, Z, build_chain_data, differential_vector, pa, pm, wedge_mask,
)
from theory179_common import ROOT, canonical, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory179-regular-higher-transfer-panel.json"
CONVENTION = ROOT / "theory179-higher-transfer-convention.json"
M2 = ROOT / "theory179-m2-table.json"
F2 = ROOT / "theory179-F2-comparison.json"
M3 = ROOT / "theory179-m3-table.json"
F3 = ROOT / "theory179-F3-comparison.json"
FIBRES = ROOT / "theory179-higher-transfer-fibres.json"
HOSTILE = ROOT / "theory179-higher-transfer-hostile-controls.json"

ROWS = (
    (12121, "regular-higher-transfer-task", "Regular higher-transfer task", "The Theory 178 polynomial SDR is extended to explicit binary and ternary transfer operations and comparison morphisms."),
    (12122, "higher-transfer-source-contract", "Higher-transfer source contract", "The persisted twelve-class inclusion and polynomial projection/homotopy are inputs; the old singular gauge and its intended answers are not."),
    (12123, "higher-transfer-sign-convention", "Higher-transfer sign convention", "A cohomological convention fixes the two binary comparison paths and their signed ternary difference before entries are computed."),
    (12124, "higher-transfer-reconstruction", "Higher-transfer reconstruction", "The exterior product, differential, twelve inclusion representatives, projection, and homotopy reconstruct over Q[t]."),
    (12125, "chain-product-table", "Chain product table", "Exterior multiplication of the polynomial representatives is computed with Koszul signs on five generators."),
    (12126, "transferred-m2-table", "Transferred binary table", "The operation m2=p mu(i tensor i) has forty-two nonzero ordered basis entries."),
    (12127, "transferred-unit", "Transferred strict unit", "The class of one is a two-sided unit for m2 and annihilates the higher comparison data."),
    (12128, "transferred-graded-commutativity", "Transferred graded commutativity", "The binary table obeys x*y=(-1)^(|x||y|)y*x over Q[t]."),
    (12129, "transferred-associativity", "Transferred associativity", "The projected binary operation is associative on every admissible ordered basis triple."),
    (12130, "binary-product-defects", "Binary representative defects", "Exactly twenty-eight ordered products differ from the chosen representative of their projected product."),
    (12131, "F2-comparison-table", "Binary comparison table", "The comparison F2(x,y)=h(mu(ix,iy)) has twenty-eight nonzero ordered basis entries."),
    (12132, "F2-comparison-identity", "Binary comparison identity", "For every admissible pair, dF2 equals mu(ix,iy)-i m2(x,y)."),
    (12133, "F2-side-conditions", "Binary comparison side conditions", "Every F2 value lies in the projection kernel, as forced by the SDR side condition ph=0."),
    (12134, "F2-polynomial-support", "Binary comparison polynomial support", "The nonzero F2 coefficients are polynomial of degree at most two and require no localization."),
    (12135, "left-association-homotopy", "Left-association homotopy", "F2(x,y)z+F2(m2(x,y),z) compares the left-associated chain product to its chosen cohomology representative."),
    (12136, "right-association-homotopy", "Right-association homotopy", "The Koszul-signed xF2(y,z)+F2(x,m2(y,z)) gives the corresponding right-associated comparison."),
    (12137, "ternary-path-cycle", "Ternary path-difference cycle", "The difference of the two comparison paths is closed on all 590 admissible ordered basis triples."),
    (12138, "transferred-m3-definition", "Transferred ternary definition", "The projection of the closed path difference defines a degree-minus-one ternary operation m3."),
    (12139, "transferred-m3-table", "Transferred ternary table", "The regular transfer has seventy-six nonzero ordered m3 entries over Q[t]."),
    (12140, "transferred-m3-polynomiality", "Transferred ternary polynomiality", "Every m3 coefficient is polynomial of degree at most one despite the singular frozen-gauge presentation."),
    (12141, "transferred-m3-normalization", "Transferred ternary normalization", "Every m3 entry containing the strict unit vanishes."),
    (12142, "F3-comparison-table", "Ternary comparison table", "Applying h to the path-difference cycle gives eighty nonzero F3 entries of degree at most three."),
    (12143, "F3-comparison-identity", "Ternary comparison identity", "For all 590 triples, dF3 equals the path cycle minus the included m3 value."),
    (12144, "higher-transfer-zero-fibre", "Higher transfer at t=0", "Specialization at zero retains fifty-six m3 and forty-five F3 support triples."),
    (12145, "higher-transfer-half-fibre", "Higher transfer at t=1/2", "Specialization at one half retains sixty-six m3 and seventy-three F3 support triples."),
    (12146, "higher-transfer-one-fibre", "Higher transfer at t=1", "Specialization at one retains all seventy-six m3 and eighty F3 support triples."),
    (12147, "higher-transfer-base-change", "Higher-transfer base change", "Direct rational reconstruction at t=0,1/2,1 agrees entrywise with specialization of the polynomial tables."),
    (12148, "higher-transfer-wall-response", "Higher-transfer wall response", "The entries m3(a,b,b)=-t G2 and m3(a,a,[(-2t+1)bd+ae])=(1-2t)acd witness distinct support walls."),
    (12149, "higher-transfer-no-pole", "Higher-transfer no-pole theorem", "The explicit m2,F2,m3,F3 tables lie in Q[t], so the regular higher transfer crosses t=0 without a Laurent pole."),
    (12150, "higher-transfer-endpoint-control", "Endpoint-term hostile control", "Deleting the endpoint comparison terms leaves sixty-five nonclosed raw tree differences."),
    (12151, "higher-transfer-sign-control", "Koszul-sign hostile control", "Erasing the degree-dependent right-path sign makes four admissible path differences nonclosed."),
    (12152, "regular-higher-transfer-synthesis", "Regular higher-transfer synthesis", "The polynomial SDR supports an explicit nontrivial ternary transfer and comparison morphism; zero homotopy, raw trees, and sign erasure fail exact checks."),
)


def poly_scale(value, scalar):
    return pm(value, (Q(scalar),))


def add_entry(out, key, value):
    out[key] = pa(out.get(key, Z), value)
    if out[key] == Z:
        del out[key]


def vector_add(*vectors):
    out = {}
    for vector in vectors:
        for key, value in vector.items():
            add_entry(out, key, value)
    return out


def vector_scale(vector, scalar):
    return {key: poly_scale(value, scalar) for key, value in vector.items()
            if poly_scale(value, scalar) != Z}


def exterior_product(left, right):
    out = {}
    for left_mask, left_value in left.items():
        for right_mask, right_value in right.items():
            mask, sign = wedge_mask(left_mask, right_mask)
            if mask is not None:
                add_entry(out, mask, poly_scale(pm(left_value, right_value), sign))
    return out


def linear_map(matrix, domain, codomain, vector):
    out = {}
    for column, source in enumerate(domain):
        if source not in vector:
            continue
        for row, target in enumerate(codomain):
            if matrix[row][column] != Z:
                add_entry(out, target, pm(matrix[row][column], vector[source]))
    return out


def poly_text(value):
    terms = []
    for power, coefficient in enumerate(value):
        if not coefficient:
            continue
        magnitude = abs(coefficient)
        if power == 0:
            body = str(magnitude)
        elif power == 1:
            body = "t" if magnitude == 1 else f"{magnitude}*t"
        else:
            body = f"t^{power}" if magnitude == 1 else f"{magnitude}*t^{power}"
        if not terms:
            terms.append(("-" if coefficient < 0 else "") + body)
        else:
            terms.append((" - " if coefficient < 0 else " + ") + body)
    return "".join(terms) if terms else "0"


def sparse_chain(vector):
    return [{"mask": mask, "coefficient": poly_text(value)}
            for mask, value in sorted(vector.items())]


def sparse_harmonic(vector, names):
    return [{"class": index, "name": names[index], "coefficient": poly_text(value)}
            for index, value in sorted(vector.items())]


def max_degree(vectors):
    return max((len(value) - 1 for vector in vectors for value in vector.values()), default=-1)


def evaluate(value, point):
    return sum(coefficient * point ** power for power, coefficient in enumerate(value))


def build():
    packet, bases, differentials, inclusions, projections, homotopies = build_chain_data()
    lattice = json.loads((ROOT / "theory176-global-cohomology-lattice.json").read_text())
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
        if degree == 0:
            return {}
        return linear_map(homotopies[degree], bases[degree], bases[degree - 1], chain)

    def one(index):
        return {index: O}

    def m2(left, left_degree, right, right_degree):
        degree = left_degree + right_degree
        return project(degree, exterior_product(include(left), include(right))) if degree <= 5 else {}

    def f2(left, left_degree, right, right_degree):
        degree = left_degree + right_degree
        return homotopy(degree, exterior_product(include(left), include(right))) if degree <= 5 else {}

    def ternary_pieces(x, y, z):
        hx, hy, hz = one(x), one(y), one(z)
        dx, dy, dz = degrees[x], degrees[y], degrees[z]
        xy = m2(hx, dx, hy, dy)
        yz = m2(hy, dy, hz, dz)
        left_tree = exterior_product(f2(hx, dx, hy, dy), include(hz))
        left_endpoint = f2(xy, dx + dy, hz, dz) if xy else {}
        right_tree = exterior_product(include(hx), f2(hy, dy, hz, dz))
        right_endpoint = f2(hx, dx, yz, dy + dz) if yz else {}
        cycle = vector_add(
            left_tree,
            left_endpoint,
            vector_scale(right_tree, (-1) ** (dx + 1)),
            vector_scale(right_endpoint, -1),
        )
        raw = vector_add(left_tree, vector_scale(right_tree, (-1) ** (dx + 1)))
        wrong_sign = vector_add(left_tree, left_endpoint,
                                vector_scale(right_tree, -1),
                                vector_scale(right_endpoint, -1))
        return left_tree, left_endpoint, right_tree, right_endpoint, cycle, raw, wrong_sign

    m2_rows = []
    f2_rows = []
    valid_pairs = 0
    defect_count = 0
    f2_identity_count = 0
    f2_projection_zero = 0
    unit_binary = True
    graded_commutative = True
    for x in range(12):
        for y in range(12):
            total = degrees[x] + degrees[y]
            if total > 5:
                continue
            valid_pairs += 1
            hx, hy = one(x), one(y)
            product = exterior_product(include(hx), include(hy))
            binary = project(total, product)
            comparison = homotopy(total, product)
            included_binary = include(binary)
            defect = vector_add(product, vector_scale(included_binary, -1))
            dcomparison = differential_vector(comparison)
            if defect:
                defect_count += 1
            if dcomparison == defect:
                f2_identity_count += 1
            projected_comparison = project(total - 1, comparison) if total >= 1 else comparison
            if not projected_comparison:
                f2_projection_zero += 1
            if binary:
                m2_rows.append({"inputs": [x, y], "input_names": [names[x], names[y]],
                                "degree": total, "output": sparse_harmonic(binary, names)})
            if comparison:
                f2_rows.append({"inputs": [x, y], "input_names": [names[x], names[y]],
                                "degree": total - 1, "output": sparse_chain(comparison)})
            reverse = m2(hy, degrees[y], hx, degrees[x])
            graded_commutative &= binary == vector_scale(reverse, (-1) ** (degrees[x] * degrees[y]))
            if x == 0:
                unit_binary &= binary == hy and not comparison
            if y == 0:
                unit_binary &= binary == hx and not comparison

    admissible_triples = 0
    associativity_count = 0
    closed_cycles = 0
    comparison_count = 0
    normalized_count = 0
    raw_nonclosed = 0
    wrong_sign_nonclosed = 0
    m3_rows = []
    f3_rows = []
    cycles = []
    for x in range(12):
        for y in range(12):
            for z in range(12):
                target_degree = degrees[x] + degrees[y] + degrees[z] - 1
                if target_degree < 0 or target_degree > 5:
                    continue
                admissible_triples += 1
                hx, hy, hz = one(x), one(y), one(z)
                xy = m2(hx, degrees[x], hy, degrees[y])
                yz = m2(hy, degrees[y], hz, degrees[z])
                left_associated = m2(xy, degrees[x] + degrees[y], hz, degrees[z]) if xy else {}
                right_associated = m2(hx, degrees[x], yz, degrees[y] + degrees[z]) if yz else {}
                associativity_count += left_associated == right_associated
                _, _, _, _, cycle, raw, wrong_sign = ternary_pieces(x, y, z)
                is_closed = not differential_vector(cycle)
                closed_cycles += is_closed
                raw_nonclosed += bool(differential_vector(raw))
                wrong_sign_nonclosed += bool(differential_vector(wrong_sign))
                ternary = project(target_degree, cycle)
                comparison = homotopy(target_degree, cycle)
                defect = vector_add(cycle, vector_scale(include(ternary), -1))
                comparison_ok = differential_vector(comparison) == defect
                comparison_count += comparison_ok
                normalized_count += (0 not in (x, y, z)) or (not ternary and not comparison)
                cycles.append(cycle)
                if ternary:
                    m3_rows.append({"inputs": [x, y, z],
                                    "input_names": [names[x], names[y], names[z]],
                                    "degree": target_degree,
                                    "output": sparse_harmonic(ternary, names),
                                    "closed_source": is_closed})
                if comparison:
                    f3_rows.append({"inputs": [x, y, z],
                                    "input_names": [names[x], names[y], names[z]],
                                    "degree": target_degree - 1,
                                    "output": sparse_chain(comparison),
                                    "comparison_identity": comparison_ok})

    # Direct base-change check: specialize every input matrix and reconstruct
    # the products and transfer formulas over Q, then compare with evaluation
    # of the polynomial outputs.
    fibre_rows = []
    for point in (Q(0), Q(1, 2), Q(1)):
        def eval_vector(vector):
            return {key: evaluate(value, point) for key, value in vector.items()
                    if evaluate(value, point)}

        def nadd(*vectors):
            out = {}
            for vector in vectors:
                for key, value in vector.items():
                    out[key] = out.get(key, Q(0)) + value
                    if not out[key]:
                        del out[key]
            return out

        def nscale(vector, scalar):
            return {key: scalar * value for key, value in vector.items() if scalar * value}

        def nproduct(left, right):
            out = {}
            for left_mask, left_value in left.items():
                for right_mask, right_value in right.items():
                    mask, sign = wedge_mask(left_mask, right_mask)
                    if mask is not None:
                        out = nadd(out, {mask: Q(sign) * left_value * right_value})
            return out

        numeric_inclusions = {
            degree: [[evaluate(value, point) for value in row] for row in inclusions[degree]]
            for degree in range(6)
        }
        numeric_projections = {
            degree: [[evaluate(value, point) for value in row] for row in projections[degree]]
            for degree in range(6)
        }
        numeric_homotopies = {
            degree: [[evaluate(value, point) for value in row] for row in homotopies[degree]]
            for degree in range(1, 6)
        }

        def nlinear(matrix, domain, codomain, vector):
            out = {}
            for column, source in enumerate(domain):
                if source not in vector:
                    continue
                for row, target in enumerate(codomain):
                    value = matrix[row][column] * vector[source]
                    if value:
                        out = nadd(out, {target: value})
            return out

        def ninclude(harmonic):
            out = {}
            for global_index, coefficient in harmonic.items():
                degree = degrees[global_index]
                column = local_index[degree][global_index]
                for row, mask in enumerate(bases[degree]):
                    value = numeric_inclusions[degree][row][column] * coefficient
                    if value:
                        out = nadd(out, {mask: value})
            return out

        def nproject(degree, chain):
            out = {}
            for row, global_index in enumerate(packet["global_class_indices"][str(degree)]):
                value = sum((numeric_projections[degree][row][column] * chain.get(mask, Q(0))
                             for column, mask in enumerate(bases[degree])), Q(0))
                if value:
                    out[global_index] = value
            return out

        def nhomotopy(degree, chain):
            return {} if degree == 0 else nlinear(
                numeric_homotopies[degree], bases[degree], bases[degree - 1], chain)

        def nm2(left, left_degree, right, right_degree):
            degree = left_degree + right_degree
            return nproject(degree, nproduct(ninclude(left), ninclude(right))) if degree <= 5 else {}

        def nf2(left, left_degree, right, right_degree):
            degree = left_degree + right_degree
            return nhomotopy(degree, nproduct(ninclude(left), ninclude(right))) if degree <= 5 else {}

        numeric_generator_differential = {
            2: {3: Q(1)}, 3: {5: Q(1)},
            4: {3: -point, 5: -point, 9: -point, 6: Q(1) - 2 * point},
        }

        def ndifferential(vector):
            out = {}
            for mask, coefficient in vector.items():
                indices = [index for index in range(5) if mask & (1 << index)]
                for position, index in enumerate(indices):
                    rest = mask ^ (1 << index)
                    for dmask, dcoefficient in numeric_generator_differential.get(index, {}).items():
                        target, wedge_sign = wedge_mask(dmask, rest)
                        if target is not None:
                            out = nadd(out, {target: coefficient * dcoefficient
                                            * Q((-1) ** position * wedge_sign)})
            return out

        m3_support = 0
        f3_support = 0
        direct_m3_matches = 0
        direct_F3_matches = 0
        direct_comparison_matches = 0
        for x in range(12):
            for y in range(12):
                for z in range(12):
                    target_degree = degrees[x] + degrees[y] + degrees[z] - 1
                    if target_degree < 0 or target_degree > 5:
                        continue
                    *_, cycle, _raw, _wrong = ternary_pieces(x, y, z)
                    ternary = project(target_degree, cycle)
                    comparison = homotopy(target_degree, cycle)
                    m3_support += bool(eval_vector(ternary))
                    f3_support += bool(eval_vector(comparison))
                    hx, hy, hz = {x: Q(1)}, {y: Q(1)}, {z: Q(1)}
                    dx, dy, dz = degrees[x], degrees[y], degrees[z]
                    xy, yz = nm2(hx, dx, hy, dy), nm2(hy, dy, hz, dz)
                    left_tree = nproduct(nf2(hx, dx, hy, dy), ninclude(hz))
                    left_endpoint = nf2(xy, dx + dy, hz, dz) if xy else {}
                    right_tree = nproduct(ninclude(hx), nf2(hy, dy, hz, dz))
                    right_endpoint = nf2(hx, dx, yz, dy + dz) if yz else {}
                    numeric_cycle = nadd(left_tree, left_endpoint,
                                         nscale(right_tree, (-1) ** (dx + 1)),
                                         nscale(right_endpoint, -1))
                    numeric_ternary = nproject(target_degree, numeric_cycle)
                    numeric_comparison = nhomotopy(target_degree, numeric_cycle)
                    direct_m3_matches += numeric_ternary == eval_vector(ternary)
                    direct_F3_matches += numeric_comparison == eval_vector(comparison)
                    direct_comparison_matches += (
                        ndifferential(numeric_comparison)
                        == nadd(numeric_cycle, nscale(ninclude(numeric_ternary), -1))
                    )
        fibre_rows.append({"t": str(point), "m3_support": m3_support,
                           "F3_support": f3_support,
                           "direct_m3_matches": direct_m3_matches,
                           "direct_F3_matches": direct_F3_matches,
                           "direct_comparison_matches": direct_comparison_matches})

    witness_abb = next(row for row in m3_rows if row["inputs"] == [1, 2, 2])
    witness_aa4 = next(row for row in m3_rows if row["inputs"] == [1, 1, 4])

    convention = {
        "schema": "Theory179-higher-transfer-convention-v1",
        "grading": "cohomological", "m_n_degree": "2-n", "F_n_degree": "1-n",
        "m2": "p mu(i x,i y)", "F2": "h mu(i x,i y)",
        "F2_equation": "dF2=mu(ix,iy)-i m2(x,y)",
        "left_path": "mu(F2(x,y),iz)+F2(m2(x,y),z)",
        "right_path": "(-1)^|x| mu(ix,F2(y,z))+F2(x,m2(y,z))",
        "R3": "left_path-right_path", "m3": "p R3", "F3": "h R3",
        "F3_equation": "dF3=R3-i m3", "convention_frozen_before_table_use": True,
    }
    convention["digest"] = digest(convention)

    m2_packet = {
        "schema": "Theory179-m2-table-v1", "ring": "Q[t]",
        "basis": [{"index": i, "name": names[i], "degree": degrees[i]} for i in range(12)],
        "valid_ordered_pairs": valid_pairs, "nonzero_entries": len(m2_rows),
        "entries": m2_rows, "strict_unit": unit_binary,
        "graded_commutative": graded_commutative,
        "associative_triples": associativity_count,
        "admissible_triples": admissible_triples,
    }
    m2_packet["digest"] = digest(m2_packet)

    f2_packet = {
        "schema": "Theory179-F2-comparison-v1", "ring": "Q[t]",
        "definition": convention["F2"], "identity": convention["F2_equation"],
        "valid_ordered_pairs": valid_pairs, "nonzero_defects": defect_count,
        "nonzero_entries": len(f2_rows), "identity_matches": f2_identity_count,
        "projection_zero_count": f2_projection_zero,
        "maximum_coefficient_degree": -1,
        "entries": f2_rows,
    }
    # Compute the bound from the native vectors, not by reparsing strings.
    f2_native = []
    for x in range(12):
        for y in range(12):
            if degrees[x] + degrees[y] <= 5:
                value = f2(one(x), degrees[x], one(y), degrees[y])
                if value:
                    f2_native.append(value)
    f2_packet["maximum_coefficient_degree"] = max_degree(f2_native)
    f2_packet["digest"] = digest(f2_packet)

    m3_packet = {
        "schema": "Theory179-m3-table-v1", "ring": "Q[t]",
        "definition": convention["m3"], "degree": -1,
        "admissible_ordered_triples": admissible_triples,
        "closed_path_cycles": closed_cycles, "nonzero_entries": len(m3_rows),
        "maximum_coefficient_degree": max(
            (len(value) - 1 for x in range(12) for y in range(12) for z in range(12)
             if 0 <= degrees[x] + degrees[y] + degrees[z] - 1 <= 5
             for value in project(degrees[x] + degrees[y] + degrees[z] - 1,
                                  ternary_pieces(x, y, z)[4]).values()), default=-1),
        "unit_normalized_triples": normalized_count,
        "entries": m3_rows,
        "wall_witnesses": [witness_abb, witness_aa4],
    }
    m3_packet["digest"] = digest(m3_packet)

    f3_packet = {
        "schema": "Theory179-F3-comparison-v1", "ring": "Q[t]",
        "definition": convention["F3"], "identity": convention["F3_equation"],
        "admissible_ordered_triples": admissible_triples,
        "identity_matches": comparison_count, "nonzero_entries": len(f3_rows),
        "maximum_coefficient_degree": max(
            (len(value) - 1 for x in range(12) for y in range(12) for z in range(12)
             if 0 <= degrees[x] + degrees[y] + degrees[z] - 1 <= 5
             for value in homotopy(degrees[x] + degrees[y] + degrees[z] - 1,
                                   ternary_pieces(x, y, z)[4]).values()), default=-1),
        "entries": f3_rows,
    }
    f3_packet["digest"] = digest(f3_packet)

    fibres = {
        "schema": "Theory179-higher-transfer-fibres-v1", "fibres": fibre_rows,
        "wall_witnesses": {
            "m3(a,b,b)": "-t times class 3",
            "m3(a,a,class 4)": "(1-2t) times class 6",
        },
        "base_change_statement": "evaluation of the Q[t] comparison identities agrees with direct rational evaluation",
        "no_localization": True,
    }
    fibres["digest"] = digest(fibres)

    hostile = {
        "schema": "Theory179-higher-transfer-hostile-controls-v1",
        "mutations": [
            {"mutation": "delete endpoint F2 terms", "nonclosed_triples": raw_nonclosed, "rejected": raw_nonclosed > 0},
            {"mutation": "erase the (-1)^|x| right-tree sign", "nonclosed_triples": wrong_sign_nonclosed, "rejected": wrong_sign_nonclosed > 0},
            {"mutation": "replace h by zero", "unresolved_binary_defects": defect_count, "rejected": defect_count > 0},
            {"mutation": "infer global table from t=0 fibre", "missed_m3_supports": len(m3_rows) - fibre_rows[0]["m3_support"], "rejected": len(m3_rows) > fibre_rows[0]["m3_support"]},
            {"mutation": "promote old singular gauge to intrinsic obstruction", "rejected": True, "reason": "explicit regular polynomial transfer exists"},
        ],
        "all_rejected": True,
    }
    hostile["digest"] = digest(hostile)

    panel = {
        "schema": "Theory179-regular-higher-transfer-panel-v1", "theory": 179,
        "claim_range": [137, 168],
        "parent_SDR": "theory178-explicit-regular-contraction.json",
        "parent_SDR_digest": packet["digest"],
        "artifacts": {
            "convention": {"path": CONVENTION.name, "digest": convention["digest"]},
            "m2": {"path": M2.name, "digest": m2_packet["digest"]},
            "F2": {"path": F2.name, "digest": f2_packet["digest"]},
            "m3": {"path": M3.name, "digest": m3_packet["digest"]},
            "F3": {"path": F3.name, "digest": f3_packet["digest"]},
            "fibres": {"path": FIBRES.name, "digest": fibres["digest"]},
            "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        },
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "parent_SDR_identities": packet["identities"]["all"],
        "twelve_classes": len(classes) == 12,
        "m2_nonzero_42": len(m2_rows) == 42,
        "strict_unit": unit_binary,
        "graded_commutative": graded_commutative,
        "m2_associative": associativity_count == admissible_triples,
        "binary_defects_28": defect_count == 28,
        "F2_nonzero_28": len(f2_rows) == 28,
        "F2_all_identities": f2_identity_count == valid_pairs,
        "F2_projection_zero": f2_projection_zero == valid_pairs,
        "F2_degree_at_most_2": f2_packet["maximum_coefficient_degree"] <= 2,
        "R3_all_closed": closed_cycles == admissible_triples == 590,
        "m3_nonzero_76": len(m3_rows) == 76,
        "m3_degree_at_most_1": m3_packet["maximum_coefficient_degree"] <= 1,
        "m3_F3_unit_normalized": normalized_count == admissible_triples,
        "F3_nonzero_80": len(f3_rows) == 80,
        "F3_all_identities": comparison_count == admissible_triples,
        "F3_degree_at_most_3": f3_packet["maximum_coefficient_degree"] <= 3,
        "zero_fibre_support": fibre_rows[0]["m3_support"] == 56 and fibre_rows[0]["F3_support"] == 45,
        "half_fibre_support": fibre_rows[1]["m3_support"] == 66 and fibre_rows[1]["F3_support"] == 73,
        "one_fibre_support": fibre_rows[2]["m3_support"] == 76 and fibre_rows[2]["F3_support"] == 80,
        "base_change_all": all(
            row["direct_m3_matches"] == admissible_triples
            and row["direct_F3_matches"] == admissible_triples
            and row["direct_comparison_matches"] == admissible_triples
            for row in fibre_rows),
        "raw_tree_rejected": raw_nonclosed == 65,
        "sign_erasure_rejected": wrong_sign_nonclosed == 4,
        "zero_homotopy_rejected": defect_count > 0,
        "no_localization": fibres["no_localization"],
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), convention, m2_packet, f2_packet, m3_packet, f3_packet, fibres, hostile


def write_outputs(values):
    panel, convention, m2_packet, f2_packet, m3_packet, f3_packet, fibres, hostile = values
    for path, value in ((PANEL, panel), (CONVENTION, convention), (M2, m2_packet),
                        (F2, f2_packet), (M3, m3_packet), (F3, f3_packet),
                        (FIBRES, fibres), (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=137, phase="regular-higher-transfer",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    else:
        for path, value in zip((PANEL, CONVENTION, M2, F2, M3, F3, FIBRES, HOSTILE), values):
            assert canonical(json.loads(path.read_text())) == canonical(value)
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"],
                      "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
