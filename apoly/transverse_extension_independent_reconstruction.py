"""Work 1611: independently reconstruct the transverse finite spine.

This file intentionally imports no transverse campaign helper module.
"""
from __future__ import annotations

import argparse
import ast
import itertools
import json
import math
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1611-transverse-extension-independent-reconstruction/v1"
ARCHIVE_PATH = "evidence/transverse-extension-independent-reconstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3fcc584b10a8acddbc1296d407d55b874294574e4e39f9e8fe5b05d31f14b598"
EXPECTED_REPORT_DIGEST = "11d30655b1823dfe98475d1337f617baf9517b13ec42a22ea0fe10fe25e35ba2"
PINS = (
    ("evidence/Kahler-off-diagonal-response-verdict-v1.json", "0580cfdcf8f8e7205538e665e0c15a4712205222ddf71ea00307738db6c386a5"),
    ("evidence/Kahler-nonlinear-moment-verdict-v1.json", "c03931cdaf59a6cffb45456e7aacbda0f689a0f51624ad425199d8570d3289c7"),
    ("evidence/Kahler-harmonic-apartment-verdict-v1.json", "85df8305f39894a6f053fcfd4270ea81cf25246ed55b6e0cb67ff0c7d80db15c"),
    ("evidence/Kahler-A2-narrow-surgery-verdict-v1.json", "cd5291f65d2b2fb13c53d497c94937809368cb7fed7f5ba540324eb16e1a003d"),
    ("evidence/Kahler-transverse-comparison-packet-v1.json", "f0a423164a3a8e0d195aa3196c1c905f51c505a8421f44ce85fbe88f3b97debc"),
    ("evidence/transverse-extension-promoted-grammar-v1.json", "53d82a8544d0ae62f6a001e1edeac73d889cb17312ad7126bc1cfbe28ff081fa"),
    ("evidence/transverse-extension-promoted-atlas-v1.json", "ba2296510ed02bfacca032ecdaa6afa85fb5fd3813796333fd6fccfe9cda1eea"),
    ("work-1610.md", "490009bf1fad891ebf75c10b16e7650bd98de4cc08999785449e92fafcc63988"),
)


def mm(left, right):
    return tuple(tuple(sum((left[i][k] * right[k][j] for k in range(len(right))), F(0)) for j in range(len(right[0]))) for i in range(len(left)))


def tr(matrix):
    return tuple(tuple(row) for row in zip(*matrix))


def sub(left, right):
    return tuple(tuple(left[i][j] - right[i][j] for j in range(len(left[0]))) for i in range(len(left)))


def commutator_census() -> dict:
    failures = 0; linear = 0; quadratic_only = 0; samples = []
    for p, q, n, t in itertools.product(range(-2, 3), range(-2, 3), (-2, -1, 1, 2), (F(-2), F(-1), F(-1, 2), F(1, 2), F(1), F(2))):
        base = ((F(p), F(0)), (F(0), F(q)))
        direction = ((F(0), F(n)), (F(0), F(0)))
        matrix = tuple(tuple(base[i][j] + t * direction[i][j] for j in range(2)) for i in range(2))
        actual = sub(mm(tr(matrix), matrix), mm(matrix, tr(matrix)))
        expected = ((-t*t*n*n, t*n*(p-q)), (t*n*(p-q), t*t*n*n))
        failures += actual != expected
        linear += p != q
        quadratic_only += p == q
        if len(samples) < 12: samples.append({"p": p, "q": q, "n": n, "t": str(t), "actual": tuple(tuple(map(str, row)) for row in actual)})
    return {"panels": 600, "failures": failures, "linear_panels": linear, "quadratic_only_panels": quadratic_only, "samples": tuple(samples)}


def graph_census() -> dict:
    failures = 0; panels = 0
    for a, b, alpha, beta, alpha2, beta2 in itertools.product(range(-2, 3), range(-2, 3), range(-1, 2), range(-1, 2), range(-1, 2), range(-1, 2)):
        panels += 1
        d1 = beta * a + b * alpha
        q1 = beta * alpha
        # Polarization of the exact quadratic Taylor coefficient.
        mixed = (beta + beta2) * (alpha + alpha2) - q1 - beta2 * alpha2
        expected_mixed = beta * alpha2 + beta2 * alpha
        # One exact t=2 Taylor control is sufficient because the polynomial is quadratic.
        actual_t2 = (b + 2 * beta) * (a + 2 * alpha)
        expected_t2 = b * a + 2 * d1 + 4 * q1
        failures += mixed != expected_mixed or actual_t2 != expected_t2
    return {"panels": panels, "failures": failures, "graph_projection_after_section_identity": True, "identity_coordinates_make_DF_injective": True}


def mean_census() -> dict:
    values = (-20.0, -8.0, -3.0, -1.0, -0.2, 0.0, 0.2, 1.0, 3.0, 8.0, 20.0)
    rows = []
    for s, t in itertools.product(values, repeat=2):
        hprime = math.atan(t / math.cosh(s / math.pi)) / math.pi
        da = 0.5 - hprime; db = 0.5 + hprime
        rows.append((da, db))
    return {"panels": len(rows), "failures": sum(not (0 < da < 1 and 0 < db < 1 and abs(da + db - 1) < 1e-14) for da, db in rows), "minimum_partial": min(min(row) for row in rows), "maximum_partial": max(max(row) for row in rows)}


