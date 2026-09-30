"""Same-S_a Abel metric, integer variational receiver, and exact germ companions.

The all-test-function coercivity and Sobolev transport proofs are written in
theory335-pole.md. Rational probes and central jets do not certify a uniform
chart radius, a PDE solution function, or a variable-coefficient heat theorem.
"""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import comb, factorial, isqrt
import json

import theory334_pole as prior

Gaussian, I = prior.Gaussian, prior.I
pole = prior.prior.prior
BASELINE = "356588eb99e2352a48da994fb4ac23d5d40635b0"
SCHEMA = "Theory335VariablePolarMetricInput-v1"
DEGREES = {"ordinary-divisor": 2, "R_Q": 1, "H_dR_Q": 2}
LOW, HIGH = Q(2, 9), Q(9, 2)


def gj(value):
    return prior.gaussian_json(value)


def conjugate(z):
    return Gaussian(z.real, -z.imag)


def norm(z):
    return z.real*z.real+z.imag*z.imag


def gaussian(value):
    return pole.prior.gaussian(value)


def rational(value):
    return prior.rational(value, 1024)


def exact_sqrt(value):
    if value < 0:
        raise ValueError("positive metric coefficient required")
    a, b = isqrt(value.numerator), isqrt(value.denominator)
    return Q(a, b) if a*a == value.numerator and b*b == value.denominator else None


def real_metric_from_weights(h1, h2, b):
    """Realification of h2|d_sigma|²+h1|d_nu+b*d_sigma|²."""
    if h1 <= 0 or h2 <= 0:
        raise ValueError("strictly positive Hermitian weights required")
    n, ar, br = norm(b), b.real, b.imag
    G = [[h2+h1*n, 0, h1*ar, h1*br], [0, h2+h1*n, -h1*br, h1*ar],
         [h1*ar, -h1*br, h1, 0], [h1*br, h1*ar, 0, h1]]
    B = [[1/h2, 0, -ar/h2, -br/h2], [0, 1/h2, br/h2, -ar/h2],
         [-ar/h2, br/h2, 1/h1+n/h2, 0], [-br/h2, -ar/h2, 0, 1/h1+n/h2]]
    if any(sum(G[i][k]*B[k][j] for k in range(4)) != int(i == j) for i in range(4) for j in range(4)):
        raise ArithmeticError("actual Abel real metric inverse failed")
    return G, B, h1*h2


def metric_coefficients(a, sigma, nu):
    """Exact squared positive Abel weights; no guessed real square roots.

    Cancellation of the apparent |sigma|^2/|sigma|^2 in the second weight is
    an identity before evaluating sigma=0, not an independently chosen sheet.
    """
    t = sigma*sigma
    if any(value == Gaussian() for value in (t+a, a*t+1, t-1)):
        raise ValueError("metric probe hits an excluded chart denominator")
    x = (a*t+1)/(t+a)
    f = pole.F(a, x+nu)
    if f == Gaussian():
        raise ValueError("first elliptic factor must remain unramified")
    b = 2*sigma*(a*a-1)/(t+a)**2
    h1sq = norm(pole.F(a, 1/a))/norm(f)
    h2sq = norm(a)/(norm(a*t+1)*norm(t+a)*norm(t-1))
    return {"X": x, "b": b, "h1_squared": h1sq,
            "h2_squared": h2sq, "b_squared_modulus": norm(b)}


def metric_probe(a, entered):
    if type(entered) is not dict or set(entered) != {"sigma", "nu"}:
        raise ValueError("literal sigma/nu metric probe required")
    sigma, nu = gaussian(entered["sigma"]), gaussian(entered["nu"])
    if max(norm(sigma), norm(nu)) > Q(1, 16):
        raise ValueError("bounded small metric probe required")
    c = metric_coefficients(a, sigma, nu)
    if (not Q(1, 4) <= c["h1_squared"] <= 4 or
            not Q(1, 4) <= c["h2_squared"] <= 4 or c["b_squared_modulus"] > Q(1, 4)):
        raise ValueError("metric probe fails supplied coefficient chart guards")
    h1, h2 = exact_sqrt(c["h1_squared"]), exact_sqrt(c["h2_squared"])
    exact = None
    if h1 is not None and h2 is not None:
        G, B, D = real_metric_from_weights(h1, h2, c["b"])
        exact = {"G": [[str(x) for x in row] for row in G],
                 "G_inverse": [[str(x) for x in row] for row in B], "volume_density": str(D)}
    return {"point": deepcopy(entered), "X": gj(c["X"]), "b": gj(c["b"]),
            "h1_squared": str(c["h1_squared"]), "h2_squared": str(c["h2_squared"]),
            "b_squared_modulus": str(c["b_squared_modulus"]),
            "h1_exact_rational_if_available": str(h1) if h1 is not None else None,
            "h2_exact_rational_if_available": str(h2) if h2 is not None else None,
            "exact_rational_metric_if_available": exact,
            "finite_probe_certifies_uniform_bounds_or_chart_inclusion": False}


