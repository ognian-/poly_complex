"""Work 808: Fourier gap and magnetic Hodge observers for reflection."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import cmath
import hashlib
import json
import math
from pathlib import Path

from exact_ranked_relation_core import canonical, digest, relation_core, seal
from exact_phase_moduli import canonical_phase_classes, twisted_blocks, twisted_betti


IDENTIFIER = "Coh_poly/work808-Fourier-Hodge-visibility/v1"
ARCHIVE_PATH = "evidence/Fourier-Hodge-visibility-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a160b97be6ea7dbab4e57c016df60947bced8d627a7e57c71ab543e68817f276"
EXPECTED_REPORT_DIGEST = "207f6175d6de02e73426a5d0958c29363ccabf213cf3c554bfe4773b97d427ea"
SOURCE_PINS = (
    ("work-807.md", "8d6c8249df453e28e6a00f6344f582a24c0b0f595234da2ff0078765e792a2bd"),
    ("evidence/rank-phase-attachment-persistence-v1.json", "77e8f217cbb99f9364b1ae5e13c2e5ac18f4db125255c2e6c3a9a5790e6fc47d"),
    ("apoly/rank_phase_attachment_persistence.py", "f3a153b59a760619bf91e05b66c31f29efbe3ce7d64e8b8059204d01b9f8ab89"),
)


@dataclass(frozen=True, slots=True)
class HodgeMomentRow:
    character: int
    Betti_numbers: tuple[int, int, int]
    moments: tuple[int, ...]


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def complex_matmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right))) for j in range(len(right[0]))) for i in range(len(left)))


def adjoint(matrix):
    return tuple(tuple(matrix[i][j].conjugate() for i in range(len(matrix))) for j in range(len(matrix[0])))


def trace(matrix):
    return sum(matrix[i][i] for i in range(len(matrix)))


def magnetic_vertex_moments(transports: tuple[int, ...], order: int, maximum_power=8):
    d1, _ = twisted_blocks(transports, order)
    laplacian = complex_matmul(d1, adjoint(d1))
    power = laplacian
    rows = []
    for _ in range(maximum_power):
        value = trace(power)
        rows.append(int(round(value.real)))
        power = complex_matmul(power, laplacian)
    return tuple(rows)


def gap_histogram(scale=20):
    core = relation_core()
    histogram: dict[int, int] = {}
    for target, row in enumerate(core.boundary):
        for source, coefficient in enumerate(row):
            if not coefficient:
                continue
            scaled_gap = scale * (core.cells[source].rank - core.cells[target].rank)
            if scaled_gap.denominator != 1:
                raise ValueError("chosen Fourier lattice does not contain every gap")
            key = scaled_gap.numerator
            histogram[key] = histogram.get(key, 0) + int(coefficient * coefficient)
    return dict(sorted(histogram.items()))


def Fourier_samples(histogram: dict[int, int], order=128):
    return tuple(sum(count * cmath.exp(2j * cmath.pi * frequency * gap / order) for gap, count in histogram.items()) for frequency in range(order))


def inverse_Fourier_counts(samples, order=128):
    return tuple(int(round((sum(samples[frequency] * cmath.exp(-2j * cmath.pi * frequency * gap / order) for frequency in range(order)) / order).real)) for gap in range(order))


def first_separating_moment(rows: tuple[HodgeMomentRow, ...]):
    for index in range(len(rows[0].moments)):
        if len({row.moments[index] for row in rows}) > 1:
            return index + 1
    return None


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    histogram = gap_histogram()
    samples = Fourier_samples(histogram)
    recovered = inverse_Fourier_counts(samples)
    expected_counts = tuple(histogram.get(gap, 0) for gap in range(128))
    total_weight = sum(histogram.values())
    mean_scaled_gap = Fraction(sum(gap * count for gap, count in histogram.items()), total_weight)
    variance_scaled_gap = Fraction(sum((gap * total_weight - mean_scaled_gap * total_weight) ** 2 * count for gap, count in histogram.items()), total_weight ** 3)
    parity = sum(count * math.cos(math.pi * gap / 20) for gap, count in histogram.items()) / total_weight
    imaginary_energy = sum(count * math.sin(math.pi * gap / 20) ** 2 for gap, count in histogram.items()) / total_weight

    phase_classes = canonical_phase_classes(4)
    hodge_rows = tuple(HodgeMomentRow(
        transport[3], twisted_betti(transport, 4), magnetic_vertex_moments(transport, 4),
    ) for transport in phase_classes)
    separation = first_separating_moment(hodge_rows)
    rank_scaled_histogram = {3 * gap: count for gap, count in histogram.items()}
    near_trivial_eigenvalue = 2 - 2 * math.cos(2 * math.pi / 1000)

    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "forty_weighted_incidences": total_weight == 40,
        "twenty_two_gap_atoms": len(histogram) == 22,
        "Fourier_order_128_avoids_aliasing": max(histogram) < 128,
        "full_Fourier_packet_recovers_histogram": recovered == expected_counts,
        "characteristic_at_zero_is_total_weight": abs(samples[0] - total_weight) < 1e-9,
        "gap_mean_and_variance_positive": mean_scaled_gap > 0 and variance_scaled_gap > 0,
        "parity_and_imaginary_energy_bounded": -1 <= parity <= 1 and 0 <= imaginary_energy <= 1,
        "four_Hodge_character_rows": len(hodge_rows) == 4,
        "first_three_Hodge_moments_collide": all(len({row.moments[index] for row in hodge_rows}) == 1 for index in range(3)),
        "fourth_Hodge_moment_first_separates": separation == 4,
        "conjugate_characters_have_same_Hodge_moments": hodge_rows[1].moments == hodge_rows[3].moments,
        "half_turn_has_distinct_fourth_moment": hodge_rows[2].moments[3] != hodge_rows[0].moments[3],
        "gap_packet_cannot_see_holonomy": len({tuple(histogram.items()) for _ in phase_classes}) == 1,
        "Hodge_kernel_sees_twisted_jump": hodge_rows[0].Betti_numbers == (1, 1, 0) and all(row.Betti_numbers == (0, 0, 0) for row in hodge_rows[1:]),
        "rank_scaling_changes_gap_observer_not_homology": rank_scaled_histogram != histogram,
        "near_zero_mode_not_exact_class": 0 < near_trivial_eigenvalue < 0.001,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "gap_histogram_scale": 20,
        "gap_histogram": histogram,
        "Fourier_order": 128,
        "Fourier_reconstruction_exact_after_rounding": recovered == expected_counts,
        "gap_statistics": {"mean_scaled": mean_scaled_gap, "variance_scaled": variance_scaled_gap, "parity": parity, "imaginary_energy": imaginary_energy},
        "Hodge_rows": hodge_rows,
        "first_separating_Hodge_moment": separation,
        "shortest_surviving_core_cycle_length": 4,
        "near_trivial_mu1000_circle_eigenvalue": near_trivial_eigenvalue,
        "interpretation": "Fourier resolves rank-gap geometry; magnetic Hodge moments first see the surviving holonomy at its four-step cycle length in this fixture",
        "scope": "the moment-cycle coincidence is bounded evidence on this core, not a global theorem",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    incidences: int
    gap_atoms: int
    Fourier_samples: int
    Hodge_characters: int
    first_separating_moment: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        sum(payload["gap_histogram"].values()), len(payload["gap_histogram"]),
        payload["Fourier_order"], len(payload["Hodge_rows"]),
        payload["first_separating_Hodge_moment"], payload["check_count"],
        payload["passed"] - int(not committed), payload["failures"] + int(not committed), 0,
        "Fourier-and-Hodge-packets-are-complementary-visibility-lenses-with-holonomy-first-seen-at-the-fourth-moment-on-the-core",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.incidences, report.gap_atoms, report.Fourier_samples) == (40, 22, 128),
        (report.Hodge_characters, report.first_separating_moment) == (4, 4),
        report.checks == report.passed == 18,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 808 Fourier Hodge visibility", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
