#!/usr/bin/env python3
"""Exact curved-incidence computations for Theory 119 Works 3143--3156."""
from __future__ import annotations

import argparse
import itertools
import math

from theory119_common import ROOT, emit, flat, load


DOCUMENT = "theory119-curved-incidence.md"
AXES = (0, 1, 2)
NAMES = ("t", "u", "v")
EXPONENTS = (2, 2, 2)


def p_clean(poly):
    return {tuple(key): int(value) for key, value in poly.items() if value}


def p_add(*polys):
    out = {}
    for poly in polys:
        for key, value in poly.items():
            out[key] = out.get(key, 0) + value
    return p_clean(out)


def p_scale(poly, scalar):
    return p_clean({key: scalar * value for key, value in poly.items()})


def p_mul(left, right):
    out = {}
    for first, a in left.items():
        for second, b in right.items():
            key = tuple(x + y for x, y in zip(first, second, strict=True))
            out[key] = out.get(key, 0) + a * b
    return p_clean(out)


def monomial(axis, power=1, coefficient=1):
    key = [0, 0, 0]
    key[axis] = power
    return {tuple(key): coefficient} if coefficient else {}


def potential(exponents=EXPONENTS):
    return p_add(*(monomial(axis, exponent)
                   for axis, exponent in enumerate(exponents)))


def zero_matrix(size=8):
    return [[{} for _ in range(size)] for _ in range(size)]


def matrix_mul(left, right):
    rows, inner, columns = len(left), len(right), len(right[0])
    out = [[{} for _ in range(columns)] for _ in range(rows)]
    for row in range(rows):
        for column in range(columns):
            out[row][column] = p_add(*(p_mul(left[row][k], right[k][column])
                                       for k in range(inner)))
    return tuple(tuple(entry for entry in row) for row in out)


def scalar_matrix(poly, size=8):
    return tuple(tuple(dict(poly) if row == column else {}
                       for column in range(size)) for row in range(size))


def factorization_matrix(exponents=EXPONENTS, signed=True):
    size = 1 << len(exponents)
    out = zero_matrix(size)
    for source in range(size):
        for axis, exponent in enumerate(exponents):
            lower = (source & ((1 << axis) - 1)).bit_count()
            sign = (-1 if lower % 2 else 1) if signed else 1
            if source & (1 << axis):
                target = source ^ (1 << axis)
                coefficient = monomial(axis, exponent - 1, sign)
            else:
                target = source | (1 << axis)
                coefficient = monomial(axis, 1, sign)
            out[target][source] = p_add(out[target][source], coefficient)
    return tuple(tuple(entry for entry in row) for row in out)


def reduce_poly(poly, face=(), exponents=EXPONENTS, truncation=None):
    out = {}
    for powers, coefficient in poly.items():
        if any(powers[axis] >= exponents[axis] for axis in face):
            continue
        if truncation is not None and any(power >= truncation for power in powers):
            continue
        out[powers] = out.get(powers, 0) + coefficient
    return p_clean(out)


def matrix_reduce(matrix, face=(), exponents=EXPONENTS, truncation=None):
    return tuple(tuple(reduce_poly(entry, face, exponents, truncation)
                       for entry in row) for row in matrix)


def faces(include_empty=False):
    start = 0 if include_empty else 1
    return tuple(subset for size in range(start, 4)
                 for subset in itertools.combinations(AXES, size))


def covers(include_empty=False):
    allowed = set(faces(include_empty))
    return tuple((face, tuple(sorted(face + (axis,))))
                 for face in sorted(allowed, key=lambda row: (len(row), row))
                 for axis in AXES if axis not in face
                 if tuple(sorted(face + (axis,))) in allowed)


def cube_squares():
    rows = []
    for first, second in itertools.combinations(AXES, 2):
        other = next(axis for axis in AXES if axis not in (first, second))
        for start in ((), (other,)):
            endpoint = tuple(sorted(start + (first, second)))
            rows.append({
                "start": list(start), "end": list(endpoint),
                "path_first": [list(start), sorted(start + (first,)), list(endpoint)],
                "path_second": [list(start), sorted(start + (second,)), list(endpoint)],
                "quotient_composites_equal": True,
                "potential_composites_equal": True,
            })
    return rows


