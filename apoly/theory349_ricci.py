"""Actual P1 x square elliptic Ricci flow; exact mode/period receipts.

Infinite geometric and analytic statements have pinned written-proof authority.
No heat quadrature, infinite determinant or global RDIC adapter is executed.
"""
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = INPUT_SORT = "Theory349ActualProductRicciInput-v1"
OUTPUT_SORT = "Theory349ActualProductRicciReceipt-v1"
MODES = ("integral-period-scale", "product-hodge-mode",
         "finite-mode-response", "remaining-time-hostile")
DEPENDENCIES = {
    "theory349-ricci.md": "d940d5215e18b8dedc44b85b5dec260dae7d7e607fa806fe92cebe8896dbf6be",
    "theory349-source-packet.json": "e4d0e9fe5f640661560f322e4a969f77b37fce90c65f557428fb9acd6e834867",
}
SPHERE_HEAT = ((1, 0), (2, -2), (1, 0))  # coefficient of h, constant
TORUS_DEGREES = (1, 2, 1)
BETTI = (1, 2, 2, 2, 1)


def verify_dependencies():
    for path, expected in DEPENDENCIES.items():
        if sha256((ROOT / path).read_bytes()).hexdigest() != expected:
            raise ValueError("changed Ricci proof/source pin: " + path)


def rational(value, label):
    if type(value) is not str or len(value) > 64:
        raise ValueError("canonical rational string required: " + label)
    try:
        q = F(value)
    except (ValueError, ZeroDivisionError):
        raise ValueError("canonical rational required: " + label) from None
    if str(q) != value or abs(q.numerator) > 10**6 or q.denominator > 10**6:
        raise ValueError("bounded canonical rational required: " + label)
    return q


def integer(value, low, high, label):
    if type(value) is not int or not low <= value <= high:
        raise ValueError("literal bounded integer required: " + label)
    return value


def encode(value):
    if isinstance(value, F):
        return str(value)
    if type(value) is dict:
        return {k: encode(v) for k, v in value.items()}
    if type(value) in (list, tuple):
        return [encode(v) for v in value]
    return value


def fixture(mode=MODES[0]):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("named actual Ricci product mode required")
    hostile = mode == "remaining-time-hostile"
    return {
        "schema": SCHEMA, "input_sort": INPUT_SORT, "mode": mode,
        "receiver": "P1(C) x C/(Z+iZ), actual product metric",
        "coefficient": "integral cycles; complex L2 forms; rational coefficients with exact pi",
        "orientation": "complex P1 and dx wedge dy on E",
        "normalization": "FS area 2*pi, E area 1, RicFS=2*omegaFS, T=1",
        "trace": "ordinary Hilbert trace, not finite probability trace",
        "domain": "maximal weighted-l2 product Hodge domain",
        "unitary": "(2*tau)^((1-q)/2) on sphere-degree q",
        "collapse_carrier": "sphere harmonic degrees 0 AND 2 tensor torus deRham",
        "scale_recipe": "tau" if hostile else "tau^2",
        "c1_fibre": 2,
        "time": "3/4", "heat_time": "1/2", "period_bound": "1",
        "sphere_degree": 0, "ell": 1, "torus_degree": 0,
        "torus_mode": [1, 0], "cycle_coefficients": [1, 0] if hostile else [0, 0],
        "cutoff_ell": 2, "cutoff_torus": 1, "automatic_promotions": 0,
    }


def checked(packet):
    if type(packet) is not dict:
        raise ValueError("literal actual Ricci packet required")
    expected = fixture(packet.get("mode"))
    if set(packet) != set(expected):
        raise ValueError("exact actual Ricci fields required")
    variable = {"time", "heat_time", "period_bound", "sphere_degree", "ell",
                "torus_degree", "torus_mode", "cycle_coefficients",
                "cutoff_ell", "cutoff_torus"}
    for key in set(expected) - variable:
        if type(packet[key]) is not type(expected[key]) or packet[key] != expected[key]:
            raise ValueError("changed actual Ricci coefficient/domain/scale/carrier guard: " + key)
    out = {key: rational(packet[key], key) for key in ("time", "heat_time", "period_bound")}
    if not 0 <= out["time"] < 1:
        raise ValueError("actual finite-time flow requires 0<=time<1")
    if not 0 < out["heat_time"] <= 8 or not 0 < out["period_bound"] <= 32:
        raise ValueError("positive bounded heat time and cycle period bound required")
    out["tau"] = 1 - out["time"]
    for key in ("sphere_degree", "torus_degree"):
        out[key] = integer(packet[key], 0, 2, key)
    out["ell"] = integer(packet["ell"], 0, 32, "ell")
    if out["sphere_degree"] == 1 and out["ell"] == 0:
        raise ValueError("sphere has no harmonic degree-one mode")
    for key in ("torus_mode", "cycle_coefficients"):
        if type(packet[key]) is not list or len(packet[key]) != 2:
            raise ValueError("literal integer pair required: " + key)
        out[key] = tuple(integer(v, -32, 32, key) for v in packet[key])
    out["cutoff_ell"] = integer(packet["cutoff_ell"], 0, 6, "cutoff_ell")
    out["cutoff_torus"] = integer(packet["cutoff_torus"], 0, 3, "cutoff_torus")
    return out


