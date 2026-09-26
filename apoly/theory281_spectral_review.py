"""Independent sparse dihedral multiplication and downstream native spot review.

Does not call the authored spectral matrix or run its test suite.
"""
from collections import defaultdict
from fractions import Fraction
from math import comb
from pathlib import Path
import hashlib
import json
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]


def mul_element(g, h, n=None):
    k = g[0]+(-1 if g[1] else 1)*h[0]
    return (k if n is None else k % n, (g[1]+h[1]) % 2)


def product(left, right, n=None):
    answer = defaultdict(int)
    for g, a in left.items():
        for h, b in right.items():
            answer[mul_element(g, h, n)] += a*b
    return {g: a for g, a in answer.items() if a}


def power(value, degree, n=None):
    out = {(0, 0): 1}
    for _ in range(degree): out = product(out, value, n)
    return out


def involution(value, n=None):
    out = {}
    for (k, e), a in value.items():
        inverse = (-(-1 if e else 1)*k, e)
        if n is not None: inverse = (inverse[0] % n, e)
        out[inverse] = a
    return out


def laplacian(a, n=None):
    u = {(0, 0): 1, (1, 0): -1}
    v = {(0, 0): 1, (0, 1): -1}
    boundary = product(power(u, a, n), v, n)
    delta = product(involution(boundary, n), boundary, n)
    q = {(0, 0): 2, (1, 0): -1, ((-1) if n is None else n-1, 0): -1}
    expected = {g: 2*c for g, c in product(power(q, a, n), v, n).items()}
    assert delta == expected
    return delta


def sha(name):
    return hashlib.sha256((ROOT/name).read_bytes()).hexdigest()


def install(name, value):
    with (ROOT/name).open("x") as stream:
        json.dump(value, stream, indent=2, sort_keys=True)
        stream.write("\n")


def spectral_review():
    infinite, finite = [], []
    for a in range(1, 6):
        delta = laplacian(a)
        for p in range(5):
            measured = power(delta, p).get((0, 0), 0)
            expected = 1 if p == 0 else 4**p*comb(2*a*p, a*p)//2
            assert measured == expected
            infinite.append({"a": a, "p": p, "constant_coefficient": measured})
    for n, a in ((3, 3), (4, 1), (6, 2), (11, 4)):
        delta = laplacian(a, n)
        elements = [(k, e) for k in range(n) for e in range(2)]
        index = {g: j for j, g in enumerate(elements)}
        matrix = sp.zeros(2*n)
        # Right regular action, independently built from the sparse group ring.
        for j, g in enumerate(elements):
            for h, coefficient in delta.items():
                matrix[index[mul_element(g, h, n)], j] += coefficient
        assert matrix == matrix.T
        polynomial = matrix.charpoly().as_poly()
        constant_after_zeros = polynomial.nth(n+1)
        assert abs(constant_after_zeros) == 4**(n-1)*n**(2*a)
        assert matrix.rank() == n-1
        moments = []
        for p in range(5):
            measured = power(delta, p, n).get((0, 0), 0)
            k = a*p
            expected = Fraction(1) if not p else Fraction(4**p*sum(
                (-1 if j % 2 else 1)*comb(2*k, k+j)
                for j in range(-k, k+1) if j % n == 0), 2)
            assert measured == expected
            assert sp.trace(matrix**p) == 2*n*measured
            moments.append({"p": p, "constant_coefficient": measured})
        assert mul_element((1, 0), (0, 1), n) != mul_element((0, 1), (1, 0), n)
        finite.append({"n": n, "a": a, "rank": n-1,
                       "characteristic_polynomial": str(polynomial.as_expr()),
                       "pseudodeterminant": int(abs(constant_after_zeros)), "moments": moments})
    return {"schema": "Theory281SpectralIndependentReview-v1", "status": "passed",
            "infinite_group_ring_moments": infinite, "finite_regular_cases": finite,
            "method": "independent sparse nonabelian multiplication, star, right regular matrices; no authored spectral helper calls",
            "analytic_authority": "independent written review, not executed analytic theorem",
            "analytic_checks": ["half-trace law", "finite pseudodeterminant", "log-integrability",
                                "heat constant", "beta zeta", "heat-Mellin strip", "negative right-pole residue"],
            "pins": {p: sha(p) for p in ("theory281-spectral.md", "apoly/theory281_spectral.py",
                                         "apoly/theory281_spectral_review.py")},
            "automatic_promotions": 0}


def native_review():
    from theory258_constructors import GuardError
    import theory281_native as native
    base = {"n": 11, "a": 4, "moment_order": 2, "coefficient": "Z"}
    result = native.dihedral([base])["value"]
    assert result["finite_moment"] == [102960, 1] and result["rank"] == 10
    assert result["pseudodeterminant"] == 4**10*11**8
    assert result["source_record_binding"] is False and result["analytic_limit_executed"] is False
    bad = [{**base, key: value} for key, value in (
        ("n", True), ("n", 2), ("n", 33), ("n", 11.0), ("a", False), ("a", 5),
        ("moment_order", True), ("moment_order", -1), ("moment_order", 5), ("coefficient", "Q"))]
    bad += [{**base, "source_record_binding": True}, {k: v for k, v in base.items() if k != "a"}]
    for packet in bad:
        try: native.dihedral([packet])
        except GuardError: pass
        else: raise AssertionError("hostile packet accepted")
    engine = native.engine([])
    assert (len(engine._rules), len(engine._interfaces)) == (84, 90)
    assert "relation-lattice-moment-exact" in engine._rules
    given = json.loads((ROOT/"search-examples/t281-dihedral-inputs.json").read_text())
    goal = json.loads((ROOT/"search-examples/t281-dihedral-goal.json").read_text())
    supplied = native.engine(given)
    packet = supplied.plan(goal)
    receipt = supplied.execute(packet, goal=goal, reviewer="independent Theory281 AC lane",
                               evidence="exact supplied literal finite dihedral moment, independently checked regular trace", checker_budget=1)
    assert receipt["status"] == "constructed"
    try: engine.plan(goal)
    except GuardError: pass
    else: raise AssertionError("empty registry invented supplied operand")
    return {"schema": "Theory281NativeIndependentReview-v1", "status": "passed",
            "spot_value": result, "hostile_packets_rejected": len(bad), "rules": 84, "interfaces": 90,
            "supplied_example_execution": receipt, "empty_registry_rejected": True,
            "author_test_suite_rerun": False, "automatic_promotions": 0,
            "pins": {p: sha(p) for p in ("apoly/theory281_native.py", "apoly/test_theory281_native.py",
                 "apoly/theory281_spectral.py", "search-examples/t281-dihedral-inputs.json",
                 "search-examples/t281-dihedral-request.json", "search-examples/t281-dihedral-goal.json")}}


if __name__ == "__main__":
    spectral = spectral_review()
    install("theory281-spectral-review.json", spectral)
    native = native_review()
    install("theory281-native-review.json", native)
    print(json.dumps({"infinite_moments": len(spectral["infinite_group_ring_moments"]),
                      "finite_matrix_cases": len(spectral["finite_regular_cases"]),
                      "native_guards": native["hostile_packets_rejected"], "status": "passed"}))