def determinant(matrix):
    n = len(matrix)
    total = matrix[0][0]*0
    for permutation in permutations(range(n)):
        parity = sum(permutation[i] > permutation[j] for i in range(n) for j in range(i+1, n))
        term = matrix[0][0]*0+1
        for i, j in enumerate(permutation):
            term *= matrix[i][j]
        total += (-1)**parity*term
    return total


def compound(matrix, degree):
    axes = list(combinations(range(4), degree))
    return axes, [[determinant([[matrix[i][j] for j in jj] for i in ii])
                   for jj in axes] for ii in axes]


class Jet1:
    """Four first real derivatives, used only for the central metric germ."""
    def __init__(self, value=0, derivatives=(0, 0, 0, 0)):
        self.value = Q(value)
        self.derivatives = tuple(Q(x) for x in derivatives)

    @staticmethod
    def coerce(other):
        return other if isinstance(other, Jet1) else Jet1(other)

    def __add__(self, other):
        other = self.coerce(other)
        return Jet1(self.value+other.value, [a+b for a, b in zip(self.derivatives, other.derivatives)])

    __radd__ = __add__

    def __neg__(self):
        return Jet1(-self.value, [-x for x in self.derivatives])

    def __sub__(self, other):
        return self+-self.coerce(other)

    def __rsub__(self, other):
        return self.coerce(other)+-self

    def __mul__(self, other):
        other = self.coerce(other)
        return Jet1(self.value*other.value,
                    [a*other.value+self.value*b for a, b in zip(self.derivatives, other.derivatives)])

    __rmul__ = __mul__


def central_metric_germ(a, degree):
    """Exact formal adjoint D_i^dagger=-D_i-M_q^-1*D_i(M_q) at the center.

    M_q=D*exterior_power_q(G^-1), with actual metric form weights retained.
    M_q(0)=Id, so the first adjoint coefficients are exact rational matrices.
    """
    beta = 2*(a*a-1)/(a*a)
    ell = pole.L(a, 1/a)
    dh = (Q(0), Q(0), -2*ell.real, 2*ell.imag)
    zero = Jet1()
    G = [[zero for _ in range(4)] for _ in range(4)]
    for k in range(4):
        G[k][k] = Jet1(1, dh if k >= 2 else (0, 0, 0, 0))
    ar = (beta.real, -beta.imag, 0, 0)
    br = (beta.imag, beta.real, 0, 0)
    for i, j, derivatives in ((0, 2, ar), (0, 3, br), (1, 2, tuple(-x for x in br)), (1, 3, ar)):
        G[i][j] = G[j][i] = Jet1(0, derivatives)
    B = [[Jet1(int(i == j), tuple(-x for x in G[i][j].derivatives)) for j in range(4)] for i in range(4)]
    axes, C = compound(B, degree)
    density = Jet1(1, dh)
    M = [[density*x for x in row] for row in C]
    return {"point": "sigma=nu=0;normalized-Abel-metric",
            "real_axes": ["Re_sigma", "Im_sigma", "Re_nu", "Im_nu"],
            "wedge_axes": [list(x) for x in axes],
            "X_sigma_sigma": gj(beta), "density_value": "1",
            "density_first_derivatives": [str(x) for x in dh],
            "G_value": [[str(int(i == j)) for j in range(4)] for i in range(4)],
            "G_first_derivatives": [[[str(G[i][j].derivatives[k]) for j in range(4)] for i in range(4)] for k in range(4)],
            "form_density_value": [[str(int(i == j)) for j in range(len(axes))] for i in range(len(axes))],
            "adjoint_zeroth_order_matrices": [[[str(M[i][j].derivatives[k]) for j in range(len(axes))]
                                              for i in range(len(axes))] for k in range(4)],
            "formal_adjoint": "D_i^dagger v=-D_i v-M_q^(-1)(D_i M_q)v;M_q=D*exterior_q(G^-1)",
            "variable_coefficient_derivatives_discarded": False}


