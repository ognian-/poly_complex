"""Exact arity-five transfer and shared-face gluing on ordered Q-cochains.

Only intervals/triangles, no polynomial truncation, no automatic promotion.
The frozen Theory290 contraction is reused as a necessary proof input.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import json

from theory290_coherence import (
    Cochain, Form, cochain_basis, dupont, integration, parity_sign,
    rational, simplex_cochain_pullback, simplices, whitney,
)
from theory291_coherence import Complex, GlobalCochain, glue, global_basis, shuffles, zero


def form_key(a):
    return a.n, a.degree, tuple(sorted(a.terms.items()))


@lru_cache(None)
def homotopy(key):
    n, degree, terms = key
    if not terms:
        return Form(n, degree-1, {})
    return dupont(Form(n, degree, dict(terms)))


@lru_cache(None)
def integrate(key):
    n, degree, terms = key
    if not terms or degree < 0 or degree > n:
        return zero(n, degree)
    return integration(Form(n, degree, dict(terms)))


@lru_cache(None)
def basis(n):
    return tuple(cochain_basis(n))


@lru_cache(None)
def lift(n, indexes):
    if len(indexes) == 1:
        return whitney(basis(n)[indexes[0]])
    degree = sum(basis(n)[i].degree for i in indexes)-len(indexes)+1
    if degree < 0 or degree >= n:
        return Form(n, degree, {})
    return homotopy(form_key(vertex(n, indexes)))


@lru_cache(None)
def vertex(n, indexes):
    degree = sum(basis(n)[i].degree for i in indexes)-len(indexes)+2
    out = Form(n, degree, {})
    if degree < 0 or degree > n:
        return out
    for k in range(1, len(indexes)):
        left, right = lift(n, indexes[:k]), lift(n, indexes[k:])
        if left.terms and right.terms:
            out = out+(left*right).scale(parity_sign(left.degree))
    return out


@lru_cache(None)
def basis_b(n, indexes):
    if not 1 <= len(indexes) <= 5:
        raise ValueError("arity 1..5 required")
    if len(indexes) == 1:
        return -basis(n)[indexes[0]].d()
    degree = sum(basis(n)[i].degree for i in indexes)-len(indexes)+2
    if degree < 0 or degree > n:
        return zero(n, degree)
    return integrate(form_key(vertex(n, indexes)))


def components(a):
    offset = sum(len(simplices(a.n, d)) for d in range(max(0, a.degree)))
    return tuple((offset+j, q) for j, q in enumerate(a.values) if q)


def b(*args):
    if not 1 <= len(args) <= 5 or len({a.n for a in args}) != 1:
        raise ValueError("one interval/triangle receiver and arity 1..5 required")
    n = args[0].n
    degree = sum(a.degree for a in args)-len(args)+2
    out = zero(n, degree)
    if any(a.is_zero() for a in args) or not 0 <= degree <= n:
        return out
    for choices in product(*(components(a) for a in args)):
        coefficient = Q(1)
        for _, q in choices:
            coefficient *= q
        out = out+basis_b(n, tuple(i for i, _ in choices)).scale(coefficient)
    return out


def coderivation_residual(args, omit_b5=False):
    out = zero(args[0].n, sum(a.degree for a in args)-len(args)+3)
    for k in range(1, len(args)+1):
        for j in range(len(args)-k+1):
            outer = len(args)-k+1
            if omit_b5 and (k == 5 or outer == 5):
                continue
            middle = b(*args[j:j+k])
            sign = parity_sign(sum(a.degree-1 for a in args[:j]))
            out = out+b(*(args[:j]+(middle,)+args[j+k:])).scale(sign)
    return out


def shuffle_residual(args, p):
    out = zero(args[0].n, sum(a.degree for a in args)-len(args)+2)
    for order in shuffles(len(args), p):
        sign = parity_sign(sum((args[order[i]].degree-1)*(args[order[j]].degree-1)
                               for i in range(len(args)) for j in range(i+1, len(args))
                               if order[i] > order[j]))
        out = out+b(*(args[i] for i in order)).scale(sign)
    return out


def global_b(*args):
    if not args or len({a.complex for a in args}) != 1:
        raise ValueError("one named ordered simplicial complex required")
    k = args[0].complex
    return glue(k, tuple(b(*(a.restrict(f) for a in args)) for f in k.facets))


def parse_inputs(value, arity):
    if not isinstance(value, dict) or set(value) != {"dimension", "inputs"}:
        raise ValueError("exact dimension/inputs fields required")
    n, rows = value["dimension"], value["inputs"]
    if type(n) is not int or n not in (1, 2):
        raise ValueError("literal interval or triangle required")
    if not isinstance(rows, list) or len(rows) != arity:
        raise ValueError("exactly %d homogeneous cochains required" % arity)
    args = []
    for row in rows:
        if (not isinstance(row, dict) or set(row) != {"degree", "values"}
                or type(row["degree"]) is not int or not 0 <= row["degree"] <= n
                or not isinstance(row["values"], list)):
            raise ValueError("literal homogeneous degree/values required")
        vals = tuple(rational(x) for x in row["values"])
        if any(abs(q.numerator) > 10**6 or q.denominator > 10**6 for q in vals):
            raise ValueError("numerator and denominator bound is 10^6")
        args.append(Cochain(n, row["degree"], vals))
    return tuple(args)


def service(value):
    args = parse_inputs(value, 5)
    value = b(*args)
    residual = coderivation_residual(args)
    shuffles_zero = [shuffle_residual(args, p).is_zero() for p in range(1, 5)]
    if not residual.is_zero() or not all(shuffles_zero):
        raise AssertionError("exact arity-five checker rejected construction")
    return {"schema": "Theory292ArityFiveCertificate-v1", "dimension": value.n,
            "coefficient": "Q", "ordinary_output_degree": value.degree,
            "b5_values": list(map(str, value.values)), "coderivation_residual_zero": True,
            "shifted_shuffle_residuals_zero": shuffles_zero, "arity_bound": 5,
            "automatic_promotions": 0, "native_binding": "supplied literal simplex cochains only"}


def build_report():
    if not __debug__:
        raise RuntimeError("audit requires assertions")
    report = {"schema": "Theory292Coherence-v1", "automatic_promotions": 0,
              "coefficient": "Q", "arity_bound": 5, "polynomial_truncation": False,
              "shift": "|sa|=|a|-1; b1=-d; tree vertex T(A,B)=(-1)^|A| A wedge B",
              "local": {}, "gluing": {}}
    for n in (1, 2):
        nonzero, denominators, witness, hostile = 0, set(), None, None
        for indexes in product(range(len(basis(n))), repeat=5):
            args = tuple(basis(n)[i] for i in indexes)
            value = basis_b(n, indexes)
            assert coderivation_residual(args).is_zero(), (n, indexes)
            for p in range(1, 5):
                assert shuffle_residual(args, p).is_zero(), (n, indexes, p)
            if not value.is_zero():
                nonzero += 1
                denominators.update(q.denominator for q in value.values if q)
                if witness is None:
                    witness = {"basis_indices": list(indexes), "degrees": [a.degree for a in args],
                               "value": list(map(str, value.values))}
            if hostile is None:
                bad = coderivation_residual(args, omit_b5=True)
                if not bad.is_zero():
                    hostile = {"basis_indices": list(indexes), "residual": list(map(str, bad.values))}
        report["local"][str(n)] = {"basis_size": len(basis(n)), "arity5_tuples": len(basis(n))**5,
            "coderivation_checks": len(basis(n))**5, "shuffle_checks": 4*len(basis(n))**5,
            "nonzero_b5_tuples": nonzero, "nonzero_denominators": sorted(denominators),
            "witness": witness, "suppress_b5_hostile": hostile}
    # Exact face naturality on a complete local basis proves gluing on all
    # global cochains, without replaying exponentially many zero restrictions.
    face_checks = 0
    for indexes in product(range(7), repeat=5):
        args = tuple(basis(2)[i] for i in indexes)
        value = basis_b(2, indexes)
        for edge in ((0, 1), (0, 2), (1, 2)):
            assert simplex_cochain_pullback(value, edge) == b(*(simplex_cochain_pullback(a, edge) for a in args))
            face_checks += 1
    report["triangle_edge_naturality_checks"] = face_checks
    for name, k in (("two_intervals", Complex(((0, 1), (1, 2)))),
                    ("two_triangles", Complex(((0, 1, 2), (1, 2, 3))))):
        dense = tuple(GlobalCochain(k, d, tuple(Q(j+1, i+2) for j in range(len(k.faces(d)))))
                      for i, d in enumerate((0, 1, 1, 1, 1)))
        result = global_b(*dense)
        for f in k.facets:
            assert result.restrict(f) == b(*(a.restrict(f) for a in dense))
        report["gluing"][name] = {"facets": k.facets,
            "cochain_ranks": [len(k.faces(d)) for d in range(k.n+1)],
            "global_basis_tuples_covered_by_local_naturality": len(global_basis(k))**5,
            "dense_output_degree": result.degree, "dense_output_values": list(map(str, result.values)),
            "global_laws": "local identities + face naturality + joint injectivity of facet restrictions"}
    return report


if __name__ == "__main__":
    print(json.dumps(build_report(), indent=2, sort_keys=True))
