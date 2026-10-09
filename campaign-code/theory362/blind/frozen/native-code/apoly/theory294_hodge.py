"""Two-parameter native octic: regular connection and marked Hodge germs.

The supplied-input inverse is calibrated to actual cycle/Betti columns.  It
never interprets rational coefficients of an arbitrary de Rham polynomial as
Betti rationality.  Authoritative geometric scope is in theory294-hodge.md.
"""
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys

import sympy as q

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from apoly import theory290_hodge_gm as old
from apoly import theory293_hodge as prior
from apoly.theory291_hodge import serialize

S, U = q.symbols("s t")
BASELINE = "096b55280bbcbda2765acd6cb04b03d8f07b446e"
CHARS = prior.CHARACTERS
ZETA = prior.ZETA
x = prior.x


def family():
    return sum(e*y**8 for e, y in zip((1, 1, -1, 1, 1, -1), x)) + S*x[0]**4*x[1]**4 + U*x[3]**4*x[4]**4


def clean_matrix(matrix):
    return matrix.applyfunc(q.cancel)


@lru_cache(maxsize=1)
def projector_audit():
    """Every literal inherited diagonal action preserves BOTH perturbations."""
    from apoly.theory291_hodge_cycles import GROUP, ANN
    shifts = ((4, 4, 0, 0, 0, 0), (0, 0, 0, 4, 4, 0))
    for B, D, Q, H in GROUP:
        # Actual subgroup acts on (x3,x4,x2,x5), leaving x0,x1 fixed.
        assert (4*(B+D)) % 8 == 0
    # rho_q^2 acts x2 -> i*x2 and also fixes each polynomial.
    assert all(2*shift[2] % 8 == 0 for shift in shifts)
    return {"group_order": len(GROUP), "both_perturbations_invariant": True,
            "rho_q_squared_invariant": True, "rational_idempotent": "e=(1-rho_q^2)/2 * average(GROUP)",
            "selected_characters": sorted(ANN), "rank_near_origin": 24}


@lru_cache(maxsize=1)
def generic_chart():
    """Griffiths--Dwork certificates on st(s²-4)(t²-4)!=0."""
    gb = old.binary_data(0, S) + old.binary_data(2, U)

    def polynomial_reduce(poly):
        poly = old.clean(poly)
        remainder, quotients = {}, [{} for _ in range(4)]
        while poly:
            exponent = max(poly)
            coefficient = poly[exponent]
            divisor = next((row for row in gb if all(a >= b for a, b in zip(exponent, row[0]))), None)
            if divisor is None:
                remainder[exponent] = coefficient
                del poly[exponent]
                continue
            lead, polynomial, certificate = divisor
            quotient = tuple(a-b for a, b in zip(exponent, lead))
            poly = old.add(poly, old.shifted(polynomial, quotient, coefficient), -1)
            for i in range(4):
                quotients[i] = old.add(quotients[i], old.shifted(certificate[i], quotient, coefficient))
        return remainder, quotients

    def pole_reduce(poly, pole, fixed_exponent):
        out = q.zeros(24, 1)
        while poly:
            remainder, quotients = polynomial_reduce(poly)
            for exponent, coefficient in remainder.items():
                out[old.INDEX[pole, fixed_exponent, exponent]] += coefficient
            if not any(quotients):
                break
            assert pole >= 2
            poly = {}
            for i in range(4):
                poly = old.add(poly, old.diff(quotients[i], i), q.Rational(1, pole-1))
            pole -= 1
        return clean_matrix(out)

    matrices = []
    for shift in ((4, 4, 0, 0), (0, 0, 4, 4)):
        matrices.append(q.Matrix.hstack(*(pole_reduce(old.shifted({shift: 1}, exponent, -pole), pole+1, fixed)
            for pole, fixed, exponent in old.BASIS)))
    change = q.Matrix.hstack(*(pole_reduce({exponent: 1}, pole, fixed)
        for pole, fixed, exponent in prior.FERMAT_BASIS))
    return change, tuple(matrices)


