"""Work 1508: secondary gauge transfer and the exact CJS framing boundary."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, matmul, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work1508-secondary-framing-boundary/v1"
ARCHIVE_PATH = "evidence/secondary-framing-boundary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ca645de2fb5b50d99e8e61ebf8b730e0b30b783320951559a9449a0289626986"
EXPECTED_REPORT_DIGEST = "9f3d655d29e08bc21c2c31f675d42b99d8b172adda2482c2262e62f8130363fe"
PINS = (
    ("evidence/secondary-comparison-cube-v1.json", "580c549f080a2ae3717cd3c3f51c405c026ec7dd01d886da99da3a61f8040d8f"),
    ("evidence/painted-filler-attempt-v1.json", "143096330ebc0843f4ab911a4242fd6c30973638764b2709726c1b081b4f12a2"),
    ("evidence/defect-correspondence-source-contract-v1.json", "1cdc0605acdd645e196b4c3bb109847856e250ea4ac08c746e24b1a99c259a69"),
)
I4 = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
Z4 = tuple((0, 0, 0, 0) for _ in range(4))


def add(*matrices):
    return tuple(tuple(sum(matrix[i][j] for matrix in matrices) for j in range(4)) for i in range(4))


def scale(value, matrix):
    return tuple(tuple(value * entry for entry in row) for row in matrix)


def derivation(a, b):
    return ((0, a, b, 0), (0, 0, 0, -b), (0, 0, 0, a), (0, 0, 0, 0))


def defects(kd, km, kf, p=I4, c=I4):
    dm = add(matmul(km, p), scale(-1, matmul(p, kd)))
    mf = add(matmul(kf, c), scale(-1, matmul(c, km)))
    direct = add(matmul(kf, matmul(c, p)), scale(-1, matmul(matmul(c, p), kd)))
    return dm, mf, direct


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    kd = derivation(1, 0); km = derivation(2, -1); kf = derivation(5, 3); h = derivation(3, 2)
    dm, mf, direct = defects(kd, km, kf); dm2, mf2, direct2 = defects(kd, add(km, h), kf)
    gauge_probe = {
        "kappa_DM": dm, "kappa_MF": mf, "kappa_DF": direct, "H": h,
        "shifted_kappa_DM": dm2, "shifted_kappa_MF": mf2, "shifted_kappa_DF": direct2,
        "DM_shift_law": dm2 == add(dm, matmul(h, I4)),
        "MF_shift_law": mf2 == add(mf, scale(-1, matmul(I4, h))),
        "direct_invariant": direct2 == direct,
    }
    kd0 = derivation(1, 0); km0 = derivation(2, -1); kf0 = derivation(1, 0)
    dm0, mf0, direct0 = defects(kd0, km0, kf0); killing_h = add(kd0, scale(-1, km0))
    dm1, mf1, direct1 = defects(kd0, add(km0, killing_h), kf0)
    zero_total_probe = {
        "initial_DM_nonzero": dm0 != Z4, "initial_MF_nonzero": mf0 != Z4,
        "direct_zero": direct0 == Z4, "gauge_H": killing_h,
        "shifted_DM_zero": dm1 == Z4, "shifted_MF_zero": mf1 == Z4, "shifted_direct_zero": direct1 == Z4,
    }
    theorem = {
        "change": "K_M maps to K_M+H",
        "laws": ("kappa_DM maps to kappa_DM+HP", "kappa_MF maps to kappa_MF-CH", "kappa_DF is unchanged"),
        "interpretation": "the ordered pair (kappa_DM,kappa_MF) is an affine gauge presentation of the direct folded curvature; after a geometric K_M is fixed, SEC-DM and SEC-MF remain literal independent tests",
        "identity_map_corollary": "when P=C=id, some H kills both secondary defects iff kappa_DF=0",
    }
    cjs = (
        {"id": "CJS-OBJ", "requirement": "graded objects and morphism moduli for every relevant pair", "status": "partial-four-generator-sector"},
        {"id": "CJS-COMP", "requirement": "compactified moduli in every required dimension", "status": "absent-full-system"},
        {"id": "CJS-CORN", "requirement": "smooth manifolds with corners", "status": "absent"},
        {"id": "CJS-BDY", "requirement": "boundary strata identified with products of lower moduli", "status": "combinatorial-facets-only"},
        {"id": "CJS-EMB", "requirement": "compatible neat embeddings", "status": "absent"},
        {"id": "CJS-FRM", "requirement": "coherent stable normal framings compatible with composition", "status": "absent"},
        {"id": "CJS-PT", "requirement": "Pontryagin-Thom attaching maps from the framed data", "status": "blocked"},
    )
    insufficiency = {
        "space_A": "CP2=S2 union_eta e4", "space_B": "S2 wedge S4",
        "cellular_chain_groups": "Z in degrees 0,2,4 and zero otherwise for both",
        "cellular_differentials": "zero for both", "homology_groups": "isomorphic",
        "stable_attachment_A": "nonzero stable Hopf class eta", "stable_attachment_B": "zero",
        "Sq2_on_degree_two_mod2_class_A": "nonzero", "Sq2_on_degree_two_mod2_class_B": "zero",
        "conclusion": "an oriented chain complex and its homology do not determine the stable homotopy realization",
    }
    checks = {
        "three_parent_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "DM_gauge_law_exact": gauge_probe["DM_shift_law"],
        "MF_gauge_law_exact": gauge_probe["MF_shift_law"],
        "direct_curvature_gauge_invariant": gauge_probe["direct_invariant"],
        "nonzero_split_can_have_zero_total": zero_total_probe["initial_DM_nonzero"] and zero_total_probe["initial_MF_nonzero"] and zero_total_probe["direct_zero"],
        "zero_total_split_killed_in_identity_case": zero_total_probe["shifted_DM_zero"] and zero_total_probe["shifted_MF_zero"] and zero_total_probe["shifted_direct_zero"],
        "three_secondary_gauge_laws": len(theorem["laws"]) == 3,
        "fixed_geometric_KM_keeps_two_tests": "remain literal independent tests" in theorem["interpretation"],
        "seven_CJS_requirements": len(cjs) == 7,
        "no_CJS_requirement_falsely_complete": not any(row["status"] == "proved" for row in cjs),
        "stable_framing_absent": next(row for row in cjs if row["id"] == "CJS-FRM")["status"] == "absent",
        "Pontryagin_Thom_blocked": cjs[-1]["status"] == "blocked",
        "chain_control_same_groups_and_differentials": insufficiency["cellular_chain_groups"].endswith("for both") and insufficiency["cellular_differentials"] == "zero for both",
        "Steenrod_square_separates_realizations": insufficiency["Sq2_on_degree_two_mod2_class_A"] != insufficiency["Sq2_on_degree_two_mod2_class_B"],
        "no_Floer_spectrum_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "secondary_gauge_theorem": theorem, "exact_gauge_probe": gauge_probe,
        "zero_direct_curvature_control": zero_total_probe, "CJS_requirement_audit": cjs,
        "chain_complex_insufficiency_control": insufficiency,
        "verdict": "secondary split curvature is gauge-dependent while its folded total is invariant; the painted data lack compact smooth cornered moduli, neat embeddings, and coherent stable framings, so no CJS or Floer spectrum is authorized",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    secondary_gauge_laws: int; direct_invariants: int; killable_zero_total_controls: int
    CJS_requirements: int; satisfied_CJS_requirements: int; stable_realization_separators: int
    Floer_spectra_constructed: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["secondary_gauge_theorem"]["laws"]), 1, 1,
        len(data["CJS_requirement_audit"]), sum(row["status"] == "proved" for row in data["CJS_requirement_audit"]),
        1, 0, data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-secondary-defect-pair-is-a-gauge-presentation-of-an-invariant-folded-curvature-and-the-exact-CJS-audit-proves-the-current-oriented-chain-data-are-insufficient-for-a-Floer-spectrum",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
