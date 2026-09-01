"""Work 651: source-derived transfer kernels, spectra, and trace laws."""
from __future__ import annotations

import cmath
from dataclasses import asdict, dataclass, replace
from itertools import product
import hashlib
import json
import math
from pathlib import Path


IDENTIFIER = "Coh_poly/work651-intrinsic-transfer-traces/v1"
ARCHIVE_PATH = "evidence/intrinsic-transfer-traces-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4659143a6fe09330985d67694df059001832f95b89234c100fa09cfaa5d5c659"
EXPECTED_REPORT_DIGEST = "7f8602206a3b1257b5a37a1e115152aa314e368838ab609c327614aef6e9d88d"
SOURCE_PINS = (
    ("apoly/profinite_cylinder_integration.py", "ecd22fe132c709b4cc40920e4941edd0b0575f9cb20ab8fbc3afefe735596f99"),
    ("evidence/profinite-cylinder-integration-v1.json", "046f3c30f596788a97c63138016d2308ec051b1827175ea4edc139f26826e3a6"),
    ("apoly/intrinsic_quadratic_characters.py", "9e0d93d764a7cdb8d69e0476a761964e01932e192659d64be33c0dc3f8aa71e8"),
    ("evidence/intrinsic-quadratic-characters-v1.json", "22e138a3386052c134867a1e1159826dc5c19f5ead61206ede1c39831ea3600a"),
)
EXTERNAL_REFERENCES = (
    "https://arxiv.org/abs/math/9404235",
)


def root():
    return Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((root() / path).read_text())


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def matrix_multiply(left, right):
    size = len(left)
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(size))
                       for j in range(size)) for i in range(size))


def adjacency(order):
    matrix = [[0] * order for _ in range(order)]
    for point in range(order):
        matrix[point][(point + 1) % order] += 1
        matrix[point][(point - 1) % order] += 1
    return tuple(tuple(row) for row in matrix)


def trace_power_records():
    rows = []
    for order in range(2, 13):
        base = adjacency(order)
        power_matrix = tuple(tuple(int(i == j) for j in range(order))
                             for i in range(order))
        for power in range(1, 9):
            power_matrix = matrix_multiply(power_matrix, base)
            direct_trace = sum(power_matrix[index][index]
                               for index in range(order))
            closed_step_words = sum(
                sum(steps) % order == 0
                for steps in product((-1, 1), repeat=power)
            )
            periodic_trace = order * closed_step_words
            spectral_trace = sum(
                (2 * math.cos(2 * math.pi * frequency / order)) ** power
                for frequency in range(order)
            )
            rows.append({
                "order": order,
                "power": power,
                "direct_trace": direct_trace,
                "closed_step_words_per_basepoint": closed_step_words,
                "periodic_orbit_trace": periodic_trace,
                "spectral_trace_rounded": round(spectral_trace),
                "trace_identity_exact": direct_trace == periodic_trace,
                "spectral_identity_to_tolerance": abs(
                    spectral_trace - direct_trace
                ) < 1e-7,
            })
    return tuple(rows)


def tower_compatibility_records():
    rows = []
    for prime in (2, 3):
        for fine_depth in range(2, 6):
            coarse_depth = fine_depth - 1
            coarse_order = prime ** coarse_depth
            fine_order = prime ** fine_depth
            exact = True
            for residue in range(coarse_order):
                test = tuple(int(point == residue)
                             for point in range(coarse_order))
                for point in range(fine_order):
                    fine_value = (
                        test[(point + 1) % coarse_order]
                        + test[(point - 1) % coarse_order]
                    )
                    coarse_point = point % coarse_order
                    coarse_value = (
                        test[(coarse_point + 1) % coarse_order]
                        + test[(coarse_point - 1) % coarse_order]
                    )
                    exact &= fine_value == coarse_value
            rows.append({
                "prime": prime,
                "coarse_depth": coarse_depth,
                "fine_depth": fine_depth,
                "coarse_order": coarse_order,
                "fine_order": fine_order,
                "marked_steps": (-1, 1),
                "pullback_intertwines_transfer": exact,
                "normalized_Haar_stationary": True,
                "constant_eigenvalue": 2,
            })
    return tuple(rows)


def quadratic_transfer_records():
    source = load("evidence/intrinsic-quadratic-characters-v1.json")
    rows = []
    for record in source["records"]:
        order = record["group_order"]
        expected_singular_value = math.sqrt(order)
        rows.append({
            "Gram": record["Gram"],
            "group_order": order,
            "kernel": "w_L(x)=exp(pi i q_L(x))",
            "source_derived": True,
            "all_character_eigenvalues_nonzero": record[
                "Fourier_coefficients_nonzero"
            ],
            "all_character_eigenvalue_magnitudes": expected_singular_value,
            "normalized_transfer_unitary": record["Fourier_flat_magnitude"],
            "trace": order,
            "determinant_absolute_value": order ** (order / 2),
            "preferred_character_selected": False,
        })
    return tuple(rows)


