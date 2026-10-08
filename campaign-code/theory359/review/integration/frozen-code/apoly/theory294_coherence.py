"""Actual face-compatible fifth AW--Whitney comparison, with literal Q inputs.

Local simplex dimensions 1,2; comparison arity and bar length at most five.
The real sphere client uses only triangular facets, not a 3-simplex transfer.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import json

import theory293_coherence as parent
import theory292_coherence as transfer
from theory290_coherence import rational

Cochain, Complex, GlobalCochain = parent.Cochain, parent.Complex, parent.GlobalCochain
basis, components, zero = parent.basis, parent.components, parent.zero
parity_sign, simplices = parent.parity_sign, parent.simplices
simplex_cochain_pullback, glue = parent.simplex_cochain_pullback, parent.glue
compositions, blocks = parent.compositions, parent.blocks
b, aw_b = lru_cache(None)(parent.b), lru_cache(None)(parent.aw_b)


def comparison_rhs(args):
    """Known RHS of b1 f5 - f5 B1 = R5 with inherited lower components."""
    out = zero(args[0].n, sum(a.degree for a in args)-3)
    for size in range(2, 6):
        for pos in range(6-size):
            sign = parity_sign(sum(a.degree-1 for a in args[:pos]))
            out = out+f(*(args[:pos]+(b(*args[pos:pos+size]),)+args[pos+size:])).scale(sign)
    for split in range(1, 5):
        out = out-aw_b(f(*args[:split]), f(*args[split:]))
    return out


def prescribed_boundary(n, indexes):
    args = tuple(basis(n)[i] for i in indexes)
    degree = sum(a.degree for a in args)-4
    if n == 2 and degree == 1:
        return Cochain(2, 1, tuple(f(*(simplex_cochain_pullback(a, edge) for a in args)).values[0]
                                  for edge in simplices(2, 1)))
    return zero(n, degree)


@lru_cache(None)
def comparison_table(n):
    if type(n) is not int or n not in (1, 2):
        raise ValueError("literal interval or triangle required")
    tuples = tuple(product(range(len(basis(n))), repeat=5))
    unknowns = tuple(t for t in tuples if sum(basis(n)[i].degree for i in t) == n+4)
    address = {t: j for j, t in enumerate(unknowns)}
    rows = []
    for indexes in tuples:
        args = tuple(basis(n)[i] for i in indexes)
        if sum(a.degree for a in args) != n+3:
            continue
        coefficients = {}
        for pos, a in enumerate(args):
            sign = parity_sign(sum(x.degree-1 for x in args[:pos]))
            for index, value in components(a.d()):
                key = address[indexes[:pos]+(index,)+indexes[pos+1:]]
                coefficients[key] = coefficients.get(key, Q(0))+sign*value
        rhs = comparison_rhs(args)+prescribed_boundary(n, indexes).d()
        rows.append((coefficients, rhs.values[0]))
    solution, rank = parent.solve_rational(rows, len(unknowns))
    table = {t: Cochain(n, n, (solution[address[t]],)) if t in address
             else prescribed_boundary(n, t) for t in tuples}
    return table, {"unknown_top_coefficients": len(unknowns), "equations": len(rows),
                   "rank": rank, "free_coefficients_set_to_zero": len(unknowns)-rank,
                   "variable_order": "lexicographic homogeneous basis tuples"}


@lru_cache(None)
def f(*args):
    if not 1 <= len(args) <= 5 or len({a.n for a in args}) != 1 or args[0].n not in (1, 2):
        raise ValueError("same interval/triangle receiver, comparison arity 1..5 required")
    if len(args) <= 4:
        return parent.f(*args)
    degree = sum(a.degree for a in args)-4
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


@lru_cache(None)
def inverse_f(*args):
    if not 1 <= len(args) <= 5 or len({a.n for a in args}) != 1:
        raise ValueError("same receiver, inverse arity 1..5 required")
    if len(args) <= 4:
        return parent.inverse_f(*args)
    degree = sum(a.degree for a in args)-4
    if any(a.is_zero() for a in args) or not 0 <= degree <= args[0].n:
        return zero(args[0].n, degree)
    out = -f(*args)
    for cuts in compositions(5):
        if 1 < len(cuts) < 5:
            out = out-f(*blocks(args, cuts, inverse_f))
    return out


def composition_residual(args, reverse=False):
    outer, inner = (inverse_f, f) if reverse else (f, inverse_f)
    out = zero(args[0].n, sum(a.degree for a in args)-len(args)+1)
    for cuts in compositions(len(args)):
        out = out+outer(*blocks(args, cuts, inner))
    return out-args[0] if len(args) == 1 else out


def morphism_residual(args, inverse=False, omit_highest=False):
    if not 1 <= len(args) <= 5:
        raise ValueError("morphism arity 1..5 required")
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
    operation, k = (inverse_f if inverse else f), args[0].complex
    return glue(k, tuple(operation(*(a.restrict(face) for a in args)) for face in k.facets))


def _validate_word(n, word):
    if type(n) is not int or n not in (1, 2) or not 1 <= len(word) <= 5:
        raise ValueError("literal simplex and word-length 1..5 required")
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
                parent.old.add_tensor(out, word[:pos]+(index,)+word[pos+size:], sign*q)
    return tuple(sorted(out.items()))


def bar_differential(n, tensor, product_kind):
    out = {}
    for word, coefficient in tensor.items():
        for target, q in _bar_differential_word(n, word, product_kind):
            parent.old.add_tensor(out, target, coefficient*q)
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
            parent.old.add_tensor(out, tuple(i for i, _ in choices), coefficient)
    return tuple(sorted(out.items()))


def bar_map(n, tensor, inverse=False):
    out = {}
    for word, coefficient in tensor.items():
        for target, q in _bar_map_word(n, word, inverse):
            parent.old.add_tensor(out, target, coefficient*q)
    return out


def deconcatenate(tensor):
    out = {}
    for word, q in tensor.items():
        for cut in range(1, len(word)):
            parent.old.add_tensor(out, (word[:cut], word[cut:]), q)
    return out


def tensor_square_map(n, tensor, inverse=False):
    out = {}
    for (left, right), coefficient in tensor.items():
        for l, q in _bar_map_word(n, left, inverse):
            for r, t in _bar_map_word(n, right, inverse):
                parent.old.add_tensor(out, (l, r), coefficient*q*t)
    return out


def service(value):
    if not isinstance(value, dict) or set(value) != {"dimension", "inputs", "direction"}:
        raise ValueError("exact dimension/inputs/direction required")
    direction, rows = value["direction"], value["inputs"]
    if direction not in ("whitney-to-aw", "aw-to-whitney"):
        raise ValueError("explicit direction required; no strict magma cast")
    if not isinstance(rows, list) or not 2 <= len(rows) <= 5:
        raise ValueError("higher comparison arity 2..5 required")
    args = parent.parse_inputs({"dimension": value["dimension"], "inputs": rows}, len(rows))
    inverse = direction == "aw-to-whitney"
    output = (inverse_f if inverse else f)(*args)
    if not morphism_residual(args, inverse=inverse).is_zero():
        raise AssertionError("exact higher comparison rejected")
    return {"schema": "Theory294HigherComparisonCertificate-v1", "direction": direction,
            "dimension": output.n, "coefficient": "Q", "ordinary_output_degree": output.degree,
            "arity": len(args), "higher_map_values": list(map(str, output.values)),
            "morphism_residual_zero": True, "linear_component": "identity", "arity_bound": 5,
            "strict_magma_transport": False, "automatic_promotions": 0,
            "native_binding": "literal ordered interval/triangle cochains only"}


def _sixth_interval_product(*args):
    """One exact next-bound tree evaluation, not an extended public b API."""
    if len(args) != 6 or any(a.n != 1 for a in args):
        raise ValueError("six interval inputs only")
    out = zero(1, sum(a.degree for a in args)-4)
    for choices in product(*(components(a) for a in args)):
        coefficient = Q(1)
        for _, q in choices:
            coefficient *= q
        key = tuple(i for i, _ in choices)
        out = out+transfer.integrate(transfer.form_key(transfer.vertex(1, key))).scale(coefficient)
    return out


def zero_sixth_extension_residual(args):
    if len(args) != 6 or any(a.n != 1 for a in args):
        raise ValueError("six interval inputs only for next-bound hostile")
    out = zero(1, sum(a.degree for a in args)-4)
    for cuts in compositions(6):
        if len(cuts) > 1:
            out = out+aw_b(*blocks(args, cuts, f))
    for size in range(2, 7):
        for pos in range(7-size):
            sign = parity_sign(sum(a.degree-1 for a in args[:pos]))
            middle = (_sixth_interval_product if size == 6 else b)(*args[pos:pos+size])
            out = out-f(*(args[:pos]+(middle,)+args[pos+size:])).scale(sign)
    return out


SPHERE = Complex(((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)))
SPHERE_RECEIVER = "real-unit-sphere-radial-tetrahedron-v1"
SPHERE_VERTICES = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (-1, -1, -1))


def sphere_chart(facet, barycentric):
    if facet not in SPHERE.facets or not isinstance(barycentric, (list, tuple)) or len(barycentric) != 3:
        raise ValueError("declared triangular sphere facet and three barycentric coordinates required")
    weights = tuple(rational(q) for q in barycentric)
    if sum(weights) != 1 or any(q < 0 for q in weights):
        raise ValueError("nonnegative barycentric coordinates summing to one required")
    point = tuple(sum(weights[j]*SPHERE_VERTICES[v][i] for j, v in enumerate(facet)) for i in range(3))
    norm_squared = sum(x*x for x in point)
    if norm_squared <= 0:
        raise AssertionError("the tetrahedron boundary cannot contain the origin")
    return {"numerator": point, "normalizing_square": norm_squared}


def sphere_service(value):
    if not isinstance(value, dict) or set(value) != {"receiver", "inputs", "direction"}:
        raise ValueError("literal sphere receiver/inputs/direction required")
    if value["receiver"] != SPHERE_RECEIVER or value["direction"] not in ("whitney-to-aw", "aw-to-whitney"):
        raise ValueError("declared real-sphere triangulation and comparison direction required")
    rows = value["inputs"]
    if not isinstance(rows, list) or not 2 <= len(rows) <= 5:
        raise ValueError("sphere comparison arity 2..5 required")
    args = []
    for row in rows:
        if (not isinstance(row, dict) or set(row) != {"degree", "values"}
                or type(row["degree"]) is not int or row["degree"] not in (0, 1, 2)
                or not isinstance(row["values"], list)
                or len(row["values"]) != len(SPHERE.faces(row["degree"]))):
            raise ValueError("sphere homogeneous degree and exact rank values required")
        values = tuple(rational(x) for x in row["values"])
        if any(abs(q.numerator) > 10**6 or q.denominator > 10**6 for q in values):
            raise ValueError("numerator and denominator bound is 10^6")
        args.append(GlobalCochain(SPHERE, row["degree"], values))
    inverse = value["direction"] == "aw-to-whitney"
    output = global_f(*args, inverse=inverse)
    for face in SPHERE.facets:
        if not morphism_residual(tuple(a.restrict(face) for a in args), inverse=inverse).is_zero():
            raise AssertionError("native sphere facet comparison rejected")
    return {"schema": "Theory294SphereComparison-v1", "receiver": SPHERE_RECEIVER,
            "polynomial_zero_set": "x^2+y^2+z^2-1=0 over R", "coefficient": "Q",
            "carrier": "simplicial cochains via specified radial tetrahedron-boundary triangulation",
            "arity": len(args), "ordinary_output_degree": output.degree,
            "values": list(map(str, output.values)), "facewise_morphism_equations_zero": True,
            "strict_magma_transport": False, "algebraic_cycle_map": False,
            "de_Rham_or_full_bar_comparison": False, "automatic_promotions": 0}


@lru_cache(None)
def build_report(progress=None):
    if not __debug__:
        raise RuntimeError("audit requires assertions")
    notify = progress or (lambda _: None)
    report = {"schema": "Theory294HigherComparison-v1", "automatic_promotions": 0,
              "coefficient": "Q", "arity_bound": 5, "word_length_bound": 5,
              "lower_components_unchanged": True, "strict_magma_transport": False, "local": {}}
    for n in (1, 2):
        table, solve = comparison_table(n)
        notify(("solved", n, solve))
        checks = faces = inverse_checks = 0
        inverse_table = []
        for indexes in product(range(len(basis(n))), repeat=5):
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
                        faces += 1
        nonzero = [{"basis_indices": list(t), "degree": v.degree, "values": list(map(str, v.values))}
                   for t, v in sorted(table.items()) if not v.is_zero()]
        report["local"][str(n)] = {"arity5_basis_tuples": len(basis(n))**5,
            "linear_solver": solve, "morphism_checks": checks, "two_sided_inverse_checks": inverse_checks,
            "directed_edge_naturality_checks": faces, "nonzero_f5_count": len(nonzero),
            "nonzero_f5_table": nonzero, "nonzero_g5_count": len(inverse_table), "nonzero_g5_table": inverse_table}
        notify(("morphism_inverse_faces_checked", n, checks, faces))
    e0, _, u = basis(1)
    report["interval_witnesses"] = {"f5_u5": list(map(str, f(u, u, u, u, u).values)),
        "g5_u5": list(map(str, inverse_f(u, u, u, u, u).values)),
        "omit_f5_on_e0_u4": list(map(str, morphism_residual((e0, u, u, u, u), omit_highest=True).values)),
        "zero_f6_on_e0_u5": list(map(str, zero_sixth_extension_residual((e0, u, u, u, u, u)).values))}
    count = 0
    for n in (1, 2):
        for length in range(1, 6):
            for word in product(range(len(basis(n))), repeat=length):
                tensor = {word: Q(1)}
                for inverse in (False, True):
                    source, target = ("aw", "whitney") if inverse else ("whitney", "aw")
                    assert bar_differential(n, bar_map(n, tensor, inverse), target) == bar_map(n, bar_differential(n, tensor, source), inverse), (n, word, inverse)
                    assert bar_map(n, bar_map(n, tensor, inverse), not inverse) == tensor
                    assert not bar_differential(n, bar_differential(n, tensor, source), source)
                    assert deconcatenate(bar_map(n, tensor, inverse)) == tensor_square_map(n, deconcatenate(tensor), inverse)
                    count += 1
            notify(("bar_checked", n, length))
    report["truncated_bar"] = {"word_length_bound": 5, "chain_map_checks": count,
        "two_sided_inverse_checks": count, "differential_square_checks": count,
        "deconcatenation_checks": count, "full_bar_or_geometric_realization": False}
    units = 0
    for n in (1, 2):
        unit = Cochain(n, 0, (Q(1),)*(n+1))
        for others in product(basis(n), repeat=4):
            for pos in range(5):
                args = others[:pos]+(unit,)+others[pos:]
                assert f(*args).is_zero() and inverse_f(*args).is_zero()
                units += 2
    report["strict_unit_arity5_checks"] = units
    packet = {"receiver": SPHERE_RECEIVER, "direction": "whitney-to-aw",
              "inputs": [{"degree": 1, "values": [1]*6} for _ in range(5)]}
    forward = sphere_service(packet)
    packet["direction"] = "aw-to-whitney"
    backward = sphere_service(packet)
    report["sphere"] = {"forward": forward, "inverse": backward, "facets": SPHERE.facets,
        "cochain_ranks": [4, 6, 4], "vertices": SPHERE_VERTICES,
        "radial_map": "p -> p/sqrt(p.p) on boundary of convex tetrahedron containing origin strictly",
        "fundamental_cycle": "[1,2,3]-[0,2,3]+[0,1,3]-[0,1,2]",
        "scope": "topological triangulated Q-cochains, not scheme/Chow/de Rham or all-arity comparison"}
    report["ETP_boundary"] = {"new_ETP_edges": 0, "strict_law_transport": False,
        "Whitney_associator_e0_e0_u": "u/4", "underlying_Q_set_is_infinite": True,
        "pinned_full_ETP_reinterpreted_or_mutated": False}
    return report


if __name__ == "__main__":
    print(json.dumps(build_report(), indent=2, sort_keys=True))