@lru_cache(maxsize=1)
def regular_connection():
    """Two regular 24x24 matrices in the actual Fermat monomial frame."""
    change, generic = generic_chart()
    inverse = clean_matrix(change.inv())
    matrices = tuple(clean_matrix(inverse*(matrix*change + change.diff(parameter)))
                     for matrix, parameter in zip(generic, (S, U)))
    for matrix, regular, parameter in zip(generic, matrices, (S, U)):
        assert clean_matrix(matrix*change + change.diff(parameter)-change*regular) == q.zeros(24)
        assert all(q.denom(entry).subs({S: 0, U: 0}) != 0 for entry in regular)
    curvature = clean_matrix(matrices[1].diff(S)-matrices[0].diff(U)+matrices[0]*matrices[1]-matrices[1]*matrices[0])
    assert curvature == q.zeros(24)
    return matrices


def direct_fermat_connection(shift):
    out = q.zeros(24)
    index = {alpha: i for i, alpha in enumerate(CHARS)}
    signs = (1, 1, -1, 1, 1, -1)
    for col, alpha in enumerate(CHARS):
        pole = sum(alpha)//8
        exponents = [n-1+r for n, r in zip(alpha, shift)]
        coefficient, current = q.Integer(-pole), pole+1
        while any(n >= 7 for n in exponents):
            j = next(i for i, n in enumerate(exponents) if n >= 7)
            coefficient *= q.Rational(exponents[j]-7, 8*signs[j]*(current-1))
            if coefficient == 0:
                break
            exponents[j] -= 8
            current -= 1
        if coefficient:
            beta = tuple(n+1 for n in exponents)
            assert sum(beta)//8 == current
            out[index[beta], col] += coefficient
    return out


@lru_cache(maxsize=1)
def first_response():
    initial = prior.special_cycles()["initial_residue_columns"]
    matrices = tuple(direct_fermat_connection(shift) for shift in
                     ((4, 4, 0, 0, 0, 0), (0, 0, 0, 4, 4, 0)))
    responses = tuple((-matrix*initial)[18:, :] for matrix in matrices)
    a, b, c, d = q.symbols("a_A b_B c_C d_D")
    coefficients = q.Matrix([a, b, c, d])
    jacobian = q.Matrix.hstack(*(response*coefficients for response in responses))
    minor = prior.reduce_constants(jacobian[[2, 5], :].det())
    assert q.expand(minor-18874368*(ZETA**3-ZETA)*((a-b)*c+(a+b)*d)) == 0
    return {"matrices_at_origin": matrices, "responses": responses,
            "mixed_jacobian": jacobian, "mixed_minor": minor,
            "rank_one_mixed_condition": (a-b)*c+(a+b)*d}


def binary_connection(p, variable=S):
    if type(p) is not int or p not in (1, 3):
        raise ValueError("the marked sector has p=1 or p=3 only")
    delta = variable**2-4
    return q.Matrix([[0, q.Rational(p*p, 16)/delta],
                     [-1, -q.Rational(p+2, 2)*variable/delta]])


def binary_horizontal_jets(p, order=7):
    if type(order) is not int or order < 1:
        raise ValueError("positive integral jet order required")
    matrix = binary_connection(p)
    coefficients = [matrix.applyfunc(lambda v: q.series(v, S, 0, order).removeO().coeff(S, j))
                    for j in range(order)]
    jets = [q.eye(2)]
    for n in range(order):
        jets.append(-sum((coefficients[j]*jets[n-j] for j in range(n+1)), q.zeros(2))/(n+1))
    return jets


