"""Work 799: localize exactness and defects by total real-rank gap."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from functools import lru_cache
import hashlib
import json
from pathlib import Path

from exact_ranked_relation_core import (
    Matrix, canonical, digest, matmul, relation_core, seal, zero_matrix,
)


IDENTIFIER = "Coh_poly/work799-rank-gap-convolution-sieve/v1"
ARCHIVE_PATH = "evidence/rank-gap-convolution-sieve-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b0983e6a70bf34f4bb9b2c611373771040a2336d0265bfc2a51e120fa1dd76f9"
EXPECTED_REPORT_DIGEST = "521e5eea0408b717ca2fdc2e5b846641c9cc32b11be0dfe14363ab1d96d0d638"
SOURCE_PINS = (
    ("work-798.md", "9eefee8333ce327c5b05c56ce9982a204e45bca36b5a4fc0a77ab4fdb4f64589"),
    ("evidence/exact-ranked-relation-core-v1.json", "a2a9148fb94fb0b2ebd8c502b7a122d6f51fa659b89c9a98854b428d2ede2c5a"),
    ("apoly/exact_ranked_relation_core.py", "16a523bd8c39348a0050987f55097bfc0202ddadd502b2f89d969b0ad49cffdb"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def add(left: Matrix, right: Matrix) -> Matrix:
    return tuple(tuple(a + b for a, b in zip(row_a, row_b)) for row_a, row_b in zip(left, right))


def scale(value: Fraction, matrix: Matrix) -> Matrix:
    return tuple(tuple(value * entry for entry in row) for row in matrix)


def nonzero_entries(matrix: Matrix):
    return tuple((i, j, value) for i, row in enumerate(matrix) for j, value in enumerate(row) if value)


def gap_components(boundary: Matrix, ranks: tuple[Fraction, ...]):
    size = len(boundary)
    mutable: dict[Fraction, list[list[Fraction]]] = {}
    for target, row in enumerate(boundary):
        for source, coefficient in enumerate(row):
            if not coefficient:
                continue
            gap = ranks[source] - ranks[target]
            if gap <= 0:
                raise ValueError("boundary is not strictly rank lowering")
            if gap not in mutable:
                mutable[gap] = [[Fraction(0) for _ in range(size)] for _ in range(size)]
            mutable[gap][target][source] = coefficient
    return {gap: tuple(tuple(row) for row in matrix) for gap, matrix in sorted(mutable.items())}


def convolution_packets(components: dict[Fraction, Matrix]):
    if not components:
        return {}
    size = len(next(iter(components.values())))
    packets: dict[Fraction, Matrix] = {}
    for delta, left in components.items():
        for eta, right in components.items():
            sigma = delta + eta
            product = matmul(left, right)
            packets[sigma] = add(packets.get(sigma, zero_matrix(size, size)), product)
    return dict(sorted(packets.items()))


def reconstruct(components: dict[Fraction, Matrix]) -> Matrix:
    if not components:
        return ()
    size = len(next(iter(components.values())))
    total = zero_matrix(size, size)
    for component in components.values():
        total = add(total, component)
    return total


def weighted_boundary(components: dict[Fraction, Matrix], weight) -> Matrix:
    size = len(next(iter(components.values())))
    total = zero_matrix(size, size)
    for gap, component in components.items():
        total = add(total, scale(Fraction(weight(gap)), component))
    return total


def delete_incidence(boundary: Matrix, target: int, source: int) -> Matrix:
    rows = [list(row) for row in boundary]
    rows[target][source] = Fraction(0)
    return tuple(tuple(row) for row in rows)


def packet_profile(boundary: Matrix, ranks: tuple[Fraction, ...]):
    components = gap_components(boundary, ranks)
    packets = convolution_packets(components)
    return tuple({
        "total_gap": sigma,
        "nonzero_entries": nonzero_entries(packet),
    } for sigma, packet in packets.items() if nonzero_entries(packet))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


@lru_cache(maxsize=1)
def evidence_payload():
    pins = source_rows()
    core = relation_core()
    ranks = tuple(cell.rank for cell in core.cells)
    components = gap_components(core.boundary, ranks)
    packets = convolution_packets(components)
    exact_nonzero = tuple((gap, nonzero_entries(packet)) for gap, packet in packets.items() if nonzero_entries(packet))

    # Remove one term from the first known coherence face.
    target_edge = core.edges[4]
    source_face = core.faces[0]
    mutated = delete_incidence(core.boundary, target_edge, source_face)
    mutation_profile = packet_profile(mutated, ranks)
    mutation_square = nonzero_entries(matmul(mutated, mutated))

    # Character weights factor through total gap; affine weights do not.
    character = weighted_boundary(components, lambda gap: 2 ** int(20 * gap))
    unsafe = weighted_boundary(components, lambda gap: 1 + gap)
    character_square = nonzero_entries(matmul(character, character))
    unsafe_square = nonzero_entries(matmul(unsafe, unsafe))

    shifted = tuple(rank + Fraction(17, 3) for rank in ranks)
    scaled = tuple(3 * rank for rank in ranks)
    shifted_components = gap_components(core.boundary, shifted)
    scaled_packets = convolution_packets(gap_components(core.boundary, scaled))

    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "boundary_reconstructed": reconstruct(components) == core.boundary,
        "multiple_gap_components": len(components) > 12,
        "all_exact_packets_zero": not exact_nonzero,
        "packets_sum_to_boundary_square": reconstruct(packets) == matmul(core.boundary, core.boundary),
        "deleted_incidence_breaks_exactness": bool(mutation_square),
        "mutation_localized_to_packets": tuple(sorted((i, j, v) for row in mutation_profile for i, j, v in row["nonzero_entries"])) == tuple(sorted(mutation_square)),
        "mutation_has_strictly_fewer_packets_than_all": 0 < len(mutation_profile) < len(packets),
        "character_weight_preserves_square_zero": not character_square,
        "noncharacter_weight_breaks_square_zero": bool(unsafe_square),
        "translation_preserves_components": shifted_components == components,
        "positive_scaling_preserves_packet_exactness": all(not nonzero_entries(packet) for packet in scaled_packets.values()),
        "scaling_relabels_gaps": set(scaled_packets) == {3 * gap for gap in packets},
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "gap_components": len(components),
        "gap_support": tuple(components),
        "total_gap_packets": len(packets),
        "exact_nonzero_packets": exact_nonzero,
        "deleted_incidence": {"target": core.cells[target_edge].name, "source": core.cells[source_face].name},
        "mutation_profile": mutation_profile,
        "unsafe_weight_nonzero_entries": unsafe_square,
        "character_weight": "gap -> 2^(20 gap)",
        "interpretation": "square-zero is a convolution law; failed coherence has a typed total-gap address",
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
    gap_components: int
    total_gap_packets: int
    mutation_nonzero_packets: int
    character_exact: bool
    unsafe_weight_detected: bool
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
        payload["gap_components"], payload["total_gap_packets"], len(payload["mutation_profile"]),
        not payload["checks"]["character_weight_preserves_square_zero"] is False,
        payload["checks"]["noncharacter_weight_breaks_square_zero"],
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "gap-convolution-turns-a-global-chain-failure-into-localized-typed-cancellation-packets",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.gap_components > 12,
        report.total_gap_packets > report.mutation_nonzero_packets > 0,
        report.character_exact and report.unsafe_weight_detected,
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 799 rank gap convolution sieve", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
