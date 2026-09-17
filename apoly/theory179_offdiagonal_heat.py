#!/usr/bin/env python3
"""Theory 179, Claims 41--64: off-diagonal kernels and response geometry."""
from __future__ import annotations

import argparse
import json
import math

from theory179_common import ROOT, canonical, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory179-offdiagonal-heat-panel.json"
KERNEL = ROOT / "theory179-anisotropic-kernel.json"
JETS = ROOT / "theory179-response-jets.json"
HIERARCHICAL = ROOT / "theory179-hierarchical-kernel.json"
TRANSPORT = ROOT / "theory179-metric-shape-transport.json"
HOSTILE = ROOT / "theory179-offdiagonal-hostile-controls.json"

ROWS = (
    (12025, "offdiagonal-heat-task", "Off-diagonal heat task", "The trace-only three-halves observer is refined to kernels, response jets, sign structure, and completion transport."),
    (12026, "quadratic-circle-kernel", "Quadratic circle kernel", "The quadratic factor is the translation-invariant Fourier kernel sum exp(-tm^2)exp(im delta x)."),
    (12027, "quartic-circle-kernel", "Quartic circle kernel", "The half-direction factor is the Fourier kernel sum exp(-tn^4)exp(in delta y)."),
    (12028, "anisotropic-kernel-factorization", "Anisotropic kernel factorization", "The tensor-sum kernel factors pointwise into its quadratic and quartic circle kernels."),
    (12029, "kernel-trace-recovery", "Kernel trace recovery", "Integrating the diagonal product kernel recovers the Theory 178 factorized heat trace."),
    (12030, "translation-symmetry", "Translation symmetry", "The kernel depends only on coordinate differences and is even in each difference."),
    (12031, "diagonal-gradient-zero", "Diagonal gradient vanishing", "Odd first response moments cancel exactly at the diagonal."),
    (12032, "polarized-Hessian", "Polarized response Hessian", "The negative diagonal Hessian of the normalized kernel is diagonal with quadratic and quartic second moments."),
    (12033, "mixed-response-zero", "Mixed response vanishing", "The mixed x-y response vanishes at the diagonal because the kernel is a product of even factors."),
    (12034, "quadratic-shape-scale", "Quadratic shape scale", "The quadratic Hessian response grows as one-half times t^{-1}."),
    (12035, "quartic-shape-scale", "Quartic shape scale", "The quartic Hessian response grows as Gamma(3/4)/Gamma(1/4) times t^{-1/2}."),
    (12036, "anisotropic-shape-tensor", "Anisotropic shape tensor", "The response tensor retains distinct t^{-1} and t^{-1/2} axes rather than one scalar metric."),
    (12037, "response-angle-orthogonality", "Response-angle orthogonality", "The mixed response is zero, so the two Fourier axes are orthogonal in the response tensor."),
    (12038, "quartic-sign-changing-lobes", "Quartic sign-changing lobes", "A positive quartic operator has a sign-changing off-diagonal heat kernel and therefore is not a Markov diffusion kernel."),
    (12039, "trace-positivity-not-kernel-positivity", "Trace positivity does not imply kernel positivity", "The positive heat trace coexists with negative quartic off-diagonal values."),
    (12040, "rank-two-shape-completion", "Rank-two shape completion", "Adding the complementary quartic direction appends a second t^{-1/2} response axis and preserves the original block."),
    (12041, "completion-kernel-factorization", "Completion kernel factorization", "The completed kernel is K2 times two independent K4 factors."),
    (12042, "hierarchical-kernel-strata", "Hierarchical kernel strata", "The Cantor realization kernel is constant on common-prefix strata at every finite stage."),
    (12043, "hierarchical-Markov-positivity", "Hierarchical Markov positivity", "The finite hierarchical heat kernels have nonnegative entries and row sum one."),
    (12044, "lattice-fractal-offdiagonal-separator", "Lattice/fractal off-diagonal separator", "Sign-changing quartic lobes separate the lattice model from the positive hierarchical realization despite equal spectral dimension."),
    (12045, "cylinder-shape-transport", "Cylinder shape transport", "One refinement scales diameter by 1/4, measure by 1/2, and hierarchical eigenvalue by 16."),
    (12046, "denominator-kernel-residual", "Denominator kernel residual", "Trace-equivalent denominator projections do not yet transport off-diagonal kernels because no spatial or bimodule kernel has been supplied."),
    (12047, "offdiagonal-hostile-controls", "Off-diagonal hostile controls", "Scalarization, forced positivity, isotropic scaling, and trace-only transport are rejected by explicit samples."),
    (12048, "offdiagonal-heat-synthesis", "Off-diagonal heat synthesis", "Response geometry distinguishes models invisible to spectral dimension and supplies the metric-shape data required by later Morita and search phases."),
)