@lru_cache(maxsize=1)
def projective_coordinate():
    """Exact scalar gauge, not a conclusion drawn from matching finite jets."""
    K1, K3 = (binary_connection(p) for p in (1, 3))
    A1, A3 = K1[0, 1], K3[0, 1]
    B1, B3 = -K1[1, 1], -K3[1, 1]
    # h=(1-u²/4)^(1/4), logarithmic derivative g; h(0)=1.
    g = S/(2*(S**2-4))
    assert q.cancel(B3-B1-2*g) == 0
    assert q.cancel(g.diff(S)+g*g-B3*g-(B3.diff(S)-A3)+(B1.diff(S)-A1)) == 0
    schwarzian = q.factor(2*A1-B1.diff(S)-B1*B1/2)
    assert q.cancel(schwarzian-(2*A3-B3.diff(S)-B3*B3/2)) == 0
    r_series = []
    for p in (1, 3):
        jets = binary_horizontal_jets(p)
        bottom_left = sum(j[1, 0]*S**n for n, j in enumerate(jets))
        bottom_right = sum(j[1, 1]*S**n for n, j in enumerate(jets))
        r_series.append(q.series(bottom_left/bottom_right, S, 0, 8).removeO())
    assert r_series[0] == r_series[1]
    assert r_series[0].coeff(S, 3) == q.Rational(11, 192)
    return {"binary_connections": (K1, K3),
            "scalar_gauge": "h(u)=(1-u^2/4)^(1/4), h(0)=1",
            "gauge_logarithmic_derivative": g,
            "common_Schwarzian": schwarzian,
            "initial_conditions": "r(0)=0, r'(0)=1, r''(0)=0",
            "definition": "r(u)=H_1[1,0](u)/H_1[1,1](u), H_p'=-K_p H_p, H_p(0)=I",
            "series_through_degree7": r_series[0],
            "exact_common_ratio_proof": "scalar second-order gauge and analytic ODE uniqueness",
            "finite_jet_used_as_proof": False}


def _rational_coefficients(coefficients):
    if len(coefficients) != 4:
        raise ValueError("four marked coefficients required")
    result = tuple(q.sympify(c) for c in coefficients)
    if any(c.is_Rational is not True for c in result):
        raise ValueError("coefficients must be exact rational Betti-basis coordinates")
    return result


def marked_hodge_germ(coefficients):
    """Exact analytic ideal classification, for supplied rational A,B,C,D data."""
    aa, bb, cc, dd = _rational_coefficients(coefficients)
    rs, rt = q.symbols("r_s r_t")
    L, M = ZETA**2*aa+bb, ZETA**3*cc+ZETA*dd
    L2, M2 = -ZETA**2*aa+bb, ZETA*cc+ZETA**3*dd
    forms = (q.expand(L*(rs+rt)+M*(rs-rt)), q.expand(L2*(rs+rt)+M2*(rs-rt)))
    obstruction = (aa-bb)*cc+(aa+bb)*dd
    if not any((aa, bb, cc, dd)):
        kind, ideal = "whole-base", ()
    elif not any((cc, dd)):
        kind, ideal = "old-AB-control", (S+U,)
    elif not any((aa, bb)):
        kind, ideal = "old-CD-control", (S-U,)
    elif obstruction:
        kind, ideal = "reduced-isolated-origin", (S, U)
    else:
        # The rational condition parametrizes the orthogonal line uniquely.
        k = cc/(aa+bb) if aa+bb else -dd/(aa-bb)
        assert cc == k*(aa+bb) and dd == -k*(aa-bb) and k != 0
        omega = ZETA+ZETA**3
        slope = prior.reduce_constants(q.expand(-(1+omega*k)**2/(1+2*k*k)))
        cubic = prior.reduce_constants(q.Rational(11, 192)*slope*(1-slope*slope))
        assert prior.reduce_constants((L-M)*slope+(L+M)) == 0
        assert cubic != 0
        kind, ideal = "new-smooth-mixed-curve", (rt-slope*rs,)
        return {"kind": kind, "ideal_in_analytic_coordinates": ideal,
                "original_equations": forms, "rational_parameter_k": k,
                "tangent_slope": slope, "nonzero_cubic_coefficient": cubic,
                "native_producer": "open; old diagonal (2,2,4) factorization obstructed",
                "exact_not_finite_jet": True}
    return {"kind": kind, "ideal": ideal, "original_equations": forms,
            "first_response_obstruction": obstruction, "exact_not_finite_jet": True}


@lru_cache(maxsize=1)
def normalized_block_audit():
    matrices = regular_connection()
    D = q.diag(1, 2, 2, 6)
    for p, block in ((1, [0, 6, 14, 20]), (3, [3, 9, 17, 23])):
        for matrix, parameter, tensor in zip(matrices, (S, U),
            (q.kronecker_product(binary_connection(p, S), q.eye(2)),
             q.kronecker_product(q.eye(2), binary_connection(p, U)))):
            # c_normalized_j=(pole_j-1)! c_j.
            assert clean_matrix(D.inv()*matrix[block, block]*D-tensor) == q.zeros(4)
        for matrix in matrices:
            assert all(matrix[i, j] == 0 for j in block for i in range(24) if i not in block)
    return {"blocks": [[0, 6, 14, 20], [3, 9, 17, 23]],
            "basis_scaling": D, "tensor_identity_exact": True,
            "coordinate_scaling": "y_normalized=D^-1*y_residue"}


