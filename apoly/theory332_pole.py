"""Actual Kummer two-variable polar split, with an explicit nonexact term.

The all-normal-germ theorem is proved in theory332-pole.md from analytic
factorizations, not extrapolated from these rational companions.  Coefficients
are returned divided by the *same* inherited analytic square-root germ R0.
No numeric square-root choice, global regulator, or atlas promotion occurs.
"""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction as Q
from math import factorial
import json

import theory331_hodge as prior

Gaussian = prior.Gaussian
I = prior.I
BASELINE = "4a3a41c7d6ed9fcf1dfef2fe1c0e2e4df70e65f7"
SCHEMA = "Theory332KummerPoleInput-v1"


def F(a, x):
    return x*(x-1)*(x-a)


def L(a, x):
    """F'/2F, on the declared unramified first-elliptic chart."""
    return (1/x+1/(x-1)+1/(x-a))/2


def Lprime(a, x):
    return -(1/(x*x)+1/(x-1)**2+1/(x-a)**2)/2


def f(a, x):
    return x*(x-1)/(2*(x-a))


def fprime(a, x):
    return ((2*x-1)*(x-a)-x*(x-1))/(2*(x-a)**2)


def norm_squared(z):
    return z.real*z.real+z.imag*z.imag


def coefficient_germs(a, nu):
    """Explicit analytic coefficient germs evaluated at entered rational nu.

    Every returned coefficient is factored as R0(nu) times an exact Gaussian
    rational. R0^2=F(1/a)/F(1/a+nu), R0(0)=1; analytic continuation, not an
    independent square-root sign, defines R0.  Derivatives include R0'.
    """
    a, nu = Gaussian.coerce(a), Gaussian.coerce(nu)
    c, t = 1/a, 1/a+nu
    x1 = (a*a-1)/(a*a)
    x2 = -x1/a
    ell = L(a, t)
    difference = L(a, c)-ell
    r1 = x1*difference
    r2 = x2*difference+x1*x1*(Lprime(a, c)-Lprime(a, t)+difference*difference)/2
    m0 = Q(3, 2)/(1-a*a)
    m1 = Q(3, 2)*a/(1-a*a)+(2*a-1)/(a*(a-1))+Q(3, 2)/(t-a)
    m2 = -Q(3, 2)*x1/(t-a)**2
    h0 = 2*a*(a+1)*f(a, t)
    pref_u = I*a/(a+1)
    pref_v = I*a/(2*(a-1)*(a+1)**2)
    a4 = pref_u*m0
    a2 = pref_u*(m1+m0*r1-m0*h0)
    da4 = -ell*a4
    da2 = pref_u*(-Q(3, 2)/(t-a)**2-m0*x1*Lprime(a, t)
                   -m0*2*a*(a+1)*fprime(a, t)
                   -ell*(m1+m0*r1-m0*h0))
    b5 = pref_v*a*a*m0
    b3 = pref_v*(a*a*m1+2*a*m0+a*a*m0*r1)
    b1 = pref_v*(a*a*m2+2*a*m1+m0+(a*a*m1+2*a*m0)*r1+a*a*m0*r2)
    return {"R0_squared": F(a, c)/F(a, t),
            "A": {-4: a4, -2: a2}, "dA_dnu": {-4: da4, -2: da2},
            "B": {-5: b5, -3: b3, -1: b1},
            "N": {-5: b5, -3: b3+da4/3, -1: b1+da2}}


def analytic_factors(a, q, nu):
    """Exact U/R, V/R in beta_sigma=sigma^-4 U, beta_nu=sigma^-5 V."""
    a, q, nu = map(Gaussian.coerce, (a, q, nu))
    x = (a*q+1)/(q+a)
    t = x+nu
    m = Q(3, 2)*(a*q+1)/(1-a*a)+q*((2*a-1)/(a*(a-1))+Q(3, 2)/(t-a))
    u = I*a/(a+1)*m*(1-2*q*(a+1)*(q+a)*f(a, t)/((1-q)*(a*q+1)))
    v = I*a*(q+a)**2*m/(2*(a-1)*(a+1)**2)
    return u, v


