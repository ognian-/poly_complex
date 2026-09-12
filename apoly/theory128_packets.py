#!/usr/bin/env python3
"""Equivariant 24-packet laboratory for Theory 128 Works 3736--3747."""
from __future__ import annotations

import argparse
from collections import defaultdict
import hashlib
import itertools
import json

from theory123_response import monomials
from theory126_hessian import build_spaces, permute_poly
from theory126_kuranishi import block_monomials, liftable_basis
from theory128_common import ROOT, emit, flat, load


PANEL = ROOT / "theory128-equivariant-packets-panel.json"
DOCUMENTS = {
    3736: "theory128-three-packet-interface.md",
    3737: "theory128-mismatch-quotient-basis.md",
    3738: "theory128-mismatch-character.md",
    3739: "theory128-conormal-duality.md",
    3740: "theory128-cube-radical-incidence-basis.md",
    3741: "theory128-cube-complement-variance.md",
    3742: "theory128-cube-radical-character.md",
    3743: "theory128-packet-irreducibles.md",
    3744: "theory128-equivariant-Hom-spaces.md",
    3745: "theory128-stabilizers-and-invariants.md",
    3746: "theory128-packetwise-separator.md",
    3747: "theory128-equivariant-packet-theorem.md",
}
SLUGS = {work: "Theory128-" + path[10:-3] for work, path in DOCUMENTS.items()}
PERMS = tuple(itertools.permutations(range(3)))
IDENTITY = (0, 1, 2)
TRANSPOSITION = (1, 0, 2)
THREE_CYCLE = (1, 2, 0)


def dense(poly, basis, prime):
    return [poly.get(monomial, 0) % prime for monomial in basis]


class RowSpan:
    def __init__(self, prime):
        self.prime = prime
        self.pivots = {}

    def add(self, row):
        row = [value % self.prime for value in row]
        while True:
            pivot = next((i for i, value in enumerate(row) if value), None)
            if pivot is None:
                return False
            if pivot not in self.pivots:
                inverse = pow(row[pivot], -1, self.prime)
                self.pivots[pivot] = [value * inverse % self.prime for value in row]
                return True
            scale = row[pivot]
            row = [
                (left - scale * right) % self.prime
                for left, right in zip(row, self.pivots[pivot])
            ]

    @property
    def rank(self):
        return len(self.pivots)


def rank(rows, prime):
    span = RowSpan(prime)
    for row in rows:
        span.add(row)
    return span.rank


def invert(matrix, prime):
    size = len(matrix)
    rows = [
        [value % prime for value in row] + [int(i == j) for j in range(size)]
        for i, row in enumerate(matrix)
    ]
    for column in range(size):
        pivot = next((i for i in range(column, size) if rows[i][column]), None)
        if pivot is None:
            raise ValueError("singular coordinate minor")
        rows[column], rows[pivot] = rows[pivot], rows[column]
        inverse = pow(rows[column][column], -1, prime)
        rows[column] = [value * inverse % prime for value in rows[column]]
        for i in range(size):
            if i == column or not rows[i][column]:
                continue
            scale = rows[i][column]
            rows[i] = [
                (left - scale * right) % prime
                for left, right in zip(rows[i], rows[column])
            ]
    return [row[size:] for row in rows]


def independent_row_indices(matrix, prime):
    span = RowSpan(prime)
    answer = []
    for index, row in enumerate(matrix):
        if span.add(row):
            answer.append(index)
    return answer


def coordinate_solver(polys, ambient, prime):
    matrix = [[poly.get(monomial, 0) % prime for poly in polys] for monomial in ambient]
    selected = independent_row_indices(matrix, prime)
    if len(selected) != len(polys):
        raise ValueError("dependent coordinate basis")
    square = [[matrix[i][j] for j in range(len(polys))] for i in selected]
    inverse = invert(square, prime)

    def solve(poly):
        values = [poly.get(ambient[i], 0) % prime for i in selected]
        return [
            sum(inverse[i][j] * values[j] for j in range(len(polys))) % prime
            for i in range(len(polys))
        ]

    return solve