def calibrated_class_inverse(column, *, comparison_reference):
    """Recover coefficients from independent residue data, retaining provenance debt.

    comparison_reference names the caller's actual Betti/residue adapter; its
    external provenance is NOT verified by matrix arithmetic.  The return is
    an exact receiver-local reconstruction, not a new rationality oracle.
    """
    if not isinstance(comparison_reference, str) or not comparison_reference.strip():
        raise ValueError("an independently supplied Betti/residue comparison is required")
    def has_float(value):
        if isinstance(value, (list, tuple, q.MatrixBase)):
            return any(has_float(entry) for entry in value)
        return isinstance(value, (float, q.Float)) or bool(q.sympify(value).atoms(q.Float))
    if has_float(column):
        raise ValueError("calibrated residue entries must be exact; floating-point atoms are rejected")
    column = q.Matrix(column)
    if column.shape != (24, 1):
        raise ValueError("a complete 24-row calibrated residue column is required")
    if column.atoms(q.Float):
        raise ValueError("calibrated residue entries must be exact; floating-point atoms are rejected")
    Y = prior.special_cycles()["initial_residue_columns"]
    rows = [6, 9, 14, 17]
    # Explicit inverse in the finite etale calibration algebra.  Unlike a
    # generic-symbol inverse this has no spurious cyclotomic denominators.
    inverse_a2 = -prior.a**2/2
    p = inverse_a2*(column[6]+column[14])/1024
    r = inverse_a2*(column[9]+column[17])/2048
    u = inverse_a2*(column[6]-column[14])/1024
    v = inverse_a2*(column[9]-column[17])/2048
    raw = q.Matrix([-ZETA**2*(p-r)/2, (p+r)/2,
                    -(ZETA*u+ZETA**3*v)/2, -(ZETA**3*u+ZETA*v)/2])
    def reduce_rational_function(value):
        numerator, denominator = q.fraction(q.cancel(value))
        # All constant inverses live in the finite etale coefficient algebra.
        if denominator.free_symbols - {prior.a, ZETA}:
            return q.cancel(value)
        inv_a = -prior.a**3/2
        inv_z = -ZETA**3
        expanded = q.expand(value)
        replaced = expanded.replace(lambda e: e.is_Pow and e.base == prior.a and e.exp.is_Integer and e.exp < 0,
                                    lambda e: inv_a**(-e.exp))
        replaced = replaced.replace(lambda e: e.is_Pow and e.base == ZETA and e.exp.is_Integer and e.exp < 0,
                                    lambda e: inv_z**(-e.exp))
        return prior.reduce_constants(replaced)
    coefficients = raw.applyfunc(reduce_rational_function)
    residual = (column-Y*coefficients).applyfunc(reduce_rational_function)
    if any(residual):
        raise ValueError("supplied class is outside the calibrated rank-four Hodge sector")
    rational = _rational_coefficients(tuple(coefficients))
    return {"coefficients_A_B_C_D": rational, "exact_residual": residual,
            "comparison_reference": comparison_reference,
            "external_comparison_provenance_verified_by_this_function": False,
            "native_signed_rational_cycle": dict(zip(("A", "B", "C", "D"), rational)),
            "integrality_claim": False, "effectivity_claim": False}


def diagonal_producer_obstruction():
    c, d = q.symbols("c d")
    Q = q.Matrix([[1, S/2, -c/2, 0], [S/2, 1, 0, -d/2],
                  [-c/2, 0, 1, U/2], [0, -d/2, U/2, 1]])
    minors = {str(indices): q.factor(Q[list(indices), list(indices)].det())
              for indices in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3))}
    assert q.expand(4*(minors[str((0, 1, 2))]-minors[str((0, 2, 3))])) == U**2-S**2
    return {"remainder_quadratic_form_in_fourth_powers": Q,
            "principal_three_by_three_minors": minors,
            "necessary_parameter_equation": S**2-U**2,
            "scope": "quadratics x2^2-A*x0*x3, x5^2-B*x1*x4 and quartic factors linear in x0^4,x1^4,x3^4,x4^4",
            "not_a_general_cycle_obstruction": True}


