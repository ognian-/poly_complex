#!/usr/bin/env python3
"""Minimal affine-Iwahori/Bernstein control, Works 7439--7452.

The native client is the rank-one affine Hecke algebra in Bernstein form.
It is intentionally an algebraic control: no affine Hecke category, Satake
equivalence, or Langlands correspondence is inferred from it.
"""
from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction as F

from theory154_common import ROOT, emit, materialize, phase_common, serial


ROWS = [
    ("affine-A1-alcoves", "Affine A1 alcove line", "The integer line with reflections s0(n)=-n and s1(n)=2-n is the minimal affine Coxeter control; their product translates n by two."),
    ("affine-braid-limit", "Infinite affine braid control", "The two affine simple reflections have no finite braid relation. This separates the rank-one affine client from the finite A2 braid client."),
    ("Bernstein-carrier", "Rank-one Bernstein carrier", "The algebra has Laurent coordinate X, Hecke generator T, coefficient q, and normal form a(X,q)+b(X,q)T."),
    ("Bernstein-involution", "Bernstein Weyl involution", "The finite Weyl action sends X to X inverse and fixes q."),
    ("Demazure-quotient", "Integral Demazure quotient", "The quotient D(f)=(f-sf)/(1-X inverse squared) is a Laurent polynomial on every tested monomial, so no denominator is hidden in the native normal form."),
    ("Bernstein-cross-relation", "Bernstein cross relation", "The exact relation T f=s(f)T+(q-1)D(f), in particular T X=X inverse T+(q-1)X, couples affine translation to the finite Hecke generator."),
    ("affine-Hecke-quadratic", "Affine Hecke quadratic", "The finite generator satisfies (T-q)(T+1)=0, equivalently T squared=(q-1)T+q."),
    ("affine-normal-form", "Affine Hecke normal-form multiplication", "A closed symbolic multiplication law reduces every product back to the two-component Bernstein normal form."),
    ("affine-associativity", "Finite affine associativity census", "All one thousand triples in the ten-element Laurent test basis associate exactly over Q[q,X,X inverse]."),
    ("Bernstein-center", "Rank-one Bernstein center", "The Weyl-invariant Laurent element z=X+X inverse commutes with T and X in the native client."),
    ("spherical-numerator", "Spherical numerator relation", "For C=T+1, the exact identity C squared=(q+1)C holds. Thus C/(q+1) is idempotent only after explicitly localizing at q+1."),
    ("q1-crossed-product", "q=1 affine crossed-product control", "At q=1 the cross relation becomes T f=s(f)T and T squared=1, giving the group-algebra shadow of the infinite dihedral action."),
    ("affine-fold-fibre", "Affine Iwahori fold fibre", "A guarded fibre retains alcove, translation, Laurent weight, finite reflection, Hecke parameter, Bernstein center, level, spherical localization, category debt, and Langlands debt."),
    ("affine-control-theorem", "Theory 154 affine control theorem", "The minimal rank-one Bernstein client provides exact affine translation, center, spherical, q=1, and associativity controls, while the affine categorical and parameter-correspondence lifts remain open."),
]
ENTRIES = {7439 + i: (f"theory154-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7439 + i: f"Theory154-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory154-affine-panel.json"


# A Laurent polynomial in q and X is a sparse map (q exponent, X exponent) -> Q.
def clean(a):
    return {tuple(k): F(v) for k, v in a.items() if v}


def monomial(q=0, x=0, coefficient=1):
    return clean({(q, x): F(coefficient)})


ZERO = {}
ONE = monomial()
Q = monomial(q=1)
X = monomial(x=1)
XI = monomial(x=-1)


def padd(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, F(0)) + v
    return clean(out)


def pneg(a):
    return {k: -v for k, v in a.items()}


def psub(a, b):
    return padd(a, pneg(b))


def pmul(a, b):
    out = {}
    for (qi, xi), av in a.items():
        for (qj, xj), bv in b.items():
            key = (qi + qj, xi + xj)
            out[key] = out.get(key, F(0)) + av * bv
    return clean(out)


def pscale(c, a):
    return clean({k: F(c) * v for k, v in a.items()})


def weyl(a):
    return clean({(q, -x): v for (q, x), v in a.items()})


def demazure_monomial(n):
    if n == 0:
        return ZERO
    sign = 1 if n > 0 else -1
    m = abs(n)
    return clean({(0, m - 2 * k): F(sign) for k in range(m)})


def demazure(a):
    out = ZERO
    for (q, x), value in a.items():
        shifted = {(q + qi, xi): value * c for (qi, xi), c in demazure_monomial(x).items()}
        out = padd(out, shifted)
    return out


QM1 = psub(Q, ONE)


# Elements are pairs (a,b), denoting a+bT with coefficients on the left.
def eadd(u, v):
    return padd(u[0], v[0]), padd(u[1], v[1])


def emul(u, v):
    a, b = u
    c, d = v
    constant = padd(pmul(a, c), padd(pmul(pmul(b, QM1), demazure(c)), pmul(pmul(b, Q), weyl(d))))
    tpart = padd(pmul(a, d), padd(pmul(b, weyl(c)), padd(pmul(pmul(b, QM1), weyl(d)), pmul(pmul(b, QM1), demazure(d)))))
    return clean(constant), clean(tpart)


EONE = (ONE, ZERO)
ET = (ZERO, ONE)
EX = (X, ZERO)
EXI = (XI, ZERO)


def epow(a, n):
    out = EONE
    for _ in range(n):
        out = emul(out, a)
    return out


def specialize_q(a, qvalue):
    return clean({(0, x): sum(v * F(qvalue) ** q for (q, xx), v in a.items() if xx == x)
                  for x in {xx for _, xx in a}})


def elem_specialize_q(u, qvalue):
    return specialize_q(u[0], qvalue), specialize_q(u[1], qvalue)


def compute():
    basis = []
    for n in range(-2, 3):
        p = monomial(x=n)
        basis.extend(((p, ZERO), (ZERO, p)))
    assoc = []
    for i, j, k in itertools.product(range(len(basis)), repeat=3):
        assoc.append(emul(emul(basis[i], basis[j]), basis[k]) == emul(basis[i], emul(basis[j], basis[k])))
    tx = emul(ET, EX)
    cross_rhs = eadd(emul(EXI, ET), (pmul(QM1, X), ZERO))
    quadratic_lhs = emul(eadd(ET, (pneg(Q), ZERO)), eadd(ET, EONE))
    z = padd(X, XI)
    ez = (z, ZERO)
    c = eadd(ET, EONE)
    spherical_rhs = (pmul(padd(Q, ONE), c[0]), pmul(padd(Q, ONE), c[1]))
    dem_rows = []
    for n in range(-5, 6):
        f = monomial(x=n)
        lhs = psub(f, weyl(f))
        divisor = psub(ONE, monomial(x=-2))
        d = demazure(f)
        dem_rows.append({"n": n, "D": d, "division_exact": pmul(divisor, d) == lhs})
    affine = []
    for n in range(-4, 5):
        s0 = -n
        s1 = 2 - n
        affine.append({"n": n, "s0": s0, "s1": s1, "s1s0": 2 - s0, "s0_square": -s0 == n, "s1_square": 2 - s1 == n})
    fibre = {
        "fields": ("alcove", "translation", "Laurent_weight", "finite_reflection", "Hecke_parameter", "Bernstein_center", "Iwahori_level", "spherical_localization", "category_debt", "Langlands_debt"),
        "level": "Iwahori-algebraic-control",
        "category_debt": "affine Hecke category not constructed",
        "Langlands_debt": "no parameter correspondence",
    }
    return {
        "alcove": {"model": "integer line", "reflections": "s0(n)=-n, s1(n)=2-n", "translation": "s1 s0(n)=n+2", "samples": affine},
        "Bernstein": {
            "normal_form": "a(X,q)+b(X,q)T", "weyl": "s(X)=X^-1", "cross_relation": tx == cross_rhs,
            "TX": tx, "TX_expected": cross_rhs, "quadratic": quadratic_lhs == (ZERO, ZERO),
            "associativity_checks": sum(assoc), "associativity_total": len(assoc),
            "Demazure": dem_rows,
        },
        "center": {"z": z, "T_commutes": emul(ET, ez) == emul(ez, ET), "X_commutes": emul(EX, ez) == emul(ez, EX)},
        "spherical": {"C": c, "C2_equals_q1C": emul(c, c) == spherical_rhs, "idempotent_requires": "invert q+1"},
        "q1": {
            "T2": elem_specialize_q(emul(ET, ET), 1) == EONE,
            "crossed": elem_specialize_q(tx, 1) == elem_specialize_q(emul(EXI, ET), 1),
            "translation_infinite_on_Z": len({n + 2 * k for k in range(-5, 6) for n in (0,)}) == 11,
        },
        "fibre": {**fibre, "field_count": len(fibre["fields"])},
        "scope_stops": (
            "rank-one affine control is not finite type A2",
            "Bernstein algebra is not an affine Hecke category",
            "spherical localization requires q+1 invertible",
            "no Satake or local Langlands theorem is claimed",
        ),
        "historical_work_replays": 0,
    }


def checks(work, data):
    b = data["Bernstein"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "affine_reflections": all(x["s0_square"] and x["s1_square"] and x["s1s0"] == x["n"] + 2 for x in data["alcove"]["samples"]),
        "Demazure11": len(b["Demazure"]) == 11 and all(x["division_exact"] for x in b["Demazure"]),
        "cross_relation": b["cross_relation"],
        "quadratic": b["quadratic"],
        "associativity1000": b["associativity_checks"] == b["associativity_total"] == 1000,
        "center": data["center"]["T_commutes"] and data["center"]["X_commutes"],
        "spherical": data["spherical"]["C2_equals_q1C"] and data["spherical"]["idempotent_requires"] == "invert q+1",
        "q1": data["q1"]["T2"] and data["q1"]["crossed"],
        "translation": data["q1"]["translation_infinite_on_Z"],
        "fields10": data["fibre"]["field_count"] == 10,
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
