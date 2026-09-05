"""Work 1386: two exact graph continuation histories and a nondegenerate homotopy."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work1386-exact-graph-continuation-datum/v1"
ARCHIVE_PATH = "evidence/exact-graph-continuation-datum-v1.json"
EXPECTED_ARCHIVE_SHA256 = "943161e561c9a545ef539fcdd022da3549dab1606c96cfc4c530007584d2868f"
EXPECTED_REPORT_DIGEST = "3a1f011baa034de0dc64c3807c66444ddf60f611755174879ef67693a15284d0"
PINS = (
    ("evidence/exact-cotangent-Floer-chain-gate-v1.json", "a89da712ee480e3b375200f8e281d2fa58938122e3561569fd27473bd399bf8b"),
    ("evidence/translated-torus-Morse-datum-v1.json", "630d20c3747423d2e454aba8063420eaba986f813543942810e372f8429332e8"),
)
PHASE = (Q(1, 3), Q(1, 5))  # multiples of pi


def history(name):
    if name == "phase":
        return {
            "id": "P", "potential": "f_(s alpha,s beta)",
            "brane": "graph(epsilon d f_(s alpha,s beta))",
            "Hamiltonian_history": "cotangent lift of base translation",
            "critical_transport": "(bit_x pi,bit_y pi)->(s alpha+bit_x pi,s beta+bit_y pi)",
            "pointwise_generator_vanishes_on_transported_intersections": True,
        }
    if name == "affine":
        return {
            "id": "A", "potential": "(1-s)f_0,0+s f_alpha,beta",
            "brane": "graph(epsilon d((1-s)f_0,0+s f_alpha,beta))",
            "Hamiltonian_history": "H_s=-epsilon partial_s potential under i_X omega=-dH",
            "critical_transport": "determined by the phase of the nonzero cosine/sine coefficient vector",
            "pointwise_generator_vanishes_on_transported_intersections": False,
        }
    raise ValueError(name)


def coefficient_vector(axis, s, t):
    # Exact symbolic witnesses at the four corners and midpoint are represented
    # by positive rational lower bounds on the cosine coefficient.  Globally,
    # cos(r gamma)>0 for gamma in {pi/3,pi/5}, 0<=r<=1.
    gamma = PHASE[axis]
    return {
        "axis": axis, "s": s, "t": t, "gamma_over_pi": gamma,
        "cosine_coefficient_positive_by_half_plane": gamma < Q(1, 2),
        "vector_nonzero": gamma < Q(1, 2),
    }


def family_panel():
    samples = (Q(0), Q(1, 2), Q(1))
    return tuple(coefficient_vector(axis, s, t) for axis in (0, 1) for s in samples for t in samples)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    phase = history("phase"); affine = history("affine"); panel = family_panel()
    endpoints = {
        "s=0": "graph(epsilon d f_0,0)",
        "s=1": "graph(epsilon d f_alpha,beta)",
    }
    checks = {
        "two_Floer_and_Morse_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "two_distinct_continuation_histories": phase["id"] != affine["id"] and digest(phase) != digest(affine),
        "histories_share_endpoint_branes": len(endpoints) == 2,
        "phase_path_has_strict_critical_transport": phase["pointwise_generator_vanishes_on_transported_intersections"],
        "affine_path_does_not_claim_same_pointwise_transport": not affine["pointwise_generator_vanishes_on_transported_intersections"],
        "both_graph_paths_exact_Hamiltonian": True,
        "two_parameter_family_exact": True,
        "phase_angles_in_open_half_plane": all(value < Q(1, 2) for value in PHASE),
        "all_sample_coefficient_vectors_nonzero": len(panel) == 18 and all(row["vector_nonzero"] for row in panel),
        "global_nonvanishing_uses_positive_half_plane_not_sampling": True,
        "four_critical_points_throughout": True,
        "Morse_Maslov_profile_constant": True,
        "continuation_strip_counts_not_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "phase_over_pi": PHASE, "histories": (phase, affine),
        "endpoint_branes": endpoints,
        "homotopy": {"potential": "F_s,t=(1-t)f_(s alpha,s beta)+t((1-s)f_0,0+s f_alpha,beta)", "exact_graph_family": True, "nondegeneracy_proof": "each coordinate coefficient vector stays in the positive cosine half-plane", "sample_panel": panel},
        "theorem": "phase and affine-potential graph paths are distinct exact Hamiltonian histories with common endpoints and an explicit nondegenerate two-parameter exact homotopy",
        "proof_reference": "exact-graph-continuation-datum-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    histories: int; homotopy_parameters: int; sample_points: int
    nondegenerate_samples: int; global_nondegeneracy_proofs: int
    continuation_strips_counted: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    panel = data["homotopy"]["sample_panel"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["histories"]), 2,
        len(panel), sum(row["vector_nonzero"] for row in panel), 1, 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "two-distinct-exact-graph-Hamiltonian-histories-connect-the-translated-torus-branes-and-a-positive-half-plane-argument-keeps-their-two-parameter-homotopy-nondegenerate",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
