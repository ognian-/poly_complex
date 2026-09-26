"""Independent character, polynomial and native guards for Theory279.

The mathematical reference routines import no author helpers. Only the native
interface comparison imports the public receiver under test. No packet writes.
"""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction
from itertools import product
import json
import sympy as s

x = s.symbols("x")


def direct_characters(matrix, n, weights=(1, 2, 1)):
    rows = [tuple(row) for row in matrix]
    rows.append(tuple(rows[0][i]+rows[1][i] for i in range(2)))
    points = list(product(range(n), repeat=2))
    values = [[(a*i+b*j) % n for i, j in points] for a, b in rows]
    kernels = [{i for i, value in enumerate(v) if value == 0} for v in values]
    common = kernels[0] & kernels[1]
    assert all(kernels[i] & kernels[j] == common for i, j in ((0, 1), (1, 2), (0, 2)))
    support = set(range(n*n))-set.union(*kernels)
    modulus = s.Poly(s.cyclotomic_poly(n, x), x, domain=s.ZZ)
    factors = []
    for v in values:
        p = s.Poly(1, x, domain=s.ZZ)
        for index in sorted(support):
            k = v[index]
            chord = s.Poly(2-x**k-x**(n-k), x, domain=s.ZZ)
            p = (p*chord).rem(modulus)
        assert p.degree() == 0 and p.nth(0) >= 1
        factors.append(int(p.nth(0)))
    sizes = [len(k) for k in kernels]
    k0 = len(common)
    orders = [n*n//k for k in sizes]
    for i in range(3):
        denominator = 1
        for j in range(3):
            if j != i:
                denominator *= sizes[j]//k0
        predicted = Fraction(orders[i]**(2*sizes[i]), denominator**(2*k0))
        assert predicted == factors[i]
        assert 1 <= factors[i] <= orders[i]**(2*sizes[i])
    assert len(support) == n*n-sum(sizes)+2*k0
    pdet = 1
    for p, w in zip(factors, weights):
        pdet *= p**w
    return {"N": n, "matrix": matrix, "weights": list(weights),
            "kernel_sizes": sizes, "common_kernel_size": k0,
            "character_orders": orders, "rank": len(support),
            "factor_products": [str(p) for p in factors], "pdet": str(pdet)}


def polynomial_boundary(forms, weights):
    # Binomial expansion and direct sparse multiplication, not Gram helpers.
    dimension = len(forms[0])
    p = {(0,)*dimension: 1}
    for form, weight in zip(forms, weights):
        q = defaultdict(int)
        for exponent, coefficient in p.items():
            for k in range(weight+1):
                key = tuple(exponent[i]+k*form[i] for i in range(dimension))
                q[key] += coefficient*int(s.binomial(weight, k))*(-1)**k
        p = {key: value for key, value in q.items() if value}
    return p


def independent_gram(matrix, n, weights):
    forms = list(matrix)+[tuple(matrix[0][i]+matrix[1][i] for i in range(2))]
    boundary = polynomial_boundary(forms, weights)
    d = s.zeros(n*n)
    for i, j in product(range(n), repeat=2):
        for (a, b), coefficient in boundary.items():
            d[((i+a) % n)*n+(j+b) % n, i*n+j] += coefficient
    gram = d.T*d
    coefficients = gram.charpoly().all_coeffs()
    nullity = 0
    for coefficient in reversed(coefficients):
        if coefficient != 0:
            break
        nullity += 1
    rank = n*n-nullity
    pdet = abs(int(coefficients[rank]))
    direct = direct_characters(matrix, n, weights)
    assert rank == direct["rank"] and str(pdet) == direct["pdet"]
    return {"matrix": matrix, "N": n, "weights": list(weights), "rank": rank, "pdet": str(pdet)}


def moments():
    circle = polynomial_boundary([(1,), (2,), (3,)], (1, 2, 1))
    torus = polynomial_boundary([(1, 0), (0, 1), (1, 1)], (1, 2, 1))
    result = {"circle_coefficients": {str(k[0]): v for k, v in circle.items()},
              "torus_coefficients": {str(k): v for k, v in torus.items()},
              "circle_first_moment": sum(v*v for v in circle.values()),
              "torus_first_moment": sum(v*v for v in torus.values())}
    assert result["circle_first_moment"] == 18
    assert result["torus_first_moment"] == 16
    # A_N^T(-2,1)=(0,N) is zero mod N for the dynamic counterexample.
    for n in (5, 7, 11, 13):
        matrix = ((1, 0), (2, n))
        assert all((-2*matrix[0][i]+matrix[1][i]) % n == 0 for i in range(2))
        packet = direct_characters(matrix, n)
        assert packet["character_orders"] == [n]*3
        assert packet["rank"] == n*n-n and int(packet["pdet"]) == n**(8*n)
    result["fixed_annihilator"] = [-2, 1]
    return result


def native_checks():
    # These are the actual public functions under review, never used to
    # compute the independent mathematical references above.
    from theory258_constructors import GuardError
    from theory279_native import character_kernel, engine

    base = {"weights": [1, 2, 1], "N": 7, "matrix": [[1, 0], [2, 7]], "coefficient": "Z"}
    cases = [base,
             {**base, "N": 4, "matrix": [[1, 1], [0, 2]]},
             {**base, "N": 4, "matrix": [[1, 0], [1, 2]]},
             {**base, "N": 6, "matrix": [[-2, 1], [2, 1]]},
             {**base, "N": 4, "matrix": [[2, 0], [0, 2]]},
             {**base, "matrix": [[1, 0], [0, 7]]}]
    outputs = []
    for case in cases:
        actual = character_kernel([case])
        assert actual["status"] == "constructed"
        actual = actual["value"]
        reference = direct_characters(case["matrix"], case["N"], case["weights"])
        for key in ("rank", "kernel_sizes", "common_kernel_size", "character_orders", "factor_products", "pdet"):
            assert actual[key] == reference[key]
        assert actual["analytic_limit_executed"] is False and actual["source_record_binding"] is False
        outputs.append({"matrix": case["matrix"], "N": case["N"], "rank": actual["rank"], "pdet": actual["pdet"]})

    patches = [{"N": True}, {"N": 1}, {"N": 33}, {"N": 7.0}, {"N": "7"},
               {"coefficient": "Q"}, {"extra": 1}, {"weights": [1, True, 1]},
               {"weights": [1, 1.0, 1]}, {"weights": [1, 0, 1]}, {"weights": [1, 7, 1]},
               {"weights": [1, 2]}, {"weights": (1, 2, 1)},
               {"matrix": [[1, 0], [0, 0]]}, {"matrix": [[1, 2], [2, 4]]},
               {"matrix": [[True, 0], [0, 1]]}, {"matrix": [[1.0, 0], [0, 1]]},
               {"matrix": [[33, 0], [0, 1]]}, {"matrix": [[-33, 0], [0, 1]]},
               {"matrix": [[1, 0]]}, {"matrix": [[1, 0, 0], [0, 1, 0]]},
               {"matrix": ((1, 0), (0, 1))}]
    invalids = [{**base, **patch} for patch in patches]
    missing = deepcopy(base)
    del missing["weights"]
    invalids += [missing, [base], None]
    for case in invalids:
        try:
            character_kernel([case])
        except GuardError:
            pass
        else:
            raise AssertionError("invalid input accepted")

    supplied = [{"id": "review-input", "type": "CharacterKernelInput", "value": base}]
    receiver = engine(supplied)
    assert (len(receiver._rules), len(receiver._interfaces)) == (82, 88)
    assert "torus-fold-exact" in receiver._rules
    goal = receiver.bind("character-kernel-exact", ["review-input"])
    plan = receiver.plan(goal)
    execution = receiver.execute(plan, goal=goal, reviewer="Theory279 independent reviewer",
                                 evidence="independent exact cyclotomic products", checker_budget=1)
    assert execution["status"] == "constructed" and execution["checker_calls"] == 1
    assert execution["result"]["rank"] == 42 and int(execution["result"]["pdet"]) == 7**56
    rejected_bindings = 0
    for names in ([], ["review-input", "review-input"], ["unknown-input"]):
        try:
            receiver.bind("character-kernel-exact", names)
        except GuardError:
            rejected_bindings += 1
        else:
            raise AssertionError("bad interface binding accepted")
    other_goal = goal.to_dict()
    other_goal["label"] = "different external goal"
    try:
        receiver.execute(plan, goal=other_goal, reviewer="review", evidence="hostile", checker_budget=1)
    except GuardError:
        rejected_bindings += 1
    else:
        raise AssertionError("external goal mismatch accepted")
    wrong_receiver = engine([{"id": "wrong-sort", "type": "TorusFoldInput", "value": base}])
    try:
        wrong_receiver.bind("character-kernel-exact", ["wrong-sort"])
    except GuardError:
        rejected_bindings += 1
    else:
        raise AssertionError("wrong input sort accepted")
    return {"independent_output_cases": outputs, "literal_guard_rejections": len(invalids),
            "binding_and_goal_rejections": rejected_bindings, "rules": 82, "interfaces": 88,
            "explicit_supplied_execution": {"rank": 42, "pdet": str(7**56), "checker_calls": 1},
            "analytic_limit_executed": False, "source_record_binding": False}


def receipt():
    matrices = [((1, 0), (0, 1)), ((1, 1), (1, -1)), ((2, 0), (0, 2)),
                ((1, 0), (0, 3)), ((-2, 1), (2, 1)), ((1, 0), (2, 4))]
    spectra = [direct_characters(a, n) for a in matrices for n in range(2, 9)]
    grams = [independent_gram(a, n, w) for a, n, w in [
        (((1, 1), (0, 2)), 4, (1, 2, 1)), (((1, 0), (1, 2)), 4, (1, 2, 1)),
        (((2, 0), (0, 2)), 4, (1, 1, 1)), (((1, 0), (0, 3)), 3, (1, 2, 1)),
        (((-2, 1), (2, 1)), 3, (2, 1, 1)), (((1, 0), (2, 5)), 5, (1, 2, 1))]]
    return {"schema": "Theory279IndependentSpectralNativeFiniteReview-v1",
            "sympy": s.__version__, "reference_uses_author_helpers": False,
            "direct_cyclotomic_cases": spectra, "independent_gram_cases": grams,
            "moments": moments(), "native": native_checks(), "all_pass": True,
            "automatic_promotions": 0, "analytic_limit_inferred_from_finite_tests": False}


if __name__ == "__main__":
    print(json.dumps(receipt(), indent=2, sort_keys=True))