def full_cohomology():
    bases = (("1",), ("a", "b"), ("v=a wedge b", "u"),
             ("u wedge a", "u wedge b"), ("u wedge v",))
    horizontal = (1, 2, 1, 0, 0)
    vertical = (0, 0, 1, 2, 1)
    assert tuple(a+b for a, b in zip(horizontal, vertical)) == BETTI
    return {
        "coefficient": "Z", "torsion": False, "betti": list(BETTI),
        "basis_by_degree": [list(b) for b in bases],
        "sphere_degree0_ranks": list(horizontal), "sphere_degree2_ranks": list(vertical),
        "c1_coordinates_on_u_v": [2, 0], "fibre_c1": 2,
        "tangent_clutching": "-z^2 on equator, winding 2",
        "E_tangent_frame": "constant holomorphic vector, clutching winding 0",
        "intersection_basis": ["u", "v"], "intersection_Gram": [[0, 1], [1, 0]],
        "intersection_determinant": -1, "top_evaluation_u_a_b": 1,
        "ring": "u^2=a^2=b^2=0; a*b=-b*a; u commutes with a,b",
        "geometric_u_L2_norm_squared": "1/(4*pi*tau)",
        "geometric_v_L2_norm_squared": "4*pi*tau",
        "authority": "written actual product cellular/clutching proof and exact rank/Gram arithmetic",
    }


def heat_coefficients():
    rows = []
    for p in range(5):
        rows.append(tuple(sum(SPHERE_HEAT[q][j]*TORUS_DEGREES[p-q]
                              for q in range(3) if 0 <= p-q <= 2) for j in range(2)))
    assert tuple(a+b for a, b in rows) == BETTI
    assert sum((-1)**p*a for p, (a, _) in enumerate(rows)) == 0
    assert sum((-1)**p*b for p, (_, b) in enumerate(rows)) == 0
    return rows


def exact_mode(tau, sphere_degree, ell, torus_degree, torus_mode):
    if type(tau) is not F or not 0 < tau <= 1:
        raise ValueError("positive exact remaining time Fraction required")
    integer(sphere_degree, 0, 2, "sphere degree")
    integer(torus_degree, 0, 2, "torus degree")
    integer(ell, 0, 32, "ell")
    if sphere_degree == 1 and ell == 0:
        raise ValueError("sphere degree one excludes ell0")
    if type(torus_mode) not in (tuple, list) or len(torus_mode) != 2:
        raise ValueError("literal torus mode pair")
    m, n = (integer(v, -32, 32, "torus index") for v in torus_mode)
    a, N = ell*(ell+1), m*m+n*n
    multiplicity = (2*ell+1)*(2 if sphere_degree == 1 else 1)*TORUS_DEGREES[torus_degree]
    return encode({
        "degree": sphere_degree+torus_degree, "sphere_degree": sphere_degree,
        "ell": ell, "torus_degree": torus_degree, "torus_mode": [m, n],
        "eigenvalue": {"rational": F(a)/tau, "pi_squared": 4*N},
        "multiplicity": multiplicity, "zero_mode": a == N == 0,
        "time_derivative_eigenvalue": F(a)/(tau*tau),
        "sphere_positive": a > 0, "torus_norm_squared": N,
        "heat_weight": "multiplicity*exp(-heat_time*(rational+pi_squared*pi^2))",
        "sphere_basis": "Y_lk, k=-ell..ell; q0:Y, q2:*Y, q1:dY/sqrt(lambdaS) and *dY/sqrt(lambdaS)",
        "torus_basis": "exp(2*pi*i*(m*x+n*y)) times degree-r basis 1, (dx,dy), or dx wedge dy",
        "authority": "exact coefficient and multiplicity identity; exponential unevaluated",
    })


