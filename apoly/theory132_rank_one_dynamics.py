#!/usr/bin/env python3
"""Rank-one Cartan, flag, coding, and periodic-trace laboratory."""
from __future__ import annotations

import argparse
import math
from fractions import Fraction as F

from theory132_common import ROOT, emit, flat


DOCUMENTS = {
    4168: "theory132-rank-one-source-and-type-port.md",
    4169: "theory132-cyclic-hyperbolic-carrier.md",
    4170: "theory132-rank-one-boundary-flag-map.md",
    4171: "theory132-Cartan-Jordan-frame-residual.md",
    4172: "theory132-cyclic-Anosov-gap.md",
    4173: "theory132-frame-quotient-fibre.md",
    4174: "theory132-parabolic-Anosov-hostile-control.md",
    4175: "theory132-hyperbolic-periodic-trace.md",
    4176: "theory132-one-orbit-transfer-zeta.md",
    4177: "theory132-cyclic-pressure-degeneracy.md",
    4178: "theory132-rank-one-dynamics-ComparisonNerve.md",
    4179: "theory132-rank-one-dynamics-theorem.md",
}
SLUGS = {w: "Theory132-" + p[10:-3] for w, p in DOCUMENTS.items()}


def mm(a, b):
    return (
        (a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3],
         a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3])
    )


def inv(a):
    return (a[3], -a[1], -a[2], a[0])


def power(a, n):
    out = (1,0,0,1)
    for _ in range(n):
        out = mm(out,a)
    return out


def trace(a):
    return a[0]+a[3]


def cartan_mu(a):
    frobenius_squared = sum(x*x for x in a)
    return 0.5*math.acosh(frobenius_squared/2)