def mixed_hodge_plane(k):
    k = q.sympify(k)
    if k.is_Rational is not True or k == 0:
        raise ValueError("a nonzero exact rational mixed parameter is required")
    inclusion = q.Matrix([[1, 0], [0, 1], [k, k], [-k, k]])
    gram = 32*inclusion.T*inclusion
    assert gram == 32*(1+2*k*k)*q.eye(2)
    first = marked_hodge_germ(tuple(inclusion[:, 0]))
    second = marked_hodge_germ(tuple(inclusion[:, 1]))
    assert first["tangent_slope"] == second["tangent_slope"]
    return {"rational_parameter": k, "marked_plane_inclusion": inclusion,
            "intersection_Gram": gram, "common_tangent_slope": first["tangent_slope"],
            "exact_flat_Hodge_rank_in_initial_four_space": 2,
            "algebraic_cycle_producer_on_branch": False}


def integral_denominator_bounds():
    """Actual group-correspondence denominator, not a Pham comparison."""
    denominator = 2*projector_audit()["group_order"]
    gram = 32*denominator**2*q.eye(4)
    determinant = gram.det()
    assert denominator == 1024 and determinant == 2**100
    return {"actual_integral_multiple_of_each_marked_class": denominator,
            "reason": "1024e is a signed sum of actual integral Betti automorphisms",
            "L0_definition": "Z*A+Z*B+Z*C+Z*D; not asserted integral",
            "Lambda_definition": "H^4(X0,Z)_free intersect span_Q(A,B,C,D)",
            "proved_lattice_bracket": "1024*L0 subset Lambda subset (1/32768)*L0",
            "integral_sublattice_Gram": gram,
            "integral_sublattice_determinant": determinant,
            "index_bound": "[Lambda:1024*L0] is a power of 2 no larger than 2^50",
            "exact_index": None, "A_B_C_D_integrality_established": False,
            "missing_input": "actual integral Fermat/Pham lattice embedding with cycle/projector comparison",
            "Gram_alone_infers_lattice": False}


def monomials_of_degree(degree, variables=6):
    if variables == 1:
        return ((degree,),)
    return tuple((first,)+tail for first in range(degree+1)
                 for tail in monomials_of_degree(degree-first, variables-1))


def fermat_remainder(polynomial):
    return prior.coefficient_reduce(q.Add(*(coefficient*q.prod(y**n for y, n in zip(x, exponent))
        for exponent, coefficient in q.Poly(q.expand(polynomial), *x).terms() if max(exponent) <= 6)))