class Series:
    """Pure sigma Taylor coefficients to degree3 at bar_sigma=nu=bar_nu=0."""
    def __init__(self, coefficients=()):
        values = list(coefficients)
        self.coefficients = tuple(Gaussian.coerce(x) for x in (values+[0]*4)[:4])

    @staticmethod
    def coerce(other):
        return other if isinstance(other, Series) else Series([other])

    def __add__(self, other):
        other = self.coerce(other)
        return Series([a+b for a, b in zip(self.coefficients, other.coefficients)])

    __radd__ = __add__

    def __neg__(self):
        return Series([-x for x in self.coefficients])

    def __sub__(self, other):
        return self+-self.coerce(other)

    def __rsub__(self, other):
        return self.coerce(other)+-self

    def __mul__(self, other):
        other = self.coerce(other)
        return Series([sum((self.coefficients[j]*other.coefficients[k-j] for j in range(k+1)), Gaussian())
                       for k in range(4)])

    __rmul__ = __mul__

    def inverse(self):
        if self.coefficients[0] == Gaussian():
            raise ValueError("invertible central metric series required")
        out = [1/self.coefficients[0]]
        for k in range(1, 4):
            out.append(-sum((self.coefficients[j]*out[k-j] for j in range(1, k+1)), Gaussian())/self.coefficients[0])
        return Series(out)

    def __truediv__(self, other):
        return self*self.coerce(other).inverse()


def normal_density_jets(a, degree, inverse=False):
    """Actual M_q pure normal derivatives through order3, not entered labels.

    Positive square-root germs are normalized to1 at the center. The square
    identities and inverse matrix identity are checked in the truncated ring.
    This ring receipt is not a proof of an all-neighborhood analytic identity.
    """
    if type(degree) is not int or degree not in (1, 2) or type(inverse) is not bool:
        raise ValueError("literal form degree1,2 and density direction required")
    x2 = (a*a-1)/(a*a)
    h1 = Series([1, 0, -pole.L(a, 1/a)*x2])
    h2 = Series([1, 0, -(a+1/a-1)/2])
    b = Series([0, 2*x2, 0, -4*x2/a])
    for weight, denominator in ((h1, Series([1, 0, 2*pole.L(a, 1/a)*x2])),
                                (h2, Series([1, 0, a+1/a-1]))):
        if (weight*weight*denominator).coefficients != Series([1]).coefficients:
            raise ArithmeticError("normalized positive-square-root metric jets failed")
    ar, br = b/2, b/(2*I)
    zero = Series()
    G = [[zero for _ in range(4)] for _ in range(4)]
    B = [[zero for _ in range(4)] for _ in range(4)]
    for k in range(4):
        G[k][k] = h2 if k < 2 else h1
        B[k][k] = (h2 if k < 2 else h1).inverse()
    for i, j, value in ((0, 2, ar), (0, 3, br), (1, 2, -br), (1, 3, ar)):
        G[i][j] = G[j][i] = h1*value
        B[i][j] = B[j][i] = -value/h2
    product = [[sum((G[i][k]*B[k][j] for k in range(4)), Series()) for j in range(4)] for i in range(4)]
    if any(product[i][j].coefficients != Series([int(i == j)]).coefficients for i in range(4) for j in range(4)):
        raise ArithmeticError("actual normal metric inverse jets failed")
    axes, C = compound(G if inverse else B, degree)
    density = h1*h2
    if inverse:
        density = density.inverse()
    M = [[density*x for x in row] for row in C]
    return axes, [[[factorial(k)*x.coefficients[k] for x in row] for row in M] for k in range(4)]


