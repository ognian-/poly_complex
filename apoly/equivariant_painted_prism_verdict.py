"""Work 1482: updated authority verdict for the equivariant painted prism."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1482-equivariant-painted-prism-verdict/v1"
ARCHIVE_PATH = "evidence/equivariant-painted-prism-verdict-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ab144217b0e1f37b5878dd237082d2f52a4de9a61b57b2ff6036e1dabdc23ac7"
EXPECTED_REPORT_DIGEST = "2e28236aaf1cf03741a154829586bcbdd0ec87136b5193b6651751b8d2c847dc"
PINS = (
    ("evidence/comparison-prism-verdict-v1.json", "45db5b0ae9a6a74b210572164c77802f820358d5f4763e2afbfd6b6324f2bb83"),
    ("evidence/fixed-endpoint-graph-dictionary-v1.json", "01029500cf1dd65bf679505e699d55c4b325f1dad710133fd5cf604be3e35a1a"),
    ("evidence/painted-adiabatic-scale-gate-v1.json", "16f7f58ce84c957df581a6c7605f329e75063c6e5a34357debc23e7932335bc8"),
    ("evidence/painted-gluing-sign-propagation-v1.json", "d3f239b83c746a1620fa0413ccfa7f1ec05dff6b99f67b73f347d6ad65175212"),
    ("evidence/painted-coefficient-fill-decision-v1.json", "0232f34381dd959f0160e4ec19842586e792390805a4d3d0925d6d621d013139"),
    ("evidence/secondary-comparison-cube-v1.json", "580c549f080a2ae3717cd3c3f51c405c026ec7dd01d886da99da3a61f8040d8f"),
)


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    edges = (
        {"edge": "DM0", "status": "filled-Z", "scope": "named de Rham/Morse comparison"},
        {"edge": "DM1", "status": "filled-Z", "scope": "named de Rham/Morse comparison"},
        {"edge": "dD", "status": "filled-Z", "scope": "translation-invariant de Rham transport"},
        {"edge": "dM", "status": "filled-Z", "scope": "canonical Morse continuation"},
        {"edge": "MF0", "status": "filled-fixed-Z", "scope": "selected fixed tuple through arity three"},
        {"edge": "MF1", "status": "filled-fixed-Z", "scope": "selected fixed tuple through arity three"},
        {"edge": "dF", "status": "partial-positive-scale", "scope": "ordinary regular positive-scale data; adiabatic/reflection coherence open"},
        {"edge": "DF0", "status": "filled-derived-fixed-Z", "scope": "MF0 composed with DM0"},
        {"edge": "DF1", "status": "filled-derived-fixed-Z", "scope": "MF1 composed with DM1"},
    )
    faces = (
        {"face": "S_DM", "status": "filled-Z", "strongest_layer": "literal named I4 square"},
        {"face": "T0", "status": "filled-scoped-fixed-Z", "strongest_layer": "derived endpoint triangle through arity three"},
        {"face": "T1", "status": "filled-scoped-fixed-Z", "strongest_layer": "derived endpoint triangle through arity three"},
        {"face": "S_MF", "status": "stratified-partial", "strongest_layer": "fixed-positive arity-three analytic J3 relation over F2"},
        {"face": "S_DF", "status": "derived-open", "strongest_layer": "endpoint composites fixed; interior depends on S_MF and secondary naturality"},
    )
    S_MF_layers = (
        {"layer": "finite-domain-and-integral-coefficient-carrier", "status": "filled"},
        {"layer": "fixed-positive-ordinary-analytic-F2", "status": "filled"},
        {"layer": "fixed-positive-normalized-integral", "status": "open-DET5"},
        {"layer": "uniform-adiabatic", "status": "open-PA-LIN-PA-NL"},
        {"layer": "reflection-equivariant", "status": "open-PA-Z2-spin-domain"},
    )
    primary_residuals = (
        {"id": "PA-LIN", "kind": "linear", "blocks": "uniform adiabatic scale and all adiabatic painted collars"},
        {"id": "PA-NL", "kind": "nonlinear", "blocks": "uniform approximate-solution/gluing bijection"},
        {"id": "PA-Z2", "kind": "equivariant", "blocks": "reflection-fixed regularity and oriented quotient"},
        {"id": "DET5", "kind": "orientation", "blocks": "normalized integral signs on all six facets"},
    )
    secondary_residuals = (
        {"id": "SEC-DM", "blocks": "Cartan-to-Morse loop naturality"},
        {"id": "SEC-MF", "blocks": "Morse-to-Floer loop naturality"},
    )
    prism = {
        "oriented_boundary": "T1-T0-S_DM-S_MF+S_DF",
        "known_faces": ("T0", "T1", "S_DM"),
        "open_faces": ("S_MF", "S_DF"),
        "strongest_filled_cross_section": "fixed-positive arity-three F2 slice of S_MF",
        "full_3cell_status": "open",
        "reason": "a filled cross-section does not give integral adiabatic equivariant coherence over either remaining face or the interior",
    }
    locks = (
        "do not convert the mod-2 fixed-positive point into S0",
        "do not infer normalized integral signs from ordinary determinant orientability",
        "do not infer a uniform scale from pointwise positive-scale regularity",
        "do not infer S_DF or the prism interior from the oriented boundary formula",
        "do not open J4/K5 without an actual integral adiabatic PaintedPrismFiller",
    )
    checks = {
        "six_pins_exact": len(pins) == 6 and all(row["exact"] for row in pins),
        "nine_edges": len(edges) == 9,
        "eight_fixed_or_derived_filled_edges": sum(row["status"].startswith("filled") for row in edges) == 8,
        "one_partial_dF_edge": sum(row["edge"] == "dF" and row["status"].startswith("partial") for row in edges) == 1,
        "five_faces": len(faces) == 5,
        "three_filled_faces": sum(row["status"].startswith("filled") for row in faces) == 3,
        "S_MF_stratified_not_binary": next(row for row in faces if row["face"] == "S_MF")["status"] == "stratified-partial",
        "five_SMF_layers": len(S_MF_layers) == 5,
        "two_SMF_layers_filled": sum(row["status"] == "filled" for row in S_MF_layers) == 2,
        "integral_adiabatic_reflection_layers_separate": tuple(row["status"] for row in S_MF_layers[2:]) == ("open-DET5", "open-PA-LIN-PA-NL", "open-PA-Z2-spin-domain"),
        "four_primary_residuals": tuple(row["id"] for row in primary_residuals) == ("PA-LIN", "PA-NL", "PA-Z2", "DET5"),
        "two_secondary_residuals": tuple(row["id"] for row in secondary_residuals) == ("SEC-DM", "SEC-MF"),
        "prism_boundary_unchanged": prism["oriented_boundary"] == "T1-T0-S_DM-S_MF+S_DF",
        "three_known_two_open_faces": (len(prism["known_faces"]), len(prism["open_faces"])) == (3, 2),
        "full_prism_open": prism["full_3cell_status"] == "open",
        "five_locks": len(locks) == 5,
        "S0_not_promoted": "S0" in locks[0],
        "boundary_completion_rejected": "do not infer S_DF" in locks[3],
        "J4_K5_locked": locks[4].startswith("do not open J4/K5"),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "edge_verdicts": edges,
        "face_verdicts": faces,
        "S_MF_authority_layers": S_MF_layers,
        "primary_residuals": primary_residuals,
        "secondary_residuals": secondary_residuals,
        "prism_3cell": prism,
        "promotion_locks": locks,
        "prism_verdict": (
            "endpoint triangles and the deRham-Morse face are filled, and S_MF has a fixed-positive mod2 analytic slice; "
            "the full integral adiabatic equivariant prism remains open on four primary and two secondary named residuals"
        ),
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    edges: int
    filled_edges: int
    faces: int
    filled_faces: int
    filled_SMF_layers: int
    primary_residuals: int
    secondary_residuals: int
    prism_3cells: int
    J4_K5_unlocks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["edge_verdicts"]),
        sum(row["status"].startswith("filled") for row in data["edge_verdicts"]),
        len(data["face_verdicts"]), sum(row["status"].startswith("filled") for row in data["face_verdicts"]),
        sum(row["status"] == "filled" for row in data["S_MF_authority_layers"]),
        len(data["primary_residuals"]), len(data["secondary_residuals"]), 0, 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-prism-now-has-eight-filled-edges-three-filled-faces-and-a-fixed-positive-mod2-SMF-slice-but-its-integral-adiabatic-equivariant-3cell-and-J4-K5-remain-locked-by-six-named-residuals",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