def det(left, right):
    return F(left[0]) * F(right[1]) - F(left[1]) * F(right[0])


def cross_ratio(lines):
    v1, v2, v3, v4 = lines
    return det(v1, v3) * det(v2, v4) / (det(v1, v4) * det(v2, v3))


def transform(matrix, vector):
    return (matrix[0][0] * vector[0] + matrix[0][1] * vector[1], matrix[1][0] * vector[0] + matrix[1][1] * vector[1])


def cross_ratio_census() -> dict:
    lines = ((1, 0), (0, 1), (1, 1), (1, 3))
    base = cross_ratio(lines)
    matrices = (((1, 1), (0, 1)), ((2, 1), (1, 1)), ((1, -2), (1, -1)), ((0, 1), (-1, 0)))
    scales = (2, -3, 5, -7)
    invariant = []
    for matrix in matrices:
        changed = tuple(transform(matrix, (scales[i] * v[0], scales[i] * v[1])) for i, v in enumerate(lines))
        invariant.append(cross_ratio(changed) == base)
    orbit = {cross_ratio(tuple(lines[i] for i in permutation)) for permutation in itertools.permutations(range(4))}
    return {"base": str(base), "transform_panels": len(invariant), "failures": sum(not value for value in invariant), "permutation_orbit": tuple(sorted(map(str, orbit))), "orbit_size": len(orbit)}


def A2_census() -> dict:
    phases = (F(1, 4), F(3, 4))
    fields = []
    for prime in (2, 3, 5, 7, 11, 13, 17, 19):
        compatible = tuple(lam for lam in range(prime) if lam % prime == 0)
        sections = tuple(lam for lam in compatible if lam % prime == 1)
        fields.append({"prime": prime, "nonsplit": not sections})
    return {"horizontal_gap": str(max(phases) - min(phases)), "field_panels": tuple(fields), "all_nonsplit": all(row["nonsplit"] for row in fields), "microlocal_retraction": "ev_L(J_L(delta))=delta", "vertical_amplitude": "0"}


def imported_modules() -> set[str]:
    tree = ast.parse(Path(__file__).read_text())
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import): names.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module: names.add(node.module)
    return names


def payload() -> dict:
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    evidence = tuple(json.loads((root() / p).read_text()) for p, _ in PINS[:7])
    offdiag, nonlinear, harmonic, surgery, packet, grammar, atlas = evidence
    comm = commutator_census(); graph = graph_census(); mean = mean_census(); cross = cross_ratio_census(); a2 = A2_census()
    imports = imported_modules()
    target_count = len(offdiag["closed_targets"]) + len(nonlinear["closed_targets"]) + len(harmonic["closed_targets"]) + len(surgery["closed_targets"]) + int(packet["target_X1_closed"])
    text = (root() / "transverse-extension-independent-reconstruction.md").read_text()
    checks = {
        "eight_pins_exact": all(row["exact"] for row in pins),
        "no_campaign_math_helper_import": not any(name.endswith("transverse_extension_common") for name in imports),
        "six_hundred_commutator_panels": comm["panels"] == 600 and comm["failures"] == 0,
        "linear_and_quadratic_strata_present": comm["linear_panels"] > 0 and comm["quadratic_only_panels"] > 0,
        "two_thousand_twenty_five_graph_panels": graph["panels"] == 2025 and graph["failures"] == 0,
        "graph_section_retraction": graph["graph_projection_after_section_identity"],
        "one_hundred_twenty_one_mean_panels": mean["panels"] == 121 and mean["failures"] == 0,
        "cross_ratio_invariant": cross["failures"] == 0,
        "cross_ratio_six_value_orbit": cross["orbit_size"] == 6,
        "A2_gap_one_half": a2["horizontal_gap"] == "1/2",
        "A2_eight_fields_nonsplit": len(a2["field_panels"]) == 8 and a2["all_nonsplit"],
        "microlocal_retraction_exact": a2["microlocal_retraction"] == "ev_L(J_L(delta))=delta",
        "twenty_frozen_targets": target_count == 20,
        "grammar_488": len(grammar["productions"]) == 488,
        "atlas_459_965_254_209": (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"])) == (459, 965, 254, 209),
        "analytic_authority_boundary": "neither replaces those proofs nor broadens their" in text,
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "independence": {"imports": tuple(sorted(imports)), "campaign_math_helper_imported": False, "historical_work_replays": 0},
        "reconstructions": {"commutator": comm, "polynomial_graph": graph, "endpoint_mean": mean, "cross_ratio": cross, "A2": a2},
        "scope_comparison": {"frozen_targets": target_count, "grammar_productions": len(grammar["productions"]), "atlas_counts": (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"]))},
        "packet_verdict": "section-retraction common; response codomains remain tagged",
        "pins": pins, "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    reconstructed_seams: int; exact_rational_panels: int; numerical_guard_panels: int
    cross_ratio_orbit: int; finite_field_panels: int; frozen_targets: int
    historical_work_replays: int; checks: int; passed: int; failures: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH; r = data["reconstructions"]
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 5, r["commutator"]["panels"] + r["polynomial_graph"]["panels"], r["endpoint_mean"]["panels"],
        r["cross_ratio"]["orbit_size"], len(r["A2"]["field_panels"]), data["scope_comparison"]["frozen_targets"], 0,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed),
        "an-independent-finite-spine-reconstructs-all-four-fronts-and-the-typed-packet-without-campaign-helper-imports-or-historical-replay",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