def matrix_jet_transport(j, metric_jets, vector):
    """M*d_sigma^j delta*v=sum(-1)^r choose(j,r)M^(r)|_D*v*d_sigma^(j-r)delta."""
    n = len(vector)
    if (type(j) is not int or not 0 <= j <= 3 or len(metric_jets) < j+1 or
            any(len(mat) != n or any(len(row) != n for row in mat) for mat in metric_jets[:j+1])):
        raise ValueError("degree-correct bounded matrix/normal jet required")
    out = {}
    for r in range(j+1):
        row = [(-1)**r*comb(j, r)*sum((metric_jets[r][i][k]*vector[k] for k in range(n)), Gaussian()) for i in range(n)]
        if any(c != Gaussian() for c in row):
            out[j-r] = row
    return out


def real_current_components(a, current):
    """Convert the inherited actual complex wedge basis, without losing factors."""
    if current == "ordinary-divisor":
        return {((0, 1), 0): Gaussian(1)}
    germs = pole.coefficient_germs(a, Gaussian())
    inherited = prior.prior.contact_R(germs) if current == "R_Q" else prior.prior.contact_H(germs)
    coframes = ({0: Gaussian(1), 1: I}, {0: Gaussian(1), 1: -I},
                {2: Gaussian(1), 3: I}, {2: Gaussian(1), 3: -I})
    out = {}
    for (axes, order), value in inherited.items():
        expansion = {(): Gaussian(1)}
        for axis in axes:
            new = {}
            for ii, c in expansion.items():
                for j, d in coframes[axis].items():
                    if j in ii:
                        continue
                    key = tuple(sorted(ii+(j,)))
                    sign = (-1)**sum(i > j for i in ii)
                    new[key] = new.get(key, Gaussian())+sign*c*d
            expansion = new
        for ii, c in expansion.items():
            key = (ii, order)
            out[key] = out.get(key, Gaussian())+value*c
    return {key: c for key, c in out.items() if c != Gaussian()}


def coefficient_transport_companion(a, current):
    degree = DEGREES[current]
    axes, jets = normal_density_jets(a, degree)
    components = real_current_components(a, current)
    _, inverse_jets = normal_density_jets(a, degree, inverse=True)
    def transported(matrices):
        out = {}
        for order in sorted({order for _, order in components}):
            vector = [components.get((ii, order), Gaussian()) for ii in axes]
            for k, row in matrix_jet_transport(order, matrices, vector).items():
                for ii, c in zip(axes, row):
                    out[(ii, k)] = out.get((ii, k), Gaussian())+c
        return out
    out, inverse_out = transported(jets), transported(inverse_jets)
    j = prior.ORDERS[current]
    if any(data.get((ii, j), Gaussian()) != components.get((ii, j), Gaussian())
           for data in (out, inverse_out) for ii in axes):
        raise ArithmeticError("invertible actual leading density/form transport failed")
    rows = lambda data: [{"wedge_axes": list(ii), "sigma_delta_derivative": k,
                          "coefficient": gj(c)} for (ii, k), c in sorted(data.items()) if c != Gaussian()]
    return {"coefficient_normalization": "over-pi-R0-for-R-and-H;ordinary-divisor-over-rho",
            "actual_real_components_at_nu0": rows(components),
            "metric_density_transported_components_at_nu0": rows(out),
            "metric_L2_rhs_M_inverse_transported_components_at_nu0": rows(inverse_out),
            "normal_form_density_jets": [[[[str(c.real), str(c.imag)] for c in row] for row in mat] for mat in jets],
            "normal_inverse_form_density_jets": [[[[str(c.real), str(c.imag)] for c in row] for row in mat] for mat in inverse_jets],
            "highest_order_preserved": True, "transported_force_is_silently_original_force": False,
            "scope": "exact central coefficient jet companion;full tangential functions and rho retained in written proof"}


def energy_bounds(m, degree):
    if type(m) is not int or m not in (1, 3, 4, 5) or type(degree) is not int or degree not in (1, 2):
        raise ValueError("bounded integer regularity1,3,4,5 and form degree1,2 required")
    lower, upper = Q(1, 4)*LOW**(m+degree), 4*HIGH**(m+degree)
    return {"metric_eigenvalue_lower": str(LOW), "metric_eigenvalue_upper": str(HIGH),
            "inverse_metric_eigenvalue_lower": str(LOW), "inverse_metric_eigenvalue_upper": str(HIGH),
            "density_lower": "1/4", "density_upper": "4",
            "form_degree": degree, "integer_regularity": m,
            "energy_coercivity": str(lower), "energy_boundedness": str(upper),
            "coordinate_Hminus_m_inverse_bound": str(1/lower),
            "comparison_norm": "zero-extension inhomogeneous Fourier H^m;ordinary real derivative tensors with binomial weights",
            "variable_metric_Gamma_constant_inferred": False}


