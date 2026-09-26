"""Independent Theory283 spectral, Mellin and supplied-pole companions.

Expected-value algorithms import no author code. The native lane imports
the submitted receiver only for comparison against its independent oracle.
"""
from collections import defaultdict
from fractions import Fraction as F
import argparse
import hashlib
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANES = ("spectral", "mellin", "native")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def install(path, data):
    with Path(path).open("x") as stream:
        json.dump(data, stream, indent=2, sort_keys=True)
        stream.write("\n")


def cancel(word):
    """Repeated leftmost adjacent-pair deletion; no author stack reducer."""
    word = tuple(word)
    while True:
        for i in range(len(word)-1):
            if word[i] == -word[i+1]:
                word = word[:i]+word[i+2:]
                break
        else:
            return word


def action(terms, vector):
    result = defaultdict(int)
    for row, column, word, coefficient in terms:
        for (slot, old), value in vector.items():
            if slot == column:
                result[(row, cancel(word+old))] += coefficient*value
    return {key: value for key, value in result.items() if value}


def spectral():
    import sympy as sp
    authored = json.loads((ROOT/"theory283-spectral.json").read_text())
    lookup = {(r["c"], r["m"], r["p"]): r for r in authored["moments"]}
    moments, matched, signs = [], 0, 0
    for c, m in itertools.product((0, 1, 2), range(7)):
        outputs = {}
        for sign in (1, -1):
            terms = [(row, row, word, coefficient) for row in (0, 1)
                     for word, coefficient in (((), 4), ((1,), -1), ((-1,), -1), ((2,), -1), ((-2,), -1))]
            terms.append((0, 1, (1,)*m, sign*c))
            adjoint = [(j, i, tuple(-a for a in word[::-1]), value) for i, j, word, value in terms]
            columns = [{(j, ()): 1} for j in (0, 1)]
            for p in range(4):
                framed = [[columns[j].get((i, ()), 0) for j in (0, 1)] for i in (0, 1)]
                outputs[sign, p] = framed
                value = F(framed[0][0]+framed[1][1], 2)
                corr = 668 if m == 0 else 534 if m == 1 else 530
                expected = (F(1), 20+F(c*c, 2), 668+40*c*c+F(c**4, 2),
                            26408+2004*c*c+F(3*c*c*corr, 2)+60*c**4+F(c**6, 2))[p]
                assert value == expected
                if sign == 1 and (c, m, p) in lookup:
                    assert framed == lookup[c, m, p]["framed_moment"]
                    assert value == F(lookup[c, m, p]["moment"])
                    matched += 1
                if sign == 1:
                    moments.append({"c": c, "m": m, "p": p, "framed": framed, "scalar": str(value)})
                if p < 3:
                    columns = [action(adjoint, action(terms, column)) for column in columns]
        for p in range(4):
            plus, minus = outputs[1, p], outputs[-1, p]
            assert all(minus[i][j] == plus[i][j]*(1 if i == j else -1) for i, j in itertools.product(range(2), repeat=2))
            signs += 1
    # Correlation reconstructed from the finite support overlap, not Delta^3.
    support = {(): 20, **{(a,): -8 for a in (1, -1, 2, -2)}}
    support.update({(a, b): 1 for a, b in itertools.product((1, -1, 2, -2), repeat=2) if a != -b})
    correlations = []
    for m in range(13):
        survivors = [(w, cancel((-1,)*m+w+(1,)*m)) for w in support]
        total = sum(support[w]*support.get(image, 0) for w, image in survivors)
        assert total == (668 if m == 0 else 534 if m == 1 else 530)
        correlations.append({"m": m, "T": total, "support_overlap": sum(image in support for _, image in survivors)})
    # New noncommuting graph control, including the constant singular mode.
    n = 6
    permutation = [1, 0, 2, 3, 4, 5]
    graph = sp.Matrix(n, n, lambda i, j: int(i != j and (i-j) % n != 3))
    lap = 4*sp.eye(n)-graph
    unitary = sp.Matrix(n, n, lambda i, j: int(i == permutation[j]))
    assert lap*unitary != unitary*lap
    B = lap.row_join(2*unitary).col_join(sp.zeros(n).row_join(lap))
    D = B.T*B
    variable = sp.Symbol("z")
    pl = (-1)**(n-1)*lap.charpoly(variable).as_expr().coeff(variable, 1)
    pd = (-1)**(2*n-1)*D.charpoly(variable).as_expr().coeff(variable, 1)
    assert D.rank() == 2*n-1 and pd == 4*pl**4
    # Schur formula checked on different exact matrices from the author's.
    A = sp.diag(2, 5); U = sp.Matrix([[0, 1], [1, 0]]); I = sp.eye(2)
    B2 = A.row_join(3*U).col_join(sp.zeros(2).row_join(A)); D2 = B2.T*B2
    zz = 1+sp.I
    R = (zz*sp.eye(4)-D2).inv()
    correct = (zz*I-A**2-9*A*U*(zz*I-A**2-9*I).inv()*U.T*A).inv()
    wrong = (zz*I-A**2-9*A*(zz*I-A**2-9*I).inv()*A).inv()
    assert sp.simplify(R[:2, :2]-correct) == sp.zeros(2)
    assert sp.simplify(R[:2, :2]-wrong) != sp.zeros(2)
    assert D2.det() == A.det()**4
    return {"matched_author_moments": matched, "regular_action_moments": moments,
            "signed_frame_checks": signs, "correlation_overlap": correlations,
            "finite_graph": {"vertices": n, "degree": 4, "constant_kernel_dimension": 1,
                "noncommuting": True, "pdet_L": str(pl), "pdet_Delta": str(pd)},
            "new_exact_Schur_check": True, "commuted_Schur_hostile_rejected": True}