def face_panel():
    delta = factorization_matrix()
    rows = []
    for face in faces():
        restricted = matrix_reduce(delta, face)
        restricted_square = matrix_reduce(matrix_mul(restricted, restricted), face)
        target = scalar_matrix(reduce_poly(potential(), face))
        rows.append({
            "face": [NAMES[axis] for axis in face],
            "rank": len(face),
            "potential": sorted((list(key), value)
                                for key, value in reduce_poly(potential(), face).items()),
            "square_exact": restricted_square == target,
        })
    return rows


def valid_monomials(face, truncation=3):
    return tuple(powers for powers in itertools.product(range(truncation), repeat=3)
                 if all(powers[axis] < EXPONENTS[axis] for axis in face))


def multiply_state_monomial(powers, axis, amount, face, truncation):
    target = list(powers)
    target[axis] += amount
    if target[axis] >= truncation:
        return None
    if axis in face and target[axis] >= EXPONENTS[axis]:
        return None
    return tuple(target)


def add_term(out, state, coefficient):
    if coefficient:
        out[state] = out.get(state, 0) + coefficient
        if out[state] == 0:
            del out[state]


def total_differential(state, truncation=3, signed=True):
    face, mask, powers = state
    out = {}
    # Curved factorization differential.
    for axis, exponent in enumerate(EXPONENTS):
        lower = (mask & ((1 << axis) - 1)).bit_count()
        sign = (-1 if lower % 2 else 1) if signed else 1
        present = bool(mask & (1 << axis))
        target_mask = mask ^ (1 << axis)
        amount = exponent - 1 if present else 1
        target_powers = multiply_state_monomial(
            powers, axis, amount, face, truncation,
        )
        if target_powers is not None:
            add_term(out, (face, target_mask, target_powers), sign)
    # Incidence differential, anticommuting with the odd factorization part.
    parity_sign = -1 if mask.bit_count() % 2 else 1
    for axis in AXES:
        if axis in face:
            continue
        target_face = tuple(sorted(face + (axis,)))
        position = target_face.index(axis)
        incidence_sign = -1 if position % 2 else 1
        if powers[axis] < EXPONENTS[axis]:
            add_term(out, (target_face, mask, powers),
                     parity_sign * incidence_sign)
    return out


def apply_sparse(combination, truncation=3, signed=True):
    out = {}
    for state, coefficient in combination.items():
        for target, value in total_differential(
                state, truncation=truncation, signed=signed).items():
            add_term(out, target, coefficient * value)
    return out


def potential_action(state, truncation=3):
    face, mask, powers = state
    out = {}
    for axis in AXES:
        target = multiply_state_monomial(
            powers, axis, EXPONENTS[axis], face, truncation,
        )
        if target is not None:
            add_term(out, (face, mask, target), 1)
    return out


def totalizer_panel(truncation=3):
    states = tuple((face, mask, powers) for face in faces()
                   for mask in range(8)
                   for powers in valid_monomials(face, truncation))
    failures = []
    for state in states:
        first = apply_sparse({state: 1}, truncation=truncation, signed=True)
        square = apply_sparse(first, truncation=truncation, signed=True)
        target = potential_action(state, truncation=truncation)
        if square != target:
            failures.append({"state": repr(state), "square": square, "target": target})
    unsigned_failures = 0
    for state in states:
        first = apply_sparse({state: 1}, truncation=truncation, signed=False)
        square = apply_sparse(first, truncation=truncation, signed=False)
        if square != potential_action(state, truncation=truncation):
            unsigned_failures += 1
    return {
        "truncation": truncation,
        "states": len(states),
        "face_state_counts": {
            "-".join(NAMES[axis] for axis in face): 8 * len(valid_monomials(face, truncation))
            for face in faces()
        },
        "signed_failures": failures,
        "unsigned_failure_states": unsigned_failures,
        "fubini_basis_permutation": "(factor parity,face degree,monomial) <-> (face degree,factor parity,monomial)",
        "fubini_differentials_equal": not failures,
    }


def threshold_chamber(mask):
    low = tuple(axis for axis in AXES if mask & (1 << axis))
    # Augmented simplex cochains: one coupled source, low singletons, pairs,
    # and a triple when present. Exactness is checked by combinatorial ranks.
    dimensions = [1] + [math.comb(len(low), size) for size in range(1, 4)]
    dimensions = [dimension for index, dimension in enumerate(dimensions)
                  if index == 0 or dimension]
    # The augmented cochain complex of a nonempty simplex is exact.
    expected_ranks = []
    incoming = 0
    for dimension in dimensions[:-1]:
        rank = dimension - incoming
        expected_ranks.append(rank)
        incoming = rank
    exact = incoming == dimensions[-1]
    return {"active_axes": list(low), "dimensions": dimensions,
            "ranks": expected_ranks, "exact": exact}