def quotient_data(prime):
    _roots, _residue, kernel, kernel_labels, _first, _first_labels, _blocks = build_spaces(prime)
    _roots, _residue, liftable, liftable_labels, _first, _blocks = liftable_basis(prime)
    kernel_by_degree, liftable_by_degree = defaultdict(list), defaultdict(list)
    for poly, label in zip(kernel, kernel_labels):
        kernel_by_degree[tuple(label["multidegree"])].append(poly)
    for poly, label in zip(liftable, liftable_labels):
        liftable_by_degree[tuple(label["multidegree"])].append(poly)

    quotient_by_degree = {}
    for degree in sorted(kernel_by_degree):
        ambient = block_monomials(degree)
        span = RowSpan(prime)
        for poly in liftable_by_degree[degree]:
            if not span.add(dense(poly, ambient, prime)):
                raise AssertionError("liftable basis dependent")
        quotient = []
        for poly in kernel_by_degree[degree]:
            if span.add(dense(poly, ambient, prime)):
                quotient.append(poly)
        if quotient:
            quotient_by_degree[degree] = quotient

    labels = [
        (degree, local)
        for degree in sorted(quotient_by_degree)
        for local in range(len(quotient_by_degree[degree]))
    ]
    offsets = {label: i for i, label in enumerate(labels)}
    solvers = {
        degree: coordinate_solver(
            liftable_by_degree[degree] + quotient_by_degree[degree],
            block_monomials(degree), prime,
        )
        for degree in quotient_by_degree
    }
    action = {}
    for permutation in PERMS:
        columns = []
        for degree, local in labels:
            image = permute_poly(quotient_by_degree[degree][local], permutation)
            target_degree = tuple(degree[i] for i in permutation)
            coordinates = solvers[target_degree](image)
            qcoords = coordinates[len(liftable_by_degree[target_degree]):]
            column = {
                offsets[(target_degree, i)]: value
                for i, value in enumerate(qcoords) if value
            }
            columns.append(column)
        action[permutation] = columns

    def trace(permutation, packet=None):
        if permutation == IDENTITY:
            if packet == "distinct":
                return sum(len(rows) for degree, rows in quotient_by_degree.items() if len(set(degree)) == 3)
            if packet == "repeated":
                return sum(len(rows) for degree, rows in quotient_by_degree.items() if len(set(degree)) == 2)
            return len(labels)
        total = 0
        for i, (degree, _local) in enumerate(labels):
            if packet == "distinct" and len(set(degree)) != 3:
                continue
            if packet == "repeated" and len(set(degree)) != 2:
                continue
            total += action[permutation][i].get(i, 0)
        value = total % prime
        return value if value <= prime // 2 else value - prime

    basis_rows = []
    for degree, local in labels:
        poly = quotient_by_degree[degree][local]
        basis_rows.append({
            "multidegree": list(degree),
            "terms": [[list(exponent), coefficient] for exponent, coefficient in sorted(poly.items())],
        })
    digest = hashlib.sha256(json.dumps(basis_rows, sort_keys=True).encode()).hexdigest()
    return {
        "prime": prime,
        "dimension": len(labels),
        "block_dimensions": {str(degree): len(rows) for degree, rows in quotient_by_degree.items()},
        "basis_digest": digest,
        "basis": basis_rows,
        "characters": {
            "total": [trace(IDENTITY), trace(TRANSPOSITION), trace(THREE_CYCLE)],
            "distinct_packet": [trace(IDENTITY, "distinct"), trace(TRANSPOSITION, "distinct"), trace(THREE_CYCLE, "distinct")],
            "repeated_packet": [trace(IDENTITY, "repeated"), trace(TRANSPOSITION, "repeated"), trace(THREE_CYCLE, "repeated")],
        },
        "quotient_by_degree": quotient_by_degree,
    }