def fixture(mode="variational"):
    if mode not in ("admission", "variational", "old-poisson-hostile"):
        raise ValueError("literal admission, variational or old-poisson-hostile mode required")
    packet = {"schema": SCHEMA, "input_sort": "VariablePolarMetricInput", "mode": mode,
              "baseline": BASELINE, "automatic_promotions": 0,
              "parameter": ["-1", "1/16"], "normal_coordinate": ["0", "0"],
              "current": "H_dR_Q", "m": 5,
              "receiver": "same-S_a-actual-pole-chart-normalized-product-Abel-metric",
              "metric": "|F_a(1/a)|*|dx1/w1|^2+|a|/(4|a+1|)*|dx2/w2|^2",
              "coordinate": "actual-Psi(sigma,nu)=(X(sigma^2)+nu,w2(sigma));real-coordinate-wedges",
              "sheet": "inherited-w2=y/(x*w1);same-R0-analytic-germ;no-new-square-root-sheet",
              "current_convention": "same-circular-PV-current;no-recomputed-PV-or-orderzero-cast",
              "cutoff": "nonzero-smooth-tangential-rho-supported-in-U;normal-chi=1-near-divisor",
              "uniform_chart_guard": "choose-compact-U-inside-actual-Psi;1/4<=h1^2,h2^2<=4;|X_sigma|^2<=1/4-throughout-U",
              "domain_boundary_gauge": "H0^m(U)=closure-Cc-in-Hm;all-higher-zero-traces;new-massive-high-order-receiver",
              "operator": "coordinate-P_mq=sum_k binom(m,k)(-partial)^k[D*exterior_q(G^-1)*(G^-1)^tensor-k*partial^k];not-Delta_g^m",
              "forcing_pairing": "unchanged-actual-q-current-on-star_flat(conjugate-v);real-component-pairing;P_mq*u=f",
              "metric_probe": {"sigma": ["0", "0"], "nu": ["0", "0"]},
              "frequency": ["1", "2", "0", "1"],
              "output": "NativeVariablePolarMetric;integer-admission-and-variational-constructor;not-global-regulator"}
    if mode == "old-poisson-hostile":
        packet["m"] = 1
    return packet


