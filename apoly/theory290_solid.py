"""Finite selected-law companions for written native order-two arguments.

None of these rational algebras is the actual E1 or a quotient of it.
The native I-adic presentation is a written infinite-field theorem, not a
claim that these fixtures evaluate infinite fields or prove nonvanishing.
"""
from copy import deepcopy
from fractions import Fraction
import json

try:
    from . import theory290_search as order2
except ImportError:
    import theory290_search as order2

sq = order2.sq


def _zero_table(a, b, c):
    return [[[Fraction(0) for _ in range(c)] for _ in range(b)] for _ in range(a)]


def _from_table(table, blocks, unit, names, source_id):
    n, m, k = blocks
    hs, js, ns = list(range(n)), list(range(n, n + m)), list(range(n + m, n + m + k))
    cut = lambda aa, bb, cc: sq._encode([[[table[a][b][c] for c in cc] for b in bb] for a in aa])
    result = {"schema": "Theory290FilteredOrderTwoInput-v1", "coefficient": "Q",
              "source_scope": {"kind": "selected-laws", "source_id": source_id,
                               "selected_laws": ["unital associative rational algebra", "I^3=0", "N=I^2", "literal regular multiplication"]},
              "base": {"basis": names[:n], "multiplication": cut(hs, hs, hs), "unit": sq._encode(unit[:n])},
              "first_layer": {"basis": names[n:n+m], "left": cut(hs, js, js), "right": cut(js, hs, js)},
              "second_layer": {"basis": names[n+m:], "left": cut(hs, ns, ns), "right": cut(ns, hs, ns)},
              "first_cocycle": cut(hs, hs, js), "second_cocycle": cut(hs, hs, ns),
              "ideal_product": cut(js, js, ns), "left_correction": cut(hs, js, ns),
              "right_correction": cut(js, hs, ns), "element": sq._encode(sq._basis(n+m+k)[n]),
              "side": "left", "right_order": "opposite"}
    return result


def polynomial_example():
    """Literal Q[t]/t^6 with I=(t^2); action corrections are essential."""
    table = _zero_table(6, 6, 6)
    for i in range(6):
        for j in range(6):
            if i + j < 6:
                table[i][j][i+j] = Fraction(1)
    return _from_table(table, (2, 2, 2), sq._basis(6)[0],
                       ["1", "t", "t2", "t3", "t4", "t5"], "selected-Q[t]/(t^6)-I=(t^2)")


def triangular_example():
    """UT3(Q), radical I, noncentral J; e12*e23=e13 survives."""
    pairs = [(0, 0), (1, 1), (2, 2), (0, 1), (1, 2), (0, 2)]
    table = _zero_table(6, 6, 6)
    for i, (a, b) in enumerate(pairs):
        for j, (c, d) in enumerate(pairs):
            if b == c:
                table[i][j][pairs.index((a, d))] = Fraction(1)
    return _from_table(table, (3, 2, 1), tuple(map(Fraction, [1, 1, 1, 0, 0, 0])),
                       ["e11", "e22", "e33", "e12", "e23", "e13"], "selected-upper-triangular-3x3-Q")


def obstructed_deformation_example():
    """H=Q[x,y]/(x,y)^2; f(x,y)=x is a nonintegrable 2-cocycle.

    J and N are regular H bimodules, mu=H product, lambda=rho=f.
    All mixed shapes pass. HHH gives the incompatible equations
    g(y,y)_1=1 from (x,y,y) and g(y,y)_1=0 from (y,y,x).
    """
    t = _zero_table(3, 3, 3)
    for i in range(3):
        t[0][i][i] = t[i][0][i] = Fraction(1)
    f = _zero_table(3, 3, 3)
    f[1][2][1] = Fraction(1)
    names = ["1", "x", "y"]
    return {"schema": "Theory290FilteredOrderTwoInput-v1", "coefficient": "Q",
            "source_scope": {"kind": "selected-laws", "source_id": "selected-radical-square-zero-two-generator-deformation",
                             "selected_laws": ["H=Q[x,y]/(x,y)^2", "f(x,y)=x; all other normalized values zero", "central parameter through degree two"]},
            "base": {"basis": names, "multiplication": sq._encode(t), "unit": [[1, 1], [0, 1], [0, 1]]},
            "first_layer": {"basis": ["e", "ex", "ey"], "left": sq._encode(t), "right": sq._encode(t)},
            "second_layer": {"basis": ["e2", "e2x", "e2y"], "left": sq._encode(t), "right": sq._encode(t)},
            "first_cocycle": sq._encode(f), "second_cocycle": sq._encode(_zero_table(3, 3, 3)),
            "ideal_product": sq._encode(t), "left_correction": sq._encode(f), "right_correction": sq._encode(f),
            "element": sq._encode(sq._basis(9)[3]), "side": "left", "right_order": "opposite"}


def run_companions():
    polynomial, triangular, obstructed = polynomial_example(), triangular_example(), obstructed_deformation_example()
    naive = deepcopy(polynomial)
    naive["left_correction"] = sq._encode(_zero_table(2, 2, 2))
    naive["right_correction"] = sq._encode(_zero_table(2, 2, 2))
    wrong_g = deepcopy(triangular)
    # Normalized because each linear functional kills (1,1,1).
    a, b = [1, -1, 0], [1, -1, 0]
    wrong_g["second_cocycle"] = [[[[a[i] * b[j], 1]] for j in range(3)] for i in range(3)]
    return {"schema": "Theory290SelectedLawCompanions-v1", "automatic_promotions": 0,
            "native_ring_evaluated": False, "native_I2_mod_I3_nonvanishing_claimed": False,
            "polynomial": order2.check_filtered_extension(polynomial),
            "triangular": order2.check_filtered_extension(triangular),
            "mixed_obstruction": order2.solve_second_cocycle(naive),
            "nonintegrable_cocycle": order2.solve_second_cocycle(obstructed),
            "wrong_second_cocycle": order2.check_filtered_extension(wrong_g),
            "second_cocycle_repair": order2.solve_second_cocycle(wrong_g),
            "feedback": [{"phase": "question", "input_sha256": sq._digest(polynomial), "claim": "Does deleting mixed corrections preserve this same filtered algebra?"},
                         {"phase": "proposal", "input_sha256": sq._digest(naive), "change": "delete lambda and rho only"},
                         {"phase": "probe", "outcome": "mixed-shape obstruction; gamma cannot fix"},
                         {"phase": "repair", "input_sha256": sq._digest(polynomial), "change": "restore separately supplied lambda and rho from direct multiplication"},
                         {"phase": "feedback", "outcome": "exact associative selected-law receiver; not native E1"}]}


if __name__ == "__main__":
    print(json.dumps(run_companions(), indent=2, sort_keys=True))