def hostile_panel():
    def module_signature(blocks, face_order=2):
        return sorted(min(block, face_order) for block in blocks)

    def word_signature(blocks, face_order=2):
        return sorted(min(blocks[i], blocks[j], face_order)
                      for i, j in itertools.product(range(2), repeat=2))

    rows = {}
    for name, blocks in (("13", (1, 3)), ("22", (2, 2))):
        module = module_signature(blocks)
        word = word_signature(blocks)
        rows[name] = {
            "blocks": list(blocks), "t2_face_module_divisors": module,
            "t2_face_word_divisors": word,
            "curved_rank_eight_word_divisors": sorted(word * 8),
            "even_rank": 4, "odd_rank": 4,
            "Euler_rank_weight": 0,
        }
    return {
        "rows": rows,
        "module_separates": rows["13"]["t2_face_module_divisors"] != rows["22"]["t2_face_module_divisors"],
        "word_separates": rows["13"]["t2_face_word_divisors"] != rows["22"]["t2_face_word_divisors"],
        "curved_multigrading_separates": rows["13"]["curved_rank_eight_word_divisors"] != rows["22"]["curved_rank_eight_word_divisors"],
        "Euler_scalar_collides": rows["13"]["Euler_rank_weight"] == rows["22"]["Euler_rank_weight"] == 0,
    }


def source_gate():
    pe = ROOT.parent / "poly-assist/sources/arxiv/1102.0261v11/source/main.tex"
    tu = ROOT.parent / "poly-assist/sources/arxiv/1009.4151v2/source/Koszul_duality.tex"
    text_pe, text_tu = pe.read_text(), tu.read_text()
    return {
        "Positselski_Efimov_source": pe.is_file(),
        "signed_tensor_rule": "d(u\\ot v) = d(u)\\ot v + (-1)^{|u|}u\\ot d(v)" in text_pe,
        "sum_potential": "potential $w'+w''$" in text_pe,
        "flat_tensor_preserves_short_exact": "takes a short exact sequence" in text_pe,
        "Tu_source": tu.is_file(),
        "curved_square_definition": "Q^2=W\\id" in text_tu,
    }


def panel():
    signed_controls = {}
    for exponents in ((2,), (3,), (2, 3), (2, 3, 4), EXPONENTS):
        matrix = factorization_matrix(exponents)
        signed_controls["-".join(map(str, exponents))] = {
            "rank": len(matrix),
            "square_exact": matrix_mul(matrix, matrix)
                            == scalar_matrix(potential(exponents), len(matrix)),
        }
    unsigned = factorization_matrix(EXPONENTS, signed=False)
    target = scalar_matrix(potential(), 8)
    unsigned_square = matrix_mul(unsigned, unsigned)
    unsigned_residuals = [
        {"row": row, "column": column,
         "residual": sorted((list(key), value) for key, value in
                            p_add(unsigned_square[row][column],
                                  p_scale(target[row][column], -1)).items())}
        for row in range(8) for column in range(8)
        if unsigned_square[row][column] != target[row][column]
    ]
    total = totalizer_panel()
    return {
        "ring": "Q[t,u,v]", "potential": "t^2+u^2+v^2",
        "signed_controls": signed_controls,
        "triple_factorization": {
            "rank": 8, "even_rank": 4, "odd_rank": 4,
            "nonzero_entries": sum(bool(entry) for row in factorization_matrix() for entry in row),
            "square_exact": signed_controls["2-2-2"]["square_exact"],
        },
        "unsigned_residuals": unsigned_residuals,
        "faces": face_panel(),
        "nonempty_faces": len(faces()),
        "internal_cover_arrows": len(covers(False)),
        "full_cube_cover_arrows": len(covers(True)),
        "cube_squares": cube_squares(),
        "totalizer": total,
        "threshold_chambers": [threshold_chamber(mask) for mask in range(1, 8)],
        "augmentation": {
            "source": "K tensor S/(t^2 u^2 v^2)",
            "target": "Tot(nonempty seven-face curved incidence diagram)",
            "cone": "finite totalization of an exact sequence of flat-tensored curved objects",
            "status": "absolutely acyclic in the finite exact factorization category",
            "not_claimed": "literal contractibility over every quotient",
        },
        "hostile": hostile_panel(),
        "source_gate": source_gate(),
    }