def literal_scaled(a, sigma, nu):
    """Actual beta/R(q,nu), reconstructed from the inherited sheet product.

    This is an algebraic companion only; sampling does not certify a chart
    radius or promote an all-normal-variable analytic claim.
    """
    a, sigma, nu = map(Gaussian.coerce, (a, sigma, nu))
    q = sigma*sigma
    x, y2 = (a*q+1)/(q+a), (q+a)/(a*q+1)
    t = x+nu
    x_sigma = 2*sigma*(a*a-1)/(q+a)**2
    y_sigma = 2*sigma*(1-a*a)/(a*q+1)**2
    z = -I*sigma*(a*a-1)/(q+a)
    y = (x-1)*z
    r = a*(1-a)
    h = -(2*a-1)/r+Q(3, 2)*(1/(t-a)+1/(y2-a))
    return (r*h*(f(a, t)*y_sigma-f(a, y2)*x_sigma)*x/y,
            -r*h*f(a, y2)*x/y)


def curvature_modes(germs):
    """All negative Laurent curvature modes, divided by R0."""
    return {p-1: p*c for p, c in germs["N"].items()}


def residue_contact_modes(germs):
    """dbar PV(beta)'s divisor terms divided by pi*R0.

    Convention: dbar(1/sigma)=pi*delta0*dbar_sigma.  The wedge order is
    dbar_sigma wedge dsigma for A and dbar_sigma wedge dnu for B.
    """
    return {"Q_scalar": {2: -germs["A"][-4]/6, 0: -germs["A"][-2]},
            "tangential": {-p-1: (-1)**(-p-1)*c/factorial(-p-1)
                            for p, c in germs["A"].items()},
            "normal": {-p-1: (-1)**(-p-1)*c/factorial(-p-1)
                        for p, c in germs["B"].items()},
            "eta_normal": {-p-1: (-1)**(-p-1)*c/factorial(-p-1)
                            for p, c in germs["N"].items()}}


def contact_action(modes, z_degree, zbar_degree):
    """Scalar derivative-of-delta action on sigma^j barsigma^k near zero.

    A test cutoff equal one near zero is understood.  The result is a scalar
    coefficient test, not an undeclared integration/wedge orientation test.
    """
    if zbar_degree:
        return Gaussian()
    return (-1)**z_degree*factorial(z_degree)*modes.get(z_degree, Gaussian())


def row_json(row):
    return {str(p): prior.parent.gaussian_json(c) for p, c in sorted(row.items())}


def fixture(mode="counterterm"):
    if mode not in ("counterterm", "current"):
        raise ValueError("literal counterterm or current mode required")
    packet = {"schema": SCHEMA, "mode": mode, "automatic_promotions": 0,
              "receiver": "actual-local-Kummer-product-chart",
              "parameter": ["-1", "1/16"], "normal_coordinate": ["0", "0"],
              "coordinate": "x1=x(sigma)+nu;x2=1/x(sigma);w2=inherited-sheet",
              "sheet": "w2=y/(x*w1);R(q,0)=1;R0(0)=1",
              "germ_scope": "analytic-normal-germ;not-cut-samples-or-finite-jet-extrapolation",
              "curvature_policy": "replace-all-negative-Laurent-curvature-by-deta",
              "current_convention": "circular-PV;dbar(1/sigma)=pi*delta0*dbar_sigma",
              "orientation": "complex-chart;d_sigma-wedge-d_nu;increasing-real-s-cut",
              "output": "local-holomorphic-counterterm;not-normalized-regulator"}
    if mode == "current":
        packet["test_monomial"] = [0, 0]
        packet["output"] = "local-PV-divisor-residual;not-KLM-admissibility"
    return packet