def mellin():
    import sympy as sp
    import mpmath as mp
    t, L, zeta2 = sp.symbols("t L zeta2")
    # Log Gamma(1+u), not the author's truncated Gamma product method.
    exponent = -L*t+3*zeta2*t*t
    one_side = sp.series(-sp.exp(exponent)/(2*t**3), t, 0, 0).removeO().expand()
    anti = sp.simplify(one_side+one_side.subs(t, -t))
    assert anti == L/t**2
    lam = sp.Symbol("lam")
    generic = sp.cancel((1-lam**-2)/(lam-1))
    assert generic == (lam+1)/lam**2
    a, e, f0, f1, gamma = sp.symbols("a e f0 f1 gamma")
    confluent = sp.expand((1/e-gamma)*f0+(-1/e-gamma)*(f0+f1*e)).coeff(e, 0)
    assert confluent == -f1-2*gamma*f0
    mp.mp.dps = 36
    def integral(aa, bb, ll, cc):
        integrand = lambda y: mp.gamma(cc+1j*y)**2*mp.gamma(aa-cc-1j*y)*mp.gamma(bb-cc-1j*y)*mp.exp(-(cc+1j*y)*ll)
        return mp.quad(integrand, [-mp.inf, -1, 0, 1, mp.inf])/(2*mp.pi)
    rows = []
    for aa, bb, ll in ((mp.mpf('.08'), mp.mpf('.21'), mp.mpc('.4', '.15')),
                       (mp.mpf('.16'), mp.mpf('.09'), mp.mpc('-.3', '.2')),
                       (mp.mpf('.14'), mp.mpf('.14'), mp.mpf('.25'))):
        h = integral(aa, bb, ll, min(aa, bb)/3)
        k = integral(aa, bb, ll, mp.mpf('.5'))
        if aa == bb:
            residue = mp.gamma(aa)**2*mp.exp(-aa*ll)*(ll-2*mp.digamma(aa)-2*mp.euler)
        else:
            residue = mp.gamma(bb-aa)*mp.gamma(aa)**2*mp.exp(-aa*ll)+mp.gamma(aa-bb)*mp.gamma(bb)**2*mp.exp(-bb*ll)
        error = abs(h-k-residue)
        assert error < mp.mpf('1e-26')
        assert abs(h-k+residue) > 1
        rows.append({"a": str(aa), "b": str(bb), "L": str(ll), "error": str(error), "wrong_sign_rejected": True})
    aa, bb = mp.mpf('.09'), mp.mpf('.22')
    barnes = mp.gamma(aa)**2*mp.gamma(bb)**2/mp.gamma(aa+bb)
    barnes_error = abs(integral(aa, bb, 0, mp.mpf('.04'))-barnes)
    assert barnes_error < mp.mpf('1e-26')
    anti_rows = []
    for tt in (mp.mpf('.0125'), mp.mpf('.00625')):
        ll = mp.mpc('.3', '.05')
        value = integral(tt, -tt, ll, mp.mpf('.5'))
        value += mp.gamma(-2*tt)*mp.gamma(tt)**2*mp.exp(-tt*ll)+mp.gamma(2*tt)*mp.gamma(-tt)**2*mp.exp(tt*ll)
        remainder = value-ll/tt**2
        assert abs(remainder) < 50  # Frozen bounded diagnostic, not an estimate proof.
        anti_rows.append({"t": str(tt), "L": str(ll), "regular_remainder": str(remainder)})
    tt = mp.mpf('.03')
    zero = integral(tt, -tt, 0, mp.mpf('.5'))+mp.gamma(-2*tt)*mp.gamma(tt)**2+mp.gamma(2*tt)*mp.gamma(-tt)**2
    assert abs(zero) < mp.mpf('1e-26')
    return {"independent_exact_Laurent_checks": 3, "one_sided_principal_part": str(one_side),
            "anti_diagonal_principal_part": str(anti), "continuation_quadratures": rows,
            "Barnes_slice_error": str(barnes_error), "anti_diagonal_diagnostics": anti_rows,
            "anti_diagonal_zero_slice_error": str(abs(zero)), "numerics_are_proof": False}