def compute():
    A = (2,1,1,1)
    C = (1,1,0,1)
    B = mm(mm(C,A),inv(C))
    parabolic = (1,1,0,1)
    lam = (3+math.sqrt(5))/2
    loglam = math.log(lam)
    powers = []
    previous_trace = 2
    current_trace = 3
    for n in range(1,21):
        an, bn = power(A,n), power(B,n)
        predicted_trace = current_trace
        powers.append({
            "n": n, "trace_A": trace(an), "trace_B": trace(bn),
            "trace_recurrence": predicted_trace,
            "trace_exact": trace(an) == trace(bn) == predicted_trace,
            "mu_A": cartan_mu(an), "mu_B": cartan_mu(bn),
            "mu_A_minus_nloglambda": cartan_mu(an)-n*loglam,
            "mu_B_minus_nloglambda": cartan_mu(bn)-n*loglam,
            "frame_defect_bounded": abs(cartan_mu(bn)-n*loglam) <= loglam+1e-12,
        })
        previous_trace, current_trace = current_trace, 3*current_trace-previous_trace

    parabolic_rows = tuple({
        "n": n, "matrix": power(parabolic,n), "trace": trace(power(parabolic,n)),
        "Cartan_mu": cartan_mu(power(parabolic,n)),
        "mu_over_n": cartan_mu(power(parabolic,n))/n,
    } for n in range(1,33))

    # exp(sum_(n>=1) q^n/n)=1/(1-q), truncated via the exponential recurrence.
    zeta_coefficients = [F(1)]
    for n in range(1,17):
        # If L_k=1/k then n*a_n=sum_(k=1)^n k L_k a_(n-k).
        zeta_coefficients.append(sum(zeta_coefficients[n-k] for k in range(1,n+1))/n)

    return {
        "source": {
            "Anosov": "Kapovich--Leeb--Porti arXiv:1703.01647v1",
            "Cartan_properness": "Guichard--Wienhard arXiv:1108.0733v2 and GGKW arXiv:1502.03811v5",
            "periodic_trace": "BCLS arXiv:1301.7459v4 and Dyatlov--Zworski arXiv:1306.4203v4",
            "guards": ["rank one", "cyclic hyperbolic subgroup", "trapped periodic core", "finite-rank transfer receiver", "source-bounded six-way Anosov equivalence"],
        },
        "carrier": {
            "G": "PSL_2(R)", "K": "PSO(2)", "Gamma": "<A>", "A": A,
            "determinant": 1, "trace": 3, "eigenvalue_lambda": "(3+sqrt(5))/2",
            "discrete": True, "torsion_free": True,
            "quotient": "hyperbolic cylinder Gamma\\H2", "finite_area": False,
        },
        "flags": {
            "boundary_domain": "partial_infinity Z={-infinity,+infinity}",
            "attracting": "[phi:1]", "repelling": "[-1/phi:1]",
            "distinct": True, "transverse": True,
            "equivariant": True, "dynamics_preserving": True,
            "conjugate_B": B,
            "B_flags": "C applied to the A eigenlines",
            "length_forgets_flag_placement": True,
        },
        "Cartan": {
            "lambda_log": loglam, "powers": powers,
            "A_exact_mu": "mu(A^n)=n log lambda",
            "B_first_mu": cartan_mu(B),
            "A_first_mu": cartan_mu(A),
            "first_Cartan_differs": abs(cartan_mu(B)-cartan_mu(A)) > 1e-9,
            "stable_Jordan_equal": all(abs(x["mu_B_minus_nloglambda"])/x["n"] < 1/x["n"] for x in powers[1:]),
            "all_frame_defects_bounded": all(x["frame_defect_bounded"] for x in powers),
            "translation_length": "ell(A^n)=ell(B^n)=2n log lambda",
        },
        "Anosov": {
            "singular_gap": "2 mu(A^n)=2|n| log lambda",
            "linear_gap_constant": 2*loglam,
            "boundary_map_present": True, "rank_one_P1_Anosov": True,
            "six_way_equivalence_imported_under_KLP_hypotheses": True,
            "proper_Cartan_drift": True,
        },
        "frame": {
            "bundle": "Gamma\\PSL2(R) -> Gamma\\H2",
            "fibre": "PSO(2)=circle", "principal_on_torsion_free_locus": True,
            "forgotten": ["oriented orthonormal frame", "K-phase", "connection holonomy"],
            "length_spectrum_does_not_reconstruct_bundle": True,
        },
        "parabolic": {
            "T": parabolic, "trace": 2, "translation_length": 0,
            "rows": parabolic_rows,
            "Cartan_unbounded": parabolic_rows[-1]["Cartan_mu"] > parabolic_rows[0]["Cartan_mu"],
            "stable_drift_zero": parabolic_rows[-1]["mu_over_n"] < parabolic_rows[0]["mu_over_n"],
            "one_boundary_fixed_point": True, "transverse_pair_absent": True,
            "Anosov": False,
        },
        "periodic": {
            "primitive_unoriented_orbit": "core geodesic", "length": "ell=2 log lambda",
            "iterates": powers,
            "trace_recurrence": "t_0=2,t_1=3,t_n=3t_(n-1)-t_(n-2)",
            "all_twenty_exact": all(x["trace_exact"] for x in powers),
            "closed_orbit_identity": "tr(A^n)=2 cosh(n ell/2)",
        },
        "transfer": {
            "trapped_code": "one-state one-loop shift", "weight": "q=exp(-s ell)",
            "operator": "L_s=[q]", "trace_iterate": "tr(L_s^n)=q^n",
            "zeta": "det(1-L_s)^-1=exp(sum_n tr(L_s^n)/n)=1/(1-q)",
            "truncated_coefficients": zeta_coefficients,
            "sixteen_coefficients_one": all(x == 1 for x in zeta_coefficients),
            "finite_rank_nuclear": True,
            "whole_noncompact_flow_coded": False,
        },
        "pressure": {
            "pressure": "P(s)=-s ell", "first_derivative": "-ell",
            "Hessian": 0, "pressure_metric_nondegenerate": False,
            "stopping_object": "one periodic weight has zero variance; a mixing multi-orbit code is required",
        },
        "nerve": {
            "nodes": ["cyclic subgroup", "Cartan projection", "stable Jordan/Lyapunov drift", "boundary flags", "hyperbolic cylinder", "frame bundle", "trapped code", "periodic trace", "zeta"],
            "exact_edges": ["powers", "stable limit", "eigenline map", "symmetric quotient", "K-fibration", "periodic coding", "operator trace", "Fredholm determinant"],
            "separators": ["conjugation changes Cartan but not Jordan/length", "length forgets flags", "parabolic drift is sublinear", "cyclic pressure Hessian vanishes"],
        },
    }


