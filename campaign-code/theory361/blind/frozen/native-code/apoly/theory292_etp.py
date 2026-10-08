"""Actual identity-linear Whitney -> AW higher comparison through arity three.

The higher components are rational linear solves of the shifted morphism
equations with literal face compatibility. They are not strict magma maps.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import json

import theory291_etp as previous_etp
from theory292_coherence import (
    Cochain, Complex, GlobalCochain, b, basis, components, glue, parity_sign,
    parse_inputs, simplex_cochain_pullback, simplices, zero,
)


def aw(left, right):
    if left.n != right.n:
        raise ValueError("one simplex receiver required")
    degree = left.degree+right.degree
    if not 0 <= degree <= left.n or min(left.degree, right.degree) < 0:
        return zero(left.n, degree)
    a = dict(zip(simplices(left.n, left.degree), left.values))
    z = dict(zip(simplices(right.n, right.degree), right.values))
    return Cochain(left.n, degree,
                   tuple(a[sigma[:left.degree+1]]*z[sigma[left.degree:]]
                         for sigma in simplices(left.n, degree)))


def aw_b(*args):
    if len(args) == 1:
        return -args[0].d()
    if len(args) == 2:
        return aw(*args).scale(parity_sign(args[0].degree))
    return zero(args[0].n, sum(a.degree for a in args)-len(args)+2)


def solve_rational(rows, variables):
    """Deterministic sparse RREF; free coefficients are explicitly set to zero."""
    pivots = {}
    for coefficients, value in rows:
        row = {i: Q(q) for i, q in coefficients.items() if q}
        rhs = Q(value)
        for p in sorted(pivots):
            if p in row:
                scale = row[p]
                old, old_rhs = pivots[p]
                for i, q in old.items():
                    row[i] = row.get(i, Q(0))-scale*q
                    if not row[i]:
                        row.pop(i)
                rhs -= scale*old_rhs
        if not row:
            if rhs:
                raise ValueError("inconsistent native higher-map equation")
            continue
        p = min(row)
        scale = row[p]
        pivots[p] = ({i: q/scale for i, q in row.items()}, rhs/scale)
    solution = [Q(0)]*variables
    for p in sorted(pivots, reverse=True):
        row, rhs = pivots[p]
        solution[p] = rhs-sum((q*solution[i] for i, q in row.items() if i != p), Q(0))
    assert all(sum((q*solution[i] for i, q in row.items()), Q(0)) == rhs for row, rhs in rows)
    return tuple(solution), len(pivots)


def comparison_rhs(args):
    """RHS of b1 f_n - f_n B1 = f_<n B_W - b2_AW(F_<n,F_<n)."""
    arity = len(args)
    out = zero(args[0].n, sum(a.degree for a in args)-arity+2)
    for k in range(2, arity+1):
        for j in range(arity-k+1):
            sign = parity_sign(sum(a.degree-1 for a in args[:j]))
            out = out+f(*(args[:j]+(b(*args[j:j+k]),)+args[j+k:])).scale(sign)
    for split in range(1, arity):
        out = out-aw_b(f(*args[:split]), f(*args[split:]))
    return out


def prescribed_boundary(n, indexes):
    args = tuple(basis(n)[i] for i in indexes)
    degree = sum(a.degree for a in args)-len(args)+1
    if degree == 0 or not 0 <= degree <= n or n == 1:
        return zero(n, degree)
    if n == 2 and degree == 1:
        return Cochain(2, 1, tuple(f(*(simplex_cochain_pullback(a, edge) for a in args)).values[0]
                                   for edge in simplices(2, 1)))
    return zero(n, degree)


@lru_cache(None)
def comparison_table(n, arity):
    if n not in (1, 2) or arity not in (2, 3):
        raise ValueError("bounded comparison supports dimensions 1,2 and arities 2,3")
    tuples = tuple(product(range(len(basis(n))), repeat=arity))
    unknowns = tuple(t for t in tuples if sum(basis(n)[i].degree for i in t) == n+arity-1)
    address = {t: i for i, t in enumerate(unknowns)}
    rows = []
    for indexes in tuples:
        args = tuple(basis(n)[i] for i in indexes)
        if sum(a.degree for a in args) != n+arity-2:
            continue
        coefficients = {}
        for j, a in enumerate(args):
            sign = parity_sign(sum(x.degree-1 for x in args[:j]))
            for i, q in components(a.d()):
                key = address[indexes[:j]+(i,)+indexes[j+1:]]
                coefficients[key] = coefficients.get(key, Q(0))+sign*q
        rhs = comparison_rhs(args)+prescribed_boundary(n, indexes).d()
        rows.append((coefficients, rhs.values[0]))
    solution, rank = solve_rational(rows, len(unknowns))
    table = {}
    for indexes in tuples:
        if indexes in address:
            table[indexes] = Cochain(n, n, (solution[address[indexes]],))
        else:
            table[indexes] = prescribed_boundary(n, indexes)
    return table, {"unknown_top_coefficients": len(unknowns), "equations": len(rows),
                   "rank": rank, "free_coefficients_set_to_zero": len(unknowns)-rank,
                   "variable_order": "lexicographic homogeneous basis tuples"}


def f(*args):
    if not 1 <= len(args) <= 3 or len({a.n for a in args}) != 1:
        raise ValueError("same receiver, comparison arity 1..3 required")
    if len(args) == 1:
        return args[0]
    degree = sum(a.degree for a in args)-len(args)+1
    out = zero(args[0].n, degree)
    if any(a.is_zero() for a in args) or not 0 <= degree <= args[0].n:
        return out
    table, _ = comparison_table(args[0].n, len(args))
    for choices in product(*(components(a) for a in args)):
        coefficient = Q(1)
        for _, q in choices:
            coefficient *= q
        out = out+table[tuple(i for i, _ in choices)].scale(coefficient)
    return out


def inverse_f(*args):
    if len(args) == 1:
        return args[0]
    if len(args) == 2:
        return -f(*args)
    if len(args) == 3:
        a, z, w = args
        return -f(*args)+f(f(a, z), w)+f(a, f(z, w))
    raise ValueError("inverse comparison arity 1..3 required")


def composition_residual(args, reverse=False):
    """Higher coefficients of F G-id or G F-id, in arities two and three."""
    outer, inner = (inverse_f, f) if reverse else (f, inverse_f)
    out = outer(*args)+inner(*args)
    if len(args) == 3:
        a, z, w = args
        out = out+outer(inner(a, z), w)+outer(a, inner(z, w))
    return out


def morphism_residual(args, inverse=False, omit_highest=False):
    """Projection to output length one of B_target F - F B_source."""
    source, target, operation = (aw_b, b, inverse_f) if inverse else (b, aw_b, f)
    arity = len(args)
    def component(*xs):
        return zero(xs[0].n, sum(a.degree for a in xs)-len(xs)+1) if omit_highest and len(xs) == arity else operation(*xs)
    out = target(component(*args))
    for split in range(1, arity):
        out = out+target(component(*args[:split]), component(*args[split:]))
    if inverse and arity == 3:
        out = out+target(*(component(a) for a in args))
    for k in range(1, arity+1):
        for j in range(arity-k+1):
            sign = parity_sign(sum(a.degree-1 for a in args[:j]))
            out = out-component(*(args[:j]+(source(*args[j:j+k]),)+args[j+k:])).scale(sign)
    return out


def global_f(*args, inverse=False):
    if not args or len({a.complex for a in args}) != 1:
        raise ValueError("one named complex required")
    k = args[0].complex
    operation = inverse_f if inverse else f
    return glue(k, tuple(operation(*(a.restrict(face) for a in args)) for face in k.facets))


def add_tensor(out, word, coefficient):
    out[word] = out.get(word, Q(0))+coefficient
    if not out[word]:
        out.pop(word)


def bar_differential(n, tensor, product_kind):
    """Actual noncounital tensor-coalgebra differential, word length <=3."""
    if product_kind not in ("aw", "whitney"):
        raise ValueError("explicit product kind required")
    operation = aw_b if product_kind == "aw" else b
    out = {}
    for word, coefficient in tensor.items():
        if not 1 <= len(word) <= 3:
            raise ValueError("bar comparison has word-length bound three")
        args = tuple(basis(n)[i] for i in word)
        for k in range(1, len(word)+1):
            for j in range(len(word)-k+1):
                sign = parity_sign(sum(a.degree-1 for a in args[:j]))
                for index, q in components(operation(*args[j:j+k])):
                    add_tensor(out, word[:j]+(index,)+word[j+k:], coefficient*sign*q)
    return out


def compositions(n):
    if n == 0:
        yield ()
    else:
        for k in range(1, n+1):
            for rest in compositions(n-k):
                yield (k,)+rest


def bar_map(n, tensor, inverse=False):
    """Ordered-partition coalgebra map assembled from the actual f1,f2,f3."""
    operation = inverse_f if inverse else f
    out = {}
    for word, coefficient in tensor.items():
        if not 1 <= len(word) <= 3:
            raise ValueError("bar comparison has word-length bound three")
        for cuts in compositions(len(word)):
            offset, factors = 0, []
            for size in cuts:
                factors.append(components(operation(*(basis(n)[i] for i in word[offset:offset+size]))))
                offset += size
            for choices in product(*factors):
                q = coefficient
                for _, scale in choices:
                    q *= scale
                add_tensor(out, tuple(i for i, _ in choices), q)
    return out


def service(value):
    if not isinstance(value, dict) or set(value) != {"dimension", "inputs", "direction"}:
        raise ValueError("exact dimension/inputs/direction fields required")
    direction = value["direction"]
    if direction not in ("whitney-to-aw", "aw-to-whitney"):
        raise ValueError("explicit higher-map direction required; no strict magma cast")
    rows = value["inputs"]
    if not isinstance(rows, list) or len(rows) not in (2, 3):
        raise ValueError("higher comparison arity 2 or 3 required")
    args = parse_inputs({"dimension": value["dimension"], "inputs": rows}, len(rows))
    inverse = direction == "aw-to-whitney"
    output = (inverse_f if inverse else f)(*args)
    if not morphism_residual(args, inverse=inverse).is_zero():
        raise AssertionError("native higher comparison rejected")
    return {"schema": "Theory292HigherComparisonCertificate-v1", "direction": direction,
            "dimension": output.n, "coefficient": "Q", "ordinary_output_degree": output.degree,
            "arity": len(args), "higher_map_values": list(map(str, output.values)),
            "morphism_residual_zero": True, "linear_component": "identity",
            "strict_magma_transport": False, "automatic_promotions": 0,
            "native_binding": "supplied literal ordered simplex cochains only"}


def build_report():
    if not __debug__:
        raise RuntimeError("audit requires assertions")
    report = {"schema": "Theory292HigherComparison-v1", "automatic_promotions": 0,
              "coefficient": "Q", "arity_bound": 3, "linear_component": "identity",
              "directions": ["whitney-to-aw", "aw-to-whitney"], "local": {}}
    for n in (1, 2):
        checks, face_checks, inverse_checks = 0, 0, 0
        data = {}
        for arity in (2, 3):
            table, solve = comparison_table(n, arity)
            nonzero, omission = 0, None
            for indexes in product(range(len(basis(n))), repeat=arity):
                args = tuple(basis(n)[i] for i in indexes)
                assert morphism_residual(args).is_zero(), (n, indexes, 'forward')
                assert morphism_residual(args, inverse=True).is_zero(), (n, indexes, 'inverse')
                checks += 2
                assert composition_residual(args).is_zero(), (n, indexes, 'FG')
                assert composition_residual(args, reverse=True).is_zero(), (n, indexes, 'GF')
                inverse_checks += 2
                if not f(*args).is_zero():
                    nonzero += 1
                if omission is None:
                    bad = morphism_residual(args, omit_highest=True)
                    if not bad.is_zero():
                        omission = {"basis_indices": list(indexes), "residual": list(map(str, bad.values))}
                if n == 2:
                    for edge in simplices(2, 1):
                        assert simplex_cochain_pullback(f(*args), edge) == f(*(simplex_cochain_pullback(a, edge) for a in args))
                        assert simplex_cochain_pullback(inverse_f(*args), edge) == inverse_f(*(simplex_cochain_pullback(a, edge) for a in args))
                        face_checks += 2
            data[str(arity)] = {"basis_tuples": len(basis(n))**arity,
                "nonzero_forward_components": nonzero, "linear_solver": solve, "omit_highest_hostile": omission,
                "nonzero_forward_table": [{"basis_indices": list(indexes), "degree": value.degree,
                    "values": list(map(str, value.values))} for indexes, value in sorted(table.items())
                    if not value.is_zero()]}
        report["local"][str(n)] = {"morphism_equations_checked": checks,
                                    "inverse_composition_equations_checked": inverse_checks,
                                    "edge_naturality_equations_checked": face_checks, "arities": data}
    edge = basis(1)[2]
    report["interval_higher_components"] = {
        "f2_u_u": list(map(str, f(edge, edge).values)),
        "f3_u_u_u": list(map(str, f(edge, edge, edge).values)),
        "g2_u_u": list(map(str, inverse_f(edge, edge).values)),
        "g3_u_u_u": list(map(str, inverse_f(edge, edge, edge).values))}
    k = Complex(((0, 1, 2), (1, 2, 3)))
    dense = tuple(GlobalCochain(k, 1, tuple(Q(j+i+1, i+2) for j in range(len(k.faces(1))))) for i in range(3))
    report["shared_edge_global_comparison"] = {"facets": k.facets,
        "f3_dense_values": list(map(str, global_f(*dense).values)),
        "g3_dense_values": list(map(str, global_f(*dense, inverse=True).values)),
        "proof": "exact local face equations and jointly injective facet restrictions"}
    bar_checks = 0
    for n in (1, 2):
        for length in range(1, 4):
            for word in product(range(len(basis(n))), repeat=length):
                tensor = {word: Q(1)}
                for inverse in (False, True):
                    source, target = ("aw", "whitney") if inverse else ("whitney", "aw")
                    assert bar_differential(n, bar_map(n, tensor, inverse), target) == bar_map(n, bar_differential(n, tensor, source), inverse)
                    assert bar_map(n, bar_map(n, tensor, inverse), not inverse) == tensor
                    assert not bar_differential(n, bar_differential(n, tensor, source), source)
                    bar_checks += 1
    report["truncated_bar"] = {"word_length_bound": 3, "chain_map_checks": bar_checks,
        "two_sided_inverse_checks": bar_checks, "differential_square_checks": bar_checks,
        "receiver": "noncounital tensor coalgebra on shifted simplex cochains, lengths1..3",
        "full_bar_or_geometric_link_realization": False}
    unit_checks = 0
    for n in (1, 2):
        unit = Cochain(n, 0, (Q(1),)*(n+1))
        for arity in (2, 3):
            for others in product(basis(n), repeat=arity-1):
                for pos in range(arity):
                    args = others[:pos]+(unit,)+others[pos:]
                    assert f(*args).is_zero() and inverse_f(*args).is_zero()
                    unit_checks += 2
    report["strict_unit_higher_component_checks"] = unit_checks
    from theory290_coherence import associator
    e0, _, u01 = basis(1)
    assert associator(e0, e0, u01).values == (Q(1, 4),)
    assert aw(e0, u01).values == (Q(1),) and aw(u01, e0).is_zero()
    try:
        previous_etp.interpreted_implication(k, 63, 1692, "finite")
    except ValueError:
        finite_rejected = True
    else:
        raise AssertionError("infinite Q carrier accepted finite-magma transport")
    report["ETP_boundary"] = {
        "strict_AW_E4512": previous_etp.law_certificate(k, 4512),
        "Whitney_E4512_false": "associator(e0,e0,u01)=u01/4",
        "higher_comparison_does_not_transport_strict_magma_laws": True,
        "finite_model_cast_rejected": finite_rejected,
        "new_ETP_edges_claimed": 0}
    return report


if __name__ == "__main__":
    print(json.dumps(build_report(), indent=2, sort_keys=True))
