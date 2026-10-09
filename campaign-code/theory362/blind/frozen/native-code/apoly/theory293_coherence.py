"""Face-compatible AW--Whitney comparison through arity/word length four.

The frozen lower components are reused unchanged.  Only f4 is constructed.
Exact Q simplex cochains, dimensions one and two; no strict magma transport.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import json

import theory292_etp as old
from theory292_coherence import (
    Cochain, Complex, GlobalCochain, b, basis, components, glue, parity_sign,
    parse_inputs, simplex_cochain_pullback, simplices, zero,
)

aw, aw_b, compositions, solve_rational = old.aw, old.aw_b, old.compositions, old.solve_rational


def comparison_rhs(args):
    """Known lower-component right side of b1 f4 - f4 B1 = R4."""
    out = zero(args[0].n, sum(a.degree for a in args)-len(args)+2)
    for size in range(2, len(args)+1):
        for pos in range(len(args)-size+1):
            sign = parity_sign(sum(a.degree-1 for a in args[:pos]))
            out = out+f(*(args[:pos]+(b(*args[pos:pos+size]),)+args[pos+size:])).scale(sign)
    for split in range(1, len(args)):
        out = out-aw_b(f(*args[:split]), f(*args[split:]))
    return out


def prescribed_boundary(n, indexes):
    args = tuple(basis(n)[i] for i in indexes)
    degree = sum(a.degree for a in args)-len(args)+1
    if n == 2 and degree == 1:
        return Cochain(2, 1, tuple(f(*(simplex_cochain_pullback(a, edge) for a in args)).values[0]
                                  for edge in simplices(2, 1)))
    return zero(n, degree)


@lru_cache(None)
def comparison_table(n):
    if type(n) is not int or n not in (1, 2):
        raise ValueError("literal interval or triangle required")
    tuples = tuple(product(range(len(basis(n))), repeat=4))
    unknowns = tuple(t for t in tuples if sum(basis(n)[i].degree for i in t) == n+3)
    address = {t: j for j, t in enumerate(unknowns)}
    rows = []
    for indexes in tuples:
        args = tuple(basis(n)[i] for i in indexes)
        if sum(a.degree for a in args) != n+2:
            continue
        coefficients = {}
        for pos, a in enumerate(args):
            sign = parity_sign(sum(x.degree-1 for x in args[:pos]))
            for index, value in components(a.d()):
                key = address[indexes[:pos]+(index,)+indexes[pos+1:]]
                coefficients[key] = coefficients.get(key, Q(0))+sign*value
        rhs = comparison_rhs(args)+prescribed_boundary(n, indexes).d()
        rows.append((coefficients, rhs.values[0]))
    solution, rank = solve_rational(rows, len(unknowns))
    table = {t: Cochain(n, n, (solution[address[t]],)) if t in address
             else prescribed_boundary(n, t) for t in tuples}
    return table, {"unknown_top_coefficients": len(unknowns), "equations": len(rows),
                   "rank": rank, "free_coefficients_set_to_zero": len(unknowns)-rank,
                   "variable_order": "lexicographic homogeneous basis tuples"}


def f(*args):
    if not 1 <= len(args) <= 4 or len({a.n for a in args}) != 1 or args[0].n not in (1, 2):
        raise ValueError("same interval/triangle receiver, comparison arity 1..4 required")
    if len(args) <= 3:
        return old.f(*args)
    degree = sum(a.degree for a in args)-3
    out = zero(args[0].n, degree)
    if any(a.is_zero() for a in args) or not 0 <= degree <= args[0].n:
        return out
    table, _ = comparison_table(args[0].n)
    for choices in product(*(components(a) for a in args)):
        coefficient = Q(1)
        for _, q in choices:
            coefficient *= q
        out = out+table[tuple(i for i, _ in choices)].scale(coefficient)
    return out


def blocks(args, cuts, operation):
    offset, result = 0, []
    for size in cuts:
        result.append(operation(*args[offset:offset+size]))
        offset += size
    return tuple(result)


def inverse_f(*args):
    if not 1 <= len(args) <= 4:
        raise ValueError("inverse comparison arity 1..4 required")
    if len(args) <= 3:
        return old.inverse_f(*args)
    out = -f(*args)
    for cuts in compositions(len(args)):
        if 1 < len(cuts) < len(args):
            out = out-f(*blocks(args, cuts, inverse_f))
    return out


def composition_residual(args, reverse=False):
    outer, inner = (inverse_f, f) if reverse else (f, inverse_f)
    out = zero(args[0].n, sum(a.degree for a in args)-len(args)+1)
    for cuts in compositions(len(args)):
        out = out+outer(*blocks(args, cuts, inner))
    return out-args[0] if len(args) == 1 else out


def morphism_residual(args, inverse=False, omit_highest=False):
    """Actual length-one projection B_target F-F B_source, all partitions."""
    if not 1 <= len(args) <= 4:
        raise ValueError("morphism arity 1..4 required")
    source, target, operation = (aw_b, b, inverse_f) if inverse else (b, aw_b, f)
    def component(*xs):
        if omit_highest and len(xs) == len(args):
            return zero(xs[0].n, sum(a.degree for a in xs)-len(xs)+1)
        return operation(*xs)
    out = zero(args[0].n, sum(a.degree for a in args)-len(args)+2)
    for cuts in compositions(len(args)):
        out = out+target(*blocks(args, cuts, component))
    for size in range(1, len(args)+1):
        for pos in range(len(args)-size+1):
            sign = parity_sign(sum(a.degree-1 for a in args[:pos]))
            out = out-component(*(args[:pos]+(source(*args[pos:pos+size]),)+args[pos+size:])).scale(sign)
    return out


def global_f(*args, inverse=False):
    if not args or len({a.complex for a in args}) != 1:
        raise ValueError("one named ordered complex required")
    operation = inverse_f if inverse else f
    k = args[0].complex
    return glue(k, tuple(operation(*(a.restrict(face) for a in args)) for face in k.facets))


def _validate_word(n, word):
    if type(n) is not int or n not in (1, 2) or not 1 <= len(word) <= 4:
        raise ValueError("literal simplex and word-length 1..4 required")
    if any(type(i) is not int or not 0 <= i < len(basis(n)) for i in word):
        raise ValueError("literal homogeneous basis indexes required")


@lru_cache(None)
def _bar_differential_word(n, word, product_kind):
    _validate_word(n, word)
    if product_kind not in ("aw", "whitney"):
        raise ValueError("explicit product kind required")
    operation = aw_b if product_kind == "aw" else b
    args, out = tuple(basis(n)[i] for i in word), {}
    for size in range(1, len(word)+1):
        for pos in range(len(word)-size+1):
            sign = parity_sign(sum(a.degree-1 for a in args[:pos]))
            for index, q in components(operation(*args[pos:pos+size])):
                old.add_tensor(out, word[:pos]+(index,)+word[pos+size:], sign*q)
    return tuple(sorted(out.items()))


def bar_differential(n, tensor, product_kind):
    out = {}
    for word, coefficient in tensor.items():
        for target, q in _bar_differential_word(n, word, product_kind):
            old.add_tensor(out, target, coefficient*q)
    return out


@lru_cache(None)
def _bar_map_word(n, word, inverse):
    _validate_word(n, word)
    operation, out = (inverse_f if inverse else f), {}
    args = tuple(basis(n)[i] for i in word)
    for cuts in compositions(len(word)):
        for choices in product(*(components(a) for a in blocks(args, cuts, operation))):
            coefficient = Q(1)
            for _, q in choices:
                coefficient *= q
            old.add_tensor(out, tuple(i for i, _ in choices), coefficient)
    return tuple(sorted(out.items()))


def bar_map(n, tensor, inverse=False):
    out = {}
    for word, coefficient in tensor.items():
        for target, q in _bar_map_word(n, word, inverse):
            old.add_tensor(out, target, coefficient*q)
    return out


def service(value):
    if not isinstance(value, dict) or set(value) != {"dimension", "inputs", "direction"}:
        raise ValueError("exact dimension/inputs/direction required")
    direction = value["direction"]
    if direction not in ("whitney-to-aw", "aw-to-whitney"):
        raise ValueError("explicit direction required; no strict magma cast")
    rows = value["inputs"]
    if not isinstance(rows, list) or not 2 <= len(rows) <= 4:
        raise ValueError("higher comparison arity 2..4 required")
    args = parse_inputs({"dimension": value["dimension"], "inputs": rows}, len(rows))
    inverse = direction == "aw-to-whitney"
    output = (inverse_f if inverse else f)(*args)
    if not morphism_residual(args, inverse=inverse).is_zero():
        raise AssertionError("exact higher comparison rejected")
    return {"schema": "Theory293HigherComparisonCertificate-v1", "direction": direction,
            "dimension": output.n, "coefficient": "Q", "ordinary_output_degree": output.degree,
            "arity": len(args), "higher_map_values": list(map(str, output.values)),
            "morphism_residual_zero": True, "linear_component": "identity", "arity_bound": 4,
            "strict_magma_transport": False, "automatic_promotions": 0,
            "native_binding": "literal ordered interval/triangle cochains only"}


def zero_fifth_extension_residual(args):
    """A hostile test, not a fifth comparison component or all-arity API."""
    if len(args) != 5 or len({a.n for a in args}) != 1:
        raise ValueError("five same-receiver inputs required for the hostile")
    out = zero(args[0].n, sum(a.degree for a in args)-3)
    # Full-length f5 and its unary insertions are exactly the omitted terms.
    for cuts in compositions(5):
        if len(cuts) > 1:
            out = out+aw_b(*blocks(args, cuts, f))
    for size in range(2, 6):
        for pos in range(6-size):
            sign = parity_sign(sum(a.degree-1 for a in args[:pos]))
            out = out-f(*(args[:pos]+(b(*args[pos:pos+size]),)+args[pos+size:])).scale(sign)
    return out


CIRCLE = Complex(((0, 1), (0, 2), (1, 2)))
CIRCLE_RECEIVER = "real-unit-circle-radial-triangulation-v1"


def circle_chart(edge, parameter):
    """Exact algebraic point p/sqrt(p.p) on x²+y²=1, returned without rounding."""
    if edge not in CIRCLE.facets or type(parameter) not in (int, Q) or not 0 <= parameter <= 1:
        raise ValueError("one declared circle edge and exact parameter in [0,1] required")
    vertices = ((Q(1), Q(0)), (Q(0), Q(1)), (-Q(1), -Q(1)))
    a, z = (vertices[i] for i in edge)
    point = tuple((1-parameter)*x+parameter*y for x, y in zip(a, z))
    norm_squared = sum(x*x for x in point)
    assert norm_squared > 0
    return {"numerator": point, "normalizing_square": norm_squared}


def circle_service(value):
    """Comparison on an explicit real polynomial zero set's triangulated cochains."""
    if not isinstance(value, dict) or set(value) != {"receiver", "inputs", "direction"}:
        raise ValueError("literal circle receiver/inputs/direction required")
    if value["receiver"] != CIRCLE_RECEIVER or value["direction"] not in ("whitney-to-aw", "aw-to-whitney"):
        raise ValueError("declared real-circle triangulation and comparison direction required")
    rows = value["inputs"]
    if not isinstance(rows, list) or not 2 <= len(rows) <= 4:
        raise ValueError("circle comparison arity 2..4 required")
    from theory290_coherence import rational
    args = []
    for row in rows:
        if (not isinstance(row, dict) or set(row) != {"degree", "values"}
                or type(row["degree"]) is not int or row["degree"] not in (0, 1)
                or not isinstance(row["values"], list) or len(row["values"]) != 3):
            raise ValueError("circle homogeneous degree and rank-three exact values required")
        values = tuple(rational(x) for x in row["values"])
        if any(abs(q.numerator) > 10**6 or q.denominator > 10**6 for q in values):
            raise ValueError("numerator and denominator bound is 10^6")
        args.append(GlobalCochain(CIRCLE, row["degree"], values))
    inverse = value["direction"] == "aw-to-whitney"
    output = global_f(*args, inverse=inverse)
    for edge in CIRCLE.facets:
        if not morphism_residual(tuple(a.restrict(edge) for a in args), inverse=inverse).is_zero():
            raise AssertionError("native circle edge comparison rejected")
    return {"schema": "Theory293CircleComparison-v1", "receiver": CIRCLE_RECEIVER,
            "polynomial_zero_set": "x^2+y^2-1=0 over R", "coefficient": "Q",
            "carrier": "simplicial cochains via the specified radial triangulation",
            "arity": len(args), "ordinary_output_degree": output.degree,
            "values": list(map(str, output.values)), "facewise_morphism_equations_zero": True,
            "strict_magma_transport": False, "algebraic_cycle_map": False,
            "de_Rham_or_full_bar_comparison": False, "automatic_promotions": 0}