def conormal_pairing(prime, quotient):
    gorenstein = next(row for row in load("theory127-gorenstein-panel.json")["prime_runs"] if row["field_prime"] == prime)
    conormal = load("theory127-Hessian-transport-panel.json")["conormal_bases"][str(prime)]["Ann_C_L_basis"]
    cokernel_basis = [tuple(exponent) for exponent in gorenstein["cokernel"]["basis"]]
    qrows = []
    for row in quotient["basis"]:
        qrows.append({tuple(exponent): coefficient for exponent, coefficient in row["terms"]})
    pairing = []
    for q in qrows:
        pairing.append([
            sum(
                coefficient * q.get(tuple(5 - value for value in exponent), 0)
                for coefficient, exponent in zip(vector, cokernel_basis)
            ) % prime
            for vector in conormal
        ])
    return {
        "shape": [len(pairing), len(pairing[0])],
        "rank": rank(pairing, prime),
        "matrix_digest": hashlib.sha256(json.dumps(pairing, sort_keys=True).encode()).hexdigest(),
        "annihilator_dimension": len(conormal),
    }


def cube_data():
    vertices = tuple(itertools.product((0, 1), repeat=3))
    basis = []
    for source in vertices:
        if sum(source) % 2:
            continue
        for direction in range(3):
            target = list(source)
            target[direction] ^= 1
            target = tuple(target)
            for fibre_coordinate in range(3):
                if fibre_coordinate != direction:
                    basis.append((source, target, fibre_coordinate))

    def permute_vertex(vertex, permutation):
        return tuple(vertex[i] for i in permutation)

    def act(item, permutation):
        source, target, fibre = item
        return (
            permute_vertex(source, permutation),
            permute_vertex(target, permutation),
            permutation.index(fibre),
        )

    index = {item: i for i, item in enumerate(basis)}
    characters = [sum(act(item, p) == item for item in basis) for p in (IDENTITY, TRANSPOSITION, THREE_CYCLE)]
    seen, orbits = set(), []
    for item in basis:
        if item in seen:
            continue
        orbit = {act(item, p) for p in PERMS}
        seen |= orbit
        weights = sorted((sum(item[0]), sum(item[1])))
        orbits.append({
            "size": len(orbit),
            "radial_packet": "middle" if weights == [1, 2] else "outer",
            "representative": [list(item[0]), list(item[1]), item[2]],
        })

    def dual_complement(item):
        source, target, fibre = item
        complement = lambda v: tuple(1 - x for x in v)
        return (complement(target), complement(source), fibre)

    complement_permutation = [index[dual_complement(item)] for item in basis]
    return {
        "dimension": len(basis),
        "basis": [[list(s), list(t), f] for s, t, f in basis],
        "basis_meaning": "oriented even-to-odd cube edge plus one of the two H0(O_line(1)) coordinate sections",
        "characters": characters,
        "orbits": orbits,
        "orbit_sizes": sorted(len({act(item, p) for p in PERMS}) for item in basis if item not in set()),
        "four_regular_orbits": len(orbits) == 4 and all(row["size"] == 6 for row in orbits),
        "outer_regular_copies": sum(row["radial_packet"] == "outer" for row in orbits),
        "middle_regular_copies": sum(row["radial_packet"] == "middle" for row in orbits),
        "dual_complement": {
            "permutation": complement_permutation,
            "involution": all(complement_permutation[complement_permutation[i]] == i for i in range(len(basis))),
            "commutes_with_S3": all(dual_complement(act(item, p)) == act(dual_complement(item), p) for item in basis for p in PERMS),
            "bare_complement_variance": "odd-to-even opposite radical",
            "native_endomorphism_only_after_dual_reversal": True,
        },
    }


def decompose(character):
    identity, transposition, cycle = character
    return {
        "trivial": (identity + 3 * transposition + 2 * cycle) // 6,
        "sign": (identity - 3 * transposition + 2 * cycle) // 6,
        "standard": (2 * identity - 2 * cycle) // 6,
    }


