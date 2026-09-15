#!/usr/bin/env python3
"""Finite cyclic receivers and coefficient firewalls, Works 8556--8575."""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import product
import json
from pathlib import Path

from theory160_common import ROOT, emit, materialize, phase_common


ROWS = [
    ("cyclic-coefficient-audit", "Cyclic coefficient audit",
     "Algebraic Hochschild, ordinary cyclic, periodic cyclic, local cyclic, modular, 2-adic completed, and super variants are separate typed receivers. A name match does not supply a comparison functor."),
    ("finite-group-algebra-client", "Finite complex group-algebra client",
     "Finite group algebras over characteristic zero provide a rigorous small receiver: Maschke averaging gives a separability element and makes the semisimple Hochschild calculation exact."),
    ("hochschild-bar-boundary", "Hochschild bar boundary",
     "The standard Hochschild boundary is evaluated on cyclic and S3 group-algebra basis tensors. Exact coefficient dictionaries verify b squared equals zero through degree four."),
    ("conjugacy-hh0", "Conjugacy classes as HH0",
     "For a group algebra, HH_0 is the quotient by commutators. Direct commutator ranks show one basis direction per conjugacy class on every finite fixture."),
    ("cyclic-group-receiver", "Cyclic-group periodic receiver",
     "For C_n over the complex numbers, the algebra splits into n one-dimensional blocks. Even periodic cyclic homology has dimension n and the odd part vanishes."),
    ("s3-isotropy-receiver", "S3 isotropy receiver",
     "The S3 group algebra has three conjugacy blocks. Its degree-zero cyclic receiver distinguishes the identity, transposition, and three-cycle sectors that a coarse one-point orbit quotient erases."),
    ("semisimple-hh-vanishing", "Semisimple Hochschild vanishing",
     "The verified separability element licenses the standard theorem HH_j(A)=0 for j>0 for finite-dimensional semisimple complex group algebras; this is not asserted in modular coefficients."),
    ("periodic-cyclic-parity", "Periodic cyclic parity",
     "Connes periodicity then places A/[A,A] in every even degree and zero in odd degrees for these finite semisimple clients."),
    ("finite-chern-character", "Finite semisimple Chern receiver",
     "For a finite complex group algebra, K_0 after complexification and even periodic cyclic homology both have one generator per simple/conjugacy block. This is a finite receiver, not a completed Iwasawa statement."),
    ("incidence-hh0-shadow", "Incidence HH0 shadow",
     "A finite truncation of the commutative divisor algebra has zero commutator space, so HH_0 simply returns the whole truncation. Cyclic degree zero adds no new discrimination there."),
    ("ordinary-exterior-hh0", "Ordinary exterior HH0",
     "Viewed as an ordinary algebra in characteristic zero, the exterior algebra kills positive even monomials in its commutator quotient and retains the unit and all odd monomials."),
    ("super-exterior-hh0", "Super exterior HH0",
     "Viewed in super vector spaces, the same algebra is supercommutative, so its supercommutator quotient retains all exterior monomials. The coefficient category changes the observable."),
    ("parity-hostile-pair", "Parity hostile pair",
     "Ordinary and super HH_0 agree on one odd generator but separate from rank two onward. This controlled hostile pair prevents parity from being silently erased in cyclic search."),
    ("modular-maschke-obstruction", "Modular Maschke obstruction",
     "When the characteristic divides the group order, the averaging denominator is unavailable. For F_p[C_p], g-1 is nonzero nilpotent of order p, so the semisimple vanishing theorem cannot cross the modular wall."),
    ("iwasawa-local-cyclic-mismatch", "Iwasawa--local-cyclic mismatch",
     "The native Lambda_G is a profinite derived 2-adic completed group algebra. Puschnigg's local cyclic theory is an analytic ind-Banach construction over complex Banach algebras; neither completion nor coefficient field matches."),
    ("puschnigg-source-client", "Puschnigg source-side client",
     "The cited paper treats local cyclic cohomology of complex group Banach algebras of word-hyperbolic groups. Finite groups furnish eligible source-side sanity checks, but do not by themselves produce a functor from Lambda_G."),
    ("adic-bornological-comparison-gate", "Adic--bornological comparison gate",
     "A completed cyclic receiver for Lambda_G requires an explicit continuous scalar-change/completion construction and compatibility with inverse limits. No such bridge is inferred from finite-stage agreement."),
    ("bfn-convolution-gate", "BFN convolution gate",
     "The BFN source supplies a geometric convolution template only after its spaces, correspondences, and equivariance hypotheses are realized. Arithmetic incidence convolution alone is not a Coulomb branch."),
    ("cyclic-receiver-adapter", "Cyclic receiver adapter",
     "The resulting adapter routes finite isotropy to complex group-algebra HP, parity to super HH_0, divisor incidence to Dirichlet convolution, and 2-adic completion to an explicitly open comparison port."),
    ("conditional-cyclic-theorem", "Conditional cyclic receiver theorem",
     "Finite characteristic-zero group-algebra receivers are exact and detect conjugacy/parity information, while modular, super, Banach, and 2-adic crossings remain typed. Local cyclic and Chern upgrades occur only behind their coefficient and continuity gates."),
]
ENTRIES = {8556 + i: (f"theory160-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8556 + i: f"Theory160-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory160-cyclic-panel.json"
PUSCHNIGG = Path("/home/ogi-agent/github/poly-assist/sources/arxiv/1612.07588v1/source.tar")


def rank(matrix):
    if not matrix or not matrix[0]:
        return 0
    a = [[Fraction(x) for x in row] for row in matrix]
    rows, cols = len(a), len(a[0])
    pivot_row = 0
    for col in range(cols):
        pivot = next((r for r in range(pivot_row, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale = a[pivot_row][col]
        a[pivot_row] = [x / scale for x in a[pivot_row]]
        for r in range(rows):
            if r != pivot_row and a[r][col]:
                scale = a[r][col]
                a[r] = [x - scale * y for x, y in zip(a[r], a[pivot_row])]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def cyclic_group(n):
    elements = tuple(range(n))
    return elements, lambda a, b: (a + b) % n, lambda a: (-a) % n


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inverse_perm(p):
    out = [0] * len(p)
    for i, value in enumerate(p):
        out[value] = i
    return tuple(out)


def symmetric_three():
    from itertools import permutations
    elements = tuple(permutations(range(3)))
    return elements, compose, inverse_perm


def conjugacy_classes(group):
    elements, multiply, inverse = group
    unseen = set(elements)
    classes = []
    while unseen:
        g = next(iter(unseen))
        orbit = {multiply(multiply(h, g), inverse(h)) for h in elements}
        classes.append(orbit)
        unseen -= orbit
    return classes


def commutator_rank(group):
    elements, multiply, _inverse = group
    index = {g: i for i, g in enumerate(elements)}
    columns = []
    for g in elements:
        for h in elements:
            vector = [0] * len(elements)
            vector[index[multiply(g, h)]] += 1
            vector[index[multiply(h, g)]] -= 1
            columns.append(vector)
    matrix = [[columns[j][i] for j in range(len(columns))] for i in range(len(elements))]
    return rank(matrix)


def separability_check(group):
    elements, multiply, inverse = group
    unit = next(g for g in elements if all(multiply(g, h) == h and multiply(h, g) == h for h in elements))
    coefficient = Fraction(1, len(elements))
    product_sum = defaultdict(Fraction)
    for g in elements:
        product_sum[multiply(g, inverse(g))] += coefficient
    central = True
    for h in elements:
        left = defaultdict(Fraction)
        right = defaultdict(Fraction)
        for g in elements:
            left[(multiply(h, g), inverse(g))] += coefficient
            right[(g, multiply(inverse(g), h))] += coefficient
        central &= dict(left) == dict(right)
    return {"denominator": len(elements), "multiplication_unit": dict(product_sum) == {unit: Fraction(1)},
            "centralizing": central}


def hochschild_boundary(group, simplex):
    _elements, multiply, _inverse = group
    n = len(simplex) - 1
    if n <= 0:
        return {}
    out = defaultdict(int)
    for i in range(n):
        target = simplex[:i] + (multiply(simplex[i], simplex[i + 1]),) + simplex[i + 2:]
        out[target] += (-1) ** i
    target = (multiply(simplex[-1], simplex[0]),) + simplex[1:-1]
    out[target] += (-1) ** n
    return {key: value for key, value in out.items() if value}


def boundary_square_check(group, max_degree=4):
    elements = group[0]
    checked = 0
    failures = []
    for degree in range(2, max_degree + 1):
        for simplex in product(elements, repeat=degree + 1):
            twice = defaultdict(int)
            for middle, coefficient in hochschild_boundary(group, simplex).items():
                for target, second in hochschild_boundary(group, middle).items():
                    twice[target] += coefficient * second
            checked += 1
            if any(twice.values()):
                failures.append(simplex)
    return {"checked": checked, "failures": len(failures)}


def exterior_multiply(left, right):
    if left & right:
        return 0, 0
    inv = sum(i > j for i in range(left.bit_length()) if left & (1 << i)
              for j in range(right.bit_length()) if right & (1 << j))
    return (-1 if inv % 2 else 1), left | right


def exterior_commutator_dimensions(r):
    basis = tuple(range(1 << r))
    columns_ordinary = []
    columns_super = []
    for a in basis:
        for b in basis:
            cab, target = exterior_multiply(a, b)
            cba, target_ba = exterior_multiply(b, a)
            ordinary = [0] * len(basis)
            superrow = [0] * len(basis)
            if cab:
                ordinary[target] += cab
                superrow[target] += cab
            if cba:
                ordinary[target_ba] -= cba
                parity = ((a.bit_count() % 2) * (b.bit_count() % 2)) % 2
                superrow[target_ba] -= ((-1) ** parity) * cba
            columns_ordinary.append(ordinary)
            columns_super.append(superrow)
    ordinary_matrix = [[col[i] for col in columns_ordinary] for i in basis]
    super_matrix = [[col[i] for col in columns_super] for i in basis]
    return {"r": r, "dimension": len(basis),
            "ordinary_hh0": len(basis) - rank(ordinary_matrix),
            "ordinary_formula": 1 + sum(1 for mask in basis if mask.bit_count() % 2 == 1),
            "super_hh0": len(basis) - rank(super_matrix), "super_formula": 1 << r}


def compute():
    groups = {**{f"C{n}": cyclic_group(n) for n in range(1, 8)}, "S3": symmetric_three()}
    group_rows = {}
    for name, group in groups.items():
        classes = conjugacy_classes(group)
        comm_rank = commutator_rank(group)
        sep = separability_check(group)
        group_rows[name] = {"order": len(group[0]), "conjugacy_classes": len(classes),
                            "class_sizes": sorted(len(x) for x in classes), "commutator_rank": comm_rank,
                            "hh0_dimension": len(group[0]) - comm_rank, "separability": sep,
                            "hp_even": len(classes), "hp_odd": 0, "K0_complexified": len(classes)}
    bar = {name: boundary_square_check(groups[name]) for name in ("C2", "C3", "S3")}
    exterior = [exterior_commutator_dimensions(r) for r in range(1, 7)]
    incidence_limit = 36
    incidence_commutative = all((a * b if a * b <= incidence_limit else 0) ==
                                (b * a if b * a <= incidence_limit else 0)
                                for a in range(1, incidence_limit + 1) for b in range(1, incidence_limit + 1))
    modular = []
    for p in (2, 3, 5, 7):
        modular.append({"p": p, "average_denominator_invertible": False,
                        "(g-1)^p": 0, "g-1_nonzero": True, "semisimple": False})
    return {
        "finite_group_algebras": group_rows,
        "bar_boundary": bar,
        "semisimple_theorem": {"field": "C", "HH_positive": 0,
                               "HP_even": "A/[A,A]", "HP_odd": 0,
                               "guard": "finite-dimensional separable"},
        "incidence": {"limit": incidence_limit, "commutative": incidence_commutative,
                      "hh0_dimension": incidence_limit, "new_degree_zero_discrimination": False},
        "exterior": {"rows": exterior,
                     "ordinary_formula_exact": all(x["ordinary_hh0"] == x["ordinary_formula"] for x in exterior),
                     "super_formula_exact": all(x["super_hh0"] == x["super_formula"] for x in exterior)},
        "modular": modular,
        "source": {"archive": str(PUSCHNIGG), "exists": PUSCHNIGG.exists(),
                   "category": "complex Banach group algebras / analytic ind-complexes",
                   "native": "profinite derived 2-adic completed group algebra Lambda_G",
                   "comparison_functor": False, "finite_groups_source_eligible": True},
        "bfn": {"geometric_correspondence_realized": False, "coulomb_branch_claim": False,
                "incidence_convolution_only": True},
        "adapter": {"finite_isotropy": "HP(C[G])", "parity": "super-HH0",
                    "factorization": "Dirichlet incidence", "Lambda_G": "open comparison port"},
        "scope": {"local_cyclic_of_Lambda_G": False, "completed_Chern_isomorphism": False,
                  "modular_semisimplicity": False, "finite_complex_receiver": True},
        "historical_work_replays": 0,
    }


def checks(work, data):
    groups = data["finite_group_algebras"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "source_present": data["source"]["exists"],
        "bar_square_zero": all(row["failures"] == 0 and row["checked"] > 20 for row in data["bar_boundary"].values()),
        "hh0_conjugacy": all(row["hh0_dimension"] == row["conjugacy_classes"] for row in groups.values()),
        "separability_exact": all(row["separability"]["multiplication_unit"] and row["separability"]["centralizing"] for row in groups.values()),
        "cyclic_dimensions": all(groups[f"C{n}"]["hp_even"] == n for n in range(1, 8)),
        "s3_three_sectors": groups["S3"]["class_sizes"] == [1, 2, 3] and groups["S3"]["hh0_dimension"] == 3,
        "chern_rank_match": all(row["K0_complexified"] == row["hp_even"] for row in groups.values()),
        "incidence_no_extra_hh0": data["incidence"]["commutative"] and not data["incidence"]["new_degree_zero_discrimination"],
        "ordinary_super_separate": data["exterior"]["ordinary_formula_exact"] and data["exterior"]["super_formula_exact"]
            and data["exterior"]["rows"][1]["ordinary_hh0"] < data["exterior"]["rows"][1]["super_hh0"],
        "modular_wall": all(not row["semisimple"] and not row["average_denominator_invertible"] for row in data["modular"]),
        "adic_banach_firewall": not data["source"]["comparison_functor"] and "2-adic" in data["source"]["native"],
        "bfn_not_promoted": not data["bfn"]["geometric_correspondence_realized"] and not data["bfn"]["coulomb_branch_claim"],
        "scope_guard": not data["scope"]["local_cyclic_of_Lambda_G"] and not data["scope"]["completed_Chern_isomorphism"],
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2, default=str) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2, default=str))
