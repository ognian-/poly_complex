"""Pure exact finite Q square-zero extensions from fully supplied tables.

No presentation quotient, source binding, filesystem access, learning, or atlas
promotion occurs in check_square_zero_extension. Table convention: xy means x
on the left. Right regular matrices satisfy R(xy)=R(y)R(x).
"""
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
import json
import math


def _fields(x, names):
    if type(x) is not dict or set(x) != set(names):
        raise ValueError("strict-fields: expected " + ",".join(sorted(names)))


def _list(x, n):
    if type(x) is not list or len(x) != n:
        raise ValueError("table-shape: expected length " + str(n))
    return x


def _scalar(x):
    _list(x, 2)
    a, b = x
    if type(a) is not int or type(b) is not int or not -128 <= a <= 128 or not 1 <= b <= 32:
        raise ValueError("scalar-bound: literal rational integer pair required")
    if math.gcd(a, b) != 1:
        raise ValueError("scalar-normal-form: rational pair must be reduced")
    return Fraction(a, b)


def _vector(x, n):
    return tuple(_scalar(a) for a in _list(x, n))


def _table(x, a, b, c):
    return tuple(tuple(_vector(v, c) for v in _list(row, b)) for row in _list(x, a))


def _names(x):
    if type(x) is not list or not 1 <= len(x) <= 4:
        raise ValueError("dimension-bound: each basis has dimension 1..4")
    if any(type(s) is not str or not s or len(s) > 40 for s in x) or len(set(x)) != len(x):
        raise ValueError("basis-names: distinct nonempty bounded strings required")
    return tuple(x)


def _zero(n):
    return (Fraction(0),) * n


def _basis(n):
    return tuple(tuple(Fraction(i == j) for j in range(n)) for i in range(n))


def _add(*vs):
    return tuple(sum(xs, Fraction(0)) for xs in zip(*vs))


def _neg(v):
    return tuple(-x for x in v)


def _bilinear(table, x, y):
    answer = [Fraction(0)] * len(table[0][0])
    for i, a in enumerate(x):
        if a:
            for j, b in enumerate(y):
                if b:
                    for k, c in enumerate(table[i][j]):
                        if c:
                            answer[k] += a * b * c
    return tuple(answer)


def _require_equal(a, b, guard):
    if a != b:
        raise ValueError(guard + ": exact supplied table identity fails")


def _encode(x):
    if isinstance(x, Fraction):
        return [x.numerator, x.denominator]
    if isinstance(x, (list, tuple)):
        return [_encode(v) for v in x]
    return x


