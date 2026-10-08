"""Exact local companions for Theory300's integral and native word lanes.

The actual field-automorphism extension and the universal native receiver
argument are written in theory300-native.md. Symbolic matrices are companions,
not substitutes for those premises. Nothing here writes or promotes evidence.
"""
from itertools import product

import sympy as sp


def _natural(value, positive=False):
    if type(value) is not int or value < int(positive):
        raise ValueError("an exact nonnegative integer is required")
    return value


def graph_polynomial(kind, x, y):
    """Actual affine-cube graph equations, x=z/(z-1)."""
    if kind == "C":
        return sp.expand(y*((2*x-1)**2-1)-(2*x-1)**2)
    if kind == "Cprime":
        return sp.expand(y*((3*x-2)**2-(2-x)**2)-(3*x-2)**2)
    if kind == "D":
        return sp.expand((x-1)*y-(3*x-2))
    raise ValueError("the named graph must be C, Cprime, or D")


def staircase_patterns():
    """Canonical affine face identifications, not numerical samples."""
    for dimension in range(5):
        seen = set()
        for labels in product(range(dimension+2), repeat=4):
            if not all(i+2 in labels for i in range(dimension)):
                continue
            rename, canonical = {}, []
            for label in labels:
                if label < 2:
                    canonical.append(label)
                else:
                    rename.setdefault(label, len(rename)+2)
                    canonical.append(rename[label])
            canonical = tuple(canonical)
            if canonical not in seen:
                seen.add(canonical)
                yield dimension, canonical


def staircase_audit(first="C", second="D"):
    variables = sp.symbols("q0:4")
    counts, failures = [0]*5, []
    for dimension, labels in staircase_patterns():
        counts[dimension] += 1
        coordinates = [sp.Integer(i) if i < 2 else variables[i-2]
                       for i in labels]
        f = graph_polynomial(first, *coordinates[:2])
        g = graph_polynomial(second, *coordinates[2:])
        if any(p != 0 and not p.free_symbols for p in (f, g)):
            continue
        bad = dimension == 0 or f == 0 or g == 0
        if not bad:
            bad = sp.Poly(sp.gcd(f, g), *variables[:dimension]).total_degree() > 0
        if bad:
            failures.append({"dimension": dimension, "labels": list(labels),
                             "first": str(f), "second": str(g)})
    return {"first": first, "second": second, "counts": counts,
            "patterns": sum(counts), "admissible": not failures,
            "failures": failures}


def boundary_correction():
    """Face valuations are literal integer multiplicities in the open cube."""
    t, x, y = sp.symbols("t x y")
    d = (t+2)/(t+1)
    assert sp.cancel(d.subs(t, x/(x-1))/(d.subs(t, x/(x-1))-1)
                     -(3*x-2)/(x-1)) == 0
    assert d.subs(t, 0) == 2 and sp.limit(d, t, sp.oo) == 1
    assert sp.factor(sp.together(d).as_numer_denom()[0]) == t+2
    assert sp.factor(sp.together(d).as_numer_denom()[1]) == t+1
    # Coordinate ordering [-2, -1, 2]; d=sum (-1)^(i-1)(face0-faceinf).
    c, moved, correction = sp.Matrix([0, -2, 0]), sp.Matrix([-2, 0, 2]), sp.Matrix([-1, 1, 1])
    assert moved-2*correction == c
    edge_c = graph_polynomial("C", x, 0)
    edge_d = graph_polynomial("D", x, 1)
    assert sp.factor(edge_c) == -(2*x-1)**2
    assert edge_d == 1-2*x
    assert sp.gcd(edge_c, edge_d) == 2*x-1
    return {"point_order": [-2, -1, 2], "dC": list(c), "dCprime": list(moved),
            "dD": list(correction), "corrected_boundary": list(moved-2*correction),
            "correction": "K=Cprime-2D", "equal_boundaries": True,
            "homotopy_supplied": False, "corrected_product_admissible": False,
            "hostile_edge": ["r", 0, "r", 1], "hostile_root": "1/2"}


def alternating_receiver(shifts):
    """Independent source shifts; adjacent embedding restrictions are retained.

    Inputs are exact SymPy expressions or Python integers, never parser strings,
    booleans, or floating point values. Every actual source specialization uses
    nonzero shifts in F. Symbolic variables parameterize that family.
    """
    if not isinstance(shifts, (tuple, list)) or not shifts:
        raise ValueError("a nonempty exact shift sequence is required")
    if any(isinstance(q, (bool, str, float)) or
           not isinstance(q, (int, sp.Expr)) for q in shifts):
        raise ValueError("shifts must be finite exact nonzero expressions")
    shifts = tuple(sp.sympify(q) for q in shifts)
    if any(q.has(sp.Float) or q.is_finite is not True or q.is_zero is not False
           for q in shifts):
        raise ValueError("shifts must be finite exact nonzero expressions")
    b, u, sv = sp.symbols("b u sv", nonzero=True)
    bs, us, ss = [b], [u], [sv]
    b_current, u_current, s_current = b, u, sv
    for shift in shifts:
        next_s = sp.expand(s_current+b_current*u_current)
        bs.append(b_current); us.append(-u_current); ss.append(next_s)
        b_current = sp.expand(b_current-shift/u_current)
        u_current, s_current = -u_current, next_s
        bs.append(b_current); us.append(u_current); ss.append(s_current)
    size = len(bs)

    def section(values):
        return sp.Matrix(size, size, lambda i, j:
                         values[i] if i == j else
                         values[j]-values[j-1] if i < j and j % 2 == 0 else 0)

    B, U, S = section(bs), sp.diag(*us), sp.diag(*ss)
    theta = (sp.eye(size)-U)/2
    e = theta*B-B*theta
    return {"b": b, "u": u, "s": sv, "shifts": shifts, "B": B,
            "U": U, "S": S, "theta": theta, "e": e,
            "b_even": tuple(bs[::2]), "s_even": tuple(ss[::2]),
            "section": section}