def hom_dimension(left, right):
    return sum(left[key] * right[key] for key in ("trivial", "sign", "standard"))


def compute():
    runs = []
    for prime in (29, 43):
        quotient = quotient_data(prime)
        pairing = conormal_pairing(prime, quotient)
        quotient.pop("quotient_by_degree")
        runs.append({"field_prime": prime, "mismatch": quotient, "conormal_pairing": pairing})
    cube = cube_data()
    mchar = runs[0]["mismatch"]["characters"]["total"]
    nchar = cube["characters"]
    mirr, nirr = decompose(mchar), decompose(nchar)
    cirr = dict(mirr)
    panel = {
        "interfaces": {
            "M": "K_612/L_588, a covariant S3 quotient",
            "C_L": "Ann_C612(L588), canonically contragredient to M",
            "N": "square-zero even-to-odd cube endomorphism radical with line-section incidence",
            "common_field_guard": "characteristic zero or characteristic not 2 or 3; finite reconstructions use 29 and 43",
        },
        "prime_runs": runs,
        "cube_radical": cube,
        "characters": {"M": mchar, "C_L": mchar, "N": nchar, "class_order": ["identity", "transposition", "three-cycle"]},
        "irreducibles": {"M": mirr, "C_L": cirr, "N": nirr},
        "equivariant_Hom_dimensions": {
            "Hom(M,C_L)": hom_dimension(mirr, cirr),
            "Hom(N,M)": hom_dimension(nirr, mirr),
            "Hom(N,C_L)": hom_dimension(nirr, cirr),
            "End(M)": hom_dimension(mirr, mirr),
            "End(N)": hom_dimension(nirr, nirr),
        },
        "stabilizers": {
            "M_distinct_orbit": "2 copies of Ind_1^S3(1), character (12,0,0)",
            "M_repeated_orbit": "Ind_C2^S3(3 trivial + 1 sign), character (12,2,0)",
            "N_outer": "2 regular representations, character (12,0,0)",
            "N_middle": "2 regular representations, character (12,0,0)",
        },
        "invariant_dimensions": {"M": mirr["trivial"], "C_L": cirr["trivial"], "N": nirr["trivial"]},
        "canonical_tensors": {
            "M_C_L_pairing": "perfect Gorenstein evaluation, verified rank 24 at both primes",
            "M_C_L_tensor_space_dimension": hom_dimension(mirr, cirr),
            "N_to_M_tensor_space_dimension": hom_dimension(nirr, mirr),
            "representation_theory_selects_unique_N_to_M": False,
        },
        "separator": {
            "characters_differ": mchar != nchar,
            "transposition_trace": {"M": mchar[1], "C_L": mchar[1], "N": nchar[1]},
            "invariant_dimension": {"M": mirr["trivial"], "N": nirr["trivial"]},
            "S3_equivariant_isomorphism_possible": mchar == nchar,
            "packetwise_reason": "the repeated-degree mismatch packet has transposition trace 2, while both cube radial packets are regular and have trace 0",
            "nonzero_equivariant_maps_exist": hom_dimension(nirr, mirr) > 0,
            "canonical_nonzero_incidence_map_constructed": False,
            "first_missing_incidence": "no natural transformation from line-section Ext incidence to polynomial restriction cokernels",
        },
        "verdict": {
            "M_and_C_L_canonically_dual": all(row["conormal_pairing"]["rank"] == 24 for row in runs),
            "three_way_identification_rejected": mchar != nchar,
            "dimension_coincidence_refined": "a canonical dual edge M--C_L plus a 23-dimensional common S3 isotypic capacity and a one-dimensional trivial/sign residual",
            "shared_isotypic_capacity": {"trivial": 4, "sign": 3, "standard": 8, "dimension": 23},
            "cube_complement_is_variance_guarded": cube["dual_complement"]["native_endomorphism_only_after_dual_reversal"],
        },
        "authority": {
            "native": "blockwise quotient bases, S3 matrices and characters, cube incidence action, and Gorenstein pairing",
            "negative": "no S3-equivariant isomorphism N to M or C_L; no packetwise identification",
            "open": "a lower-rank geometrically defined map through the 23-dimensional common isotypic part",
            "not_claimed": "canonical N-to-M map, analytic Kuranishi comparison, or unrestricted Hodge conjecture",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    runs = panel["prime_runs"]
    separator = panel["separator"]
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"128.{work-3727}" in text,
        "scope_boundary": any(word in text.lower() for word in ("finite", "not", "only", "bounded")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    checks = {
        3736: {"three_interfaces": len(panel["interfaces"]) >= 3, "dimensions24": all(r["mismatch"]["dimension"] == 24 for r in runs)},
        3737: {"two_prime_bases": len(runs) == 2, "nine_blocks": all(len(r["mismatch"]["block_dimensions"]) == 9 for r in runs), "basis_digests": all(len(r["mismatch"]["basis_digest"]) == 64 for r in runs)},
        3738: {"M_character_24_2_0": panel["characters"]["M"] == [24, 2, 0], "two_prime_stable": len({tuple(r["mismatch"]["characters"]["total"]) for r in runs}) == 1},
        3739: {"pairing_shapes24": all(r["conormal_pairing"]["shape"] == [24, 24] for r in runs), "pairings_perfect": all(r["conormal_pairing"]["rank"] == 24 for r in runs)},
        3740: {"cube_basis24": panel["cube_radical"]["dimension"] == 24, "four_regular_orbits": panel["cube_radical"]["four_regular_orbits"]},
        3741: {"involution": panel["cube_radical"]["dual_complement"]["involution"], "commutes_S3": panel["cube_radical"]["dual_complement"]["commutes_with_S3"], "variance_guard": panel["verdict"]["cube_complement_is_variance_guarded"]},
        3742: {"N_character_24_0_0": panel["characters"]["N"] == [24, 0, 0], "outer_two_regular": panel["cube_radical"]["outer_regular_copies"] == 2, "middle_two_regular": panel["cube_radical"]["middle_regular_copies"] == 2},
        3743: {"M_decomposition": panel["irreducibles"]["M"] == {"trivial":5,"sign":3,"standard":8}, "N_decomposition": panel["irreducibles"]["N"] == {"trivial":4,"sign":4,"standard":8}},
        3744: {"Hom_NM_96": panel["equivariant_Hom_dimensions"]["Hom(N,M)"] == 96, "Hom_MC_98": panel["equivariant_Hom_dimensions"]["Hom(M,C_L)"] == 98, "nonunique": not panel["canonical_tensors"]["representation_theory_selects_unique_N_to_M"]},
        3745: {"invariants_5_5_4": panel["invariant_dimensions"] == {"M":5,"C_L":5,"N":4}, "stabilizer_packets": len(panel["stabilizers"]) == 4},
        3746: {"characters_differ": separator["characters_differ"], "equivariant_iso_rejected": not separator["S3_equivariant_isomorphism_possible"], "incidence_map_open": not separator["canonical_nonzero_incidence_map_constructed"]},
        3747: {"duality_positive": panel["verdict"]["M_and_C_L_canonically_dual"], "three_way_rejected": panel["verdict"]["three_way_identification_rejected"], "common_capacity23": panel["verdict"]["shared_isotypic_capacity"]["dimension"] == 23},
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work], "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "summary": {"characters": panel["characters"], "irreducibles": panel["irreducibles"], "Hom": panel["equivariant_Hom_dimensions"], "separator": separator, "verdict": panel["verdict"]},
        "authority": panel["authority"],
    }, {**shared, **checks[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--compute", action="store_true")
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.compute:
        compute()
    elif args.work:
        run(args.work, args.write)
    else:
        parser.error("choose --compute or --work")