def pole_oracle(left, right, contour):
    """Intersect actual finite pole occurrence sets; no difference solver.

    Numerator bounds imply |alpha|,|beta|<=32. A collision has n+m<=64,
    so both occurrence indices are at most64; no larger one can meet.
    """
    left_points, right_points = defaultdict(list), defaultdict(list)
    for i, alpha in enumerate(left):
        for n in range(65): left_points[alpha-n].append([i, n])
    for j, beta in enumerate(right):
        for m in range(65): right_points[beta+m].append([j, m])
    encode = lambda value: [value.numerator, value.denominator]
    groups = [{"position": encode(x), "left_occurrences": left_points[x],
               "right_occurrences": right_points[x],
               "multiplicity": len(left_points[x])+len(right_points[x])}
              for x in sorted(set(left_points) & set(right_points))]
    low, high = max(left, default=None), min(right, default=None)
    return {"lower": None if low is None else encode(low),
            "upper": None if high is None else encode(high),
            "vertical_strip_nonempty": low is None or high is None or low < high,
            "supplied_vertical_contour_valid": all(a < contour for a in left) and all(contour < b for b in right),
            "opposed_collisions": groups}


def native():
    # Submitted implementations are used ONLY as subjects, not expected-value
    # oracles. The collision oracle above uses only standard-library rationals.
    from theory283_poles import receiver
    from theory283_native import engine, unit_poles
    from theory258_constructors import GuardError
    encode = lambda value: [value.numerator, value.denominator]
    packet = lambda left, right, c: {"left": list(map(encode, left)), "right": list(map(encode, right)),
        "contour": encode(c), "branch": 0, "coefficient": "Q"}
    choices = [()] + [(a,) for a in (F(-1, 2), F(0), F(1, 2))]
    choices += list(itertools.product((F(-1, 2), F(0), F(1, 2)), repeat=2))
    cases = [(a, b, c) for a, b, c in itertools.product(choices, choices, (F(-1), F(0), F(1))) if a or b]
    extremes = (F(-32), F(-2), F(-1, 2), F(0), F(1, 2), F(2), F(32))
    cases += [((a,), (b,), F(0)) for a, b in itertools.product(extremes, repeat=2)]
    cases += [((F(0),)*4, (F(0),)*4, F(0)), ((F(0),)*8, (), F(1))]
    rows = []
    for left, right, cc in cases:
        supplied = packet(left, right, cc)
        actual, expected = receiver(supplied), pole_oracle(left, right, cc)
        for key, value in expected.items(): assert actual[key] == value
        assert len(actual["factor_occurrences"]) == len(left)+len(right)
        assert actual["all_opposed_collisions_enumerated"]
        for key in ("analytic_continuation_executed", "convergence_certified", "source_record_binding"):
            assert actual[key] is False
        assert actual["general_contour_exists"] is actual["parameter_singularity_order"] is None
        rows.append({"input": supplied, "expected": expected})
    base = packet((F(0),), (F(1, 5),), F(1, 10))
    bad = [{"left": [[True, 1]]}, {"right": [[1, 0]]}, {"right": [[1, -2]]},
           {"left": [[33, 1]]}, {"left": [[1, 33]]}, {"branch": True}, {"branch": -5},
           {"branch": 1.0}, {"contour": 0.1}, {"coefficient": "R"}, {"extra": 1},
           {"left": [], "right": []}, {"left": [[0, 1]]*9}, {"left": [(0, 1)]}]
    for changed in bad:
        try: unit_poles([{**base, **changed}])
        except GuardError: pass
        else: raise AssertionError("hostile accepted: "+str(changed))
    given = [{"id": "p", "type": "UnitPoleSeparationInput", "value": base}]
    service = engine(given)
    goal = service.bind("unit-pole-separation-exact", ["p"])
    found = service.search(goal, reviewer="Theory283 independent reviewer",
        evidence="frozen exact rational input and independent occurrence oracle", checker_budget=1)
    stopped = service.search(goal, reviewer="Theory283 independent reviewer",
        evidence="zero-budget hostile", checker_budget=0)
    assert found["status"] == "constructed" and found["checker_calls"] == 1
    assert found["result"]["convergence_certified"] is False
    assert stopped["status"] == "budget-stop" and stopped["checker_calls"] == 0
    assert len(service._rules) == 86 and len(service._interfaces) == 92
    try: engine([{**given[0], "type": "UnitPoleSeparationCertificate"}])
    except GuardError: pass
    else: raise AssertionError("raw certificate injection accepted")
    return {"oracle_cases": rows, "exact_cases": len(rows), "hostiles_rejected": len(bad)+1,
            "bound_search": found, "zero_budget_search": stopped,
            "oracle_imports_author": False, "submitted_receiver_imported_only_for_comparison": True}