def receive_packet(packet):
    """Strict receiver-local execution. Any changed hard guard raises."""
    if type(packet) is not dict:
        raise ValueError("literal packet required")
    packet = deepcopy(packet)
    expected = fixture(packet.get("mode"))
    variables = {"parameter", "normal_coordinate", "test_monomial"}
    if set(packet) != set(expected) or any(type(packet[k]) is not type(v) or packet[k] != v
                                         for k, v in expected.items() if k not in variables):
        raise ValueError("changed receiver, branch, coordinate, curvature, authority or output")
    a, nu = prior.gaussian(packet["parameter"]), prior.gaussian(packet["normal_coordinate"])
    if not a.imag > 0 or not 0 < norm_squared(a+1) < Q(1, 64):
        raise ValueError("inherited punctured upper-half parameter sector required")
    c = 1/a
    # This explicit normal slice guard keeps t off 0,1,a.  No effective sigma
    # chart radius is asserted; local analytic shrinking is in the proof.
    if norm_squared(nu) >= min(norm_squared(c), norm_squared(c-1), norm_squared(c-a))/16:
        raise ValueError("normal slice must obey |nu|<min(|1/a|,|1/a-1|,|1/a-a|)/4")
    germs = coefficient_germs(a, nu)
    assert germs["N"][-5] != Gaussian()
    result = {"coefficient_convention": "each A,B,dA,N,curvature coefficient is divided by R0(nu)",
              "root_germ": {"R0_squared": prior.parent.gaussian_json(germs["R0_squared"]),
                            "normalization": "R0(0)=1;unique local analytic continuation",
                            "independent_numeric_square_root_selected": False},
              "tangential_polar_coefficients_over_R0": row_json(germs["A"]),
              "normal_polar_coefficients_over_R0": row_json(germs["B"]),
              "tangential_nu_derivatives_over_R0": row_json(germs["dA_dnu"]),
              "nonexact_eta_coefficients_over_R0": row_json(germs["N"]),
              "changed_curvature_coefficients_over_R0": row_json(curvature_modes(germs)),
              "Q": "-A[-4](nu)/(3*sigma^3)-A[-2](nu)/sigma",
              "eta": "(N[-5](nu)/sigma^5+N[-3](nu)/sigma^3+N[-1](nu)/sigma)*dnu",
              "regularized_beta": "beta-d_hol Q-eta;holomorphic across sigma=0",
              "curvature_replacement": "d_hol(beta_reg)=d_hol(beta)-d_hol(eta)",
              "nonexact_counterterm": True,
              "all_normal_germ_authority": "written analytic factorization and removable-divisor proof;not-finite-samples",
              "effective_sigma_radius_computed": False,
              "normal_Laurent_residue_is_Poincare_residue": False,
              "scalar_exact_smoothing_possible": False,
              "global_regulator_or_benchmark_gate_discharged": False}
    if packet["mode"] == "current":
        powers = packet["test_monomial"]
        if type(powers) is not list or len(powers) != 2 or any(type(v) is not int or not 0 <= v <= 4 for v in powers):
            raise ValueError("literal test exponents in 0..4 required")
        residues = residue_contact_modes(germs)
        result["divisor_contact_coefficients_over_pi_R0"] = {k: row_json(v) for k, v in residues.items()}
        result["scalar_test_actions_over_pi_R0"] = {
            k: prior.parent.gaussian_json(contact_action(v, *powers)) for k, v in residues.items()}
        result["PV_identity"] = "PV(beta)-d(PV(Q))-PV(eta)=beta_reg-dbar(PV(Q))"
        result["smooth_current_identity"] = "PV(beta)-PV(d_hol Q)-PV(eta)=[beta_reg]"
        result["distributionally_exact_subtraction_alone_is_smooth"] = False
        result["KLM_real_cut_face_admissibility_or_normalization_supplied"] = False
    return {"accepted": True, "analysis": {"input": packet, "result": result},
            "automatic_promotions": 0, "standing_hard_gate_discharged": False}


def certificate():
    off_cut = fixture()
    off_cut["normal_coordinate"] = ["1/1024", "-1/1024"]
    return {"schema": "Theory332KummerPoleEvidence-v1", "baseline": BASELINE,
            "counterterm": receive_packet(fixture()), "current": receive_packet(fixture("current")),
            "off_cut_coefficient_evaluation": receive_packet(off_cut),
            "authority": "advisory packet;main-agent adjudication required",
            "automatic_promotions": 0}


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.parse_args()
    print(json.dumps(certificate(), indent=2, sort_keys=True))
