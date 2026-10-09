"""Exact companions for common-domain mixed response and native torus covers.

Infinite proofs live in theory327-spectral.md and theory327-trace.md. These
finite packets do not numerically solve an infinite inverse or prove descent.
"""
from copy import deepcopy
from fractions import Fraction as F
from math import isqrt

import theory326_spectral as prior


def sqrt_lower(value, bits=24):
    value = F(value)
    if value < 0:
        raise ValueError("nonnegative radicand required")
    scale = 1 << bits
    return F(isqrt(value.numerator*scale*scale//value.denominator), scale)


def matmul(a, b):
    return [[sum((x*y for x, y in zip(row, col)), F(0)) for col in zip(*b)] for row in a]


def finite_projection_jet(eigenvalues, z, w, rank=2):
    """Exact algebraic shadow; a supplied finite spectrum is NOT native evidence."""
    lam = list(map(F, eigenvalues))
    n = len(lam)
    z, w = [[list(map(F, row)) for row in a] for a in (z, w)]
    if not 0 < rank < n or not max(lam[:rank]) < min(lam[rank:]):
        raise ValueError("bottom finite cluster needs an exterior gap")
    if any(len(a) != n or any(len(row) != n for row in a) for a in (z, w)):
        raise ValueError("square finite perturbations required")
    if any(a[i][j] != a[j][i] for a in (z, w) for i in range(n) for j in range(n)):
        raise ValueError("symmetric finite perturbations required")
    derivatives = []
    for a in (z, w):
        d = [[F(0)]*n for _ in range(n)]
        for k in range(rank, n):
            for i in range(rank):
                d[k][i] = d[i][k] = -a[k][i]/(lam[k]-lam[i])
        derivatives.append(d)
    dz, dw = derivatives
    products = [matmul(dz, dw), matmul(dw, dz)]
    dd = [[F(0)]*n for _ in range(n)]
    zw, wz, wz2, zw2 = matmul(z, dw), matmul(dw, z), matmul(w, dz), matmul(dz, w)
    for i in range(n):
        for j in range(n):
            if i < rank and j < rank:
                dd[i][j] = -sum(p[i][j] for p in products)
            elif i >= rank and j >= rank:
                dd[i][j] = sum(p[i][j] for p in products)
            elif i >= rank:
                dd[i][j] = -(zw[i][j]-wz[i][j]+wz2[i][j]-zw2[i][j])/(lam[i]-lam[j])
    for i in range(rank):
        for j in range(rank, n):
            dd[i][j] = dd[j][i]
    return {"P_z": dz, "P_w": dw, "P_zw": dd,
            "sum_mixed_Hessian": sum(matmul(dw, z)[i][i] for i in range(n)),
            "authority": "finite algebraic formula shadow only"}


def fixture():
    return {"receiver": "actual-domain-mixed-cluster-response",
            "operator": prior.fixture(), "minimum_coupling": "1/8"}


def analysis(p):
    if type(p) is not dict or set(p) != set(fixture()) or p["receiver"] != fixture()["receiver"]:
        raise ValueError("literal mixed actual-domain receiver required")
    old = prior.analysis(p["operator"])
    req = p["operator"]["request"]
    bits = prior.integer(int(req["precision_bits"]), 8, 24)
    e0 = prior.rational(p["minimum_coupling"])
    radius = F(req["coupling_radius"])
    if not 0 <= e0 <= radius:
        raise ValueError("coupling floor inside inherited radius required")
    if abs(F(req["coupling"])) < e0:
        raise ValueError("current literal operator is outside the requested coupling annulus")
    gap = F(old["cluster"]["outer_gap_lower"])
    alo, ahi = map(F, old["uniform_unit_potential_window"])
    rows = []
    polynomials, norms, scalar_error = [], [], []
    for s in old["inherited_scalar_certificates"]:
        w = s["trial_witnesses"][s["response"]["witness_index"]]
        v = list(map(F, w["variance"]))
        mu = list(map(F, w["mean"]))
        var = max(prior.poly.evaluate(v, a) for a in (alo, ahi))
        upper = prior.poly.evaluate(mu, ahi)
        scalar_gap = 36-upper
        if scalar_gap <= 0:
            raise ValueError("native trial/exterior scalar separation required")
        eta = var/scalar_gap**2
        distance = prior.rdic.sqrt_up(2*eta, bits)
        rows.append({"variance_uniform_upper": var, "ground_uniform_upper": upper,
                     "excited_mass_uniform_upper": eta, "ground_trial_distance_upper": distance})
        wpoly = list(map(F, w["polynomial"]))
        polynomials.append(wpoly)
        norms.append(prior.rdic.dot(wpoly, wpoly))
        scalar_error.append(distance)
    overlap = prior.rdic.dot(polynomials[0], [F(0)]+polynomials[1])
    q2 = overlap**2/(norms[0]*norms[1])
    c_lower = max(F(0), sqrt_lower(q2, bits)-sum(scalar_error))
    base_gap = gap+2*radius
    schur_denominator = base_gap-2*radius
    # h(e)=2 e c-e²/(Delta-2e) is concave on 0<=e<Delta/2.
    endpoint_bounds = [2*t*c_lower-t*t/(base_gap-2*t) for t in (e0, radius)]
    internal = max(F(0), min(endpoint_bounds)) if e0 > 0 else F(0)
    hessian = [[1/gap, 2/gap, 2/gap],
               [2/gap, 4/gap, 4/gap],
               [2/gap, 4/gap, 4/gap]]
    out = {"schema": "Theory327MixedClusterCertificate-v1", "input": deepcopy(p),
           "actual_domain": old["actual_domain"], "inherited": old,
           "parameters": ["a", "b", "e"], "Hessian_absolute_entry_upper": hessian,
           "Hessian_negative_semidefinite": True,
           "projector_second_mixed_HS_upper": [[16/gap**2]*3 for _ in range(3)],
           "projector_second_bound_uses_internal_gap": False,
           "scalar_native_overlap_certificate": rows,
           "trial_overlap_squared": q2, "ground_overlap_uniform_lower": c_lower,
           "uncoupled_outer_gap_lower": base_gap,
           "Schur_remainder_uniform_upper": radius**2/schur_denominator,
           "minimum_coupling": e0, "internal_gap_uniform_lower": internal,
           "internal_gap_positive_certified": internal > 0,
           "zero_coupling_uniform_internal_gap_claimed": False,
           "analytic_projector_claimed": True,
           "global_analytic_ordered_eigenvectors_claimed": False,
           "source_KE_theorem_transferred": False, "native_global_building_map": False,
           "authority": "written common-domain analytic proof and exact trial/Schur bound",
           "automatic_promotions": 0}
    return prior.rdic.encode(out)


def contraction_fixture():
    return {"receiver": "actual-domain-vector-cubic-correction",
            "potential": "1", "shift": "0", "coupling": "1/4",
            "domain": "inherited-singular-plus-Dirichlet",
            "norm": "L-infinity-vector-Euclidean", "nonlinearity": "norm-square-times-vector",
            "trial_scale": "1/32", "residual_scale": "1/8", "ball_radius": "1/16",
            "iteration_bound": 8}


def contraction_analysis(p):
    f = contraction_fixture()
    if type(p) is not dict or set(p) != set(f):
        raise ValueError("literal vector-cubic receiver required")
    for k in ("receiver", "domain", "norm", "nonlinearity"):
        if p[k] != f[k]:
            raise ValueError("actual domain, Banach norm and vector cubic required")
    a, b, e, kappa, eta, radius = [prior.rational(p[k]) for k in
        ("potential", "shift", "coupling", "trial_scale", "residual_scale", "ball_radius")]
    steps = prior.integer(p["iteration_bound"], 0, 16)
    if not 0 <= a <= 64 or abs(b) > 4 or abs(e) > 1 or not 0 <= kappa <= F(1, 4):
        raise ValueError("bounded native operator and trial family required")
    if not 0 < eta <= 1 or not 0 < radius <= 1:
        raise ValueError("positive residual and radius required")
    delta = 9-abs(b)-abs(e)
    inverse = 3/delta
    alpha1, alpha3 = eta/4, 3*kappa+3*radius/2
    invariant = inverse*(alpha1+alpha3*radius**2)
    q = 2*inverse*alpha3*radius
    if invariant > radius or q >= 1:
        raise ValueError("invariant-ball and strict vector-cubic contraction gates required")
    us, uo = [F(0), F(0), kappa, F(0), -3*kappa/5], [F(0), kappa, -kappa]
    squared_norm = prior.poly.poly_add(prior.poly.poly_mul(us, us), prior.poly.poly_mul(uo, uo))
    nonlinear = [prior.poly.poly_mul(squared_norm, u) for u in (us, uo)]
    hs = prior.poly.poly_add(prior.rdic.scalar_operator(us, "singular", a), prior.poly.poly_scale(us, b))
    hs = prior.poly.poly_add(hs, prior.poly.poly_scale([F(0)]+uo, e))
    ho = prior.poly.poly_add(prior.rdic.scalar_operator(uo, "regular", a), prior.poly.poly_scale(uo, -b))
    ho = prior.poly.poly_add(ho, prior.poly.poly_scale([F(0)]+us, e))
    residual = [[F(0), F(0), eta, -eta], [F(0), eta, -2*eta, eta]]
    forcing = [prior.poly.poly_add(prior.poly.poly_add(h, n), r)
               for h, n, r in zip((hs, ho), nonlinear, residual)]
    return prior.rdic.encode({"schema": "Theory327VectorCubicCertificate-v1", "input": deepcopy(p),
        "trial_polynomials": [us, uo], "forcing_polynomials": forcing,
        "residual_polynomials": residual, "trial_norm_upper": kappa,
        "coercivity_lower": delta, "inverse_Linfinity_upper": inverse,
        "residual_norm_upper": alpha1, "quadratic_Lipschitz_constant": alpha3,
        "invariant_image_radius_upper": invariant, "contraction_constant": q,
        "solution_correction_upper": inverse*alpha1/(1-q),
        "iteration_error_upper": q**steps*inverse*alpha1/(1-q),
        "linearization_multiplication": "|u0|² I+2 u0 u0^T (positive semidefinite)",
        "actual_operator_domain_solution": True, "fixed_point_defined_on_entire_norm_ball": True,
        "infinite_inverse_numerically_applied": False, "KE_metric_constructed": False,
        "automatic_promotions": 0})


def determinant(matrix):
    a = [list(map(F, row)) for row in matrix]
    n, out = len(a), F(1)
    if any(len(row) != n for row in a):
        raise ValueError("square matrix required")
    for i in range(n):
        pivot = next((j for j in range(i, n) if a[j][i]), None)
        if pivot is None:
            return F(0)
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            out = -out
        p = a[i][i]
        out *= p
        for j in range(i+1, n):
            if a[j][i]:
                ratio = a[j][i]/p
                for k in range(i+1, n):
                    a[j][k] -= ratio*a[i][k]
                a[j][i] = F(0)
    return out


def torus_laplacian(n, rx, ry):
    n = prior.integer(n, 1, 8)
    rx, ry = F(rx), F(ry)
    dim = n*n
    a = [[F(0)]*dim for _ in range(dim)]
    for x in range(n):
        for y in range(n):
            j = n*x+y
            a[j][j] = rx*rx+ry*ry+2
            for dx, dy, scale in ((1, 0, rx), (-1, 0, rx), (0, 1, ry), (0, -1, ry)):
                a[n*((x+dx)%n)+(y+dy)%n][j] -= scale
    return a


def trace_fixture():
    return {"receiver": "equivariant-two-torus-local-coefficient-cover",
            "degree": 6, "radius_x": "1", "radius_y": "1",
            "deck_action": "left-regular-Cn-times-Cn", "trace": "normalized-cover-dimension",
            "kernel_convention": "reduced-pseudodeterminant", "precision_bits": 24}


def trace_analysis(p):
    f = trace_fixture()
    if type(p) is not dict or set(p) != set(f):
        raise ValueError("literal equivariant two-torus cover required")
    for k in ("receiver", "deck_action", "trace", "kernel_convention"):
        if p[k] != f[k]:
            raise ValueError("native deck action, normalized cover trace and kernel convention required")
    n = prior.integer(p["degree"], 1, 8)
    bits = prior.integer(p["precision_bits"], 8, 32)
    rx, ry = [prior.rational(p[k]) for k in ("radius_x", "radius_y")]
    if not F(1, 2) <= rx <= 2 or not F(1, 2) <= ry <= 2:
        raise ValueError("positive coefficient radii in [1/2,2] required")
    matrix = torus_laplacian(n, rx, ry)
    critical = rx == ry == 1
    det = F(0) if critical else determinant(matrix)
    reduced = n*n*determinant([row[1:] for row in matrix[1:]]) if critical else det
    if reduced <= 0:
        raise ValueError("strictly positive reduced determinant required")
    logdet = [v/(n*n) for v in prior.log_interval(reduced, bits)]
    gap = (rx-1)**2+(ry-1)**2
    if critical:
        error = (40/F(n)+(40+F(22, 7)*(2*prior.log_interval(F(n), bits)[1]+1))/F(n*n)
                 if n >= 5 else None)
    else:
        error = 44*(rx+ry)/(7*n*gap)
    return prior.rdic.encode({"schema": "Theory327EquivariantTorusLogCertificate-v1", "input": deepcopy(p),
        "group": [n, n], "cell_dimensions": [n*n, 2*n*n, n*n],
        "d0": "(rx R_x-I,ry R_y-I)", "d1": "(ry R_y-I,-(rx R_x-I))",
        "d1_d0_zero": True, "deck_equivariant_in_every_degree": True,
        "degree_laplacians": "Delta0,diag(Delta0,Delta0),Delta0",
        "degree_zero_laplacian_matrix": matrix, "finite_determinant": det,
        "finite_reduced_determinant": reduced, "kernel_dimensions": [1, 2, 1] if critical else [0, 0, 0],
        "normalized_degree_zero_kernel_trace": F(int(critical), n*n),
        "diffuse_kernel_trace": F(0), "normalized_logdet_interval": logdet,
        "finite_to_Haar_log_error_upper": error,
        "Haar_log_interval": None if error is None else [logdet[0]-error, logdet[1]+error],
        "uniform_positive_gap_lower": gap, "critical_error_proved_from_degree": 5,
        "finite_backend_degree_upper": 8, "analytic_all_degree_theorem": True,
        "old_diagonal_character_action_repaired": False,
        "noncyclic_for_degree_greater_than_one": n > 1,
        "perfectoid_or_global_building_realization": False,
        "automatic_promotions": 0})