def freeze():
    parameters = {
        "spectral": {"c": [0, 1, 2], "m": [0, 6], "moments": [0, 3], "correlation_m": [0, 12], "signs": [-1, 1], "graph": "K6 minus opposite perfect matching; swap vertices0,1; c=2", "Schur": "L=diag(2,5), U=swap, c=3, z=1+i"},
        "mellin": {"precision": 36, "quadrature_tolerance": "1e-26", "continuation_points": [[".08", ".21", ".4+.15i"], [".16", ".09", "-.3+.2i"], [".14", ".14", ".25"]], "Barnes": [".09", ".22", ".04"], "anti_t": [".0125", ".00625"], "anti_L": ".3+.05i", "anti_remainder_bound": 50, "anti_zero_t": ".03"},
        "native": {"small_shifts": ["-1/2", "0", "1/2"], "occurrences_each_side": [0, 2], "contours": [-1, 0, 1], "extreme_shifts": [-32, -2, "-1/2", 0, "1/2", 2, 32], "index_enumeration": [0, 64], "max_multiplicity": 8, "checker_budgets": [0, 1], "malformed_payloads": 14, "raw_certificate_injection": True}}
    for lane in LANES:
        names = ["apoly/theory283_independent_review.py", f"theory283-{lane}.md", f"apoly/theory283_{lane}.py"]
        if lane != "native": names += [f"theory283-{lane}.json", f"theory283-{lane}-design.json"]
        if lane == "spectral": names.append("theory282-spectral.md")
        if lane == "native": names += ["apoly/theory283_poles.py", "apoly/test_theory283_native.py", "apoly/theory213_mellin.py", "apoly/theory282_native.py", "apoly/theory261_search.py", "apoly/theory260_planner.py", "apoly/theory258_constructors.py"]
        install(ROOT/f"theory283-{lane}-review-design.json", {
            "schema": "Theory283IndependentReviewDesign-v1", "lane": lane,
            "baseline": "1fd7628b9eb45ddcae11f29fe488acfa0f285779", "parameters": parameters[lane],
            "pins": {name: sha(ROOT/name) for name in names}, "expected_value_code_imports_author": False,
            "scope": "independent exact finite reconstruction plus separate written analytic/native review",
            "automatic_promotions": 0})
    return {lane: sha(ROOT/f"theory283-{lane}-review-design.json") for lane in LANES}


def run(lane):
    design = ROOT/f"theory283-{lane}-review-design.json"
    frozen = json.loads(design.read_text())
    for path, digest in frozen["pins"].items():
        assert sha(ROOT/path) == digest, "changed review dependency: "+path
    index = 1
    while (ROOT/f"theory283-{lane}-review-attempt-{index:03d}.json").exists(): index += 1
    result = {"schema": "Theory283IndependentReview-v1", "lane": lane,
              "design_sha256": sha(design), "expected_value_code_imports_author": False, "automatic_promotions": 0}
    try:
        result.update(status="passed", checks=globals()[lane]())
    except Exception as error:
        result.update(status="failed", failure={"class": type(error).__name__, "message": str(error)})
        raise
    finally:
        install(ROOT/f"theory283-{lane}-review-attempt-{index:03d}.json", result)
    install(ROOT/f"theory283-{lane}-review.json", result)
    return {"lane": lane, "status": result["status"], "receipt_sha256": sha(ROOT/f"theory283-{lane}-review.json")}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("freeze",)+LANES)
    args = parser.parse_args()
    print(json.dumps(freeze() if args.mode == "freeze" else run(args.mode), sort_keys=True))