def period_record(tau, cycle, bound, hostile=False):
    nF, nB = cycle
    r2 = tau if hostile else tau*tau
    gap, k = tau/r2, 2*nF
    normalized = gap*k if nB == 0 else None
    admissible = nB == 0 and abs(normalized) <= bound
    forced = gap > bound
    if admissible and forced:
        assert k == 0
    return encode({
        "integral_cycle": {"fibre": nF, "base": nB},
        "unscaled_period": {"rational": nB, "pi": 4*tau*nF},
        "c1_pairing": k, "c1_integral": True, "c1_even_in_this_receiver": True,
        "r_squared": r2, "remaining_time": tau, "gap": gap,
        "rescaled_period": {"rational": F(nB)/r2, "pi": 4*gap*nF},
        "base_disc_Stokes_compatible": nB == 0,
        "normalized_period_in_units_2pi_if_base_zero": normalized,
        "supplied_global_cycle_meets_bounded_local_period_test": admissible,
        "fixed_cycle_bound": bound, "integer_zero_forced_IF_bounded_and_confined": forced,
        "scale_gap_diverges_as_tau_to_zero": not hostile,
        "limit": "P1 x C, nonexact" if hostile else "flat C2, exact",
        "fibre_period_at_limit": "4*pi" if hostile else "no fixed nonzero fibre cycle in local flat limit",
        "nonzero_global_fibre_obstruction": nF != 0 and not hostile,
        "threshold": "cycle-by-cycle: gap>B; no uniform all-cycle cutoff",
        "authority": "exact integral period arithmetic; written smooth-local-limit proof",
    })


def operator_record():
    return {
        "actual_flow": "omega(t)=2*(1-t)*omegaFS+betaE, partial_t omega=-Ric(omega)",
        "volume": "4*pi*tau", "sphere_radius_squared": "tau",
        "Ricci_source_full_proof_reconstructed": False,
        "Hilbert_carrier": "complex L2 total differential forms of actual compact product",
        "unitary_to_fixed_FS_E": "(2*tau)^((1-q)/2) on sphere-degree q",
        "raw_norm_squared_factor": "(2*tau)^(1-q)",
        "identified_operator": "(2*tau)^-1 DeltaFS tensor I + I tensor DeltaE",
        "maximal_domain": "sum |z_nu|^2 finite and sum lambda_nu(tau)^2 |z_nu|^2 finite",
        "common_domain_for_each_positive_tau": True,
        "uniform_domain_norm_equivalence_at_tau0": False,
        "compact_resolvent_for_tau_positive": True,
        "positive_gap_each_total_degree": "min(2/tau,4*pi^2)",
        "uniform_positive_gap_lower_bound_for_0_tau_le1": 2,
        "trace": "ordinary Hilbert trace; trace(I)=infinity",
        "standing_RDIC_bridge": False,
        "authority": "pinned written geometric/spectral proof, not a finite computation",
    }


def collapse_record():
    rows = heat_coefficients()
    return {
        "heat_coefficients_times_Theta": [
            {"degree": p, "h_coefficient": a, "constant": b}
            for p, (a, b) in enumerate(rows)],
        "h": "sum_l>=0 (2*l+1)*exp(-s*l*(l+1)/tau)",
        "Theta": "sum_(m,n)inZ2 exp(-4*pi^2*s*(m^2+n^2))",
        "fixed_positive_heat_time_limit_coefficients": list(BETTI),
        "false_base_only_coefficients": [1, 2, 1, 0, 0],
        "retained_vertical_coefficients": [0, 0, 1, 2, 1],
        "strong_heat_limit": "P_sphere-harmonic-degrees0AND2 * exp(-s*DeltaE), s>0",
        "full_carrier_limit_resolvent_is_densely_defined_operator_resolvent": False,
        "restricted_limit_carrier": "base deRham plus degree2 shift",
        "positive_time_limiting_semigroup_right_limit_at_zero": "sphere harmonic projection",
        "pointwise_zero_heat_time_collapse_limit": "identity",
        "zero_heat_time_and_collapse_iterated_limits_commute": False,
        "kernel_erased": False, "numerical_heat_sum_evaluated": False,
        "authority": "exact degree convolution; pinned written infinite-series limit proof",
    }


