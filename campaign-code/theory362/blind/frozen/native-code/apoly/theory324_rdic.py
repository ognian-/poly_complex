"""Exact trial/response/heat certificates on the inherited actual RDIC pair.

The infinite-dimensional argument is theory324-rdic.md. Finite Ritz values
are upper bounds, not the actual spectrum. No floats, new extensions or
coefficient-trace substitutions are used. Public receiver: analysis(spec).
"""
from copy import deepcopy
from fractions import Fraction as F
from math import isqrt
import hashlib
import json
from pathlib import Path

import theory323_rdic as prior

old = prior.old
SCHEMA = "Theory324RDICInput-v1"
RECEIVER = "actual-right-cut-trial-response-heat"
KIND = "power1-rich-trial-certificate"
REQUEST_KEYS = {
    "kind", "branch", "weight_kind", "weight_exponent", "boundary",
    "amplitude", "length", "trial_dimension", "inverse_steps",
    "precision_bits", "heat_terms", "heat_time", "response_radius",
}


def fixture(branch="+", dimension="4"):
    p = old.fixture("singular", branch=branch)
    p["schema"], p["receiver"] = SCHEMA, RECEIVER
    p["request"] = {
        "kind": KIND, "branch": branch, "weight_kind": "power",
        "weight_exponent": "1", "boundary": "maximal-cut-free-primal",
        "amplitude": "1", "length": "1", "trial_dimension": dimension,
        "inverse_steps": "3", "precision_bits": "16", "heat_terms": "4",
        "heat_time": "1/3", "response_radius": "1/4",
    }
    return p


def bounded_integer(value, low, high):
    x = prior.rational(value)
    if x.denominator != 1 or not low <= x <= high:
        raise ValueError(f"canonical integer in {low}..{high} required")
    return int(x)


def dot(a, b):
    return prior.integral(prior.poly_mul(a, b))


def scalar_operator(w, kind, potential=F(0)):
    if kind not in ("singular", "regular"):
        raise ValueError("named scalar square required")
    if len(w) < 3 or w[0] or (kind == "singular" and w[1]):
        raise ValueError("actual polynomial origin domain failed")
    if kind == "singular":
        if sum(prior.derivative(w))+sum(w):
            raise ValueError("singular regular-end Robin condition failed")
    elif sum(w):
        raise ValueError("regular Dirichlet endpoint failed")
    out = prior.poly_scale(prior.derivative(prior.derivative(w)), F(-1))
    if kind == "singular":
        out = prior.poly_add(out, prior.poly_scale(w[2:], F(2)))
    return prior.poly_add(out, [F(0), F(0)]+prior.poly_scale(w, potential))


def trial_basis(kind, dimension):
    basis = [prior.trial_data(kind)["polynomial"]]
    for i in range(1, dimension):
        if kind == "singular":
            power = 2*(i+1)
            w = [F(0)]*(power+3)
            w[power], w[power+2] = F(1), -F(power+1, power+3)
        else:
            power = i+1
            w = [F(0)]*(power+2)
            w[power], w[power+1] = F(1), F(-1)
        basis.append(w)
    for w in basis:
        scalar_operator(w, kind)
    return basis


def matrices(basis, kind, potential):
    images = [scalar_operator(w, kind, potential) for w in basis]
    gram = [[dot(v, w) for w in basis] for v in basis]
    energy = [[dot(v, aw) for aw in images] for v in basis]
    if any(energy[i][j] != energy[j][i] for i in range(len(basis)) for j in range(len(basis))):
        raise ValueError("actual-domain Green symmetry failed")
    return gram, energy


def positive_definite(matrix):
    """Exact symmetric LDL test; zero/nonpositive pivot means not positive definite."""
    n = len(matrix)
    if any(len(row) != n for row in matrix):
        return False
    if any(matrix[i][j] != matrix[j][i] for i in range(n) for j in range(n)):
        return False
    a = [list(row) for row in matrix]
    for k in range(n):
        pivot = a[k][k]
        if pivot <= 0:
            return False
        for i in range(k+1, n):
            for j in range(k+1, n):
                a[i][j] -= a[i][k]*a[k][j]/pivot
    return True


def solve(matrix, rhs):
    a = [list(row)+[v] for row, v in zip(matrix, rhs)]
    n = len(rhs)
    for k in range(n):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            raise ValueError("singular trial system")
        a[k], a[pivot] = a[pivot], a[k]
        scale = a[k][k]
        a[k] = [v/scale for v in a[k]]
        for i in range(n):
            if i != k:
                scale = a[i][k]
                a[i] = [x-scale*y for x, y in zip(a[i], a[k])]
    return [row[-1] for row in a]