def analyze(packet):
    if type(packet) is not dict:
        raise ValueError("literal variable polar metric packet required")
    packet = deepcopy(packet)
    expected = fixture(packet.get("mode"))
    variables = {"parameter", "current", "m", "metric_probe", "frequency"}
    if packet["mode"] == "old-poisson-hostile":
        variables.remove("m")
    if set(packet) != set(expected) or any(type(packet[key]) is not type(value) or packet[key] != value
                                         for key, value in expected.items() if key not in variables):
        raise ValueError("changed metric/carrier/chart/PV/cutoff/operator/domain/pairing/authority guard")
    if type(packet["current"]) is not str or packet["current"] not in DEGREES:
        raise ValueError("named actual ordinary-divisor, R_Q or H_dR_Q current required")
    m, current = packet["m"], packet["current"]
    degree, j = DEGREES[current], prior.ORDERS[current]
    bounds = energy_bounds(m, degree)
    if packet["mode"] == "variational" and m == 1:
        raise ValueError("high-order variational pilots are m=3,4,5")
    inherited = prior.fixture()
    inherited["parameter"], inherited["s"], inherited["current"] = packet["parameter"], str(m), current
    actual = prior.receive_packet(inherited)["analysis"]["result"]
    a = gaussian(packet["parameter"])
    probe = metric_probe(a, packet["metric_probe"])
    frequency = packet["frequency"]
    if type(frequency) is not list or len(frequency) != 4:
        raise ValueError("literal four-real-frequency companion required")
    frequency = [rational(x) for x in frequency]
    if any(abs(x) > 16 for x in frequency):
        raise ValueError("bounded frequency companion required")
    germ = central_metric_germ(a, degree)
    transport = coefficient_transport_companion(a, current)
    result = {"output_sort": "NativeVariablePolarMetric", "actual_current": current,
              "same_actual_S_a_carrier": True,
              "inherited_irrational_Kummer_A1_metric_identified_with_S_a": False,
              "metric_pulled_from_actual_elliptic_Abel_differentials": True,
              "metric_is_CY_or_global_resolution_extension": False,
              "admission": actual["admission"], "root_germ": actual["root_germ"],
              "actual_inherited_complex_wedge_components": actual["actual_wedge_components"],
              "energy_bounds": bounds, "metric_probe": probe, "central_metric_germ": germ,
              "actual_metric_density_jet_transport": transport,
              "principal_symbol": "D*exterior_q(G^-1)*(xi^T*G^-1*xi)^m;positive-elliptic-order-2m",
              "central_principal_symbol_scalar": str(sum((x*x for x in frequency), Q(0))**m),
              "full_formal_operator": packet["operator"],
              "coefficient_derivatives_and_lower_order_terms_retained": True,
              "formal_metric_L2_operator_and_forcing": "L_mq=M_q^-1*P_mq;L_mq*u=M_q^-1*f;explicit-density/form-adapter-not-silent-f-cast",
              "cutoff_derivative_transition": "d(rho*R_Q)=rho*H+d(rho) wedge R_Q;extra transverse order<=2;rho*H not silently closed",
              "normal_cutoff_Leibniz": "chi*d_sigma^j delta=sum_r(-1)^r*choose(j,r)*(d_sigma^r chi)|D*d_sigma^(j-r)delta",
              "integer_dual_Sobolev_equivalence": "metric-energy-dual=coordinate-Hminus-m(U),equivalent-norms;written-uniform-bounds-not-probes",
              "flat_Gamma_and_Mellin_residue_constants_are_flat_only": True,
              "variable_heat_asymptotics_or_fractional_spectral_scale_supplied": False,
              "old_second_order_Poisson_boundary_or_metric_changed": False,
              "actual_solution_function_evaluated": False,
              "standing_hard_gate_discharged": False}
    if packet["mode"] == "variational":
        if m <= j+1:
            raise ValueError("actual forcing fails strict integer Hminus-m admission;no variational solution emitted")
        result["native_solution"] = {"constructor": "Riesz_B_mq(F_f);unique-u-in-H0^m(U)-with-B_mq(u,v)=<f,v>-for-all-v",
            "coordinate_operator_equation": "P_mq*u=f in Hminus-m(U)",
            "regularity": m, "differential_order": 2*m,
            "zero_kernel": "mass-k0-term-positive;coercivity", "unique_in_declared_space": True,
            "inverse_coordinate_norm_upper_bound": bounds["coordinate_Hminus_m_inverse_bound"],
            "solution_defined_from_actual_current_not_manufactured_forcing": True,
            "old_H0_1_Poisson_or_Global_Kummer_inverse": False}
    if packet["mode"] == "old-poisson-hostile":
        result["old_Hminus1_gate_rejects_actual_current"] = True
        result["unprovided_A1_to_pole_same_carrier_adapter_rejected"] = True
    return {"accepted": True, "analysis": {"input": packet, "result": result}, "automatic_promotions": 0}


def receive_packet(packet):
    return analyze(packet)


def certificate():
    pilots = {}
    for current in DEGREES:
        for m in (3, 4, 5):
            packet = fixture("admission")
            packet["current"], packet["m"] = current, m
            pilots[f"{current}_m{m}"] = analyze(packet)
    r = fixture()
    r["current"], r["m"] = "R_Q", 4
    return {"schema": "Theory335VariablePolarMetricEvidence-v1", "baseline": BASELINE,
            "same_surface_R_m4": analyze(r), "same_surface_H_m5": analyze(fixture()),
            "integer_admission_pilots": pilots, "old_Hminus1_rejection": analyze(fixture("old-poisson-hostile")),
            "authority": "receiver-local-written-proof-plus-exact-central-and-rational-companions;not-Lean-or-PDE-evaluation",
            "automatic_promotions": 0}


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.parse_args()
    print(json.dumps(certificate(), indent=2, sort_keys=True))
