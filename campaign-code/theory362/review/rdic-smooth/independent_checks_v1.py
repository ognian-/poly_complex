"""Independent new exact shadows. No root checker or geometric replay."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[4]
OUTDIR = Path(__file__).resolve().parent
OUT = OUTDIR / "independent-receipt-v1.json"


def pin(relative):
    data = (ROOT / relative).read_bytes()
    return {"path": relative, "bytes": len(data), "sha256": sha256(data).hexdigest()}


# Exact Q(omega) pairs with omega^2+omega+1=0, independent of Sage.
def mul(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c-b*d


def sub(z, w):
    return z[0]-w[0], z[1]-w[1]


def abs2(z):
    result = mul(z, (z[0]-z[1], -z[1]))
    assert result[1] == 0
    return result[0]


PHASES = [(Q(1), Q(0)), (Q(0), Q(1)), (Q(-1), Q(-1))]


def phase(j):
    return PHASES[j % 3]


def scale(c, z):
    return c*z[0], c*z[1]


def add(g, h):
    return tuple((a+b) % 3 for a, b in zip(g, h))


def neg(g):
    return tuple(-a % 3 for a in g)


def w(s, g, c, adjoint=False):
    if adjoint:
        return add(g, neg(s)), scale(c, phase(-g[0]))
    target = add(g, s)
    return target, scale(c, phase(target[0]))


def v(s, basis, c):
    ancillary, g = basis
    target, coefficient = w(s, g, c, adjoint=(ancillary == 0))
    return (1-ancillary, target), coefficient


def main():
    assert not OUT.exists(), "append-only output already exists"
    root = json.loads((ROOT / "campaign-code/theory362/rdic-smooth/exact-v1.json").read_text())
    proof = pin("campaign-code/theory362/rdic-smooth/root-chiral-proof.md")
    assert root["proof"]["sha256"] == proof["sha256"]
    assert root["automatic_promotions"] == 0
    assert root["actual_geometric_eigenfunction_numerically_constructed"] is False
    assert root["native_benchmark_output"] is False
    group = list(product(range(3), repeat=4))
    detector = (1, 0, 0, 0)
    amplitudes, weights = [Q(0), Q(1, 3), Q(1)], [Q(1, 7), Q(2, 7), Q(4, 7)]
    assert sum(weights) == 1
    counts = dict(character=0, covariance=0, normality=0, chiral=0, commutator=0)
    for g in group:
        for h in group:
            assert phase(add(g, h)[0]) == mul(phase(g[0]), phase(h[0]))
            counts["character"] += 1
    for s in group:
        for h in group:
            g = (2, 1, 0, 2)
            target, coefficient = w(s, add(g, neg(h)), Q(1))
            rhs_target, rhs_coefficient = w(s, g, Q(1))
            assert add(target, h) == rhs_target
            assert coefficient == mul(phase(-h[0]), rhs_coefficient)
            counts["covariance"] += 1
        for c in amplitudes:
            diagonal_trace = (Q(0), Q(0))
            for g in group:
                for adjoint in (False, True):
                    target, c1 = w(s, g, c, adjoint=adjoint)
                    target2, c2 = w(s, target, c, adjoint=not adjoint)
                    assert target2 == g and mul(c1, c2) == (c*c, Q(0))
                    counts["normality"] += 1
                target, c1 = w(s, g, c)
                if target == g:
                    diagonal_trace = (diagonal_trace[0]+c1[0], diagonal_trace[1]+c1[1])
                for ancillary in (0, 1):
                    basis = (ancillary, g)
                    vt, vc = v(s, basis, c)
                    vvt, vvc = v(s, vt, c)
                    assert vvt == basis and mul(vc, vvc) == (c*c, Q(0))
                    assert (1-2*ancillary)*(1-2*vt[0]) == -1
                    counts["chiral"] += 1
                    uv_target = (vt[0], add(vt[1], detector))
                    vu_target, vu_coefficient = v(s, (ancillary, add(g, detector)), c)
                    assert uv_target == vu_target
                    assert abs2(sub(vc, vu_coefficient)) == 3*c*c
                    counts["commutator"] += 1
            assert diagonal_trace == (Q(0), Q(0))
    shadow_m2 = sum(weight*c*c for weight, c in zip(weights, amplitudes))
    assert shadow_m2 > 0
    series = []
    for n in range(1, 65):
        e, p, dissipation = Q(1, 2*n*(2*n-1)), Q(1, 2*n-1), Q(2*n, 2*n-1)
        egap, fgap = p-2*e, dissipation-2*p
        assert egap >= 0 and fgap >= 0
        assert (egap == 0) == (n == 1) and (fgap == 0) == (n == 1)
        assert p == 2*n*e and dissipation == 2*n*p
        original = root["series_coefficients"][n-1]
        assert Q(original["entropy"]) == e
        assert Q(original["production_over_rate"]) == p and Q(original["gap"]) == egap
        series.append({"n": n, "entropy": str(e), "production_over_rate": str(p),
                       "production_dissipation_over_rate_squared": str(dissipation),
                       "entropy_gap": str(egap), "fisher_gap": str(fgap)})
    a, N = Q(1, 2), 32
    e = sum(Q(1, 2*n*(2*n-1))*a**(2*n) for n in range(1, N+1))
    p = sum(Q(1, 2*n-1)*a**(2*n) for n in range(1, N+1))
    et = a**(2*N+2)/((2*N+2)*(2*N+1)*(1-a*a))
    pt = a**(2*N+2)/((2*N+1)*(1-a*a))
    assert [Q(t) for t in root["bounded_half_amplitude_entropy"]] == [e, e+et]
    assert [Q(t) for t in root["bounded_half_amplitude_production_over_rate"]] == [p, p+pt]
    hostile = [Q(3, 2), Q(3, 4), Q(3, 4)]
    assert sum(hostile)/3 == 1 and min(hostile) > 0
    deck = [2*hostile[k]-hostile[(k-1) % 3]-hostile[(k+1) % 3] for k in range(3)]
    assert deck == [3*(x-1) for x in hostile]
    assert 9**6-2*8**6 == 7153 > 0
    correction = sum((x-1)**2/x for x in hostile)/3
    assert correction == Q(1, 9)
    log2_lower = 2*sum(Q(1, 3)**(2*n+1)/Q(2*n+1) for n in range(2))
    assert log2_lower == Q(56, 81) > Q(2, 3)
    # The commuting-expectation geometry has two surviving scalar sectors:
    # angular mean first, then branch mean; branch mean first, then angular.
    # This finite rational shadow tests only coefficient order, not DPI.
    data = [[Q(1, 2), Q(3, 2)], [Q(2), Q(3)], [Q(4), Q(5)]]
    angular_weights = [Q(1, 3), Q(2, 3)]
    angular_first = sum(sum(x*weight for x, weight in zip(row, angular_weights)) for row in data)/3
    branch_first = sum(sum(data[k][j] for k in range(3))/3*angular_weights[j] for j in range(2))
    assert angular_first == branch_first
    result = {
        "schema": "Theory362SmoothRDICIndependentExactReview-v1", "status": "PASS",
        "automatic_promotions": 0,
        "authority": "Exact finite-address and coefficient controls; analytic smooth/domain/DPI proofs are separately written.",
        "backend": "Python standard-library exact rationals and Q(omega) pairs; root checker not imported",
        "proof": proof, "root_exact_receipt": pin("campaign-code/theory362/rdic-smooth/exact-v1.json"),
        "checker": pin("campaign-code/theory362/review/rdic-smooth/independent_checks_v1.py"),
        "group_order": len(group), "all_displacements_checked": len(group), "counts": counts,
        "amplitude_shadow": {"values": [str(x) for x in amplitudes], "weights": [str(x) for x in weights],
                             "second_moment": str(shadow_m2), "commutator_square": str(3*shadow_m2),
                             "actual_metric_or_eigenfunction_evaluated": False},
        "coefficient_checks": len(series), "series_coefficients": series,
        "root_half_amplitude_shadow_bounds_reconstructed": True,
        "half_amplitude_bounds_are_actual_f_integrals": False,
        "same_receiver_smooth_branch_hostile": {
            "density": [str(x) for x in hostile], "deck_vector": [str(x) for x in deck],
            "geometric_rate": "0", "joint_clock_rate": "r0=Psi(3q)",
            "entropy": "log(9/8)/2", "production": "r0*log(2)/6", "integer_margin": 7153,
            "production_dissipation_at_zero": "r0^2*(log(2)/6+1/9)",
            "fisher_correction": str(correction), "log2_rational_lower_bound": str(log2_lower),
            "smooth_lift_authority": "written derivation from branch constants and actual equal branch masses"},
        "finite_commuting_means_shadow": str(angular_first), "DPI_numerically_or_formally_proved": False,
        "old_dependency_checks_replayed": 0, "numerical_geometric_eigenfunction_constructed": False,
        "native_constructor_admission": False, "analytic_claim_kernel_checked": False,
        "all_density_original_clock_CMLSI_inferred": False,
    }
    OUT.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n")
    print(json.dumps({"status": "PASS", "all_displacements_checked": len(group),
                      "coefficient_checks": len(series), "same_receiver_hostile": "PASS",
                      "output": str(OUT.relative_to(ROOT))}, sort_keys=True))


if __name__ == "__main__":
    main()