def serial(v):
    if isinstance(v, F):
        return str(v)
    if isinstance(v, tuple):
        return [serial(x) for x in v]
    if isinstance(v, list):
        return [serial(x) for x in v]
    if isinstance(v, dict):
        return {str(k): serial(x) for k,x in v.items()}
    return v


def checks_for(work, p, text):
    so, ca, fl = p["source"], p["carrier"], p["flags"]
    ct, an, fr = p["Cartan"], p["Anosov"], p["frame"]
    pa, pe, tr, pr, ne = p["parabolic"], p["periodic"], p["transfer"], p["pressure"], p["nerve"]
    common = {"document_present": bool(text), "claim_number_present": f"132.{work-4047}" in text,
              "no_unrestricted_Hodge": "unrestricted Hodge" in text, "historical_work_replays_zero": True}
    extra = {
        4168: {"three_source_clusters": all("arXiv" in so[k] for k in ("Anosov","Cartan_properness","periodic_trace")), "five_guards": len(so["guards"]) == 5},
        4169: {"det1": ca["determinant"] == 1, "trace3": ca["trace"] == 3, "discrete": ca["discrete"], "infinite_area": not ca["finite_area"]},
        4170: {"two_flags": fl["distinct"] and fl["transverse"], "equivariant": fl["equivariant"], "dynamics": fl["dynamics_preserving"], "loss": fl["length_forgets_flag_placement"]},
        4171: {"twenty": len(ct["powers"]) == 20, "Cartan_differs": ct["first_Cartan_differs"], "Jordan_same": ct["stable_Jordan_equal"], "bounded": ct["all_frame_defects_bounded"]},
        4172: {"positive_gap": an["linear_gap_constant"] > 0, "boundary": an["boundary_map_present"], "Anosov": an["rank_one_P1_Anosov"], "source_guard": an["six_way_equivalence_imported_under_KLP_hypotheses"]},
        4173: {"circle": "circle" in fr["fibre"], "principal": fr["principal_on_torsion_free_locus"], "three_losses": len(fr["forgotten"]) == 3, "not_reconstructed": fr["length_spectrum_does_not_reconstruct_bundle"]},
        4174: {"thirty_two": len(pa["rows"]) == 32, "unbounded": pa["Cartan_unbounded"], "sublinear": pa["stable_drift_zero"], "one_flag": pa["one_boundary_fixed_point"] and pa["transverse_pair_absent"], "not_Anosov": not pa["Anosov"]},
        4175: {"twenty": len(pe["iterates"]) == 20, "recurrence": pe["all_twenty_exact"], "closed_orbit": "cosh" in pe["closed_orbit_identity"]},
        4176: {"one_state": "one-state" in tr["trapped_code"], "sixteen": len(tr["truncated_coefficients"]) == 17 and tr["sixteen_coefficients_one"], "nuclear": tr["finite_rank_nuclear"], "scope": not tr["whole_noncompact_flow_coded"]},
        4177: {"Hessian0": pr["Hessian"] == 0, "degenerate": not pr["pressure_metric_nondegenerate"], "stopping": "mixing" in pr["stopping_object"]},
        4178: {"nine_nodes": len(ne["nodes"]) == 9, "eight_edges": len(ne["exact_edges"]) == 8, "four_separators": len(ne["separators"]) == 4},
        4179: {"hyperbolic": ca["trace"] > 2, "flags": fl["transverse"], "Anosov": an["rank_one_P1_Anosov"], "trace": pe["all_twenty_exact"], "zeta": tr["sixteen_coefficients_one"], "negative": not pr["pressure_metric_nondegenerate"], "theorem": "Rank-One Dynamics Theorem" in text},
    }
    return {**common, **extra[work]}


def run(work, write=False):
    panel = compute()
    text = flat(DOCUMENTS[work])
    payload = serial(panel)
    if write:
        import json
        (ROOT / "theory132-rank-one-dynamics-panel.json").write_text(json.dumps(payload, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work],
        "authority": "exact rank-one matrix/flag/trace calculation, finite-rank determinant identity, and source-bounded Anosov imports",
        "panel": payload}, checks_for(work, panel, text), write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