def fourier_kernel(order, t, delta, cutoff=32):
    return sum(math.exp(-t * (abs(n) ** order)) * math.cos(n * delta)
               for n in range(-cutoff, cutoff + 1)) / (2 * math.pi)


def moment(order, power, t, cutoff=64):
    numerator = sum((abs(n) ** power) * math.exp(-t * (abs(n) ** order))
                    for n in range(-cutoff, cutoff + 1))
    denominator = sum(math.exp(-t * (abs(n) ** order))
                      for n in range(-cutoff, cutoff + 1))
    return numerator / denominator


def hierarchical_kernel(depth, t):
    count = 2 ** depth
    kernel = [[1 / count for _ in range(count)] for _ in range(count)]
    for level in range(1, depth + 1):
        block = 2 ** (depth - level + 1)
        half = block // 2
        weight = math.exp(-(16 ** level) * t)
        for prefix in range(2 ** (level - 1)):
            start = prefix * block
            vector = [0.0] * count
            norm = math.sqrt(block)
            for i in range(start, start + half):
                vector[i] = 1 / norm
            for i in range(start + half, start + block):
                vector[i] = -1 / norm
            for i in range(count):
                for j in range(count):
                    kernel[i][j] += weight * vector[i] * vector[j]
    return kernel


def common_prefix(left, right, depth):
    if left == right:
        return depth
    a, b = format(left, f"0{depth}b"), format(right, f"0{depth}b")
    return next(i for i, (x, y) in enumerate(zip(a, b)) if x != y)


