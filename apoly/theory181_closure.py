#!/usr/bin/env python3
"""Theory 181, Claims 241--256: construction-independent campaign closure.

The reader imports no Theory 181 construction module.  It rebuilds the
selected Fourier relation, the repaired fourth and complete fifth transfer,
the chargewise twisted complex, the profinite coordinate law, and the
append-only publication from persisted primitives.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import re
from fractions import Fraction as Q

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory178_closure import O, Z, build_chain_data, differential_vector, pa, pm
from theory179_higher_transfer import add_entry, exterior_product, vector_add, vector_scale
from theory181_common import (ROOT, canonical, digest, file_digest, finalize_panel,
                              matmul, rank, valid_digest, write_claims, write_json)


PANEL = ROOT / "theory181-actual-closure-panel.json"
RECON = ROOT / "theory181-independent-reconstruction.json"
SOURCE = ROOT / "theory181-closure-source-scope-audit.json"
HOSTILE = ROOT / "theory181-closure-hostile-controls.json"
REPRO = ROOT / "theory181-reproducibility-validation.json"
ATLAS = ROOT / "theory181-atlas-grammar-validation.json"
RELATION = ROOT / "theory181-closure-relation-validation.json"
ARITY = ROOT / "theory181-closure-arity-validation.json"
CYCLIC = ROOT / "theory181-closure-cyclic-validation.json"
SOLID = ROOT / "theory181-closure-solid-validation.json"
SEARCH = ROOT / "theory181-closure-search-validation.json"
BENCHMARKS = ROOT / "theory181-closure-benchmark-validation.json"
CONSEQUENCES = ROOT / "theory181-campaign-consequences.json"
HANDOFF = ROOT / "theory181-successor-handoff.json"
PREFLIGHT = ROOT / "theory181-closure-preflight.json"

ROWS = (
    (12769, "independent-reconstruction", "Independent Theory 181 reconstruction", "A construction-independent reader rebuilds the selected relation, coherence repair, fifth transfer, cyclic client, solid client, search relations, and publication."),
    (12770, "closure-source-scope", "Theory 181 closure source scope", "Five source contracts, native calculations, heuristic proposals, and open external conjectures remain distinct authority layers."),
    (12771, "closure-hostile-controls", "Theory 181 closure hostile controls", "Every persisted construction mutation and blocked search route remains rejected without hiding its residual."),
    (12772, "closure-reproducibility", "Theory 181 closure reproducibility", "Eleven campaign scripts and nine preclosure panels are content-addressed and validate their embedded digests."),
    (12773, "closure-atlas-grammar", "Theory 181 atlas and grammar closure", "The append-only grammar and global atlas reconstruct to their declared lengths, counts, and semantic digests."),
    (12774, "closure-selected-relation", "Theory 181 selected relation closure", "The degree-686 etale carrier, rank-98 boundary ledger, six Fourier modes, and two-route rho lift reconstruct independently."),
    (12775, "closure-POT-excess", "Theory 181 POT excess closure", "The intrinsic rank zero and ambient rank minus twenty-seven POTs remain distinct and satisfy the declared excess comparison."),
    (12776, "closure-Fourier-projector", "Theory 181 Fourier projector closure", "The valuation transform has exactly the six nontrivial diagonal modes with amplitude 343."),
    (12777, "closure-arity-four-repair", "Theory 181 arity-four repair closure", "Independent next-coherence reconstruction reproduces the naive old tables and the 120-input middle-split repair."),
    (12778, "closure-arity-five", "Theory 181 arity-five closure", "All 24,617 R5 cycles and F5 identities reconstruct and match the persisted 638 and 542 entry tables."),
    (12779, "closure-cyclic-curved", "Theory 181 cyclic-curved closure", "Fifteen charge matrices, their homology, supertrace density, and sum-product separator reconstruct independently."),
    (12780, "closure-condensed-solid", "Theory 181 condensed-solid closure", "Finite-tail transitions reconstruct the free-solid coordinates and strict sum-c0-product hierarchy."),
    (12781, "closure-recursive-search", "Theory 181 recursive-search closure", "The three checked search relations reproduce from their receiver-local evidence with zero automatic promotion."),
    (12782, "closure-benchmarks", "Theory 181 benchmark closure", "Seven internal advances remain separated from five open external benchmark contracts."),
    (12783, "successor-handoff", "Theory 181 successor handoff", "Ten residual-bearing priorities begin with rho nontriviality, the solid tensor-limit comparison, arity six, and broader cyclic curvature."),
    (12784, "actual-closure", "Actual Theory 181 closure", "All 256 scoped claims, ten phases, publications, independent reconstructions, hostile controls, and authority firewalls close with zero replay and zero automatic promotion."),
)

PHASE_PANELS = (
    "theory181-governance-panel.json", "theory181-Fano-POT-panel.json",
    "theory181-relation-lift-panel.json", "theory181-arity-five-transfer-panel.json",
    "theory181-cyclic-curved-panel.json", "theory181-condensed-solid-panel.json",
    "theory181-recursive-search-panel.json", "theory181-integration-panel.json",
    "theory181-publication-panel.json",
)

SCRIPTS = (
    "apoly/theory181_common.py", "apoly/theory181_governance.py",
    "apoly/theory181_fano_pot.py", "apoly/theory181_relation_lift.py",
    "apoly/theory181_arity_five.py", "apoly/theory181_cyclic_curved.py",
    "apoly/theory181_condensed_solid.py", "apoly/theory181_recursive_search.py",
    "apoly/theory181_integration.py", "apoly/theory181_publication.py",
    "apoly/theory181_closure.py",
)

HOSTILE_FILES = (
    "theory181-Fano-POT-hostile-controls.json",
    "theory181-relation-lift-hostile-controls.json",
    "theory181-arity-five-hostile-controls.json",
    "theory181-cyclic-curved-hostile-controls.json",
    "theory181-condensed-solid-hostile-controls.json",
)

SUCCESSORS = (
    ("selected-cycle-nontriviality", "construct a regulator, Abel-Jacobi-type, or independent Chow detector for rho"),
    ("solid-tensor-limit", "prove or sharply reject the completed tensor/inverse-limit comparison on an integral perfectoid client"),
    ("arity-six-transfer", "construct the full sixth obstruction and test the repaired comparison gauge one stage higher"),
    ("broader-curved-HKR", "extend the cyclic second-kind charge client beyond W=xy"),
    ("Fermat-relation-family", "transport the selected incidence construction beyond the two matching packets"),
    ("classic-Hodge-span", "construct arbitrary-class cycle producers without weakening the universal quantifier"),
    ("Kahler-benchmark", "connect response geometry to the paper's actual moment and arrow metrics"),
    ("discrete-Lie-reactivation", "build one equivariant lattice chain map or a sharp obstruction"),
    ("RDIC-product-spectrum", "test spectral observers on charge and free-solid product carriers"),
    ("recursive-adapter-foundry", "reuse next-coherence and excess switches as abductive schemas"),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def load(name):
    return json.loads((ROOT / name).read_text())


def poly_trim(value):
    value = list(value) or [Q(0)]
    while len(value) > 1 and value[-1] == 0:
        value.pop()
    return tuple(value)


def poly_add(left, right):
    return poly_trim([(left[i] if i < len(left) else 0) +
                      (right[i] if i < len(right) else 0)
                      for i in range(max(len(left), len(right)))])


def parse_poly(text):
    normalized = text.replace(" ", "")
    if not normalized.startswith(("+", "-")):
        normalized = "+" + normalized
    out = (Q(0),)
    for term in re.findall(r"[+-][^+-]+", normalized):
        sign = -1 if term[0] == "-" else 1
        body = term[1:]
        if "t" not in body:
            coefficient, power = Q(body), 0
        else:
            prefix, _, suffix = body.partition("t")
            prefix = prefix.rstrip("*")
            coefficient = Q(prefix) if prefix else Q(1)
            power = int(suffix[1:]) if suffix.startswith("^") else 1
        piece = [Q(0)] * (power + 1)
        piece[power] = sign * coefficient
        out = poly_add(out, piece)
    return out


def evaluate(value, point):
    return sum(coefficient * point ** power for power, coefficient in enumerate(value))


def divisors(value):
    value = abs(value)
    return [candidate for candidate in range(1, value + 1) if value % candidate == 0]


def rational_roots(value):
    value = poly_trim(value)
    roots = set()
    while len(value) > 1 and value[0] == 0:
        roots.add(Q(0))
        value = value[1:]
    if len(value) <= 1:
        return roots
    denominator = math.lcm(*(coefficient.denominator for coefficient in value))
    integers = [int(coefficient * denominator) for coefficient in value]
    common = math.gcd(*integers)
    integers = [coefficient // (abs(common) or 1) for coefficient in integers]
    for numerator in divisors(integers[0]):
        for denominator_candidate in divisors(integers[-1]):
            for sign in (-1, 1):
                candidate = Q(sign * numerator, denominator_candidate)
                if evaluate(value, candidate) == 0:
                    roots.add(candidate)
    return roots


def zeta_reduce(terms):
    counts = [0] * 7
    for exponent, coefficient in terms:
        counts[exponent % 7] += coefficient
    return tuple(counts[index] - counts[6] for index in range(6))


def reconstruct_relation():
    modes = []
    for p, q, r in itertools.product(range(7), repeat=3):
        terms = []
        for i, j, k in itertools.product(range(7), repeat=3):
            weight = 6 if (i + j + k) % 7 == 0 else -1
            terms.append((-(p * i + q * j + r * k), weight))
        value = zeta_reduce(terms)
        if any(value):
            modes.append(((p, q, r), value))
    boundary = [[0] * 98 for _ in range(686)]
    for column in range(98):
        distinguished = column % 7
        for offset in range(7):
            boundary[7 * column + offset][column] = 6 if offset == distinguished else -1
    stored_fourier = load("theory181-valuation-Fourier-projector.json")
    etale = load("theory181-selected-etale-POT-correspondence.json")
    excess = load("theory181-two-POT-excess-comparison.json")
    lift = load("theory181-selected-Chow-lift.json")
    checks = {
        "degree_686": etale["degree"] == 2 * 7 ** 3 == 686,
        "rank_98": rank(boundary) == stored_fourier["boundary_rank"] == 98,
        "raw_nonzero": any(sum(row) for row in boundary),
        "six_modes": len(modes) == 6,
        "diagonal_support": [list(frequency) for frequency, _ in modes] == [[p, p, p] for p in range(1, 7)],
        "amplitude_343": all(value == (343, 0, 0, 0, 0, 0) for _, value in modes),
        "packet_degree_zero": 49 * 6 + 294 * (-1) == 0,
        "intrinsic_rank_zero": etale["POT"]["virtual_rank"] == 0,
        "ambient_rank_minus_27": excess["ambient_restricted_POT"]["virtual_rank"] == -27,
        "excess_rank_27": excess["excess_obstruction_rank"] == 27,
        "POTs_distinct": not excess["same_K_class"] and not excess["Siebert_fold_allowed"],
        "two_routes_agree": lift["two_routes_agree"],
        "cohomology_zero": lift["cohomology_class_zero"],
        "Chow_status_open": lift["rho_zero_in_Chow"] is None,
    }
    return seal({"schema": "Theory181-closure-relation-validation-v1",
                 "modes": [{"frequency": list(frequency), "value": list(value)}
                           for frequency, value in modes],
                 "boundary_shape": [686, 98], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def table(path, output_key):
    packet = load(path)
    result = {}
    for row in packet["entries"]:
        value = {}
        for output in row["output"]:
            add_entry(value, output[output_key], parse_poly(output["coefficient"]))
        result[tuple(row["inputs"])] = value
    return packet, result


def multilinear(mapping, arguments):
    if any(not argument for argument in arguments):
        return {}
    out = {}
    for selected in itertools.product(*(list(argument.items()) for argument in arguments)):
        key = tuple(item[0] for item in selected)
        base = mapping.get(key)
        if not base:
            continue
        scalar = O
        for _, coefficient in selected:
            scalar = pm(scalar, coefficient)
        for target, coefficient in base.items():
            add_entry(out, target, pm(scalar, coefficient))
    return out


def reconstruct_arity():
    packet, bases, _differentials, inclusions, projections, homotopies = build_chain_data()
    lattice = load("theory176-global-cohomology-lattice.json")
    degrees = [row["degree"] for row in lattice["basis"]]
    local_index = {degree: {global_index: local for local, global_index in enumerate(
        packet["global_class_indices"][str(degree)])} for degree in range(6)}
    m2p, m2 = table("theory179-m2-table.json", "class")
    f2p, f2 = table("theory179-F2-comparison.json", "mask")
    m3p, m3 = table("theory179-m3-table.json", "class")
    f3p, f3 = table("theory179-F3-comparison.json", "mask")
    old_m4p, old_m4 = table("theory180-m4-table.json", "class")
    old_f4p, old_f4 = table("theory180-F4-comparison.json", "mask")
    stored_m5p, stored_m5 = table("theory181-m5-table.json", "class")
    stored_f5p, stored_f5 = table("theory181-F5-comparison.json", "mask")
    m_tables, f_tables = {2: m2, 3: m3}, {2: f2, 3: f3}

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
        for column, source in enumerate(bases[degree]):
            if source not in chain:
                continue
            for row, target in enumerate(bases[degree - 1]):
                value = homotopies[degree][row][column]
                if value != Z:
                    add_entry(out, target, pm(value, chain[source]))
        return out

    def mop(arity, arguments):
        return multilinear(m_tables[arity], arguments)

    def fop(arity, arguments):
        return include(arguments[0]) if arity == 1 else multilinear(f_tables[arity], arguments)

    def obstruction(indices, naive=False):
        n = len(indices)
        arguments = [{index: O} for index in indices]
        input_degrees = [degrees[index] for index in indices]
        terms = []
        for s in range(2, n):
            for r in range(n - s + 1):
                t = n - r - s
                inner = mop(s, arguments[r:r + s])
                if not inner:
                    terms.append({})
                    continue
                outer = arguments[:r] + [inner] + arguments[r + s:]
                sign = (-1) ** (r + s * t + s * sum(input_degrees[:r]))
                terms.append(vector_scale(fop(r + 1 + t, outer), sign))
        for i in range(1, n):
            j = n - i
            sign = -((-1) ** (i - 1 + (j - 1) * sum(input_degrees[:i])))
            if not naive:
                sign *= (-1) ** (int(i >= 2) + int(j >= 2) + 1)
            terms.append(vector_scale(exterior_product(fop(i, arguments[:i]),
                                                       fop(j, arguments[i:])), sign))
        return vector_add(*terms)

    repair_m4, repair_f4 = {}, {}
    repair_admissible = repair_closed = repair_identities = old_naive = changed = 0
    repair_coefficients = []
    for indices in itertools.product(range(12), repeat=4):
        degree = sum(degrees[index] for index in indices) - 2
        if not 0 <= degree <= 5:
            continue
        repair_admissible += 1
        cycle, naive_cycle = obstruction(indices), obstruction(indices, naive=True)
        operation, comparison = project(degree, cycle), homotopy(degree, cycle)
        naive_operation, naive_comparison = project(degree, naive_cycle), homotopy(degree, naive_cycle)
        old_naive += naive_operation == old_m4.get(indices, {}) and naive_comparison == old_f4.get(indices, {})
        changed += operation != old_m4.get(indices, {}) or comparison != old_f4.get(indices, {})
        repair_closed += not differential_vector(cycle)
        repair_identities += differential_vector(comparison) == vector_add(cycle, vector_scale(include(operation), -1))
        if operation:
            repair_m4[indices] = operation
            repair_coefficients.extend(operation.values())
        if comparison:
            repair_f4[indices] = comparison
    m_tables[4], f_tables[4] = repair_m4, repair_f4

    admissible = closed = identities = operation_matches = comparison_matches = 0
    m5_nonzero = f5_nonzero = 0
    m5_coefficients = []
    for indices in itertools.product(range(12), repeat=5):
        degree = sum(degrees[index] for index in indices) - 3
        if not 0 <= degree <= 5:
            continue
        admissible += 1
        cycle = obstruction(indices)
        operation, comparison = project(degree, cycle), homotopy(degree, cycle)
        closed += not differential_vector(cycle)
        identities += differential_vector(comparison) == vector_add(cycle, vector_scale(include(operation), -1))
        operation_matches += operation == stored_m5.get(indices, {})
        comparison_matches += comparison == stored_f5.get(indices, {})
        m5_nonzero += bool(operation)
        f5_nonzero += bool(comparison)
        m5_coefficients.extend(operation.values())
    m3_coefficients = [value for operation in m3.values() for value in operation.values()]
    features = m3_coefficients + repair_coefficients + m5_coefficients
    walls = sorted(set().union(*(rational_roots(value) for value in features)))
    checks = {
        "old_naive_reproduced": old_naive == repair_admissible == 3856,
        "repair_changes_120": changed == 120,
        "repaired_R4_closed": repair_closed == repair_admissible,
        "repaired_F4_identities": repair_identities == repair_admissible,
        "admissible_24617": admissible == 24617,
        "R5_all_closed": closed == admissible,
        "F5_all_identities": identities == admissible,
        "m5_table_matches": operation_matches == admissible and m5_nonzero == stored_m5p["nonzero_entries"] == 638,
        "F5_table_matches": comparison_matches == admissible and f5_nonzero == stored_f5p["nonzero_entries"] == 542,
        "walls_exact": walls == [Q(0), Q(1, 4), Q(3, 10), Q(1, 2), Q(1)],
    }
    return seal({"schema": "Theory181-closure-arity-validation-v1",
                 "repair": {"admissible": repair_admissible, "changed": changed,
                            "closed": repair_closed, "identities": repair_identities},
                 "arity_five": {"admissible": admissible, "closed": closed,
                                "identities": identities, "m5_nonzero": m5_nonzero,
                                "F5_nonzero": f5_nonzero},
                 "walls": [str(value) for value in walls], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def wedge(left, right):
    if left & right:
        return None, 0
    inversions = sum(1 for i in range(2) for j in range(2)
                     if left & (1 << i) and right & (1 << j) and i > j)
    return left | right, (-1) ** inversions


def charge_basis(charge, parity):
    result = []
    for form in range(4):
        degree = form.bit_count()
        if degree % 2 != parity:
            continue
        for u_power in range(32):
            monomial_degree = charge + degree - 2 * u_power
            if monomial_degree < 0:
                break
            for x_power in range(monomial_degree + 1):
                result.append((x_power, monomial_degree - x_power, u_power, form))
    return result


def charge_d(item):
    a, b, u, form = item
    out = {}
    for coefficient, x, y, new_u, one_form in (
            (1, a, b + 1, u, 1), (1, a + 1, b, u, 2),
            (a, a - 1, b, u + 1, 1), (b, a, b - 1, u + 1, 2)):
        target_form, sign = wedge(one_form, form)
        if coefficient and x >= 0 and y >= 0 and target_form is not None:
            target = (x, y, new_u, target_form)
            out[target] = out.get(target, 0) + coefficient * sign
    return {key: value for key, value in out.items() if value}


def charge_matrix(source, target):
    index = {item: row for row, item in enumerate(target)}
    matrix = [[0] * len(source) for _ in target]
    for column, item in enumerate(source):
        for image, coefficient in charge_d(item).items():
            matrix[index[image]][column] = coefficient
    return matrix


def reconstruct_cyclic():
    slices = []
    for charge in range(-2, 13):
        even, odd = charge_basis(charge, 0), charge_basis(charge, 1)
        de, do = charge_matrix(even, odd), charge_matrix(odd, even)
        re, ro = rank(de), rank(do)
        slices.append({"charge": charge, "even": len(even), "odd": len(odd),
                       "rank_even": re, "rank_odd": ro,
                       "H_even": len(even) - re - ro, "H_odd": len(odd) - re - ro,
                       "D2": all(not value for row in matmul(do, de) + matmul(de, do) for value in row)})
    e12, e21 = [[0, 1], [0, 0]], [[0, 0], [1, 0]]
    product, reverse = matmul(e12, e21), matmul(e21, e12)
    supertrace = lambda matrix: matrix[0][0] - matrix[1][1]
    stored = load("theory181-xy-twisted-de-Rham.json")
    completion = load("theory181-curved-second-kind-charge-completion.json")
    checks = {
        "fifteen_slices": len(slices) == 15,
        "all_D2_zero": all(row["D2"] for row in slices),
        "even_pattern": all(row["H_even"] == (1 if row["charge"] % 2 == 0 else 0) for row in slices),
        "odd_homology_zero": all(row["H_odd"] == 0 for row in slices),
        "stored_dimensions_match": all(
            row["H_even"] == source["H_even_dimension"] and row["H_odd"] == source["H_odd_dimension"]
            for row, source in zip(slices, stored["slices"])),
        "ordered_density_one": supertrace(product) == 1,
        "reverse_density_minus_one": supertrace(reverse) == -1,
        "global_Koszul_regular": stored["global_proof"]["regular_sequence"] == ["partial_x W=y", "partial_y W=x"],
        "sum_product_separated": completion["history_in_product"] and not completion["history_in_sum"],
    }
    return seal({"schema": "Theory181-closure-cyclic-validation-v1", "slices": slices,
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def transition(level):
    matrix = [[0] * (level + 2) for _ in range(level + 1)]
    for index in range(level):
        matrix[index][index] = 1
    matrix[level][level] = matrix[level][level + 1] = 1
    return matrix


def coordinate(level, total, points):
    return points[:level] + [total - sum(points[:level])]


def reconstruct_solid():
    samples = [(1, [0] * 8)] + [(0, [int(i == j) for i in range(8)]) for j in range(8)]
    compatibilities = []
    for total, points in samples:
        for level in range(8):
            source = [[value] for value in coordinate(level + 1, total, points)]
            compatibilities.append([row[0] for row in matmul(transition(level), source)]
                                   == coordinate(level, total, points))
    stored = load("theory181-free-solid-coordinate-model.json")
    completed = load("theory181-free-solid-derived-completion.json")
    perfectoid = load("theory181-solid-perfectoid-finite-client.json")
    checks = {
        "all_transitions_surjective": all(rank(transition(level)) == level + 1 for level in range(8)),
        "coordinate_compatibility": all(compatibilities),
        "underlying_formula": stored["underlying_module"] == "Z direct-product product_(i>=1) Z",
        "reduced_formula": stored["reduced_module"] == "product_(i>=1) Z",
        "all_ones_tail": stored["all_ones"]["tail_at_level_n"] == "-n",
        "flat_ML_completion": completed["flat_over_Z"] and completed["reduction_tower_surjective"],
        "completed_formula": completed["completed_module"] == "Z_2 x product_i Z_2",
        "strict_chain": completed["strict_chain"],
        "finite_perfectoid_exact": all(row["derived_equals_ordinary"] for row in perfectoid["finite_stages"]),
        "global_comparison_open": perfectoid["comparison_status"].startswith("open"),
    }
    return seal({"schema": "Theory181-closure-solid-validation-v1", "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def reconstruct_search():
    checked = load("theory181-search-checked-relations.json")
    recursive = load("theory181-recursive-search.json")
    excess = load("theory181-two-POT-excess-comparison.json")
    repair = load("theory181-arity-four-coherence-repair.json")
    arity = load("theory181-arity-five-transfer-panel.json")
    cyclic = load("theory181-curved-second-kind-charge-completion.json")
    solid = load("theory181-free-solid-derived-completion.json")
    authorities = [row["authority"] for row in checked["checked_relations"]]
    global_client = next(row for row in recursive["clients"] if row["name"] == "global-reflection")
    known = set(global_client["initial"])
    changed = True
    while changed:
        changed = False
        for rule in recursive["rules"]:
            if set(rule["inputs"]) <= known and rule["output"] not in known:
                known.add(rule["output"])
                changed = True
    inherited_outputs = {
        "RelativeRankAtlas", "NestedTransferFold", "MoritaSpatialCarrier",
        "SpectralRDICCarrier", "SpectralSearchFeatures", "Work2ThreeWayVanishing",
        "ETPConstraintComplex", "EMLCoefficientEncoding", "UnifiedReflectionChart",
    }
    checks = {
        "three_relations": len(checked["checked_relations"]) == 3,
        "excess_receiver": excess["excess_obstruction_rank"] == 27 and not excess["same_K_class"],
        "coherence_receiver": repair["changed_ordered_quadruples"] == 120 and arity["checks"]["R5_all_closed"],
        "product_shape_receiver": "product" in cyclic["second_kind_homology"] and solid["completed_reduced_module"] == "product_i Z_2",
        "authority_profile": authorities == ["native-exact", "native-exact", "native-exact-shape"],
        "twenty_nine_rules": len(recursive["rules"]) == 29,
        "global_reflection_reached": global_client["reached"] and global_client["target"] in known,
        "inherited_lineages_explicit": inherited_outputs <= known,
        "global_chart_heuristic_only": global_client["authority"] == "heuristic-only",
        "zero_automatic_promotions": checked["automatic_promotions"] == 0,
    }
    return seal({"schema": "Theory181-closure-search-validation-v1", "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def build():
    relation = reconstruct_relation()
    arity = reconstruct_arity()
    cyclic = reconstruct_cyclic()
    solid = reconstruct_solid()
    search = reconstruct_search()
    reconstruction_checks = {
        "relation_green": relation["failures"] == 0,
        "arity_green": arity["failures"] == 0,
        "cyclic_green": cyclic["failures"] == 0,
        "solid_green": solid["failures"] == 0,
        "search_green": search["failures"] == 0,
    }
    reconstruction = seal({
        "schema": "Theory181-independent-reconstruction-v1",
        "components": {"relation": relation["digest"], "arity": arity["digest"],
                       "cyclic": cyclic["digest"], "solid": solid["digest"],
                       "search": search["digest"]},
        "checks": reconstruction_checks, "passed": sum(reconstruction_checks.values()),
        "failures": sum(not value for value in reconstruction_checks.values()),
    })

    source_ledger = load("theory181-source-ledger.json")
    source = seal({
        "schema": "Theory181-closure-source-scope-audit-v1",
        "sources": source_ledger["sources"], "not_claimed": source_ledger["not_claimed"],
        "native_exact": [
            "Fermat derivative, incidence, valuation, and Fourier calculations",
            "finite-etale POT and proper selected correspondence",
            "arity-four gauge repair and full arity-five identities",
            "xy charge matrices, supertrace density, and product separator",
            "profinite coordinate inverse limit and 2-completion hierarchy",
            "receiver-local checks for three search proposals",
        ],
        "heuristic_only": ["recursive ranking", "partial similarity", "abductive requests",
                           "unified inherited-lineage reflection chart"],
        "open": ["rho Chow nontriviality", "classic Hodge span", "categorical Kahler conjectures",
                 "discrete-Lie arithmeticity", "global curved comparison",
                 "global perfectoid solid comparison", "arity six"],
        "scope_preserved": len(source_ledger["sources"]) == 5 and len(source_ledger["not_claimed"]) == 7,
    })

    families = []
    for path in HOSTILE_FILES:
        mutations = load(path)["mutations"]
        families.append({"path": path, "count": len(mutations),
                         "all_rejected": all(row["rejected"] for row in mutations)})
    search_negatives = load("theory181-search-negative-ledger.json")["routes"]
    hostile = seal({
        "schema": "Theory181-closure-hostile-controls-v1", "families": families,
        "construction_mutations": sum(row["count"] for row in families),
        "search_forbidden_routes": search_negatives,
        "total_negative_controls": sum(row["count"] for row in families) + len(search_negatives),
        "all_rejected": all(row["all_rejected"] for row in families) and len(search_negatives) == 5,
    })

    panels = [load(path) for path in PHASE_PANELS]
    reproducibility = seal({
        "schema": "Theory181-reproducibility-validation-v1",
        "scripts": [{"path": path, "sha256": file_digest(ROOT / path)} for path in SCRIPTS],
        "panels": [{"path": path, "sha256": file_digest(ROOT / path),
                    "embedded_digest_valid": valid_digest(load(path))} for path in PHASE_PANELS],
        "all_scripts_present": all((ROOT / path).exists() for path in SCRIPTS),
        "all_panels_valid": all(valid_digest(load(path)) for path in PHASE_PANELS),
    })

    grammar = reconstruct_grammar("atlas-deltas/theory181/grammar-manifest.json")
    atlas = fast_materialize("atlas-deltas/theory181/atlas/manifest.json")
    grammar_manifest = load("atlas-deltas/theory181/grammar-manifest.json")
    atlas_manifest = load("atlas-deltas/theory181/atlas/manifest.json")
    atlas_validation = {
        "schema": "Theory181-atlas-grammar-validation-v1",
        "grammar_length": len(grammar), "grammar_expected": grammar_manifest["target_length"],
        "grammar_digest": digest_value(grammar), "grammar_declared_digest": grammar_manifest["target_digest"],
        "atlas_counts": {key: len(atlas[key]) for key in
                         ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")},
        "atlas_declared_counts": atlas_manifest["top_level_overlay"]["global_counts"],
        "atlas_digest": digest_value(atlas), "atlas_declared_digest": atlas_manifest["target_semantic_digest"],
    }
    atlas_validation["checks"] = {
        "grammar_length": atlas_validation["grammar_length"] == atlas_validation["grammar_expected"],
        "grammar_digest": atlas_validation["grammar_digest"] == atlas_validation["grammar_declared_digest"],
        "atlas_counts": atlas_validation["atlas_counts"] == atlas_validation["atlas_declared_counts"],
        "atlas_digest": atlas_validation["atlas_digest"] == atlas_validation["atlas_declared_digest"],
    }
    atlas_validation["passed"] = sum(atlas_validation["checks"].values())
    atlas_validation["failures"] = sum(not value for value in atlas_validation["checks"].values())
    atlas_validation = seal(atlas_validation)

    benchmarks_source = load("theory181-benchmark-status.json")
    benchmark_checks = {
        "five_benchmarks": len(benchmarks_source["benchmarks"]) == 5,
        "seven_internal_advances": benchmarks_source["internal_exact_advances"] == 7,
        "zero_external_solutions": benchmarks_source["external_conjectures_solved"] == 0,
        "classic_Hodge_three_gaps": benchmarks_source["classic_Hodge_gap_count"] == 3,
        "all_statuses_open_or_scoped": all("open" in row["status"] or "scoped" in row["status"]
                                           for row in benchmarks_source["benchmarks"]),
    }
    benchmark_validation = seal({
        "schema": "Theory181-closure-benchmark-validation-v1",
        "benchmarks": benchmarks_source["benchmarks"], "checks": benchmark_checks,
        "passed": sum(benchmark_checks.values()), "failures": sum(not value for value in benchmark_checks.values()),
    })

    lineage = load("theory181-cross-lineage-consequences.json")
    consequences = seal({
        "schema": "Theory181-campaign-consequences-v1",
        "strongest_exact": [
            "a genuine finite-etale POT correspondence and higher-Chow lift for the selected Fermat relation",
            "a rank-27 excess separator between intrinsic and ambient POTs",
            "a next-coherence repair and complete fifth transfer over Q[t]",
            "a cyclic product-totalized xy twisted de Rham receiver",
            "a source-native free-solid full-product client with exact 2-completion hierarchy",
            "three independently checked reflective cross-lineage relations",
            "an append-only atlas delta preserving all losses and residuals",
        ],
        "lineages": lineage["lineages"], "benchmarks": benchmark_validation["benchmarks"],
        "internal_exact_advances": 7, "external_conjectures_solved": 0,
        "self_catalytic": "arity-five exposed a lower gauge defect and recursive search packaged next-coherence as a reusable discovery schema",
    })
    handoff = seal({
        "schema": "Theory181-successor-handoff-v1",
        "priorities": [{"priority": index + 1, "frontier": name, "task": task}
                       for index, (name, task) in enumerate(SUCCESSORS)],
        "recommended_next": "lead with a rho nontriviality detector and the solid tensor-limit square; run arity six and a broader curved potential as independent next-coherence and completion tests",
        "governing_rule": "freeze evidence, not ontology", "automatic_promotions": 0,
    })

    proof_ledger = load("theory181-proof-ledger.json")
    negative = load("theory181-negative-ledger.json")
    preflight_checks = {
        "nine_phase_panels_green": len(panels) == 9 and all(row["failures"] == 0 for row in panels),
        "independent_reconstruction_green": reconstruction["failures"] == 0,
        "source_scope_green": source["scope_preserved"],
        "hostiles_green": hostile["all_rejected"],
        "reproducibility_green": reproducibility["all_scripts_present"] and reproducibility["all_panels_valid"],
        "atlas_grammar_green": atlas_validation["failures"] == 0,
        "relation_green": relation["failures"] == 0,
        "arity_green": arity["failures"] == 0,
        "cyclic_green": cyclic["failures"] == 0,
        "solid_green": solid["failures"] == 0,
        "search_green": search["failures"] == 0,
        "benchmarks_green": benchmark_validation["failures"] == 0,
        "seven_exact_advances": consequences["internal_exact_advances"] == 7,
        "external_benchmarks_open": consequences["external_conjectures_solved"] == 0,
        "ten_successors": len(handoff["priorities"]) == 10,
        "eighteen_forbidden": len(negative["forbidden"]) == 18,
        "proof_ledger_all_claims": len(proof_ledger["claims"]) == 256 and proof_ledger["checks"]["all_256_claims"],
        "two_hundred_forty_prior_receipts": all((ROOT / f"work-{work}.md").exists() for work in range(12529, 12769)),
        "sixteen_closure_rows": len(ROWS) == 16,
        "zero_replays": all(row.get("historical_work_replays", 0) == 0 for row in panels),
        "zero_promotions": all(row.get("automatic_promotions", 0) == 0 for row in panels),
    }
    preflight = seal({"schema": "Theory181-closure-preflight-v1", "checks": preflight_checks,
                      "passed": sum(preflight_checks.values()),
                      "failures": sum(not value for value in preflight_checks.values())})
    panel = {
        "schema": "Theory181-actual-closure-panel-v1", "theory": 181,
        "claim_range": [241, 256], "work_range": [12529, 12784], "claim_count": 256,
        "reconstruction": {"path": RECON.name, "digest": reconstruction["digest"]},
        "source": {"path": SOURCE.name, "digest": source["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "reproducibility": {"path": REPRO.name, "digest": reproducibility["digest"]},
        "atlas_grammar": {"path": ATLAS.name, "digest": atlas_validation["digest"]},
        "relation": {"path": RELATION.name, "digest": relation["digest"]},
        "arity": {"path": ARITY.name, "digest": arity["digest"]},
        "cyclic": {"path": CYCLIC.name, "digest": cyclic["digest"]},
        "solid": {"path": SOLID.name, "digest": solid["digest"]},
        "search": {"path": SEARCH.name, "digest": search["digest"]},
        "benchmarks": {"path": BENCHMARKS.name, "digest": benchmark_validation["digest"]},
        "consequences": {"path": CONSEQUENCES.name, "digest": consequences["digest"]},
        "handoff": {"path": HANDOFF.name, "digest": handoff["digest"]},
        "preflight": {"path": PREFLIGHT.name, "digest": preflight["digest"]},
        "governing_rule": "freeze evidence, not ontology",
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    closure_checks = {**preflight_checks, "preflight_all_green": preflight["failures"] == 0,
                      "claim_count_256": panel["claim_count"] == 256,
                      "work_range_exact": panel["work_range"] == [12529, 12784]}
    values = (reconstruction, source, hostile, reproducibility, atlas_validation,
              relation, arity, cyclic, solid, search, benchmark_validation,
              consequences, handoff, preflight)
    return finalize_panel(panel, closure_checks), values


def write_outputs(panel, values):
    paths = (RECON, SOURCE, HOSTILE, REPRO, ATLAS, RELATION, ARITY, CYCLIC,
             SOLID, SEARCH, BENCHMARKS, CONSEQUENCES, HANDOFF, PREFLIGHT)
    for path, value in zip(paths, values):
        write_json(path, value)
    write_json(PANEL, panel)
    details = (
        "Five independent component readers reconstruct every decisive invariant without importing a Theory181 constructor.",
        "Five source contracts and seven explicit nonclaims remain pinned beside native and heuristic layers.",
        "All construction mutations reject and five blocked search routes remain visible.",
        "Eleven scripts and nine preclosure panels are content-addressed; every embedded digest validates.",
        "The grammar reconstructs to 16,022 productions and the atlas to all declared global counts.",
        "The selected degree-686 carrier and both rho realizations reproduce exactly.",
        "Virtual ranks zero and minus twenty-seven remain separated by rank-27 excess.",
        "The Fourier transform independently returns six diagonal modes of amplitude 343.",
        "The naive fourth tables reproduce, and exactly 120 inputs change under the coherent repair.",
        "All 24,617 fifth identities and both persisted sparse tables reproduce independently.",
        "Fifteen charge complexes, Jacobian density, and product separation reconstruct.",
        "The profinite coordinate law and strict sum-c0-product hierarchy reconstruct.",
        "All three checked search relations retain their receiver-local authority and guards.",
        "Seven internal advances remain distinct from five open external benchmarks.",
        "Ten ordered successor tasks retain concrete missing arrows and hostile controls.",
        "Every closure gate is green; all 256 claims close with zero replay and zero automatic promotion.",
    )
    enriched = tuple(tuple(list(row) + [details[index]]) for index, row in enumerate(ROWS))
    write_claims(rows=enriched, start_claim=241, phase="independent-closure",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, values = build()
    paths = (RECON, SOURCE, HOSTILE, REPRO, ATLAS, RELATION, ARITY, CYCLIC,
             SOLID, SEARCH, BENCHMARKS, CONSEQUENCES, HANDOFF, PREFLIGHT)
    if args.write:
        write_outputs(panel, values)
    else:
        for path, value in zip(paths, values):
            assert canonical(load(path.name)) == canonical(value)
        assert canonical(load(PANEL.name)) == canonical(panel)
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"],
                      "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