@lru_cache(maxsize=1)
def period_kernel_reconstruction():
    """Unprojected actual CI only: multiplication annihilator over Q[a]/(a⁴+2)."""
    from sympy.polys.matrices import DomainMatrix
    factors = prior.special_cycles()["factor_pairs_A"]
    full = prior.coefficient_reduce(prior.determinant().subs(
        {prior.T: 0, prior.c: -2, prior.b: prior.a}, simultaneous=True))
    P = fermat_remainder(full)
    for factor in factors:
        assert fermat_remainder(P*factor) == 0
    # The global nonzero i factor has no effect on the kernel; this leaves a
    # genuine irreducible number field, avoiding independent-root ambiguity.
    simple_P = q.expand(P/ZETA**2)
    root = q.root(-2, 4)
    field = q.QQ.algebraic_field(root)
    coefficient_cache = {}
    def convert(value):
        if value not in coefficient_cache:
            coefficient_cache[value] = field.from_sympy(value.subs(prior.a, root))
        return coefficient_cache[value]
    terms = q.Poly(simple_P, *x).terms()
    stages = []
    for degree in (2, 4):
        basis = monomials_of_degree(degree)
        output_exponents = sorted({tuple(i+j for i, j in zip(m, n))
            for m in basis for n, _ in terms if all(i+j <= 6 for i, j in zip(m, n))})
        row_lookup = {m: j for j, m in enumerate(output_exponents)}
        entries = {}
        for col, monomial in enumerate(basis):
            for exponent, coefficient in terms:
                output = tuple(i+j for i, j in zip(monomial, exponent))
                if max(output) <= 6:
                    entries.setdefault(row_lookup[output], {})[col] = convert(coefficient)
        matrix = DomainMatrix(entries, (len(output_exponents), len(basis)), field)
        rank = matrix.rank()
        expected_kernel = 2 if degree == 2 else 43
        assert len(basis)-rank == expected_kernel
        stages.append({"degree": degree, "input_dimension": len(basis),
                       "multiplication_rank": rank, "kernel_dimension": expected_kernel,
                       "output_monomials": len(output_exponents)})
    q1, q2 = factors[0], factors[2]
    U4 = x[0]**4+x[3]**4
    V4 = x[1]**4+x[4]**4
    projected = prior.special_cycles()["projected_determinants_A_B_C_D"][0]
    hostile = fermat_remainder(q1*projected)
    assert hostile != 0
    return {"actual_unprojected_residue_polynomial": P,
            "all_six_factor_annihilations_exact": True, "stages": stages,
            "degree2_kernel_basis": [q1, q2],
            "degree4_kernel": "q1*S2 + q2*S2 + span(U4,V4), dimension 43",
            "quartic_residual_basis_mod_quadratics": [U4, V4],
            "actual_surface_quartic": factors[4], "complementary_quartic": factors[5],
            "actual_surface_ideal_degree4_dimension": 42,
            "degree4_period_kernel_selects_surface_uniquely": False,
            "projected_class_hostile_q1_product": hostile,
            "projected_class_recovers_same_quadratics": False,
            "source": {"title": "On reconstructing subvarieties from their periods",
                "authors": "Hossein Movasati and Emre Can Sertöz",
                "version": "arXiv:1908.03221v2, 2020-10-03",
                "url": "https://arxiv.org/html/1908.03221v2",
                "pdf_url": "https://arxiv.org/pdf/1908.03221v2",
                "pdf_sha256": "60a5b116890748c6e001cd30e7ee71d99d1c3c24f06132ed6b62e9b7154433a5",
                "anchors": "Definition 2.1, Proposition 2.5, Corollaries 2.6 and 2.7, Example 2.11",
                "read_after_blind_freeze": True},
            "scope": "native actual complete intersection; no general Hodge-cycle reconstruction theorem"}


def receipt():
    Ns, Nt = regular_connection()
    direct = first_response()["matrices_at_origin"]
    assert Ns.subs(S, 0) == direct[0] and Nt.subs(U, 0) == direct[1]
    return serialize({"schema": "Theory294TwoParameterHodge-v1", "baseline": BASELINE,
        "automatic_promotions": 0, "family": family(), "projector": projector_audit(),
        "regular_residue_characters": CHARS, "regular_connection_s": Ns,
        "regular_connection_t": Nt, "flatness_curvature_zero": True,
        "smooth_base": "(s^2-4)*(t^2-4)!=0; local marked germ at (0,0)",
        "factorial_tensor_blocks": normalized_block_audit(),
        "projective_coordinate": projective_coordinate(), "first_response": first_response(),
        "marked_germ_examples": {str(c): marked_hodge_germ(c) for c in
            ((0, 0, 0, 0), (1, 2, 0, 0), (0, 0, 1, 2), (1, 0, 1, 0), (1, 0, 1, -1), (1, 1, 2, 0))},
        "new_rank_two_Hodge_plane_example": mixed_hodge_plane(1),
        "native_producer_obstruction": diagonal_producer_obstruction(),
        "unprojected_period_kernel": period_kernel_reconstruction(),
        "integral_lattice": integral_denominator_bounds(),
        "nonclaims": ["native cycles on new mixed branches", "all-fibre Hodge generation",
            "integral saturation", "rational de Rham coefficients imply rational Betti class",
            "degree4 period kernel uniquely reconstructs surface", "formal proof"]})


if __name__ == "__main__":
    print(json.dumps(receipt(), indent=2, sort_keys=True))