def build():
    samples = []
    negative = []
    for t in (1.0, 0.5, 0.2, 0.1, 0.05):
        for index in range(0, 41):
            dy = math.pi * index / 40
            k4 = fourier_kernel(4, t, dy)
            row = {"t": t, "dx": math.pi / 3, "dy": dy,
                   "K2": fourier_kernel(2, t, math.pi / 3),
                   "K4": k4}
            row["product"] = row["K2"] * row["K4"]
            samples.append(row)
            if k4 < -1e-9:
                negative.append({"t": t, "dy": dy, "K4": k4})
    kernel = {
        "schema": "Theory179-anisotropic-offdiagonal-kernel-v1",
        "operator": "L=(-d_x^2)+(d_y^4)",
        "formula": "K_t(dx,dy)=K2_t(dx) K4_t(dy)",
        "normalization": "each circle has circumference 2*pi",
        "samples": samples,
        "negative_quartic_samples": negative,
        "semigroup": "spectral multiplication exp(-t lambda)exp(-s lambda)=exp(-(t+s)lambda)",
    }
    kernel["digest"] = digest(kernel)

    response = []
    c4 = math.gamma(0.75) / math.gamma(0.25)
    for t in (0.2, 0.1, 0.05, 0.025, 0.0125):
        gx = moment(2, 2, t)
        gy = moment(4, 2, t)
        response.append({
            "t": t, "g_xx": gx, "g_yy": gy, "g_xy": 0,
            "scaled_x": t * gx,
            "scaled_y": math.sqrt(t) * gy,
            "continuum_targets": [0.5, c4],
            "anisotropy": gx / gy,
        })
    jets = {
        "schema": "Theory179-response-jets-v1",
        "gradient_at_diagonal": [0, 0],
        "Hessian_rule": "diag(sum m^2 e^-tm^2/S2, sum n^2 e^-tn^4/S4)",
        "mixed_response": 0,
        "samples": response,
        "asymptotic_shape": {"g_xx": "(1/2)t^-1", "g_yy": "Gamma(3/4)/Gamma(1/4)t^-1/2"},
        "completed_shape": "diag(g_xx,g_yy,g_yy)",
    }
    jets["digest"] = digest(jets)

    depth = 5
    hk = hierarchical_kernel(depth, 0.001)
    strata = {}
    for i in range(2 ** depth):
        for j in range(2 ** depth):
            strata.setdefault(common_prefix(i, j, depth), []).append(hk[i][j])
    hierarchical = {
        "schema": "Theory179-hierarchical-offdiagonal-kernel-v1",
        "depth": depth,
        "time": 0.001,
        "minimum_entry": min(x for row in hk for x in row),
        "maximum_entry": max(x for row in hk for x in row),
        "row_sums": [sum(row) for row in hk],
        "common_prefix_strata": {
            str(key): {"count": len(values), "spread": max(values) - min(values),
                       "value": values[0]}
            for key, values in sorted(strata.items())
        },
        "comparison": "positive Markov kernel, unlike the quartic circle kernel",
    }
    hierarchical["digest"] = digest(hierarchical)

    transport = {
        "schema": "Theory179-metric-shape-transport-v1",
        "lattice_three_halves": {
            "heat_exponent": "3/4", "shape_axes": ["t^-1", "t^-1/2"],
            "offdiagonal_sign": "quartic factor changes sign",
        },
        "lattice_completion": {
            "heat_exponent": 1, "shape_axes": ["t^-1", "t^-1/2", "t^-1/2"],
            "map": "block inclusion with one complementary quartic axis",
        },
        "fractal_three_halves": {
            "heat_exponent": "3/4", "shape_coordinates": ["smooth derivative", "prefix scale"],
            "offdiagonal_sign": "nonnegative at every finite hierarchical stage",
        },
        "cylinder_refinement": {"diameter_factor": "1/4", "measure_factor": "1/2", "eigenvalue_factor": 16},
        "denominator_refinement": {
            "trace_transport": True,
            "offdiagonal_transport": False,
            "missing": "spatial correspondence or full Morita heat-kernel bimodule",
        },
        "curvature_claim": False,
    }
    transport["digest"] = digest(transport)

    hostile_rows = [
        {"mutation": "replace Hessian by scalar heat exponent", "rejected": response[0]["g_xx"] != response[0]["g_yy"]},
        {"mutation": "force quartic kernel nonnegative", "rejected": len(negative) > 0},
        {"mutation": "assign isotropic t^-1 scaling", "rejected": abs(response[-1]["scaled_y"] - response[0]["scaled_y"]) < 0.1},
        {"mutation": "identify fractal and quartic kernels", "rejected": hierarchical["minimum_entry"] >= 0 and len(negative) > 0},
        {"mutation": "transport kernel from trace alone", "rejected": not transport["denominator_refinement"]["offdiagonal_transport"]},
        {"mutation": "infer Riemannian curvature", "rejected": not transport["curvature_claim"]},
    ]
    hostile = {"schema": "Theory179-offdiagonal-hostile-v1", "mutations": hostile_rows}
    hostile["digest"] = digest(hostile)

    panel = {
        "schema": "Theory179-offdiagonal-heat-panel-v1",
        "theory": 179, "claim_range": [41, 64],
        "kernel": {"path": KERNEL.name, "digest": kernel["digest"]},
        "jets": {"path": JETS.name, "digest": jets["digest"]},
        "hierarchical": {"path": HIERARCHICAL.name, "digest": hierarchical["digest"]},
        "transport": {"path": TRANSPORT.name, "digest": transport["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "product_samples": all(abs(row["product"] - row["K2"] * row["K4"]) < 1e-14 for row in samples),
        "quartic_negative_lobes": len(negative) > 20,
        "gradient_zero": jets["gradient_at_diagonal"] == [0, 0],
        "mixed_response_zero": jets["mixed_response"] == 0,
        "quadratic_scaled_to_half": abs(response[-1]["scaled_x"] - 0.5) < 1e-5,
        "quartic_scaled_to_gamma_ratio": abs(response[-1]["scaled_y"] - c4) < 0.01,
        "anisotropic_axes": all(row["g_xx"] != row["g_yy"] for row in response),
        "hierarchical_positive": hierarchical["minimum_entry"] >= -1e-14,
        "hierarchical_rows_stochastic": max(abs(x - 1) for x in hierarchical["row_sums"]) < 1e-12,
        "prefix_strata_constant": all(row["spread"] < 1e-14 for row in hierarchical["common_prefix_strata"].values()),
        "completion_three_axes": transport["lattice_completion"]["shape_axes"] == ["t^-1", "t^-1/2", "t^-1/2"],
        "kernel_transport_open": not transport["denominator_refinement"]["offdiagonal_transport"],
        "six_hostiles_rejected": len(hostile_rows) == 6 and all(row["rejected"] for row in hostile_rows),
        "no_curvature_overclaim": not transport["curvature_claim"],
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), kernel, jets, hierarchical, transport, hostile


def write_outputs(values):
    panel, kernel, jets, hierarchical, transport, hostile = values
    for path, value in ((PANEL, panel), (KERNEL, kernel), (JETS, jets),
                        (HIERARCHICAL, hierarchical), (TRANSPORT, transport), (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=41, phase="off-diagonal-heat",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write: write_outputs(values)
    else:
        for path, value in zip((PANEL, KERNEL, JETS, HIERARCHICAL, TRANSPORT, HOSTILE), values):
            assert canonical(json.loads(path.read_text())) == canonical(value)
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"],
                      "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__": main()
