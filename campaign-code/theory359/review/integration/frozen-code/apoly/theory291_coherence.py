"""Exact arity-four shifted transfer and native gluing over Q.

No polynomial truncation, no all-arity implementation, no geometric producer.
The 290 polynomial implementation is reused as a necessary proof input.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, permutations, product
import json

from theory290_coherence import (
    Cochain, Form, cochain_basis, dupont, integration, m2, m3,
    parity_sign, rational, simplices, simplex_cochain_pullback, whitney,
)


def zero(n, degree):
    return Cochain(n, degree, (Q(0),)*len(simplices(n, degree)))


@lru_cache(None)
def tree_lift(args):
    """Degree-zero shifted F_n, stored as underlying polynomial form."""
    if len(args) == 1:
        return whitney(args[0])
    return dupont(tree_vertex(args))


@lru_cache(None)
def tree_vertex(args):
    n = args[0].n
    degree = sum(a.degree for a in args)-len(args)+2
    value = Form(n, degree, {})
    if any(a.is_zero() for a in args):
        return value
    for split in range(1, len(args)):
        left, right = tree_lift(args[:split]), tree_lift(args[split:])
        value = value+(left*right).scale(parity_sign(left.degree))
    return value


@lru_cache(None)
def b(*args):
    """b_n(sa_1,...,sa_n), desuspended only for storage; |sa|=|a|-1."""
    if not 1 <= len(args) <= 4 or len({a.n for a in args}) != 1:
        raise ValueError("one receiver and arity 1..4 required")
    if len(args) == 1:
        return -args[0].d()
    degree = sum(a.degree for a in args)-len(args)+2
    if degree < 0 or degree > args[0].n or any(a.is_zero() for a in args):
        return zero(args[0].n, degree)
    return integration(tree_vertex(args))


def coderivation_residual(args, omit_b4=False):
    degree = sum(a.degree for a in args)-len(args)+3
    out = zero(args[0].n, degree)
    for k in range(1, len(args)+1):
        for j in range(len(args)-k+1):
            outer = len(args)-k+1
            if omit_b4 and (k == 4 or outer == 4):
                continue
            middle = b(*args[j:j+k])
            sign = parity_sign(sum(a.degree-1 for a in args[:j]))
            out = out+b(*(args[:j]+(middle,)+args[j+k:])).scale(sign)
    return out


def shuffles(n, p):
    for left in combinations(range(n), p):
        left = set(left)
        a, z, order = 0, p, []
        for i in range(n):
            if i in left:
                order.append(a); a += 1
            else:
                order.append(z); z += 1
        yield tuple(order)


def shuffle_residual(args, p):
    n = len(args)
    out = zero(args[0].n, sum(a.degree for a in args)-n+2)
    for order in shuffles(n, p):
        exponent = sum((args[order[i]].degree-1)*(args[order[j]].degree-1)
                       for i in range(n) for j in range(i+1, n)
                       if order[i] > order[j])
        out = out+b(*(args[i] for i in order)).scale(parity_sign(exponent))
    return out


@dataclass(frozen=True)
class Complex:
    """Finite ordered simplicial complex with pure facets of dimension 1 or 2."""
    facets: tuple

    def __post_init__(self):
        if (not self.facets or len(set(map(len, self.facets))) != 1
                or len(self.facets[0]) not in (2, 3)
                or any(type(v) is not int or v < 0 for f in self.facets for v in f)
                or any(tuple(sorted(set(f))) != f for f in self.facets)
                or len(set(self.facets)) != len(self.facets)):
            raise ValueError("distinct increasing pure interval/triangle facets required")

    @property
    def n(self):
        return len(self.facets[0])-1

    @lru_cache(None)
    def faces(self, degree):
        if not 0 <= degree <= self.n:
            return ()
        return tuple(sorted({s for f in self.facets for s in combinations(f, degree+1)}))


@dataclass(frozen=True)
class GlobalCochain:
    complex: Complex
    degree: int
    values: tuple

    def __post_init__(self):
        if len(self.values) != len(self.complex.faces(self.degree)):
            raise ValueError("global cochain rank mismatch")
        object.__setattr__(self, "values", tuple(rational(v) for v in self.values))

    def restrict(self, facet):
        if facet not in self.complex.facets:
            raise ValueError("facet is not in the named complex")
        lookup = dict(zip(self.complex.faces(self.degree), self.values))
        return Cochain(len(facet)-1, self.degree,
                       tuple(lookup[tuple(facet[i] for i in s)]
                             for s in simplices(len(facet)-1, self.degree)))

    def d(self):
        lookup = dict(zip(self.complex.faces(self.degree), self.values))
        vals = tuple(sum(((-1)**j*lookup[s[:j]+s[j+1:]] for j in range(len(s))), Q(0))
                     for s in self.complex.faces(self.degree+1)) if self.degree >= 0 else (Q(0),)*len(self.complex.faces(0))
        return GlobalCochain(self.complex, self.degree+1, vals)


def glue(complex_, locals_):
    """Reject inconsistent common-face values, rather than silently overwrite."""
    if len(locals_) != len(complex_.facets) or len({a.degree for a in locals_}) != 1:
        raise ValueError("one compatible-degree local cochain per facet required")
    degree = locals_[0].degree
    entries = {}
    for facet, local in zip(complex_.facets, locals_):
        if local.n != complex_.n:
            raise ValueError("local simplex dimension mismatch")
        for s, q in zip(simplices(local.n, degree), local.values):
            face = tuple(facet[i] for i in s)
            if face in entries and entries[face] != q:
                raise ValueError("common-face mismatch at "+str(face))
            entries[face] = q
    return GlobalCochain(complex_, degree, tuple(entries[f] for f in complex_.faces(degree)))


def global_b(*args):
    if not args or len({a.complex for a in args}) != 1:
        raise ValueError("same named complex required")
    k = args[0].complex
    return glue(k, tuple(b(*(a.restrict(f) for a in args)) for f in k.facets))


def global_basis(k):
    return tuple(GlobalCochain(k, d, tuple(Q(i == j) for i in range(len(k.faces(d)))))
                 for d in range(k.n+1) for j in range(len(k.faces(d))))


def service(value):
    """Literal bounded arity-four query; no atlas record or source-name cast."""
    if not isinstance(value, dict) or set(value) != {"dimension", "inputs"}:
        raise ValueError("exact dimension/inputs fields required")
    n = value["dimension"]
    if type(n) is not int or n not in (1, 2):
        raise ValueError("literal interval or triangle dimension required")
    rows = value["inputs"]
    if not isinstance(rows, list) or len(rows) != 4:
        raise ValueError("exactly four homogeneous literal cochains required")
    args = []
    for row in rows:
        if not isinstance(row, dict) or set(row) != {"degree", "values"}:
            raise ValueError("exact homogeneous degree/values fields required")
        if type(row["degree"]) is not int or not 0 <= row["degree"] <= n or not isinstance(row["values"], list):
            raise ValueError("valid homogeneous cochain required")
        vals = tuple(rational(q) for q in row["values"])
        if any(abs(q.numerator) > 10**6 or q.denominator > 10**6 for q in vals):
            raise ValueError("rational numerator and denominator bound is 10^6")
        args.append(Cochain(n, row["degree"], vals))
    args = tuple(args)
    result = b(*args)
    residual = coderivation_residual(args)
    shuffles_zero = [shuffle_residual(args, p).is_zero() for p in (1, 2, 3)]
    if not residual.is_zero() or not all(shuffles_zero):
        raise AssertionError("arity-four exact checker rejected its constructed operation")
    return {"schema": "Theory291ArityFourCertificate-v1", "dimension": n,
            "coefficient": "Q", "ordinary_output_degree": result.degree,
            "b4_values": list(map(str, result.values)), "coderivation_residual_zero": True,
            "shifted_shuffle_residuals_zero": shuffles_zero, "arity_bound": 4,
            "automatic_promotions": 0, "native_binding": "supplied literal simplex cochains only"}


def build_report():
    if not __debug__:
        raise RuntimeError("audit requires assertions")
    report = {"schema": "Theory291Coherence-v1", "automatic_promotions": 0,
              "coefficient": "Q", "arity_bound": 4, "polynomial_truncation": False,
              "shift": "|sa|=|a|-1; b1=-d; b2=(-1)^|a| m2; b3=(-1)^|b| m3",
              "local": {}, "gluing": {}}
    for n in (1, 2):
        basis = tuple(cochain_basis(n))
        for a, z in product(basis, repeat=2):
            assert b(a, z) == m2(a, z).scale(parity_sign(a.degree))
        for args in product(basis, repeat=3):
            assert b(*args) == m3(*args).scale(parity_sign(args[1].degree))
        nonzero, denominators, witness, hostile = 0, set(), None, None
        for indexes in product(range(len(basis)), repeat=4):
            args = tuple(basis[i] for i in indexes)
            value = b(*args)
            assert coderivation_residual(args).is_zero(), indexes
            for p in (1, 2, 3):
                assert shuffle_residual(args, p).is_zero(), (indexes, p)
            if not value.is_zero():
                nonzero += 1
                denominators.update(q.denominator for q in value.values if q)
                if witness is None:
                    witness = {"basis_indices": list(indexes), "degrees": [a.degree for a in args],
                               "value": list(map(str, value.values))}
            bad = coderivation_residual(args, omit_b4=True)
            if hostile is None and not bad.is_zero():
                hostile = {"basis_indices": list(indexes), "residual": list(map(str, bad.values))}
        report["local"][str(n)] = {"basis_size": len(basis), "arity4_tuples": len(basis)**4,
            "coderivation_checks": len(basis)**4, "shuffle_checks": 3*len(basis)**4,
            "nonzero_b4_tuples": nonzero, "nonzero_denominators": sorted(denominators),
            "witness": witness, "suppress_b4_hostile": hostile}
    for name, k in (("two_intervals", Complex(((0, 1), (1, 2)))),
                    ("two_triangles", Complex(((0, 1, 2), (1, 2, 3))))):
        basis = global_basis(k)
        overlap_counts = {}
        for arity in range(1, 5):
            for args in product(basis, repeat=arity):
                value = global_b(*args)  # actual overlap equality checked by glue
                for f in k.facets:
                    assert value.restrict(f) == b(*(a.restrict(f) for a in args))
            overlap_counts[str(arity)] = len(basis)**arity
        report["gluing"][name] = {"facets": k.facets,
            "cochain_ranks": [len(k.faces(d)) for d in range(k.n+1)],
            "arity4_overlap_checks": len(basis)**4,
            "all_implemented_arity_overlap_checks": overlap_counts,
            "global_laws": "local arity4 identities plus jointly injective facet restrictions"}
    report["geometric_assembly"] = {"old_Theory284_target_matrix": None,
        "residual": "old Theory284 same-object projected-boundary producer and target coordinates remain required",
        "new_own_image_receipt": "theory291-coherence-assembly.json",
        "old_conic_fixture_not_relabelled_as_target": True}
    return report


if __name__ == "__main__":
    print(json.dumps(build_report(), indent=2, sort_keys=True))
