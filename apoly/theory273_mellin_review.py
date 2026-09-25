"""Independent finite algebra checks for Theory273 Mellin.

No author module is imported.  These checks do not prove convergence,
analytic continuation, equality with the initial integral germ, or global
monodromy as an analytic claim; those have written proofs in the review.
"""
import json
import sympy as sp

a, r, L, h, C, K, G = sp.symbols("a r L h C K G")


def coefficient(n):
    return sp.Integer(-1)**n * sp.prod(a + r + k for k in range(n)) / sp.prod(
        (1 + r + k)**3 for k in range(n)
    )


def run():
    recurrence_residuals = []
    for n in range(1, 7):
        residual = sp.cancel(
            (n + r)**3 * coefficient(n)
            + (a + n - 1 + r) * coefficient(n - 1)
        )
        assert residual == 0
        recurrence_residuals.append(str(residual))
    # Initial residual is r^3 e^(rL), not zero for the auxiliary family.
    initial = r**3 * sp.exp(r * L)
    assert all(sp.diff(initial, r, order).subs(r, 0) == 0 for order in range(3))
    assert sp.diff(initial, r, 3).subs(r, 0) == 6

    monodromy = sp.Matrix([[1, h, h*h], [0, 1, 2*h], [0, 0, 1]])
    difference = monodromy - sp.eye(3)
    solution = G / 2 * sp.Matrix([C*C + K, 2*C, 1])
    assert difference**3 == sp.zeros(3)
    second = sp.simplify(difference**2 * solution)
    assert second == sp.Matrix([G*h*h, 0, 0])
    central = sp.simplify((monodromy + monodromy.inv() - 2*sp.eye(3)) * solution)
    assert central == second
    cyclic_determinant = sp.factor(
        sp.Matrix.hstack(solution, difference * solution, second).det()
    )
    assert cyclic_determinant == -G**3*h**3/2

    # Independent coefficient-log derivatives and their harmonic translations.
    for n in range(5):
        cn = coefficient(n)
        log_first = sp.cancel(sp.diff(cn, r).subs(r, 0) / cn.subs(r, 0))
        log_second = sp.cancel(
            sp.diff(cn, r, 2).subs(r, 0) / cn.subs(r, 0) - log_first**2
        )
        first_expected = sum(1/(a+k) for k in range(n)) - 3*sp.harmonic(n)
        second_expected = -sum(1/(a+k)**2 for k in range(n)) + 3*sp.harmonic(n, 2)
        assert sp.cancel(log_first - first_expected) == 0
        assert sp.cancel(log_second - second_expected) == 0

    return {
        "schema": "Theory273MellinIndependentFiniteCheck-v1",
        "coefficient_recurrence_n": list(range(1, 7)),
        "recurrence_residuals": recurrence_residuals,
        "homogeneous_auxiliary_derivative_orders": [0, 1, 2],
        "third_auxiliary_derivative_is_homogeneous": False,
        "third_auxiliary_residual_at_r_zero": 6,
        "monodromy_nilpotency_index": 3,
        "second_response_coordinates": [str(x) for x in second],
        "cyclic_determinant": str(cyclic_determinant),
        "log_coefficient_derivative_n": list(range(5)),
        "exact_arithmetic": "symbolic rational functions and polynomial matrices",
        "author_modules_imported": False,
        "analytic_convergence_verified_by_code": False,
        "native_integral_evaluated": False,
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