def boundary_report():
    e0, _, u = basis(1)
    hostile = zero_fifth_extension_residual((e0, u, u, u, u))
    assert hostile.values == (Q(1, 120),)
    packet = {"receiver": CIRCLE_RECEIVER, "direction": "whitney-to-aw",
              "inputs": [{"degree": 1, "values": [1, 1, 1]} for _ in range(4)]}
    forward = circle_service(packet)
    packet["direction"] = "aw-to-whitney"
    inverse = circle_service(packet)
    return {"schema": "Theory293CoherenceBoundaries-v1", "automatic_promotions": 0,
            "zero_f5_extension": {"input": ["e0", "u", "u", "u", "u"],
                "exact_residual": list(map(str, hostile.values)), "f5_constructed": False},
            "circle": {"forward": forward, "inverse": inverse,
                "facets": CIRCLE.facets, "cochain_ranks": [3, 3],
                "vertices": [[1, 0], [0, 1], [-1, -1]],
                "radial_map": "p -> p/sqrt(p.p) on the boundary of the triangle",
                "squared_norm_polynomials": ["2(t-1/2)^2+1/2", "5(t-2/5)^2+1/5", "5(t-2/5)^2+1/5"],
                "homeomorphism_proof": "origin strictly inside convex triangle, so every ray meets its boundary exactly once",
                "scope": "actual topological polynomial-zero-set cochains; no scheme/Chow/de Rham realization"}}