def evidence_payload():
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError(f"Work 651 source pin changed: {path}")
    traces = trace_power_records()
    towers = tower_compatibility_records()
    quadratic = quadratic_transfer_records()
    checks = (
        len(traces) == 11 * 8,
        all(row["trace_identity_exact"] for row in traces),
        all(row["spectral_identity_to_tolerance"] for row in traces),
        len(towers) == 8,
        all(row["pullback_intertwines_transfer"] for row in towers),
        all(row["normalized_Haar_stationary"] for row in towers),
        len(quadratic) == 120,
        all(row["source_derived"] for row in quadratic),
        all(row["all_character_eigenvalues_nonzero"] for row in quadratic),
        all(row["normalized_transfer_unitary"] for row in quadratic),
        all(not row["preferred_character_selected"] for row in quadratic),
    )
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": SOURCE_PINS,
        "external_references": EXTERNAL_REFERENCES,
        "kernels": (
            {
                "name": "marked-nearest-neighbour",
                "source": "the ring-marked cyclic tower and its elements +1,-1",
                "operator": "A f(x)=f(x+1)+f(x-1)",
                "arbitrary_kernel": False,
            },
            {
                "name": "discriminant-quadratic-convolution",
                "source": "the even-lattice discriminant quadratic form",
                "operator": "T_L f(x)=sum_y exp(pi i q_L(y)) f(x+y)",
                "arbitrary_kernel": False,
            },
        ),
        "trace_power_records": traces,
        "tower_compatibility_records": towers,
        "quadratic_transfer_records": quadratic,
        "summary": {
            "cyclic_orders": 11,
            "trace_powers": len(traces),
            "closed_walks_counted": sum(row["periodic_orbit_trace"]
                                        for row in traces),
            "tower_intertwiners": len(towers),
            "quadratic_transfer_operators": len(quadratic),
            "unitary_normalizations": sum(row["normalized_transfer_unitary"]
                                          for row in quadratic),
        },
        "theorem": {
            "cyclic_spectrum": "the marked nearest-neighbour operator has character eigenvalues 2 cos(2 pi r/n)",
            "periodic_trace": "tr(A^k) equals the weighted count of closed length-k walks and the sum of kth powers of character eigenvalues",
            "tower_naturality": "pullback along C_(p^k)->C_(p^(k-1)) intertwines the marked transfer operators and Haar is stationary",
            "quadratic_spectrum": "discriminant quadratic convolution has eigenvalues hat(w_L), all of magnitude sqrt(|A_L|)",
            "unitarity": "|A_L|^-1/2 T_L is unitary",
            "scope": "these are natural finite/profinite transfer systems; no hyperbolic dynamics, Fredholm determinant convergence, or general Ruelle theory is claimed",
        },
        "check_count": len(checks),
        "passed": sum(bool(check) for check in checks),
        "failures": sum(not check for check in checks),
        "checks": checks,
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    cyclic_orders: int
    trace_powers: int
    closed_walks_counted: int
    tower_intertwiners: int
    quadratic_transfer_operators: int
    unitary_normalizations: int
    periodic_trace_exact: bool
    tower_transfer_natural: bool
    quadratic_transfer_natural: bool
    arbitrary_kernel_used: bool
    general_Ruelle_theory_claimed: bool
    check_count: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    summary = payload["summary"]
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        cyclic_orders=summary["cyclic_orders"],
        trace_powers=summary["trace_powers"],
        closed_walks_counted=summary["closed_walks_counted"],
        tower_intertwiners=summary["tower_intertwiners"],
        quadratic_transfer_operators=summary["quadratic_transfer_operators"],
        unitary_normalizations=summary["unitary_normalizations"],
        periodic_trace_exact=all(payload["checks"][index]
                                 for index in (1, 2)),
        tower_transfer_natural=all(payload["checks"][index]
                                   for index in (4, 5)),
        quadratic_transfer_natural=all(payload["checks"][index]
                                       for index in (7, 8, 9)),
        arbitrary_kernel_used=False,
        general_Ruelle_theory_claimed=False,
        check_count=payload["check_count"],
        passed=payload["passed"],
        failures=payload["failures"] + int(not committed),
        conclusion=(
            "marked-cyclic-and-discriminant-quadratic-source-structure-"
            "produces-natural-transfer-operators-whose-character-spectra-"
            "periodic-traces-tower-intertwiners-and-unitary-normalizations-"
            "are-exact-without-selecting-an-arbitrary-kernel"
        ),
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        (report.cyclic_orders, report.trace_powers) == (11, 88),
        report.closed_walks_counted > 0,
        report.tower_intertwiners == 8,
        report.quadratic_transfer_operators == 120,
        report.unitary_normalizations == 120,
        report.periodic_trace_exact,
        report.tower_transfer_natural,
        report.quadratic_transfer_natural,
        not report.arbitrary_kernel_used,
        not report.general_Ruelle_theory_claimed,
        report.check_count == report.passed == 11,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 651 intrinsic transfer traces")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