def _digest(x):
    return sha256(json.dumps(x, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def _linear_system(rows, rhs):
    """Exact RREF; retain a dual inconsistency witness rather than just rank."""
    nr, nc = len(rows), len(rows[0])
    a = [list(row) + [b] for row, b in zip(rows, rhs)]
    combinations = [list(v) for v in _basis(nr)]
    pivots, pivot_row = [], 0
    for col in range(nc):
        hit = next((i for i in range(pivot_row, nr) if a[i][col]), None)
        if hit is None:
            continue
        a[pivot_row], a[hit] = a[hit], a[pivot_row]
        combinations[pivot_row], combinations[hit] = combinations[hit], combinations[pivot_row]
        c = a[pivot_row][col]
        a[pivot_row] = [v / c for v in a[pivot_row]]
        combinations[pivot_row] = [v / c for v in combinations[pivot_row]]
        for i in range(nr):
            if i != pivot_row and a[i][col]:
                c = a[i][col]
                a[i] = [v - c * w for v, w in zip(a[i], a[pivot_row])]
                combinations[i] = [v - c * w for v, w in zip(combinations[i], combinations[pivot_row])]
        pivots.append(col)
        pivot_row += 1
        if pivot_row == nr:
            break
    inconsistent = next((i for i in range(nr) if not any(a[i][:nc]) and a[i][-1]), None)
    if inconsistent is not None:
        witness = tuple(v / a[inconsistent][-1] for v in combinations[inconsistent])
        assert all(sum(witness[i] * rows[i][j] for i in range(nr)) == 0 for j in range(nc))
        assert sum(witness[i] * rhs[i] for i in range(nr)) == 1
        return {"status": "nonsplit-algebra", "rank": len(pivots),
                "dual_obstruction": _encode(witness), "section": None}
    solution = [Fraction(0)] * nc
    for i, col in enumerate(pivots):
        solution[col] = a[i][-1]
    assert all(sum(c * x for c, x in zip(row, solution)) == b for row, b in zip(rows, rhs))
    return {"status": "split-algebra", "rank": len(pivots),
            "solution_dimension": nc - len(pivots), "dual_obstruction": None,
            "section": _encode(solution)}


def _splitting(t, left, right, f, unit):
    n, m = len(t), len(f[0][0])
    ea = _basis(n)
    em = _basis(m)
    rows, rhs, labels = [], [], []
    # h_i has m coordinates. delta h(a,b)=a h(b)-h(ab)+h(a)b.
    for i in range(n):
        for j in range(n):
            for k in range(m):
                row = []
                for s in range(n):
                    for v in range(m):
                        c = left[i][v][k] if j == s else Fraction(0)
                        c += right[v][j][k] if i == s else Fraction(0)
                        c -= t[i][j][s] if k == v else Fraction(0)
                        row.append(c)
                rows.append(tuple(row)); rhs.append(-f[i][j][k])
                labels.append(["multiplicativity", i, j, k])
    for k in range(m):
        rows.append(tuple(unit[s] if v == k else Fraction(0) for s in range(n) for v in range(m)))
        rhs.append(Fraction(0)); labels.append(["unit", k])
    result = _linear_system(rows, rhs)
    result.update(equation="delta(h)=-f; h(1)=0", variables=n * m,
                  equations=len(rows), equation_labels=labels,
                  coefficient_matrix=_encode(rows), rhs=_encode(rhs))
    if result["section"] is not None:
        flat = tuple(Fraction(*x) for x in result["section"])
        h = tuple(flat[i * m:(i + 1) * m] for i in range(n))
        result["section"] = _encode(h)
        result["section_convention"] = "s(a)=(a,h(a)); identity on quotient and ideal"
    return result


def _matrix(table, x, side):
    e = _basis(len(table))
    cols = [_bilinear(table, x, v) if side == "left" else _bilinear(table, v, x) for v in e]
    return tuple(tuple(cols[j][i] for j in range(len(e))) for i in range(len(e)))


def _matmul(a, b):
    n = len(a)
    return tuple(tuple(sum((a[i][k] * b[k][j] for k in range(n)), Fraction(0))
                       for j in range(n)) for i in range(n))


def _sparse(a):
    return [[i, j, _encode(c)] for i, row in enumerate(a) for j, c in enumerate(row) if c]


def check_square_zero_extension(value):
    """Validate every supplied axiom, construct A plus_f M, and test action.

    Dimensions are each 1..4 over Q, scalar pairs reduced with |num|<=128,
    1<=den<=32. No interpretation of an invalid table as a quotient occurs.
    The selected observer status never erases exact element coordinates.
    """
    _fields(value, {"coefficient", "receiver", "element", "observer", "side", "right_order"})
    if type(value["coefficient"]) is not str or value["coefficient"] != "Q":
        raise ValueError("coefficient: exactly Q required")
    for key, allowed in (("observer", {"regular", "constituents"}),
                         ("side", {"left", "right"}), ("right_order", {"opposite", "same"})):
        if type(value[key]) is not str or value[key] not in allowed:
            raise ValueError(key + ": invalid literal choice")
    if value["right_order"] != "opposite":
        raise ValueError("right-variance: R(xy)=R(y)R(x), opposite order required")
    r = value["receiver"]
    _fields(r, {"algebra", "bimodule", "cocycle"})
    _fields(r["algebra"], {"basis", "multiplication", "unit"})
    _fields(r["bimodule"], {"basis", "left", "right"})
    names = _names(r["algebra"]["basis"])
    mnames = _names(r["bimodule"]["basis"])
    n, m = len(names), len(mnames)
    t = _table(r["algebra"]["multiplication"], n, n, n)
    u = _vector(r["algebra"]["unit"], n)
    left = _table(r["bimodule"]["left"], n, m, m)
    right = _table(r["bimodule"]["right"], m, n, m)
    f = _table(r["cocycle"], n, n, m)
    x = _vector(value["element"], n + m)
    ea, em = _basis(n), _basis(m)
    mul = lambda a, b: _bilinear(t, a, b)
    lm = lambda a, v: _bilinear(left, a, v)
    rm = lambda v, a: _bilinear(right, v, a)
    coc = lambda a, b: _bilinear(f, a, b)
    for a in ea:
        _require_equal(mul(u, a), a, "base-left-unit")
        _require_equal(mul(a, u), a, "base-right-unit")
        for b in ea:
            for c in ea:
                _require_equal(mul(mul(a, b), c), mul(a, mul(b, c)), "base-associativity")
    for v in em:
        _require_equal(lm(u, v), v, "module-left-unit")
        _require_equal(rm(v, u), v, "module-right-unit")
        for a in ea:
            for b in ea:
                _require_equal(lm(mul(a, b), v), lm(a, lm(b, v)), "module-left-associativity")
                _require_equal(rm(rm(v, a), b), rm(v, mul(a, b)), "module-right-associativity")
                _require_equal(rm(lm(a, v), b), lm(a, rm(v, b)), "module-mixed-compatibility")
    for a in ea:
        _require_equal(coc(u, a), _zero(m), "cocycle-left-normalization")
        _require_equal(coc(a, u), _zero(m), "cocycle-right-normalization")
        for b in ea:
            for c in ea:
                d = _add(lm(a, coc(b, c)), _neg(coc(mul(a, b), c)),
                         coc(a, mul(b, c)), _neg(rm(coc(a, b), c)))
                _require_equal(d, _zero(m), "cocycle-closure")
    d = n + m
    eb = _basis(d)
    extmul = lambda a, b: mul(a[:n], b[:n]) + _add(lm(a[:n], b[n:]), rm(a[n:], b[:n]), coc(a[:n], b[:n]))
    ext = tuple(tuple(extmul(a, b) for b in eb) for a in eb)
    one = u + _zero(m)
    for a in eb:
        _require_equal(extmul(one, a), a, "extension-left-unit")
        _require_equal(extmul(a, one), a, "extension-right-unit")
        for b in eb:
            for c in eb:
                _require_equal(extmul(extmul(a, b), c), extmul(a, extmul(b, c)), "extension-associativity")
    for a in eb[n:]:
        for b in eb[n:]:
            _require_equal(extmul(a, b), _zero(d), "square-zero-ideal")
    ls = [_matrix(ext, a, "left") for a in eb]
    rs = [_matrix(ext, a, "right") for a in eb]
    for i, a in enumerate(eb):
        for j, b in enumerate(eb):
            _require_equal(_matrix(ext, extmul(a, b), "left"), _matmul(ls[i], ls[j]), "left-regular-variance")
            _require_equal(_matrix(ext, extmul(a, b), "right"), _matmul(rs[j], rs[i]), "right-regular-variance")
            _require_equal(_matmul(ls[i], rs[j]), _matmul(rs[j], ls[i]), "regular-mixed-variance")
    splitting = _splitting(t, left, right, f, u)
    side, observer = value["side"], value["observer"]
    if observer == "regular":
        action = _matrix(ext, x, side)
    else:
        # Direct sum of the actual quotient A and ideal M constituent actions.
        cols = [(mul(x[:n], a[:n]) + lm(x[:n], a[n:]) if side == "left"
                 else mul(a[:n], x[:n]) + rm(a[n:], x[:n])) for a in eb]
        action = tuple(tuple(cols[j][i] for j in range(d)) for i in range(d))
    sparse = _sparse(action)
    status = "nonzero-witness" if sparse else ("exact-zero" if not any(x) else "partial-constituent-observer")
    if observer == "regular":
        _require_equal(tuple(sum(action[i][j] * one[j] for j in range(d)) for i in range(d)), x,
                       "regular-unit-separation")
    nc = next(([i, j, _encode(_add(left[i][j], _neg(right[j][i])))]
               for i in range(n) for j in range(m) if left[i][j] != right[j][i]), None)
    return {"schema": "Theory289SquareZeroCertificate-v1", "status": status,
            "automatic_promotions": 0, "coefficient": "Q", "dimensions": {"algebra": n, "ideal": m, "extension": d},
            "basis": ["A:" + s for s in names] + ["M:" + s for s in mnames],
            "receiver_sha256": _digest(r), "extension_multiplication": _encode(ext), "extension_unit": _encode(one),
            "element": _encode(x), "element_zero": not any(x), "observer": observer, "side": side,
            "orientation_valid": True, "sparse_operator": sparse, "operator_sha256": _digest(sparse),
            "witness": sparse[0] if sparse else None, "regular_unit_witness": _encode(x) if observer == "regular" else None,
            "noncentral_bimodule": nc is not None, "noncentral_witness": nc,
            "algebra_splitting": splitting,
            "regular_module_extension": {"status": "nonsplit-left-and-right-B-modules",
                "hypothesis": "ideal dimension is positive; B is unital; M squared is zero",
                "witness_ideal_basis_index": n,
                "argument": "Any section lifts 1 to (1,v); multiplication by nonzero (0,m) gives (0,m), while M kills quotient A. This forbids a B-linear section on either side.",
                "not_an_algebra_splitting_claim": True},
            "residual": [] if status != "partial-constituent-observer" else ["constituents kill the square-zero ideal; supply the middle regular module"],
            "native_realization_debt": "No map, module, cocycle or coefficient transport to the native H/conormal/Hodge/solid receiver is supplied.",
            "checks": {"base_associativity": n ** 3, "base_unit": 2 * n,
                "module_laws": 3 * n * n * m + 2 * m, "cocycle_closure": n ** 3,
                "cocycle_normalization": 2 * n, "extension_associativity": d ** 3,
                "extension_unit": 2 * d, "square_zero_products": m ** 2,
                "regular_matrix_laws": 3 * d * d},
            "checker_calls": 1, "scope": "finite explicit Q tables only; no automatic quotient, completed input, source binding, or promotion"}


def _request(design, job, arm):
    return {"coefficient": "Q", "receiver": deepcopy(design["receivers"][job["receiver"]]),
            "element": deepcopy(job["element"]),
            **{k: arm[k] for k in ("observer", "side", "right_order")}}


def _probe(payload):
    try:
        return check_square_zero_extension(payload)
    except ValueError as error:
        return {"status": "rejected-input", "reason": str(error), "checker_calls": 1, "automatic_promotions": 0}


def run_workload(design):
    arms = []
    for arm in design["arms"]:
        runs = [{"job": job["id"], "question": job["question"],
                 "literal_input": _request(design, job, arm)} for job in design["jobs"]]
        counts = {}
        for run in runs:
            run["receipt"] = _probe(run["literal_input"])
            status = run["receipt"]["status"]
            counts[status] = counts.get(status, 0) + 1
        arms.append({"arm": arm["id"], "checker_calls": len(runs), "status_counts": counts, "runs": runs})
    feedback = []
    for event in design["feedback"]:
        job = next(j for j in design["jobs"] if j["id"] == event["job"])
        arm = next(a for a in design["arms"] if a["id"] == event["changed_arm"])
        before = next(r for a in arms if a["arm"] == event["parent_arm"] for r in a["runs"] if r["job"] == event["job"])
        after_input = _request(design, job, arm)
        feedback.append({**event, "before_input": before["literal_input"], "before": before["receipt"],
                         "after_input": after_input, "after": _probe(after_input)})
    return {"schema": "Theory289SquareZeroWorkloadResult-v1", "automatic_promotions": 0,
            "arms": arms, "feedback": feedback, "checker_calls": sum(a["checker_calls"] for a in arms) + len(feedback),
            "authored_mechanism_families": 1, "independent_holdout": False, "learned_policy": False,
            "default_ranker_changed": False, "automatic_source_bindings": 0,
            "warning": "Observer repair is not an improvement over direct exact coordinate equality; all arms retain the supplied element coordinates."}


if __name__ == "__main__":
    import argparse
    from pathlib import Path
    p = argparse.ArgumentParser(description=__doc__)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--input", type=Path)
    g.add_argument("--workload", type=Path)
    args = p.parse_args()
    data = json.loads((args.input or args.workload).read_text())
    print(json.dumps(check_square_zero_extension(data) if args.input else run_workload(data), indent=2, sort_keys=True))