def positive_response(mode, tau):
    a = mode["ell"]*(mode["ell"]+1)
    N = mode["torus_norm_squared"]
    if a == N == 0:
        raise ValueError("joint harmonic zero mode has no logarithmic determinant")
    return encode({
        "multiplicity": mode["multiplicity"], "a": a, "b_pi_squared": 4*N,
        "inverse_time_rho": 1/tau,
        "lambda_in_rho": "a*rho+b", "lambda_in_tau": "a/tau+b",
        "d_rho_log": "a/(a*rho+b)", "d2_rho_log": "-a^2/(a*rho+b)^2",
        "d_tau_log": "-a/(tau*(a+b*tau))",
        "d2_tau_log": "a*(a+2*b*tau)/(tau^2*(a+b*tau)^2)",
        "d2_tau_numerator": {"rational": a*a, "pi_squared": 8*a*N*tau},
        "rho_log_concave": True, "tau_log_convex": True, "strict_both": a > 0,
        "time_derivative_lambda": F(a)/(tau*tau),
        "positive_mode": True, "log_or_pi_numerically_evaluated": False,
        "authority": "exact positive coefficient/sign identity; analytic pi unevaluated",
    })


def finite_response(tau, L, M, degree):
    rows = []
    zero_count = 0
    for q in range(3):
        r = degree-q
        if not 0 <= r <= 2:
            continue
        for ell in range(1 if q == 1 else 0, L+1):
            for mn in product(range(-M, M+1), repeat=2):
                mode = exact_mode(tau, q, ell, r, mn)
                if mode["zero_mode"]:
                    zero_count += mode["multiplicity"]
                    continue
                rows.append({"mode": mode, "response": positive_response(mode, tau)})
    S, T = (L+1)**2, (2*M+1)**2
    a, b = heat_coefficients()[degree]
    total = (a*S+b)*T
    assert zero_count == BETTI[degree]
    assert sum(row["mode"]["multiplicity"] for row in rows) == total-zero_count
    return {
        "degree": degree, "cutoff_ell": L, "cutoff_torus": M,
        "full_truncated_dimension": total, "removed_actual_zero_modes": zero_count,
        "positive_dimension": total-zero_count, "terms": rows,
        "finite_logdet": "sum multiplicity*log(lambda) over listed positive modes",
        "finite_logdet_concave_in_inverse_time": True,
        "finite_logdet_convex_in_remaining_time": True,
        "strict_if_positive_sphere_mode_present": any(row["response"]["strict_both"] for row in rows),
        "infinite_zeta_determinant_supplied": False, "global_RDIC_adapter": False,
        "authority": "finite exact product/multiplicity/response receipts only",
    }


def receive_packet(packet):
    verify_dependencies()
    v = checked(packet)
    mode = exact_mode(v["tau"], v["sphere_degree"], v["ell"],
                      v["torus_degree"], v["torus_mode"])
    result = {
        "output_sort": OUTPUT_SORT, "mode": packet["mode"], "automatic_promotions": 0,
        "cohomology": full_cohomology(), "operator": operator_record(),
        "selected_mode": mode, "collapse": collapse_record(),
        "integral_period": period_record(v["tau"], v["cycle_coefficients"],
                                        v["period_bound"], packet["mode"] == MODES[3]),
        "heat_time": str(v["heat_time"]), "standing_hard_gate_discharged": False,
        "formal_verification": False,
    }
    if packet["mode"] == "finite-mode-response":
        result["selected_positive_response"] = positive_response(mode, v["tau"])
        result["finite_response"] = finite_response(
            v["tau"], v["cutoff_ell"], v["cutoff_torus"], mode["degree"])
    return {"accepted": True, "analysis": {"input": deepcopy(packet), "result": result},
            "automatic_promotions": 0}


def evidence():
    verify_dependencies()
    probes = [exact_mode(F(1, d), q, ell, r, mn)
              for d, q, ell, r, mn in (
                  (1, 0, 0, 0, (0, 0)), (2, 2, 0, 0, (0, 0)),
                  (4, 0, 1, 0, (0, 0)), (4, 1, 1, 1, (1, 0)),
                  (8, 2, 2, 2, (-1, 2)), (16, 0, 3, 1, (2, -2)))]
    return {
        "schema": "Theory349ActualProductRicciEvidence-v1", "automatic_promotions": 0,
        "code_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "dependencies": dict(DEPENDENCIES),
        "modes": {m: receive_packet(fixture(m))["analysis"]["result"] for m in MODES},
        "exact_coefficient_probes": probes, "companion_mathematical_families": 1,
        "numerical_heat_sum_or_quadrature_performed": False, "formal_verification": False,
        "first_origin": "source-selected integral quantization; independent actual product flow/Hodge and finite parameter-response reconstruction",
    }


if __name__ == "__main__":
    (ROOT/"theory349-ricci-evidence.json").write_text(
        json.dumps(evidence(), indent=2, sort_keys=True)+"\n")
    print("PASS actual product Ricci periods, Hodge modes, collapse and finite responses")