def word_matrix(receiver, indices):
    if not isinstance(indices, (tuple, list)) or not indices:
        raise ValueError("a nonempty word is required")
    for index in indices:
        _natural(index)
    if len(indices) > len(receiver["shifts"]):
        raise ValueError("word exceeds the finite receiver level")
    value = sp.eye(receiver["B"].rows)
    for index in indices:
        value = value*receiver["e"]*receiver["B"]**index
    return value


def right_action_symbols(n):
    _natural(n, positive=True)
    b, u, sv = sp.symbols("b u sv", nonzero=True)
    variables = sp.symbols(f"Y1:{n+1}")
    right_s = sv+u*(b+sum((-1)**j*variables[j-1] for j in range(1, n)))
    return {"variables": variables, "b": variables[-1],
            "theta": (1-(-1)**n*u)/2, "u": (-1)**n*u,
            "s": sp.expand(right_s)}


def native_word_checks(max_level=3, max_exponent=2):
    _natural(max_level, positive=True); _natural(max_exponent)
    rows = []
    for n in range(1, max_level+1):
        shifts = sp.symbols(f"lambda1:{n+1}", nonzero=True)
        receiver = alternating_receiver(shifts)
        b, u, sv = receiver["b"], receiver["u"], receiver["s"]
        e, B, S, theta = (receiver[key] for key in ("e", "B", "S", "theta"))
        assert all(sp.cancel(v) == 0 for v in S*B-B*S-B*e)
        assert all(sp.cancel(v) == 0 for v in e*receiver["U"]+receiver["U"]*e)
        for j, shift in enumerate(shifts):
            assert sp.cancel(e[2*j, 2*j+2]-shift) == 0
        jacobian = sp.Matrix(receiver["b_even"][1:]).jacobian(shifts)
        determinant = sp.factor(jacobian.det())
        assert determinant == (-1)**(n*(n+1)//2)/u**n
        action = right_action_symbols(n)
        substitutions = dict(zip(action["variables"], receiver["b_even"][1:]))
        assert sp.cancel(action["s"].subs(substitutions)-receiver["s_even"][-1]) == 0
        checked = 0
        for indices in product(range(max_exponent+1), repeat=n):
            word = word_matrix(receiver, indices)
            expected = sp.prod(shifts)*sp.prod(receiver["b_even"][j+1]**index
                                              for j, index in enumerate(indices))
            assert sp.cancel(word[0, 2*n]-expected) == 0
            assert all(value == 0 for i in range(2*n+1) for j in range(2*n+1)
                       if (i, j) != (0, 2*n) for value in [word[i, j]])
            assert sp.cancel((word*theta)[0, 2*n]-action["theta"]*expected) == 0
            assert sp.cancel((word*B)[0, 2*n]-receiver["b_even"][-1]*expected) == 0
            checked += 1
        rows.append({"level": n, "words_checked": checked,
                     "shift_to_right_b_jacobian": str(determinant),
                     "right_s": str(action["s"]), "right_theta": str(action["theta"])})
    shifts = sp.symbols("lambda1 lambda2", nonzero=True)
    receiver = alternating_receiver(shifts)
    e, B = receiver["e"], receiver["B"]
    defect = sp.factor((e*e*B-B*e*e)[0, 4])
    expected = shifts[0]*shifts[1]*(shifts[1]-shifts[0])/receiver["u"]
    assert sp.cancel(defect-expected) == 0
    assert defect.subs(shifts[1], shifts[0]) == 0
    return {"levels": rows, "same_shift_blind_defect": str(defect),
            "all_degree_authority": "written independent-automorphism and polynomial proof",
            "spans_whole_associated_graded": False, "full_right_H_closure": False}


def checks():
    correction = boundary_correction()
    audits = [staircase_audit("C", name) for name in ("Cprime", "D")]
    assert audits[0]["admissible"]
    assert len(audits[1]["failures"]) == 1
    assert audits[1]["failures"][0]["labels"] == [2, 0, 2, 1]
    return {"schema": "Theory300NativeChecks-v1", "automatic_promotions": 0,
            "boundary_correction": correction, "staircase_audits": audits,
            "native_words": native_word_checks()}


if __name__ == "__main__":
    import json
    print(json.dumps(checks(), indent=2, default=str))
