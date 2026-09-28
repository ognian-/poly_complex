"""Independent algebraic reconstruction for the Theory300 metric review.

The expected formulas below do not import the submitted implementation.
Only comparison_audit calls the submitted constructors, after reconstruction.
"""
from itertools import product

import sympy as s


def partial_isometry_audit():
    t, R = s.symbols("t R", real=True)
    M = s.Matrix([[t-s.Rational(1, 2), -R], [R, t+s.Rational(1, 2)]])
    q = t*t + R*R-s.Rational(1, 4)
    reduce = lambda expression: s.rem(s.expand(expression), q, R)
    assert reduce(M.det()) == 0
    assert reduce(s.trace(M.T*M)-1) == 0
    for matrix in ((M.T*M)**2-M.T*M, (M*M.T)**2-M*M.T, M*M.T*M-M):
        assert all(reduce(value) == 0 for value in matrix)
    assert M[1, 1]-M[0, 0] == 1
    return {"rank_exactly_one": True, "partial_isometry_polynomial_identity": True,
            "both_zero_row_endpoints_included": True}


def independent_triangle(p, h):
    """Assemble affine barycentric gradient energy, ordering hidden,left,right."""
    gradients = (s.Matrix([0, 1/h]), s.Matrix([-1, (p-1)/h]),
                 s.Matrix([1, -p/h]))
    return s.Matrix(3, 3, lambda i, j: s.factor(h*gradients[i].dot(gradients[j])/2))


def independent_response(apices):
    n = len(apices)
    laplacian = s.zeros(n+2)
    for hidden, (p, h) in enumerate(apices):
        triangle = independent_triangle(s.sympify(p), s.sympify(h))
        addresses = (hidden, n, n+1)
        for i, j in product(range(3), repeat=2):
            laplacian[addresses[i], addresses[j]] += triangle[i, j]
    z = s.Symbol("z")
    hidden = laplacian[:n, :n]
    coupling = laplacian[:n, n:]
    boundary = laplacian[n:, n:]
    rational = z*s.eye(2)-boundary-coupling.T*(z*s.eye(n)-hidden).inv()*coupling
    return rational.applyfunc(s.factor), laplacian


def moment_audit():
    m, P, Q, a = s.symbols("m P Q a", positive=True)
    residue = a*a*s.Matrix([[m-2*P+Q, P-Q], [P-Q, Q]])
    one = s.Matrix([1, 1])
    e2 = s.Matrix([0, 1])
    assert s.expand((one.T*residue*one)[0]/a**2-m) == 0
    assert s.expand((one.T*residue*e2)[0]/a**2-P) == 0
    assert s.expand(residue[1, 1]/a**2-Q) == 0
    assert s.expand(residue.det()/a**4-(m*Q-P**2)) == 0
    return {"symmetric_residue_reconstructed_from_m_P_Q": True,
            "determinant_divided_by_a4": "m*Q-P^2=m*V",
            "constant_block_per_group": "S/a + m/(4a)*[[1,-1],[-1,1]]",
            "complete_full_fibre": "product over distinct poles of moment spheres, modulo within-group permutations"}


def collision_audit():
    half = s.Rational(1, 2)
    first = [(-1, half), (0, half), (1, half)]
    second = [(-s.Rational(5, 7), half), (-s.Rational(3, 7), half), (s.Rational(8, 7), half)]
    R1, L1 = independent_response(first)
    R2, L2 = independent_response(second)
    assert (R1-R2).applyfunc(s.simplify) == s.zeros(2)
    left1 = sorted(p*p+h*h for p, h in first)
    left2 = sorted(p*p+h*h for p, h in second)
    assert left1 != left2 and half**2 in left1 and half**2 not in left2
    assert L1*s.ones(5, 1) == s.zeros(5, 1)
    assert L2*s.ones(5, 1) == s.zeros(5, 1)
    return {"independent_barycentric_full_response_equality": True,
            "first_left_edge_squared_lengths": [str(x) for x in left1],
            "second_left_edge_squared_lengths": [str(x) for x in left2],
            "nonisometric_as_addressed_simplicial_metric_cell_complexes": True,
            "planar_manifold_asserted": False}


