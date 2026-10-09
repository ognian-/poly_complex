"""Exact rational-shadow companions for the restricted native tensor algebra.

The source fields, actual relative-tensor presentation, and native injectivity
are proved in theory301-native.md, not by this symbolic implementation. Here
u is an indeterminate; admitting a symbolic denominator is NOT a decision
that its specialization in the actual E is nonzero. No evidence is written.
"""
from dataclasses import dataclass

import sympy as sp

from apoly.theory300_native import alternating_receiver


B, U, S = sp.symbols("b u sv", nonzero=True)


def _natural(value):
    if type(value) is not int or value < 0:
        raise ValueError("an exact nonnegative integer is required")
    return value


def variables(n):
    _natural(n)
    return sp.symbols(f"Y1:{n+1}")


def _expression(value, allowed):
    if isinstance(value, (bool, str, float)) or not isinstance(value, (int, sp.Expr)):
        raise ValueError("an exact expression, not a parser string, is required")
    value = sp.sympify(value)
    if value.has(sp.Float, sp.oo, -sp.oo, sp.zoo, sp.nan):
        raise ValueError("finite exact rational expressions are required")
    if not value.free_symbols <= set(allowed):
        raise ValueError("expression contains an undeclared symbol")
    numerator, denominator = sp.fraction(sp.cancel(value))
    try:
        sp.Poly(numerator, *allowed)
        sp.Poly(denominator, *allowed)
    except sp.PolynomialError as error:
        raise ValueError("expression must be rational") from error
    return sp.cancel(value)


def action(n):
    """The degree-n right coefficient map, including the degree-zero unit."""
    ys = variables(n)
    if n == 0:
        return {B: B, U: U, S: S}
    return {B: ys[-1], U: (-1)**n*U,
            S: sp.expand(S+U*(B+sum((-1)**j*ys[j-1] for j in range(1, n))))}


def transport(n, expression, arity=0):
    """Apply phi_n to coefficients and shift local Y_j to Y_(n+j)."""
    _natural(n); _natural(arity)
    local = variables(arity)
    expression = _expression(expression, (B, U, S, *local))
    substitution = action(n)
    substitution.update(zip(local, variables(n+arity)[n:]))
    return sp.cancel(expression.xreplace(substitution))


def prefix_denominator(prefix, polynomial):
    """Check a symbolic Q(u)[s,b] source and return its prefix image.

    Nonzero here is symbolic nonzero only; native nonzero is a written guard.
    """
    _natural(prefix)
    polynomial = _expression(polynomial, (B, U, S))
    try:
        sp.Poly(polynomial, B, S, domain=sp.QQ.frac_field(U))
    except sp.PolynomialError as error:
        raise ValueError("a prefix source must be polynomial in s and b") from error
    if polynomial == 0:
        raise ValueError("a denominator source must be nonzero")
    return transport(prefix, polynomial)


@dataclass(frozen=True)
class PrefixFraction:
    """A polynomial numerator with an explicit finite prefix certificate.

    Prefix zero records left K denominators. This is deliberately not an
    arbitrary fraction-field parser or an actual native ideal-membership test.
    """

    degree: int
    numerator: sp.Expr = sp.Integer(1)
    denominators: tuple = ()

    def __post_init__(self):
        _natural(self.degree)
        numerator = _expression(self.numerator, (B, U, S, *variables(self.degree)))
        try:
            sp.Poly(numerator, B, S, *variables(self.degree), domain=sp.QQ.frac_field(U))
        except sp.PolynomialError as error:
            raise ValueError("put s,b,Y denominators in the prefix certificate") from error
        if not isinstance(self.denominators, tuple):
            raise ValueError("the finite denominator certificate must be a tuple")
        normalized = []
        for entry in self.denominators:
            if not isinstance(entry, tuple) or len(entry) != 2:
                raise ValueError("each denominator is a (prefix, source) pair")
            prefix, polynomial = entry
            _natural(prefix)
            if prefix > self.degree:
                raise ValueError("a denominator prefix cannot exceed word length")
            prefix_denominator(prefix, polynomial)
            normalized.append((prefix, sp.cancel(polynomial)))
        object.__setattr__(self, "numerator", numerator)
        object.__setattr__(self, "denominators", tuple(normalized))

    @property
    def value(self):
        return sp.cancel(self.numerator/sp.prod(prefix_denominator(k, q)
                                                for k, q in self.denominators))

    def star(self, other):
        if not isinstance(other, PrefixFraction):
            raise ValueError("a product needs two typed prefix fractions")
        numerator = self.numerator*transport(self.degree, other.numerator, other.degree)
        certificates = self.denominators+tuple((self.degree+k, q)
                                               for k, q in other.denominators)
        return PrefixFraction(self.degree+other.degree, numerator, certificates)


def rational_receiver_check():
    """Independent native diagonal lifts test a genuine middle inverse.

    Here s is in L and b is in T, so S^-1 and B^-1 are actual inverse lifts.
    The field coefficient (b-s)^-1 instead uses Psi, via H=L+T; its section
    matrix need not be the inverse of B-S, and neither equality is assumed.
    """
    shifts = sp.symbols("lambda1:4", nonzero=True)
    receiver = alternating_receiver(shifts)
    e, bmatrix, smatrix = (receiver[key] for key in ("e", "B", "S"))
    bvalues = tuple(receiver["B"][j, j] for j in range(7))
    svalues = tuple(receiver["S"][j, j] for j in range(7))
    lift = receiver["section"]([1/(b-s) for b, s in zip(bvalues, svalues)])
    word = e*bmatrix.inv()*e*lift*e*smatrix.inv()
    y1, y2, _ = variables(3)
    expected_fraction = PrefixFraction(3, 1, ((1, B), (2, B-S), (3, S)))
    substitution = dict(zip(variables(3), receiver["b_even"][1:]))
    expected = sp.prod(shifts)*expected_fraction.value.subs(substitution)
    assert sp.cancel(word[0, 6]-expected) == 0
    assert sp.cancel(expected_fraction.value-1/(y1*(y2-action(2)[S])*action(3)[S])) == 0
    return {"word": "e b^-1 e (b-s)^-1 e s^-1", "degree": 3,
            "prefix_denominators": [1, 2, 3],
            "normalized_extreme_entry": str(expected_fraction.value),
            "native_field_section_assumed": False}


def checks():
    composition = 0
    for n in range(5):
        for m in range(5):
            for coefficient in (B, U, S):
                assert sp.cancel(transport(n, action(m)[coefficient], m)
                                 -action(n+m)[coefficient]) == 0
                composition += 1
    first = PrefixFraction(1, 1, ((1, B),))
    second = PrefixFraction(1)
    assert first.star(second).value == 1/variables(2)[0]
    # The endpoint denominator retains a nonzero restriction at Y1=0.
    hostile_sources = (B, S, B-S, S**2+B**2+1, B*S+1)
    restrictions = [sp.cancel(prefix_denominator(2, q).subs(variables(2)[0], 0))
                    for q in hostile_sources]
    assert all(value != 0 for value in restrictions)
    return {"schema": "Theory301NativeChecks-v1", "automatic_promotions": 0,
            "coefficient_composition_identities": composition,
            "endpoint_only_nonclosure_witness": str(first.star(second).value),
            "endpoint_restriction_companions": list(map(str, restrictions)),
            "rational_native_receiver": rational_receiver_check(),
            "symbolic_u_is_not_actual_E": True,
            "universal_tensor_authority": "written relative-tensor/localization proof",
            "full_PBW": False, "native_filtered_field_section": False}


if __name__ == "__main__":
    import json
    print(json.dumps(checks(), indent=2))