def build_report():
    if not __debug__:
        raise RuntimeError("audit requires assertions")
    report = {"schema": "Theory293HigherComparison-v1", "automatic_promotions": 0,
              "coefficient": "Q", "arity_bound": 4, "word_length_bound": 4,
              "lower_components_unchanged": True, "strict_magma_transport": False, "local": {}}
    for n in (1, 2):
        table, solve = comparison_table(n)
        checks = face_checks = inverse_checks = 0
        inverse_table = []
        for indexes in product(range(len(basis(n))), repeat=4):
            args = tuple(basis(n)[i] for i in indexes)
            for inverse in (False, True):
                assert morphism_residual(args, inverse=inverse).is_zero(), (n, indexes, inverse)
                assert composition_residual(args, reverse=inverse).is_zero(), (n, indexes, inverse)
                checks += 1
                inverse_checks += 1
            reverse_value = inverse_f(*args)
            if not reverse_value.is_zero():
                inverse_table.append({"basis_indices": list(indexes), "degree": reverse_value.degree,
                                      "values": list(map(str, reverse_value.values))})
            if n == 2:
                for edge in simplices(2, 1):
                    restricted = tuple(simplex_cochain_pullback(a, edge) for a in args)
                    for operation in (f, inverse_f):
                        assert simplex_cochain_pullback(operation(*args), edge) == operation(*restricted)
                        face_checks += 1
        nonzero = [{"basis_indices": list(t), "degree": v.degree, "values": list(map(str, v.values))}
                   for t, v in sorted(table.items()) if not v.is_zero()]
        report["local"][str(n)] = {"arity4_basis_tuples": len(basis(n))**4,
            "linear_solver": solve, "morphism_checks": checks, "two_sided_inverse_checks": inverse_checks,
            "directed_edge_naturality_checks": face_checks, "nonzero_f4_count": len(nonzero),
            "nonzero_f4_table": nonzero, "nonzero_g4_count": len(inverse_table), "nonzero_g4_table": inverse_table}
    e0, _, u = basis(1)
    report["interval_witnesses"] = {"f4_u_u_u_u": list(map(str, f(u, u, u, u).values)),
        "g4_u_u_u_u": list(map(str, inverse_f(u, u, u, u).values)),
        "omit_f4_on_e0_u_u_u": list(map(str, morphism_residual((e0, u, u, u), omit_highest=True).values))}
    bar_checks = 0
    for n in (1, 2):
        for length in range(1, 5):
            for word in product(range(len(basis(n))), repeat=length):
                tensor = {word: Q(1)}
                for inverse in (False, True):
                    source, target = ("aw", "whitney") if inverse else ("whitney", "aw")
                    assert bar_differential(n, bar_map(n, tensor, inverse), target) == bar_map(n, bar_differential(n, tensor, source), inverse), (n, word, inverse)
                    assert bar_map(n, bar_map(n, tensor, inverse), not inverse) == tensor
                    assert not bar_differential(n, bar_differential(n, tensor, source), source)
                    bar_checks += 1
    report["truncated_bar"] = {"word_length_bound": 4, "chain_map_checks": bar_checks,
        "two_sided_inverse_checks": bar_checks, "differential_square_checks": bar_checks,
        "full_bar_or_geometric_realization": False}
    unit_checks = 0
    for n in (1, 2):
        unit = Cochain(n, 0, (Q(1),)*(n+1))
        for others in product(basis(n), repeat=3):
            for pos in range(4):
                args = others[:pos]+(unit,)+others[pos:]
                assert f(*args).is_zero() and inverse_f(*args).is_zero()
                unit_checks += 2
    report["strict_unit_arity4_checks"] = unit_checks
    report["gluing"] = {}
    for name, k in (("two_intervals", Complex(((0, 1), (1, 2)))),
                    ("two_triangles", Complex(((0, 1, 2), (1, 2, 3))))):
        args = tuple(GlobalCochain(k, 1, tuple(Q(i+j+1, i+2) for j in range(len(k.faces(1))))) for i in range(4))
        forward, inverse = global_f(*args), global_f(*args, inverse=True)
        for facet in k.facets:
            assert forward.restrict(facet) == f(*(a.restrict(facet) for a in args))
            assert inverse.restrict(facet) == inverse_f(*(a.restrict(facet) for a in args))
        report["gluing"][name] = {"facets": k.facets, "cochain_ranks": [len(k.faces(d)) for d in range(k.n+1)],
            "dense_f4_values": list(map(str, forward.values)), "dense_g4_values": list(map(str, inverse.values)),
            "proof": "complete local face equations and joint injectivity of facet restrictions"}
    report["ETP_boundary"] = {"new_ETP_edges": 0, "strict_law_transport": False,
        "Whitney_associator_e0_e0_u": "u/4", "underlying_Q_set_is_infinite": True,
        "arity_is_not_cell_degree": True, "pinned_parent_ETP_reinterpreted_or_mutated": False}
    return report


if __name__ == "__main__":
    print(json.dumps(build_report(), indent=2, sort_keys=True))