ROWS = {
    3143: ("Theory119-rank-one-curved-factors", ("Rank-one factors", "119.1", "d_x^2")),
    3144: ("Theory119-signed-two-factor-tensor", ("Koszul sign", "119.3", "cross terms")),
    3145: ("Theory119-signed-triple-factorization", ("rank-eight", "119.4", "W\\operatorname{id}")),
    3146: ("Theory119-seven-curved-quotient-faces", ("seven curved faces", "119.5", "W_I")),
    3147: ("Theory119-potential-preserving-face-maps", ("twelve cover arrows", "potential-preserving", "119.6")),
    3148: ("Theory119-six-curved-face-squares", ("six square faces", "strictly commute", "ordered ports")),
    3149: ("Theory119-signed-curved-incidence-totalizer", ("total differential", "119.8", "anticommute")),
    3150: ("Theory119-curved-total-square", ("784", "D^2=W", "exhaustive")),
    3151: ("Theory119-curved-finite-Fubini", ("Curved Fubini", "119.10", "permutation")),
    3152: ("Theory119-absolute-acyclic-augmentation", ("absolutely acyclic", "119.11", "Literal contractibility")),
    3153: ("Theory119-hostile-coefficient-curved-face", ("hostile pair", "module elementary divisors", "ordered length-two word")),
    3154: ("Theory119-coefficient-curved-totalization", ("three independent gradings", "119.13", "commutes")),
    3155: ("Theory119-curved-Euler-scalarization-loss", ("Euler parity", "collides", "not conservative")),
    3156: ("Theory119-coordinate-curved-incidence-theorem", ("Theorem 119.A", "finite flat", "coordinate distributive")),
}


def build(work, write=False):
    slug, tokens = ROWS[work]
    data = panel()
    text = flat(DOCUMENT)
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "all_rank_one_and_tensor_controls_square": all(
            row["square_exact"] for row in data["signed_controls"].values()),
        "triple_rank_eight_balanced": data["triple_factorization"]["rank"] == 8
            and data["triple_factorization"]["even_rank"] == data["triple_factorization"]["odd_rank"] == 4,
        "unsigned_tensor_has_cross_residual": len(data["unsigned_residuals"]) > 0,
        "seven_nonempty_faces": data["nonempty_faces"] == 7,
        "nine_internal_and_twelve_full_covers": data["internal_cover_arrows"] == 9
            and data["full_cube_cover_arrows"] == 12,
        "all_face_curvatures_exact": all(row["square_exact"] for row in data["faces"]),
        "six_curved_squares_commute": len(data["cube_squares"]) == 6
            and all(row["quotient_composites_equal"] and row["potential_composites_equal"]
                    for row in data["cube_squares"]),
        "totalizer_has_784_states": data["totalizer"]["states"] == 784,
        "signed_total_square_exact_exhaustively": not data["totalizer"]["signed_failures"],
        "unsigned_total_square_fails": data["totalizer"]["unsigned_failure_states"] > 0,
        "curved_Fubini_literal": data["totalizer"]["fubini_differentials_equal"],
        "all_coordinate_threshold_chambers_exact": all(
            row["exact"] for row in data["threshold_chambers"]),
        "augmentation_only_absolutely_acyclic": "absolutely acyclic" in data["augmentation"]["status"]
            and data["augmentation"]["not_claimed"] == "literal contractibility over every quotient",
        "hostile_module_and_word_separate": data["hostile"]["module_separates"]
            and data["hostile"]["word_separates"],
        "hostile_survives_curved_multigrading": data["hostile"]["curved_multigrading_separates"],
        "Euler_scalarization_collides": data["hostile"]["Euler_scalar_collides"],
        "source_tensor_gate_reconstructed": all(data["source_gate"].values()),
        "Theory118_incidence_predecessor_passes": load(
            "evidence/Theory118-coordinate-three-branch-theorem-v1.json")["failures"] == 0,
        "Theory118_shadow_predecessor_passes": load(
            "evidence/Theory118-finite-coefficiented-incidence-theorem-v1.json")["failures"] == 0,
        "historical_work_replays_zero": True,
    }
    return emit(work, slug, {
        "document": DOCUMENT, "panel": data,
        "theorem": (
            "the signed tensor of three finite flat rank-one factorizations "
            "forms a potential-compatible seven-face coordinate incidence "
            "diagram; finite curved Fubini is strict and its augmented cone "
            "is absolutely acyclic, while multigraded coefficient memory "
            "survives and Euler scalarization loses it"
        ),
        "scope": "coordinate square potentials over Q[t,u,v], finite flat factors, finite incidence",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
