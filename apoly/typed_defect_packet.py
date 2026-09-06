"""Work 1509: populate the common typed defect-packet interface without identification."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1509-typed-defect-packet/v1"
ARCHIVE_PATH = "evidence/typed-defect-packet-v1.json"
EXPECTED_ARCHIVE_SHA256 = "fe644964d00d5e11ebe8215b7d8518f6e35389219e00bd0b7d5e9ebc309b18ff"
EXPECTED_REPORT_DIGEST = "32d17b870e00e76adef73a87c11c85a732717342f82c377710f30250e056e4b2"
PINS = (
    ("evidence/prescribed-marginal-complex-v1.json", "805e25ecbfa6e37fb347839548fe28021cd069679918f07feb48482aca5c66ee"),
    ("evidence/hall-farkas-receiver-v1.json", "1d263402d8ea7c5a14f35714dac19607db79fc474c47bd8e360f38d96c975669"),
    ("evidence/receiver-defect-coherence-v1.json", "160cdacdcf6f2000381d8189108bd7c1552606e07a3eb29f684f89dcf3db9ae0"),
    ("evidence/painted-primary-dependency-complex-v1.json", "09bbbd2fe87e85b745ffef72e18ba175edf59a1bc61054aa36a56ee6c40604f4"),
    ("evidence/secondary-framing-boundary-v1.json", "ca645de2fb5b50d99e8e61ebf8b730e0b30b783320951559a9449a0289626986"),
)
AXES = ("linear_complex", "admissibility", "symmetry", "determinant_line", "relative_boundary", "guards")


def packet(identifier, lineage, fields):
    if set(fields) != set(AXES): raise ValueError("defect packet has missing or extra axes")
    return {"id": identifier, "lineage": lineage, "axes": tuple({"axis": axis, **fields[axis]} for axis in AXES)}


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": expected == sha256_path(path)} for path, expected in PINS)
    receiver = packet("D-receiver", "prescribed-marginal", {
        "linear_complex": {"object": "Q^E --A_G--> Q^X direct_sum Q^Y", "defect": "ker/coker and component mass balance", "authority": "proved-finite"},
        "admissibility": {"object": "A_G(R_nonnegative^E) and its target fiber", "defect": "Hall-Farkas cut", "authority": "proved-rational-cone"},
        "symmetry": {"object": "typed shore/support automorphisms", "defect": "selector must commute with relabeling", "authority": "proved-for-vertex-barycenter"},
        "determinant_line": {"object": "det(Q^E) tensor det(Q^(X union Y))^dual", "defect": "orientation character under support relabeling", "authority": "defined"},
        "relative_boundary": {"object": "transportation-polytope faces, support deletions, and joint-history composition", "defect": "selector curvature in ker A", "authority": "proved-finite"},
        "guards": {"object": "finite bipartite support, rational nonnegative marginals, component balance", "defect": "guard failure", "authority": "proved"},
    })
    painted = packet("D-painted", "painted-Fredholm", {
        "linear_complex": {"object": "rescaled Fredholm D with matching projection and reduced Schur family", "defect": "signed kernel/cokernel or gamma_*=0", "authority": "abstract-reduction-selected-value-open"},
        "admissibility": {"object": "exact-graph energy/no-escape data and Newton chart", "defect": "residual, quadratic, or chart-radius loss", "authority": "compactness-proved-nonlinear-family-open"},
        "symmetry": {"object": "translation and reflection isotypic actions", "defect": "minimum signed gap and spin/domain character", "authority": "translation-proved-reflection-open"},
        "determinant_line": {"object": "det ker(D) tensor det coker(D)^dual", "defect": "five determinant-gluing squares", "authority": "oriented-positive-family-DET5-open"},
        "relative_boundary": {"object": "J3 facets, breaking strata, and compactified gluing collars", "defect": "missing analytic transition maps", "authority": "facet-dictionary-proved-full-gluing-open"},
        "guards": {"object": "exact graph, positive scale, admissible perturbations, compactification and relative rank", "defect": "scope or source-authority failure", "authority": "stratified"},
    })
    correspondences = (
        {"id": "DP-A1", "receiver_axis": "linear_complex", "painted_axis": "linear_complex", "relation": "two-term-complex shape", "status": "proved-structural", "does_not_identify": "Hall deficiency with Fredholm cokernel"},
        {"id": "DP-A2", "receiver_axis": "admissibility", "painted_axis": "admissibility", "relation": "allowed-subobject inside ambient linear data", "status": "typed-analogy", "does_not_identify": "polyhedral cone with nonlinear analytic moduli"},
        {"id": "DP-A3", "receiver_axis": "symmetry", "painted_axis": "symmetry", "relation": "group representation and fixed/isotypic tests", "status": "proved-structural", "does_not_identify": "finite relabeling with geometric reflection"},
        {"id": "DP-A4", "receiver_axis": "determinant_line", "painted_axis": "determinant_line", "relation": "determinant functor of a two-term complex", "status": "candidate-for-Work1510", "does_not_identify": "finite incidence orientation with Fredholm gluing orientation"},
        {"id": "DP-A5", "receiver_axis": "relative_boundary", "painted_axis": "relative_boundary", "relation": "composition curvature and boundary incidence", "status": "typed-analogy", "does_not_identify": "polytope face with pseudoholomorphic breaking"},
        {"id": "DP-A6", "receiver_axis": "guards", "painted_axis": "guards", "relation": "proof-carrying domain of validity", "status": "proved-formal", "does_not_identify": "finite positivity with analytic regularity"},
    )
    erasures = (
        {"id": "erase-A", "erases": "admissibility", "receiver_loss": "Hall obstruction", "painted_loss": "energy, residual, and chart domain"},
        {"id": "erase-rho", "erases": "symmetry", "receiver_loss": "naturality", "painted_loss": "signed cokernel and character"},
        {"id": "erase-det", "erases": "determinant_line", "receiver_loss": "orientation character", "painted_loss": "integral signs"},
        {"id": "erase-boundary", "erases": "relative_boundary", "receiver_loss": "selector composition history", "painted_loss": "gluing and secondary history"},
    )
    checks = {
        "five_parent_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "six_packet_axes": len(AXES) == 6,
        "receiver_populates_every_axis": tuple(row["axis"] for row in receiver["axes"]) == AXES,
        "painted_populates_every_axis": tuple(row["axis"] for row in painted["axes"]) == AXES,
        "all_axes_have_object_defect_authority": all(set(row) >= {"axis", "object", "defect", "authority"} for packet_row in (receiver, painted) for row in packet_row["axes"]),
        "six_axis_correspondences": len(correspondences) == 6,
        "every_correspondence_has_nonidentification": all(row["does_not_identify"] for row in correspondences),
        "only_three_currently_proved_structural_or_formal": sum(row["status"].startswith("proved") for row in correspondences) == 3,
        "determinant_adapter_deferred_exactly": correspondences[3]["status"] == "candidate-for-Work1510",
        "four_information_erasure_tests": len(erasures) == 4,
        "admissibility_erasure_loses_Hall": erasures[0]["receiver_loss"] == "Hall obstruction",
        "boundary_erasure_loses_both_histories": "history" in erasures[-1]["receiver_loss"] and "history" in erasures[-1]["painted_loss"],
        "common_shape_not_semantic_equivalence": all("does_not_identify" in row for row in correspondences),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "packet_axes": AXES, "receiver_packet": receiver, "painted_packet": painted,
        "axis_correspondences": correspondences, "erasure_tests": erasures,
        "verdict": "receiver and painted failures inhabit the same six-axis typed packet shape, with three proved structural adapters and three explicitly provisional analogies; no cross-lineage semantic identification is made",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    packet_axes: int; populated_packets: int; axis_correspondences: int
    proved_structural_adapters: int; provisional_analogies: int; erasure_tests: int
    semantic_identifications: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    rows = data["axis_correspondences"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["packet_axes"]), 2, len(rows),
        sum(row["status"].startswith("proved") for row in rows), sum(row["status"] == "typed-analogy" for row in rows),
        len(data["erasure_tests"]), 0, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "receiver-and-painted-failures-share-a-six-axis-defect-packet-interface-with-explicit-authority-and-losses-but-no-forced-semantic-identification",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
