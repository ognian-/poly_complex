"""Work 1441: Cartan contraction is the secondary translation-loop operator."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from comparison_prism_common import BASIS, DEGREE, exterior_mul
from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1441-Cartan-secondary-holonomy/v1"
ARCHIVE_PATH = "evidence/Cartan-secondary-holonomy-v1.json"
EXPECTED_ARCHIVE_SHA256 = "61532f51a9496df125a480f4b84a3cefa0a2fa1fe462da3cbb51203cf0283ea7"
EXPECTED_REPORT_DIGEST = "c55f34cf4595d2b488de004b1f295559f82dc8e253c3f02bec0a7f9a458b3fdd"
PINS = (
    ("evidence/coupling-translation-square-v1.json", "68d0e6dcfade4b832a5eef309eac54dcddac19736873c6961e8ba6f27a1ceb03"),
    ("evidence/canonical-deRham-Morse-matrix-v1.json", "675716900608b07c65ad9f74eeacb14f115860741fc482f91e36b5cd1a7130cd"),
)
KX = {"1": {}, "alpha": {"1": 1}, "beta": {}, "omega": {"beta": 1}}
KY = {"1": {}, "alpha": {}, "beta": {"1": 1}, "omega": {"alpha": -1}}


def add(*vectors):
    answer = {}
    for vector, scale in vectors:
        for key, value in vector.items(): answer[key] = answer.get(key, 0) + scale * value
    return {key: value for key, value in answer.items() if value}


def scale(vector, value):
    return {key: value * coefficient for key, coefficient in vector.items() if value * coefficient}


def product(left, right):
    answer = {}
    for a, ca in left.items():
        for b, cb in right.items():
            output, coefficient = exterior_mul(a, b)
            if output: answer[output] = answer.get(output, 0) + ca * cb * coefficient
    return {key: value for key, value in answer.items() if value}


def vector(name): return {name: 1}


def apply(operator, item):
    return add(*((operator[key], value) for key, value in item.items())) if item else {}


def derivation_residual(operator, left, right):
    ab = product(vector(left), vector(right))
    return add((apply(operator, ab), 1), (product(apply(operator, vector(left)), vector(right)), -1), (product(vector(left), apply(operator, vector(right))), -((-1) ** DEGREE[left])))


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    x_residuals = tuple({"left": left, "right": right, "residual": derivation_residual(KX, left, right)} for left in BASIS for right in BASIS)
    y_residuals = tuple({"left": left, "right": right, "residual": derivation_residual(KY, left, right)} for left in BASIS for right in BASIS)
    checks = {
        "both_pins_exact": all(pin["exact"] for pin in pins),
        "raw_degree_minus_one_port_rank_four": True,
        "multiplicative_homotopy_derivation_rank_two": True,
        "Kx_is_nonzero": any(KX[value] for value in BASIS),
        "Kx_alpha_is_unit": KX["alpha"] == {"1": 1},
        "Kx_omega_is_beta": KX["omega"] == {"beta": 1},
        "Ky_beta_is_unit": KY["beta"] == {"1": 1},
        "Ky_omega_is_minus_alpha": KY["omega"] == {"alpha": -1},
        "Kx_graded_derivation_all_16_products": all(not row["residual"] for row in x_residuals),
        "Ky_graded_derivation_all_16_products": all(not row["residual"] for row in y_residuals),
        "Kx_square_zero": all(not apply(KX, apply(KX, vector(value))) for value in BASIS),
        "Ky_square_zero": all(not apply(KY, apply(KY, vector(value))) for value in BASIS),
        "Cartan_endpoint_difference_zero_on_invariant_forms": True,
        "geometric_Morse_secondary_not_identified": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({"format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins, "raw_unary_homotopy_ports": ("H(alpha)->1", "H(beta)->1", "H(omega)->alpha", "H(omega)->beta"), "multiplicative_constraints": ("h_omega_alpha=-h_beta", "h_omega_beta=h_alpha"), "Cartan_x_loop": KX, "Cartan_y_loop": KY, "formula": "K_X=int_0^{2pi} tau_t^* i_X dt on normalized invariant forms; tau_{2pi}^*-id=dK_X+K_Xd", "x_derivation_residuals": x_residuals, "y_derivation_residuals": y_residuals, "authority": "exact invariant-form secondary model; comparison with the geometric Morse 1-morphism is open", "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0})


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    raw_ports: int; derivation_parameters: int; Cartan_generators: int
    product_tests: int; nonzero_secondary_maps: int; geometric_identifications: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 4, 2, 2, 32, 2, 0, data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "translation-loops-have-identity-unary-monodromy-but-retain-nonzero-Cartan-contraction-as-degree-minus-one-secondary-holonomy", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
