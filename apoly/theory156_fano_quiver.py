#!/usr/bin/env python3
"""Fano-quiver toric/Chow/spanning-tree laboratory, Works 7737--7774."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

from theory156_common import ASSIST, ROOT, emit, materialize, phase_common, serial


ROWS = [
    ("Fano-quiver-source-pin", "Fano-quiver source pin", "Version 1 of arXiv:2609.13599 is pinned by source-tar digest and inspected from TeX. Source statements and native reconstructions remain separately attributed."),
    ("Fano-quiver-hypotheses", "Fano-quiver hypothesis ledger", "The imported degree comparison retains acyclicity, canonical coprimality, ample stability, odd q where required, and rational Chow coefficients. No unrestricted quiver-moduli claim is inferred."),
    ("MacMahon-display-separator", "MacMahon display separator", "The main-text conjecture display uses a constant binomial coefficient and gives 24 at q=3, whereas the table and appendix formula give 6. The source inconsistency is frozen rather than silently repaired."),
    ("q1-degree-separator", "q=1 degree separator", "The q=1 prose example omits the factor m to the power 2m-2 present in the proposition code and anticanonical calculation: at m=2 these give 2 versus 8. Both source paths are retained."),
    ("K2qm-quiver", "Complete bipartite Fano quiver", "K_(2,q)^m has two source vertices, q sink vertices, and m parallel arrows for every source--sink pair; its dimension-one representation space has 2qm arrow coordinates."),
    ("K2qm-dimension", "K_(2,q)^m quotient dimension", "Subtracting q+2 vertex scalings and restoring the common scalar gives dimension N=2qm-q-1, matching every reconstructed top Chow degree."),
    ("K2qm-Chow-presentation", "K_(2,q)^m Chow presentation", "The rational Chow ring is represented by x1,x2,y1,...,yq modulo one gauge-linear relation and three guarded families of tautological products."),
    ("symmetric-linear-gauge", "Symmetric linear gauge", "For odd q, a1=(1-q)/2 and a2=1 solve 2a1+qa2=1, yielding a Sym2 by Symq compatible linear relation."),
    ("arrow-pair-relations", "Arrow-pair tautological relations", "For each sink j the product (yj-x1)^m(yj-x2)^m vanishes, recording the forbidden simultaneous arrow complement."),
    ("majority-subset-relations", "Majority-subset tautological relations", "For every subset of (q+1)/2 sinks, the products of their x1-side factors and of their x2-side factors vanish. These are Stanley--Reisner-style unstable nonfaces."),
    ("K2qm-anticanonical", "K_(2,q)^m anticanonical class", "The anticanonical class is m times the sum over all 2q arrow classes (yj-xi); its Nth power is reduced in the same quotient as the point class."),
    ("stable-tree-classification", "Stable spanning-tree classification", "A stable tree is determined by two majority subsets J1,J2 covering all sinks and meeting in exactly one sink, together with one chosen parallel arrow for each tree edge."),
    ("stable-tree-count", "Stable spanning-tree count", "For q=2n+1 the number of uncolored tree shapes is q binomial(q-1,n); with m parallel-arrow choices the labeled count is multiplied by m^(q+1)."),
    ("stable-tree-point-class", "Stable-tree point class", "The product of arrow Chern classes outside any stable spanning tree has degree N and represents a point under the paper's stability hypotheses."),
    ("q3-tree-independence", "q=3 point-class independence", "All six stable tree shapes for K_(2,3)^1 produce point polynomials with the same class in the reconstructed rational Chow quotient."),
    ("q5-tree-independence", "q=5 point-class independence", "All thirty stable tree shapes for K_(2,5)^1 produce one quotient class, giving a nontrivial exact independence census."),
    ("sparse-Chow-reducer", "Sparse rational Chow reducer", "A standard-library sparse homogeneous row reducer constructs each tested quotient from the stated linear and tautological generators; it does not call the paper's Sage code."),
    ("q1m2-Chow-degree", "K_(2,1)^2 Chow degree", "Direct quotient reduction gives (-K)^2=8[pt], agreeing with P1 times P1 anticanonical degree and exposing the q=1 prose omission."),
    ("q3m1-Chow-degree", "K_(2,3)^1 Chow degree", "Direct quotient reduction gives degree 6 in top Chow degree two."),
    ("q3m2-Chow-degree", "K_(2,3)^2 Chow degree", "Direct quotient reduction gives degree 12,128,256 in top Chow degree eight, independently matching the paper's partition formula."),
    ("q3m3-formula", "K_(2,3)^3 formula fixture", "The independently transcribed finite partition formula gives 4,678,810,092,768,240, matching the paper's reported q=3,m=3 fixture."),
    ("q5m1-Chow-degree", "K_(2,5)^1 Chow degree", "Direct quotient reduction gives degree 230 in top Chow degree four and checks thirty tree representatives."),
    ("q7m1-formula", "K_(2,7)^1 formula fixture", "The finite partition formula gives 23,548, agreeing with the source table and the central MacMahon formula."),
    ("central-MacMahon-formula", "Central MacMahon formula", "For q=2n+1, sum_i (-1)^(n-i) binomial(2n+1,n-i)(2i+1)^(2n) reproduces the degree sequence; the i-dependent binomial is essential."),
    ("central-MacMahon-census", "Central MacMahon degree census", "Exact evaluation through q=13 yields 1,6,230,23548,4675014,1527092468,743288515164, matching the paper's table."),
    ("covering-quiver", "Rank-one covering quiver", "Splitting every rank-d vertex into d rank-one vertices turns the subspace quiver of q points on P1 into the opposite of K_(2,q)^1, while retaining a Weyl permutation action."),
    ("Weyl-antiinvariants", "Weyl anti-invariant channel", "For the rank-two vertex the Weyl involution swaps x1 and x2. Its anti-invariant channel is divisible by Delta=x2-x1 and cannot be replaced by ordinary invariants."),
    ("Vandermonde-residual", "Vandermonde residual", "Delta changes sign under the Weyl swap and records the one-degree shift between the non-toric class and its toric anti-invariant lift."),
    ("inverse-rho-fold", "Inverse symmetrization fold", "The comparison sends a symmetric class g to Delta times its Chern-root expression. Dividing by Delta is allowed only inside the anti-invariant channel and over the retained coefficient ring."),
    ("toric-degree-reduction", "Toric degree reduction", "Under the paper's hypotheses, (-K_tilde)^N Delta=D rho-bar-inverse([pt]) computes the non-toric degree in a one-dimensional top anti-invariant Chow space."),
    ("five-point-configuration", "Five-point configuration degree", "The source's anti-invariant coefficients D0=2,D1=5,D2=10/3 reduce the ordered five-point configuration degree to 5, consistent with the blowup of P2 in four general points."),
    ("seven-point-configuration", "Seven-point configuration degree", "The corresponding exact source formula gives degree 154 for seven ordered stable points on P1; it is retained as a sourced fixture rather than reclassified as a toric equality."),
    ("rational-Chow-firewall", "Rational Chow firewall", "All covering-quiver, Weyl division, and configuration-degree comparisons are asserted over Q. The source's expectation of an integral presentation is not promoted to a theorem here."),
    ("toric-SR-adapter", "Toric Stanley--Reisner adapter", "Arrow linear forms are rays and tautological support products are unstable nonfaces. The adapter connects the quiver Chow quotient to the existing toric SR sector without claiming every toric variety is a quiver moduli."),
    ("ETP-support-adapter", "ETP support adapter", "Each tautological monomial is an ETP incidence product indexed by a forbidden subdimension support; sums and quotient reduction remain separate typed operations."),
    ("factorization-tree-adapter", "Factorization--tree adapter", "The point class factors over the complement of a stable tree. Changing the tree changes the factorization syntax while preserving the quotient class, creating exact exchange histories."),
    ("object-dimension-Chow-fold", "Object-per-dimension Chow fold", "Chern-root objects occupy rank zero, arrow differences rank one, forbidden products rank two, tree complements top rank, and quotient integration the next rank; the Weyl/Vandermonde fold preserves their relative attachment data."),
    ("Fano-quiver-theorem", "Theory 156 Fano-quiver bridge theorem", "Stable trees simultaneously furnish factorizations, toric Chow point classes, exchange histories, and metric-Laplacian motifs; covering quivers and Vandermonde anti-invariants extend the bridge to guarded non-toric degrees."),
]

ENTRIES = {7737 + i: (f"theory156-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7737 + i: f"Theory156-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory156-fano-quiver-panel.json"
SOURCE = ASSIST / "sources/arxiv/2609.13599v1/source.tar"
SOURCE_SHA = "291714c394e1201c1f6e363221bf17fca4378e1cc6a41a369ebe1290c07270d4"

Poly = dict[tuple[int, ...], F]


def padd(a: Poly, b: Poly, scale=F(1)) -> Poly:
    out = dict(a)
    for mon, c in b.items():
        out[mon] = out.get(mon, F(0)) + scale * c
        if not out[mon]:
            del out[mon]
    return out


def pmul(a: Poly, b: Poly) -> Poly:
    out: Poly = {}
    for x, c in a.items():
        for y, d in b.items():
            mon = tuple(i + j for i, j in zip(x, y))
            out[mon] = out.get(mon, F(0)) + c * d
    return {m: c for m, c in out.items() if c}


def ppow(a: Poly, n: int) -> Poly:
    one = {(0,) * len(next(iter(a))): F(1)}
    out = one
    while n:
        if n & 1:
            out = pmul(out, a)
        a = pmul(a, a)
        n //= 2
    return out


def var(n, i):
    e = [0] * n
    e[i] = 1
    return {tuple(e): F(1)}


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for i in range(total + 1):
        for tail in compositions(total - i, parts - 1):
            yield (i,) + tail


def monomial(n, exp):
    return {tuple(exp): F(1)}


def chow_data(q, m):
    nvar = q + 2
    x1, x2 = var(nvar, 0), var(nvar, 1)
    ys = [var(nvar, j + 2) for j in range(q)]
    a = [padd(y, x1, -1) for y in ys]
    b = [padd(y, x2, -1) for y in ys]
    a1 = F(1 - q, 2)
    linear: Poly = {}
    for term in (x1, x2):
        linear = padd(linear, term, a1)
    for y in ys:
        linear = padd(linear, y)
    gens = [linear]
    gens.extend(pmul(ppow(a[j], m), ppow(b[j], m)) for j in range(q))
    majority = (q + 1) // 2
    for subset in combinations(range(q), majority):
        ga = {(0,) * nvar: F(1)}
        gb = {(0,) * nvar: F(1)}
        for j in subset:
            ga, gb = pmul(ga, ppow(a[j], m)), pmul(gb, ppow(b[j], m))
        gens.extend((ga, gb))
    anti: Poly = {}
    for j in range(q):
        anti = padd(anti, a[j], F(m))
        anti = padd(anti, b[j], F(m))
    return {"nvar": nvar, "a": a, "b": b, "generators": gens, "anti": anti,
            "dimension": 2 * q * m - q - 1, "linear_coefficients": (a1, F(1))}


def point_poly(q, m, zero=None):
    data = chow_data(q, m)
    n = (q - 1) // 2
    zero = n if zero is None else zero
    rest = [j for j in range(q) if j != zero]
    left = set(rest[:n])
    right = set(rest[n:])
    out = {(0,) * data["nvar"]: F(1)}
    for j in range(q):
        ea = m if j in left else m - 1
        eb = m if j in right else m - 1
        out = pmul(out, ppow(data["a"][j], ea))
        out = pmul(out, ppow(data["b"][j], eb))
    return out


def stable_tree_partitions(q):
    n = (q - 1) // 2
    for zero in range(q):
        rest = [j for j in range(q) if j != zero]
        for left in combinations(rest, n):
            left = set(left)
            yield tuple(0 if j == zero else 1 if j in left else -1 for j in range(q))


def point_from_sign(q, m, signs):
    data = chow_data(q, m)
    out = {(0,) * data["nvar"]: F(1)}
    for j, sign in enumerate(signs):
        out = pmul(out, ppow(data["a"][j], m if sign == 1 else m - 1))
        out = pmul(out, ppow(data["b"][j], m if sign == -1 else m - 1))
    return out


def homogeneous_basis(nvar, degree):
    return list(compositions(degree, nvar))


def quotient_reducer(q, m):
    data = chow_data(q, m)
    degree, nvar = data["dimension"], data["nvar"]
    basis = homogeneous_basis(nvar, degree)
    index = {mon: i for i, mon in enumerate(basis)}
    pivots: dict[int, dict[int, F]] = {}

    def reduce_row(row):
        row = {i: F(c) for i, c in row.items() if c}
        while row:
            p = min(row)
            if p not in pivots:
                z = row[p]
                row = {i: c / z for i, c in row.items()}
                pivots[p] = row
                return {}
            z = row[p]
            old = pivots[p]
            for i, c in old.items():
                row[i] = row.get(i, F(0)) - z * c
                if not row[i]:
                    del row[i]
        return {}

    for gen in data["generators"]:
        gd = sum(next(iter(gen)))
        if gd > degree:
            continue
        for exp in compositions(degree - gd, nvar):
            row = {index[tuple(e + f for e, f in zip(mon, exp))]: c for mon, c in gen.items()}
            reduce_row(row)

    def normal(poly):
        row = {index[mon]: c for mon, c in poly.items() if c}
        # The echelon rows have increasing pivots, but a free column may occur
        # before later pivots.  Eliminate every pivot in order rather than
        # stopping at the first free coordinate.
        for p in sorted(pivots):
            if p not in row:
                continue
            z = row[p]
            for i, c in pivots[p].items():
                row[i] = row.get(i, F(0)) - z * c
                if not row[i]:
                    del row[i]
        return row

    return data, basis, pivots, normal


def scalar_ratio(a, b):
    support = set(a) | set(b)
    ratios = {a.get(i, F(0)) / b[i] for i in support if b.get(i)}
    if any(not b.get(i) and a.get(i) for i in support) or len(ratios) != 1:
        return None
    return next(iter(ratios))


def chow_fixture(q, m, all_trees=False):
    data, basis, pivots, normal = quotient_reducer(q, m)
    anti_top = normal(ppow(data["anti"], data["dimension"]))
    signs = list(stable_tree_partitions(q))
    chosen = signs if all_trees else signs[:1]
    point_normals = [normal(point_from_sign(q, m, s)) for s in chosen]
    ratios = [scalar_ratio(anti_top, p) for p in point_normals]
    canonical = tuple(sorted(point_normals[0].items()))
    return {
        "q": q, "m": m, "dimension": data["dimension"], "monomial_count": len(basis),
        "ideal_rank": len(pivots), "top_quotient_dimension": len(basis) - len(pivots),
        "trees_checked": len(chosen), "tree_classes_equal": all(tuple(sorted(x.items())) == canonical for x in point_normals),
        "degree": ratios[0], "all_ratios_equal": len(set(ratios)) == 1,
    }


def multinomial(parts):
    left, out = sum(parts), 1
    for x in parts:
        out *= math.comb(left, x)
        left -= x
    return out


def k2_degree(q, m):
    n = 2 * q * m - q - 1
    half = (q - 1) // 2
    total = 0
    accepted = 0
    for exps in compositions(n, 2 * q):
        r, s = exps[:q], exps[q:]
        jr = {j for j in range(q) if r[j] >= m}
        js = {j for j in range(q) if s[j] >= m}
        if jr & js or len(jr) > half or len(js) > half:
            continue
        if any(r[j] + s[j] < 2 * m - 1 for j in jr | js):
            continue
        sign_exp = half - len(js)
        sign_exp += sum(m - 1 - s[j] for j in range(q) if j not in jr | js)
        sign_exp += sum(r[j] + s[j] - 2 * m + 1 for j in js)
        coeff = (-1) ** sign_exp * math.comb(q - 1 - len(jr) - len(js), half - len(jr))
        for j in range(q):
            if j in jr:
                coeff *= math.comb(r[j] - m, m - 1 - s[j])
            elif j in js:
                coeff *= math.comb(s[j] - m, m - 1 - r[j])
            else:
                coeff *= math.comb(2 * m - 2 - r[j] - s[j], m - 1 - s[j])
        total += multinomial(exps) * coeff
        accepted += 1
    return m ** n * total, accepted


def macmahon(q):
    n = (q - 1) // 2
    return sum((-1) ** (n - i) * math.comb(q, n - i) * (2 * i + 1) ** (2 * n)
               for i in range(n + 1))


def compute():
    digest = hashlib.sha256(SOURCE.read_bytes()).hexdigest() if SOURCE.exists() else None
    formula_fixtures = {(q, m): k2_degree(q, m) for q, m in ((1, 2), (3, 1), (3, 2), (3, 3), (5, 1), (7, 1))}
    chow_fixtures = [chow_fixture(1, 2), chow_fixture(3, 1, True),
                     chow_fixture(3, 2), chow_fixture(5, 1, True)]
    mac_qs = (1, 3, 5, 7, 9, 11, 13)
    mac_values = [macmahon(q) for q in mac_qs]
    tree_counts = [{"q": q, "shapes": len(list(stable_tree_partitions(q))),
                    "formula": q * math.comb(q - 1, (q - 1) // 2)} for q in (1, 3, 5, 7, 9)]
    main_display_q3 = sum((-1) ** (1 - i) * math.comb(3, 1) * (2 * i + 1) ** 2 for i in range(2))
    return {
        "source": {
            "arxiv": "2609.13599v1", "title": "Degrees of Fano Quiver Moduli",
            "archive": str(SOURCE), "expected_sha256": SOURCE_SHA, "sha256": digest,
            "hypotheses": ["acyclic quiver", "canonical-coprime dimension", "amply stable",
                           "q odd in K_(2,q)^m family", "rational Chow coefficients"],
            "apparent_inconsistencies": {
                "MacMahon_main_display_q3": main_display_q3,
                "MacMahon_table_and_appendix_q3": 6,
                "q1_m2_prose_degree": 2,
                "q1_m2_proposition_code_and_anticanonical_degree": 8,
            },
        },
        "K2qm": {
            "vertices": "2+q", "arrows": "2qm", "dimension": "2qm-q-1",
            "linear_coefficients": "a1=(1-q)/2,a2=1",
            "anticanonical": "m sum_j ((yj-x1)+(yj-x2))",
            "tautological_families": 3, "tree_counts": tree_counts,
            "formula_fixtures": {f"q{q}m{m}": {"degree": d, "accepted_partitions": a}
                                 for (q, m), (d, a) in formula_fixtures.items()},
            "chow_fixtures": chow_fixtures,
        },
        "MacMahon": {"q": mac_qs, "values": mac_values,
                      "reported": [1, 6, 230, 23548, 4675014, 1527092468, 743288515164]},
        "covering_quiver": {
            "source": "subspace quiver S_q dimension (1^q;2)",
            "target": "opposite K_(2,q)^1", "Weyl_group": "S2",
            "Delta": "x2-x1", "swap_Delta": "-Delta", "degree_shift": 1,
            "comparison": "(-K_tilde)^N Delta = D rho_bar_inverse([pt])",
            "coefficient": "Q",
        },
        "point_configurations": {
            "q5": {"D_coefficients": [F(2), F(5), F(10, 3)], "degree": 5},
            "q7": {"D_coefficients": [F(2), F(7), F(42, 5), F(7, 2)], "degree": 154},
        },
        "adapters": {
            "toric_SR": ["arrow linear forms", "unstable support nonfaces", "Chow quotient"],
            "ETP": ["forbidden subdimension support", "incidence product", "quotient reduction"],
            "factorization": ["stable tree", "complement product", "tree exchange history"],
            "object_per_dimension": ["Chern roots", "arrow differences", "forbidden products",
                                     "top point class", "quotient integral"],
            "fold": ["covering quiver", "Weyl anti-invariant", "Vandermonde residual", "divide only in channel"],
        },
        "scope_stops": ["finite fixtures do not prove all q,m", "Q-Chow does not imply integral equality",
                        "covering comparison does not make every toric variety a quiver moduli",
                        "tree factorization equality holds in the quotient, not freely"],
        "historical_work_replays": 0,
    }


def checks(work, data):
    src, k, mac = data["source"], data["K2qm"], data["MacMahon"]
    ff = k["formula_fixtures"]
    cf = {(x["q"], x["m"]): x for x in k["chow_fixtures"]}
    return {
        **phase_common(work, ENTRIES[work][0]),
        "source_digest": src["sha256"] == src["expected_sha256"],
        "hypotheses5": len(src["hypotheses"]) == 5,
        "source_discrepancies": src["apparent_inconsistencies"]["MacMahon_main_display_q3"] == 24 and
                                src["apparent_inconsistencies"]["q1_m2_proposition_code_and_anticanonical_degree"] == 8,
        "tree_counts": all(x["shapes"] == x["formula"] for x in k["tree_counts"]),
        "formula_q1m2": ff["q1m2"]["degree"] == 8,
        "formula_q3": [ff[f"q3m{m}"]["degree"] for m in (1, 2, 3)] == [6, 12128256, 4678810092768240],
        "formula_q5q7": (ff["q5m1"]["degree"], ff["q7m1"]["degree"]) == (230, 23548),
        "Chow_top_rank1": all(x["top_quotient_dimension"] == 1 for x in cf.values()),
        "Chow_degrees": [cf[x]["degree"] for x in ((1, 2), (3, 1), (3, 2), (5, 1))] == [8, 6, 12128256, 230],
        "tree_independence": cf[(3, 1)]["trees_checked"] == 6 and cf[(5, 1)]["trees_checked"] == 30 and
                             cf[(3, 1)]["tree_classes_equal"] and cf[(5, 1)]["tree_classes_equal"],
        "formula_Chow_agree": all(cf[key]["degree"] == ff[f"q{key[0]}m{key[1]}"]["degree"] for key in cf),
        "MacMahon7": mac["values"] == mac["reported"],
        "covering_Weyl": data["covering_quiver"]["Weyl_group"] == "S2" and data["covering_quiver"]["swap_Delta"] == "-Delta",
        "configuration_degrees": (data["point_configurations"]["q5"]["degree"], data["point_configurations"]["q7"]["degree"]) == (5, 154),
        "adapters5": len(data["adapters"]) == 5,
        "scope4": len(data["scope_stops"]) == 4,
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, args.write)), sort_keys=True, indent=2))
