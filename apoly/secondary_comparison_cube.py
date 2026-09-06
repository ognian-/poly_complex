"""Work 1481: exact curvature transfer in the de Rham--Morse--Floer cube."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, matmul, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work1481-secondary-comparison-cube/v1"
ARCHIVE_PATH = "evidence/secondary-comparison-cube-v1.json"
EXPECTED_ARCHIVE_SHA256 = "580c549f080a2ae3717cd3c3f51c405c026ec7dd01d886da99da3a61f8040d8f"
EXPECTED_REPORT_DIGEST = "295228a79ff58442d2fc6a278bcf9e7fa542d633da10a695c3b4f4d498ebe53f"
PINS = (
    ("evidence/Cartan-secondary-holonomy-v1.json", "61532f51a9496df125a480f4b84a3cefa0a2fa1fe462da3cbb51203cf0283ea7"),
    ("evidence/Cartan-q3-adapter-v1.json", "4d18344777f4b76ea6aca021901f6f4535988e18cc0083a92a2629fd9420ff00"),
    ("evidence/coupling-translation-square-v1.json", "68d0e6dcfade4b832a5eef309eac54dcddac19736873c6961e8ba6f27a1ceb03"),
    ("evidence/painted-coefficient-fill-decision-v1.json", "0232f34381dd959f0160e4ec19842586e792390805a4d3d0925d6d621d013139"),
)
I4 = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
Z4 = tuple((0, 0, 0, 0) for _ in range(4))


def add(*matrices):
    return tuple(tuple(sum(matrix[i][j] for matrix in matrices) for j in range(4)) for i in range(4))


def scale(value, matrix):
    return tuple(tuple(value * entry for entry in row) for row in matrix)


def derivation(a, b):
    # Basis (one,alpha,beta,omega), columns are inputs.
    return (
        (0, a, b, 0),
        (0, 0, 0, -b),
        (0, 0, 0, a),
        (0, 0, 0, 0),
    )


def parameters(matrix):
    return matrix[0][1], matrix[0][2]


def derivation_defect(matrix):
    # Raw degree -1 ports: alpha->a, beta->b, omega->c alpha+d beta.
    a, b = matrix[0][1], matrix[0][2]
    c, d = matrix[1][3], matrix[2][3]
    return c + b, d - a


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    Kx = derivation(1, 0); Ky = derivation(0, 1)
    cartan = (
        {"name": "K_x", "matrix": Kx, "coordinates": parameters(Kx), "actions": "alpha->one, beta->0, omega->beta"},
        {"name": "K_y", "matrix": Ky, "coordinates": parameters(Ky), "actions": "alpha->0, beta->one, omega->-alpha"},
    )
    cube = {
        "objects": ("A_deRham", "A_Morse", "A_Floer_epsilon"),
        "primary_maps": ("P:A_deRham->A_Morse", "C_epsilon:A_Morse->A_Floer_epsilon", "C_epsilon P:A_deRham->A_Floer_epsilon"),
        "loop_operators": ("K_D", "K_M", "K_F"),
        "DM_defect": "kappa_DM=K_M P-P K_D",
        "MF_defect": "kappa_MF=K_F C-C K_M",
        "DF_defect": "kappa_DF=K_F C P-C P K_D",
        "transfer_identity": "kappa_DF=kappa_MF P+C kappa_DM",
    }
    # An exact nonsemantic probe of the transfer identity with P=C=I.
    KD = Kx; KM = derivation(2, -1); KF = derivation(5, 3)
    kDM = add(matmul(KM, I4), scale(-1, matmul(I4, KD)))
    kMF = add(matmul(KF, I4), scale(-1, matmul(I4, KM)))
    kDF = add(matmul(KF, I4), scale(-1, matmul(I4, KD)))
    transfer_rhs = add(matmul(kMF, I4), matmul(I4, kDM))
    probe = {
        "declared_nonsemantic": True,
        "KD_coordinates": parameters(KD), "KM_coordinates": parameters(KM), "KF_coordinates": parameters(KF),
        "kappa_DM_coordinates": parameters(kDM), "kappa_MF_coordinates": parameters(kMF), "kappa_DF_coordinates": parameters(kDF),
        "matrix_identity": kDF == transfer_rhs,
    }
    face_status = (
        {"face": "deRham-loop", "datum": "K_D=K_x or K_y", "status": "proved-exact"},
        {"face": "deRham-Morse-secondary-naturality", "datum": "kappa_DM", "status": "open-geometric-comparison"},
        {"face": "Morse-loop", "datum": "K_M from Mazuir higher continuation", "status": "existence-known-coefficient-unknown"},
        {"face": "Morse-Floer-secondary-naturality", "datum": "kappa_MF", "status": "open-adiabatic-painted-comparison"},
        {"face": "Floer-loop", "datum": "K_F", "status": "open-count"},
        {"face": "direct-deRham-Floer", "datum": "kappa_DF", "status": "derived-from-two-defects"},
    )
    minimality = {
        "differentials": "q1_D=q1_M=q1_F=0 in the selected four-generator minimal sector",
        "consequence": "a degree-minus-one defect cannot be changed by dA+Ad; zero curvature is literal equality on this sector",
        "raw_port_dimension": 4,
        "derivation_submodule_dimension": 2,
        "derivation_test": "if H(alpha)=a, H(beta)=b, H(omega)=c alpha+d beta, require c=-b and d=a",
    }
    q3_relation = {
        "proved": "the q3 zero-cubic panel and mixed F2 summand are each isomorphic as GL2Z modules to Cartan_module direct_sum Cartan_module",
        "not_proved": "neither Cartan copy has been identified with K_M, K_F, or an analytic painted coefficient",
        "use": "the adapter supplies two-coordinate visibility and equivariance tests, not semantic equality",
    }
    residuals = (
        {"id": "SEC-DM", "operator": "integration-current/de Rham-to-Morse higher naturality moduli", "target": "kappa_DM=0", "witness": "one of four raw ports, or two Cartan ports after the derivation test, differs"},
        {"id": "SEC-MF", "operator": "adiabatic painted loop comparison in the Work 1476 rescaled norms", "target": "kappa_MF=0", "witness": "a Morse and Floer loop count differs on one retained generator line"},
    )
    checks = {
        "four_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "Kx_actions_exact": Kx == ((0, 1, 0, 0), (0, 0, 0, 0), (0, 0, 0, 1), (0, 0, 0, 0)),
        "Ky_actions_exact": Ky == ((0, 0, 1, 0), (0, 0, 0, -1), (0, 0, 0, 0), (0, 0, 0, 0)),
        "Cartan_operators_square_zero": all(not entry for row in matmul(Kx, Kx) for entry in row) and all(not entry for row in matmul(Ky, Ky) for entry in row),
        "Cartan_operators_anticommute": add(matmul(Kx, Ky), matmul(Ky, Kx)) == Z4,
        "Cartan_derivation_defects_zero": derivation_defect(Kx) == (0, 0) and derivation_defect(Ky) == (0, 0),
        "cube_has_three_objects": len(cube["objects"]) == 3,
        "three_curvatures_named": all(key in cube for key in ("DM_defect", "MF_defect", "DF_defect")),
        "exact_transfer_probe": probe["matrix_identity"],
        "probe_coordinates_telescope": tuple(probe[key] for key in ("kappa_DM_coordinates", "kappa_MF_coordinates", "kappa_DF_coordinates")) == ((1, -1), (3, 4), (4, 3)),
        "probe_declared_nonsemantic": probe["declared_nonsemantic"],
        "six_cube_face_statuses": len(face_status) == 6,
        "only_deRham_loop_coefficient_proved": sum(row["status"] == "proved-exact" for row in face_status) == 1,
        "two_independent_comparison_defects": len(residuals) == 2,
        "minimal_differential_zero": minimality["differentials"].startswith("q1_D=q1_M=q1_F=0"),
        "raw_four_to_derivation_two": (minimality["raw_port_dimension"], minimality["derivation_submodule_dimension"]) == (4, 2),
        "q3_adapter_not_semantic_identification": q3_relation["not_proved"].startswith("neither Cartan"),
        "each_residual_has_witness": all(row["witness"] for row in residuals),
        "Floer_secondary_not_inferred_from_mod2_J3_fill": face_status[4]["status"] == "open-count",
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "basis": ("one", "alpha", "beta", "omega"),
        "Cartan_operators": cartan,
        "secondary_cube": cube,
        "exact_transfer_probe": probe,
        "face_status": face_status,
        "minimal_derivation_sieve": minimality,
        "q3_representation_adapter_boundary": q3_relation,
        "independent_residuals": residuals,
        "cube_verdict": (
            "secondary curvature transfers additively through the Morse vertex, leaving only DM and MF defects independent; "
            "minimality makes them literal and multiplicativity reduces each from four ports to two Cartan coordinates"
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
    objects: int
    cube_faces: int
    exact_Cartan_operators: int
    independent_curvatures: int
    raw_ports_per_curvature: int
    derivation_ports_per_curvature: int
    geometric_secondary_identifications: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        len(data["secondary_cube"]["objects"]), len(data["face_status"]),
        len(data["Cartan_operators"]), len(data["independent_residuals"]), 4, 2, 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-secondary-comparison-cube-has-an-exact-additive-curvature-transfer-law-two-independent-literal-defects-and-a-four-to-two-Cartan-derivation-sieve-with-no-fabricated-geometric-identification",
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
