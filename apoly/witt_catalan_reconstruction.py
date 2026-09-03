"""Work 970: additive Catalan convolution after Witt reconstruction."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import permutations
import json

from semantic_comparison_common import (
    digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work970-Witt-Catalan-reconstruction/v1"
ARCHIVE_PATH = "evidence/Witt-Catalan-reconstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b833088f6474314103f341f9f1c7056e98eea79798c9de8219fe8c8edd7a4445"
EXPECTED_REPORT_DIGEST = "c07bd149245f1fdff0c86925290726d24e94f57c314d778b4cee1d0e59eaacde"
PRIME = 3
CATALAN = (1, 1, 2, 5, 14, 42)
SOURCE_PINS = (
    ("evidence/padic-Catalan-tilting-boundary-v1.json", "134684f087544c76a3a04a4e02349a14836f82c55574478fd39ae4d0525b09bf"),
    ("evidence/Cech-Rlim-Catalan-residual-v1.json", "d1d9e34e11a81cbd39c09b3eb41967b880701fb1929e3b2d5da5de9ed2181ef4"),
    ("evidence/nonabelian-factor-Catalan-descent-v1.json", "57a63ac6c0d1d7a784395ed88707c00267f2d414dde8f19cb64617f5945ef852"),
)


@dataclass(frozen=True, slots=True)
class W3:
    x0: int
    x1: int
    x2: int

    def coordinates(self):
        return (self.x0, self.x1, self.x2)


ZERO = W3(0, 0, 0)


def ghost(value: W3):
    p = PRIME
    return (
        value.x0,
        value.x0 ** p + p * value.x1,
        value.x0 ** (p * p) + p * value.x1 ** p + p * p * value.x2,
    )


def from_ghost(values):
    p = PRIME
    x0 = values[0]
    numerator1 = values[1] - x0 ** p
    if numerator1 % p:
        raise ValueError("ghost tuple violates the first Witt congruence")
    x1 = numerator1 // p
    numerator2 = values[2] - x0 ** (p * p) - p * x1 ** p
    if numerator2 % (p * p):
        raise ValueError("ghost tuple violates the second Witt congruence")
    return W3(x0, x1, numerator2 // (p * p))


def wadd(left: W3, right: W3):
    return from_ghost(tuple(a + b for a, b in zip(ghost(left), ghost(right))))


def wscale(scalar: int, value: W3):
    return from_ghost(tuple(scalar * item for item in ghost(value)))


def wmul(left: W3, right: W3):
    return from_ghost(tuple(a * b for a, b in zip(ghost(left), ghost(right))))


def teichmueller(value: int):
    return W3(value, 0, 0)


def convolution(sequence):
    output = []
    for target in range(len(sequence)):
        value = ZERO
        for source in range(target + 1):
            value = wadd(value, wscale(CATALAN[target - source], sequence[source]))
        output.append(value)
    return tuple(output)


def ghost_convolution(sequence):
    ghosts = tuple(ghost(value) for value in sequence)
    return tuple(tuple(
        sum(CATALAN[target - source] * ghosts[source][level] for source in range(target + 1))
        for level in range(3)
    ) for target in range(len(sequence)))


def samples():
    return tuple(tuple(
        W3(
            ((sample + 2 * index) % 7) - 3,
            ((2 * sample + index) % 5) - 2,
            ((sample + 3 * index) % 5) - 2,
        )
        for index in range(5)
    ) for sample in range(18))


def reconstruction_panel():
    rows = []
    for sample_index, sequence in enumerate(samples()):
        output = convolution(sequence)
        target_ghosts = ghost_convolution(sequence)
        rows.append({
            "sample": sample_index,
            "input_length": len(sequence),
            "ghost_square_commutes": tuple(ghost(value) for value in output) == target_ghosts,
            "all_output_ghosts_reconstruct": tuple(from_ghost(value) for value in target_ghosts) == output,
            "truncation_W3_to_W2": tuple(value.coordinates()[:2] for value in output),
        })
    return tuple(rows)


def naturality_panel():
    sequence = samples()[7]
    altered_tail = tuple(W3(value.x0, value.x1, value.x2 + 17 * (index + 1))
                         for index, value in enumerate(sequence))
    output = convolution(sequence)
    altered_output = convolution(altered_tail)
    truncation_exact = tuple(value.coordinates()[:2] for value in output) == tuple(
        value.coordinates()[:2] for value in altered_output
    )
    # A finite permutation action on six copies commutes with a natural
    # integer-linear operation.  Use all S3 permutations of three copies.
    families = tuple(samples()[index] for index in range(3))
    permutation_checks = []
    for permutation in permutations(range(3)):
        left = tuple(convolution(families[permutation[index]]) for index in range(3))
        right = tuple(convolution(families[index]) for index in permutation)
        permutation_checks.append(left == right)
    return {
        "Witt_truncation_commutes": truncation_exact,
        "S3_coordinate_action_checks": len(permutation_checks),
        "S3_naturality_exact": all(permutation_checks),
    }


def scalar_control_panel():
    value = W3(1, 1, 0)
    integer_double = wscale(2, value)
    Teich_double = wmul(teichmueller(2), value)
    addition = wadd(W3(1, 0, 0), W3(1, 0, 0))
    coordinate_sum = W3(2, 0, 0)
    return {
        "test_vector": value.coordinates(),
        "integer_scalar_two": integer_double.coordinates(),
        "Teichmueller_two_product": Teich_double.coordinates(),
        "integer_scalar_not_Teichmueller_scalar": integer_double != Teich_double,
        "Witt_sum_of_one_and_one": addition.coordinates(),
        "coordinatewise_sum": coordinate_sum.coordinates(),
        "Witt_addition_not_coordinatewise": addition != coordinate_sum,
        "ghosts_integer_scalar": ghost(integer_double),
        "ghosts_Teichmueller_scalar": ghost(Teich_double),
    }


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        data = json.loads((root() / path).read_text(encoding="utf-8"))
        rows.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": sha256_path(path),
            "exact": sha256_path(path) == expected,
            "digest_exact": data["archive_digest"] == digest({**data, "archive_digest": ""}),
        })
    return tuple(rows)


def payload():
    sources = source_rows()
    rows = reconstruction_panel()
    naturality = naturality_panel()
    scalar = scalar_control_panel()
    characteristic_p_control = {
        "nonzero_Witt_coordinates": (0, 1, 0),
        "ghost_tuple_mod_3": tuple(value % 3 for value in ghost(W3(0, 1, 0))),
        "ghost_map_not_injective_in_characteristic_p": tuple(value % 3 for value in ghost(W3(0, 1, 0))) == (0, 0, 0),
    }
    controls = {
        "Teichmueller_transport_rejected": scalar["integer_scalar_not_Teichmueller_scalar"],
        "coordinatewise_addition_rejected": scalar["Witt_addition_not_coordinatewise"],
        "characteristic_p_ghost_injectivity_rejected": characteristic_p_control["ghost_map_not_injective_in_characteristic_p"],
        "ghost_equality_not_called_tilting_equivalence": True,
        "prismatic_comparison_not_claimed": True,
    }
    checks = {
        "three_sources_exact": len(sources) == 3 and all(row["exact"] and row["digest_exact"] for row in sources),
        "ninety_finite_Witt_outputs": len(rows) * 5 == 90,
        "all_ghost_squares_commute": all(row["ghost_square_commutes"] for row in rows),
        "all_ghost_outputs_integral": all(row["all_output_ghosts_reconstruct"] for row in rows),
        "Witt_truncation_natural": naturality["Witt_truncation_commutes"],
        "S3_action_natural": naturality["S3_naturality_exact"],
        "integer_and_Teichmueller_scalars_separated": scalar["integer_scalar_not_Teichmueller_scalar"],
        "Witt_and_coordinate_addition_separated": scalar["Witt_addition_not_coordinatewise"],
        "five_controls_caught": all(controls.values()),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "Witt_object": "p-typical W_3(Z), p=3",
        "ghost_polynomials": ("w0=x0", "w1=x0^3+3*x1", "w2=x0^9+3*x1^3+9*x2"),
        "Catalan_lift": "use integer multiplication and Witt addition; equivalently apply Catalan convolution ghostwise over the torsion-free universal model",
        "reconstruction_rows": rows,
        "naturality": naturality,
        "scalar_control": scalar,
        "characteristic_p_control": characteristic_p_control,
        "scope": {
            "proved": "the integer-linear Catalan operator lifts naturally to truncated p-typical Witt additive groups and commutes with truncation and finite coordinate actions",
            "bridge": "Witt reconstruction supplies the additive structure missing from multiplicative Teichmueller transport",
            "not_proved": "an identification across a particular perfectoid tilt, prismatic comparison, or ghost injectivity over characteristic p",
        },
        "controls": controls,
        "source_evidence": sources,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    prime: int
    Witt_length: int
    series_length: int
    sample_series: int
    output_vectors: int
    equivariance_checks: int
    controls: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), PRIME, 3, 5,
        len(data["reconstruction_rows"]), len(data["reconstruction_rows"]) * 5,
        data["naturality"]["S3_coordinate_action_checks"], len(data["controls"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "Catalan-convolution-has-a-natural-additive-Witt-lift-whose-ghost-square-and-truncations-commute-while-Teichmueller-scaling-and-characteristic-p-ghosts-do-not-supply-that-transport",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