def round_down(value, bits):
    scale = 1 << bits
    return F((value.numerator*scale)//value.denominator, scale)


def round_up(value, bits):
    return -round_down(-value, bits)


def sqrt_up(value, bits):
    if value < 0:
        raise ValueError("nonnegative square-root target required")
    scale = 1 << bits
    z = isqrt((value.numerator*scale*scale)//value.denominator)
    if F(z, scale)**2 < value:
        z += 1
    out = F(z, scale)
    if out*out < value:
        raise ValueError("square-root enclosure failed")
    return out


def exp_minus_interval(x, bits):
    """Outward dyadic enclosure of exp(-x), using exact alternating series."""
    if x < 0 or type(bits) is not int or not 8 <= bits <= 24:
        raise ValueError("nonnegative exponent and 8..24 exact precision bits required")
    if x == 0:
        return F(1), F(1)
    if x >= bits:
        # e>2, so exp(-x)<2^-bits. No large-denominator underflow fiction.
        return F(0), F(1, 1 << bits)
    y, squarings = x, 0
    while y > 1:
        y /= 2
        squarings += 1
    degree = 2*((bits+1)//2)
    term, even = F(1), F(1)
    for n in range(1, degree+1):
        term *= -y/n
        even += term
    odd = even-term*y/(degree+1)
    work_bits = bits+8
    lo, hi = round_down(odd, work_bits), round_up(even, work_bits)
    for _ in range(squarings):
        lo, hi = round_down(lo*lo, work_bits), round_up(hi*hi, work_bits)
    return max(F(0), round_down(lo, bits)), min(F(1), round_up(hi, bits))


def trial_witnesses(basis, kind, potential, steps, bits):
    gram, energy = matrices(basis, kind, potential)
    if not positive_definite(gram) or not positive_definite(energy):
        raise ValueError("positive independent actual-domain trial space required")
    x = [F(1)]+[F(0)]*(len(basis)-1)
    vectors = [x]
    for _ in range(steps):
        rhs = [sum((g*y for g, y in zip(row, x)), F(0)) for row in gram]
        x = solve(energy, rhs)
        scale = next((y for y in x if y), None)
        if scale is None:
            raise ValueError("nonzero trial witness required")
        x = [round_down(y/scale+F(1, 1 << (bits+1)), bits) for y in x]
        vectors.append(x)
    out = []
    for x in vectors:
        w = [F(0)]
        for v, c in zip(basis, x):
            w = prior.poly_add(w, prior.poly_scale(v, c))
        scalar_operator(w, kind)
        norm = dot(w, w)
        if norm <= 0:
            raise ValueError("positive trial norm required")
        kinetic = scalar_operator(w, kind)
        position = [F(0), F(0)]+w
        mean = [dot(w, kinetic)/norm, dot(w, position)/norm]
        variance = [dot(kinetic, kinetic)/norm-mean[0]**2,
                    2*dot(kinetic, position)/norm-2*mean[0]*mean[1],
                    dot(position, position)/norm-mean[1]**2]
        if variance[2] < 0:
            raise ValueError("convex variance polynomial required")
        out.append({"coordinates": x, "polynomial": w, "norm_squared": norm,
                    "mean": mean, "variance": variance})
    return out


def ritz_upper_bounds(basis, kind, potential, bits):
    gram, energy = matrices(basis, kind, potential)
    result = []
    for n in range(1, len(basis)+1):
        def above(t):
            return positive_definite([[t*gram[i][j]-energy[i][j] for j in range(n)] for i in range(n)])
        low, high = F(0), F(1)
        for _ in range(24):
            if above(high):
                break
            high *= 2
        else:
            raise ValueError("bounded Ritz bracket exhausted")
        for _ in range(bits):
            mid = (low+high)/2
            if above(mid):
                high = mid
            else:
                low = mid
        if not above(high):
            raise ValueError("strict Ritz majorant failed")
        result.append(high)
    return result


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, list):
        return [encode(x) for x in value]
    if isinstance(value, dict):
        return {k: encode(v) for k, v in value.items()}
    return value


def scalar_certificate(kind, alo, ahi, ell, radius, dim, steps, bits, terms, heat):
    basis = trial_basis(kind, dim)
    candidates = trial_witnesses(basis, kind, (alo+ahi)/2, steps, bits)
    lower, upper = F(9), min(prior.evaluate(x["mean"], ahi) for x in candidates)
    response_options = []
    for i, x in enumerate(candidates):
        ml, mh = [prior.evaluate(x["mean"], a) for a in (alo, ahi)]
        vl, vh = [prior.evaluate(x["variance"], a) for a in (alo, ahi)]
        if min(vl, vh) < 0:
            raise ValueError("negative exact residual variance")
        if ml < 36:
            lower = max(lower, ml-vl/(36-ml))
        if mh < 36:
            eta = max(vl, vh)/(36-mh)**2
            response_options.append((eta, i))
    if not response_options or not lower < upper:
        raise ValueError("actual ground isolation/Temple gate failed")
    eta, response_index = min(response_options)
    witness = candidates[response_index]
    error = 2*sqrt_up(eta, bits)
    slope = witness["mean"][1]
    response_low, response_high = max(F(0), slope-error), min(F(1), slope+error)
    uniform_upper = min(prior.evaluate(x["mean"], ahi+radius) for x in candidates)
    if uniform_upper >= 36:
        raise ValueError("response-radius uniform separation gate failed")
    ritz = ritz_upper_bounds(basis, kind, ahi, bits)
    rows, sum_low, sum_high = [], F(0), F(0)
    first_exp = None
    for n in range(1, terms+1):
        low, high = F(9*n*n), F(16*n*n)+ahi
        if n == 1:
            low, high = max(low, lower), min(high, upper)
        if n <= len(ritz):
            high = min(high, ritz[n-1])
        if not low < high:
            raise ValueError("ordered actual-eigenvalue enclosure failed")
        elo = exp_minus_interval(heat*high/ell**2, bits)[0]
        ehi = exp_minus_interval(heat*low/ell**2, bits)[1]
        rows.append({"index": n, "square_interval": [low/ell**2, high/ell**2],
                     "heat_term_interval": [elo, ehi]})
        sum_low += elo
        sum_high += ehi
        if n == 1:
            first_exp = elo, ehi
    q = 9*heat/ell**2
    numerator = exp_minus_interval(q*(terms+1)**2, bits)[1]
    ratio = exp_minus_interval(q*(2*terms+3), bits)[1]
    if ratio >= 1:
        raise ValueError("rounded heat-tail geometric denominator must stay positive")
    tail = numerator/(1-ratio)
    heat_response_sum_low = response_low*first_exp[0]
    heat_response_sum_high = response_high*first_exp[1]+sum_high-first_exp[1]+tail
    return {
        "kind": kind, "trial_basis": basis, "trial_witnesses": candidates,
        "actual_endpoint_domains_checked": True,
        "unit_ground_interval": [lower, upper],
        "physical_ground_square_interval": [lower/ell**2, upper/ell**2],
        "unit_ritz_upper_bounds_by_prefix_dimension": ritz,
        "ritz_values_are_actual_eigenvalues": False,
        "response": {"witness_index": response_index, "excited_mass_upper_bound": eta,
                     "trial_position_mean": slope, "expectation_error_upper": error,
                     "d_unit_ground_d_unit_potential_interval": [response_low, response_high],
                     "physical_d_ground_d_kappa_interval": [ell**2*response_low, ell**2*response_high],
                     "radius": radius, "uniform_ground_upper_on_radius": uniform_upper,
                     "taylor_remainder_for_step_delta": "-delta^2/(4*(36-uniform_upper)) <= remainder <= 0",
                     "quadratic_remainder_coefficient": 1/(4*(36-uniform_upper))},
        "heat": {"prefix": rows, "prefix_trace_interval": [sum_low, sum_high],
                 "omitted_tail_upper": tail, "tail_geometric_ratio_upper": ratio,
                 "scalar_trace_interval": [sum_low, sum_high+tail],
                 "scalar_d_trace_d_unit_potential_interval": [-heat/ell**2*heat_response_sum_high,
                                                                -heat/ell**2*heat_response_sum_low],
                 "omitted_derivative_tail_absolute_upper": heat/ell**2*tail},
    }


def analysis(spec):
    if type(spec) is not dict or set(spec) != prior.TOP_KEYS:
        raise ValueError("exact literal trial/response/heat fields required")
    if (type(spec["schema"]) is not str or spec["schema"] != SCHEMA
            or type(spec["receiver"]) is not str or spec["receiver"] != RECEIVER):
        raise ValueError("literal schema and receiver required")
    req = spec["request"]
    if type(req) is not dict or set(req) != REQUEST_KEYS or type(req["kind"]) is not str or req["kind"] != KIND:
        raise ValueError("exact named trial request required")
    c, ell, heat, radius = [prior.positive(req[k]) for k in ("amplitude", "length", "heat_time", "response_radius")]
    dim = bounded_integer(req["trial_dimension"], 1, 4)
    steps = bounded_integer(req["inverse_steps"], 0, 4)
    bits = bounded_integer(req["precision_bits"], 8, 24)
    terms = bounded_integer(req["heat_terms"], 1, 32)
    native = old.receive_packet(prior.old_packet(spec, {
        "kind": "right-cut-power1-J-singular-pair", "branch": req["branch"],
        "weight_kind": req["weight_kind"], "weight_exponent": req["weight_exponent"],
        "weight_amplitude": req["amplitude"], "length": req["length"],
        "boundary": req["boundary"], "series_terms": "2",
    }))
    sl, sh = prior.sqrt233_interval(bits)
    slo, shi = ((29+sl)/2, (29+sh)/2) if req["branch"] == "+" else ((29-sh)/2, (29-sl)/2)
    alo, ahi = slo*c*c*ell**4, shi*c*c*ell**4
    if alo <= radius:
        raise ValueError("entire response-radius interval must have positive potential")
    squares = [scalar_certificate(kind, alo, ahi, ell, radius, dim, steps, bits, terms, heat)
               for kind in ("singular", "regular")]
    m = native["coefficient_fibre_complex_dimension"]
    trace = [F(m)+2*m*sum((x["heat"]["scalar_trace_interval"][i] for x in squares), F(0)) for i in (0, 1)]
    response = [2*m*sum((x["heat"]["scalar_d_trace_d_unit_potential_interval"][i] for x in squares), F(0)) for i in (0, 1)]
    return encode({
        "schema": "ActualTrialResponseHeatCertificate-v1", "input": deepcopy(spec),
        "unit_potential_interval": [alo, ahi], "scalar_squares": squares,
        "pair_positive_gap_squared_interval": [min(x["physical_ground_square_interval"][i] for x in squares) for i in (0, 1)],
        "coefficient_fibre_complex_dimension": m,
        "coefficient_projection_normalized_trace": native["coefficient_projection_normalized_trace"],
        "Dirac_zero_complex_multiplicity": m,
        "Dirac_square_heat_trace_interval": trace,
        "Dirac_heat_d_unit_potential_interval": response,
        "Dirac_heat_omitted_tail_upper": 2*m*sum((x["heat"]["omitted_tail_upper"] for x in squares), F(0)),
        "Dirac_heat_derivative_omitted_tail_absolute_upper": 2*m*sum((x["heat"]["omitted_derivative_tail_absolute_upper"] for x in squares), F(0)),
        "heat_quantity": "ordinary complex-Hilbert trace of exp(-h*Dirac^2) on the selected pair tensor pM_N(C)",
        "coefficient_trace_used_as_spatial_multiplicity": False,
        "floating_point_roots_or_quadrature_used": False,
        "new_selfadjoint_extension_selected": False,
        "full_unrestricted_RDIC_spectrum_claimed": False,
        "native_lattice_action_supplied": False, "solid_or_perfectoid_adapter_supplied": False,
        "authority": "written actual-domain proof plus exact finite certificate; not kernel-checked analysis",
        "automatic_promotions": 0,
    })


def certificate():
    root = Path(__file__).resolve().parents[1]
    paths = ["theory324-blind-analysis.md", "theory322-rdic.md", "theory323-rdic.md", "theory324-rdic.md",
             "apoly/theory318_rdic.py", "apoly/theory322_rdic.py", "apoly/theory323_rdic.py",
             "apoly/theory324_rdic.py", "tests/test_theory324_rdic.py"]
    cases = [analysis(fixture(dimension="1")), analysis(fixture()), analysis(fixture(branch="-"))]
    return {"schema": "Theory324RDICCertificate-v1", "baseline": "2788d9a7daa350fe35cee007c260806c3a6a4238",
            "cases": cases, "source_pins": [{"path": p, "sha256": hashlib.sha256((root/p).read_bytes()).hexdigest()} for p in paths],
            "Lie_and_condensed_hard_obligations_changed": False,
            "corpus_read": False, "external_theorems_transferred": False, "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2, sort_keys=True))