def comparison_audit():
    from theory300_metric import singular_stop, response, residue_moments
    comparisons = 0
    # Rational points on t^2+R^2=1/4, plus the missing endpoint.
    charts = [(s.Rational(1-r*r, 2*(1+r*r)), s.Rational(r, 1+r*r))
              for r in range(5)] + [(-s.Rational(1, 2), s.Integer(0))]
    for t, R in charts:
        M = s.Matrix([[t-s.Rational(1, 2), -R], [R, t+s.Rational(1, 2)]])
        nonzero_row = next(M.row(i) for i in range(2) if M.row(i) != s.zeros(1, 2))
        unit = nonzero_row.T/s.sqrt(nonzero_row.dot(nonzero_row))
        for norm, expected in ((0, 2), (s.Rational(3, 5), 2), (1, 1), (2, 0)):
            x0, rho = norm*unit, s.Integer(10)
            w = M*x0
            a = s.simplify(2*rho*w[0]-(t-s.Rational(1, 2))**2-R**2)
            b = s.simplify(2*rho*w[1]-(t+s.Rational(1, 2))**2-R**2)
            assert (rho*rho-a).is_positive and (rho*rho-b).is_positive
            result = singular_stop(R, rho, a, b, t)
            assert result["real_lift_count"] == expected
            for direction in result["directions"]:
                assert (M*direction-w).applyfunc(s.simplify) == s.zeros(2, 1)
                assert s.simplify(direction.dot(direction)-1) == 0
            comparisons += 1
    # The inconsistent rank-one range condition is separately necessary.
    assert singular_stop(s.Rational(1, 2), 1, 0, 0, 0)["status"] == "inconsistent"
    for apices in ([(-1, 1), (4, 1)], [(0, 1), (2, 2), (3, 3)],
                   [(2, s.Rational(1, 2))]*4):
        expected, _ = independent_response(apices)
        actual = response(apices)
        assert (actual["response"]-expected).applyfunc(s.simplify) == s.zeros(2)
        for pole, residue in actual["unsigned_pole_residues"].items():
            positions = [s.sympify(p) for p, h in apices if 1/(2*s.sympify(h)) == pole]
            recovered = residue_moments(pole, residue)
            assert recovered["multiplicity"] == len(positions)
            assert recovered["sum"] == sum(positions)
            assert recovered["sum_squares"] == sum(p*p for p in positions)
    h1, h2 = s.sqrt(3-2*s.sqrt(2)), s.sqrt(2)-1
    assert s.simplify(h1-h2) == 0 and h1.is_positive and h2.is_positive
    equal_heights = response([(0, h1), (1, h2)])
    group_count = len(equal_heights["unsigned_pole_residues"])
    canonical_grouping = group_count == 1
    if canonical_grouping:
        pole, residue = next(iter(equal_heights["unsigned_pole_residues"].items()))
        assert residue_moments(pole, residue)["multiplicity"] == 2
    return {"singular_generated_positive_radius_cases": comparisons,
            "both_zero_row_endpoints_tested": True,
            "independent_response_reconstruction_cases": 5,
            "equal_algebraic_height_group_count": group_count,
            "equal_algebraic_heights_are_grouped": canonical_grouping}


def interface_audit():
    from theory300_interfaces import singular_service, response_service
    singular = {"receiver": "singular-oriented-marked-ruler-stop", "coefficient": "Q",
                "R": "1/2", "rho": "1/2", "a": 0, "b": -1, "s": 0}
    triangles = {"receiver": "unit-base-independent-triangle-family", "coefficient": "Q",
                 "apices": [[-1, "1/2"], [0, "1/2"], [1, "1/2"]]}
    assert singular_service(singular)["result"]["real_lift_count"] == 2
    assert response_service(triangles)["all_individual_geometry_recovered"] is False
    rejected = 0
    bad_scalars = (True, 0.5, "sqrt(2)", "1e2", "1/0", "1000001", "1/1000001", "1"*25)
    bad_calls = [(singular_service, {**singular, "a": value}) for value in bad_scalars]
    bad_calls += [(response_service, {**triangles, "apices": value}) for value in
                  ([], [[0, 1]]*9, [[0]], [[0, 1, 2]], [(0, 1)], [[0, 0]], [[0, -1]])]
    bad_calls += [(response_service, {**triangles, "receiver": "arbitrary-planar-surface"}),
                  (response_service, {**triangles, "coefficient": "Z"}),
                  (response_service, {**triangles, "source_record": "not-a-native-input"})]
    for function, data in bad_calls:
        try:
            function(data)
        except ValueError:
            rejected += 1
        else:
            raise AssertionError("malformed or out-of-scope public input was accepted")
    assert response_service({**triangles, "apices": [[0, 1]]*8})["all_individual_geometry_recovered"]
    return {"literal_Q_fields_only": True, "triangle_arity_bound": [1, 8],
            "rational_reduced_numerator_denominator_bound": 1000000,
            "expression_text_not_evaluated": True, "independent_hostiles_rejected": rejected,
            "arbitrary_geometry_or_source_record_cast": False}


def receipt():
    return {"schema": "Theory300MetricIndependentReview-v1", "automatic_promotions": 0,
            "partial_isometry": partial_isometry_audit(), "moment_fibre": moment_audit(),
            "nonisometry": collision_audit(), "implementation_comparison": comparison_audit(),
            "public_metric_interfaces": interface_audit(),
            "proof_authority": "independent symbolic and receiver-local reconstruction; not a formal Lean proof"}


if __name__ == "__main__":
    import json
    print(json.dumps(receipt(), indent=2, sort_keys=True))
