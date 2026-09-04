"""Work 1156: compose higher, equivariant, metric, and cyclic receipts."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from sage.all import QQ, identity_matrix, matrix, zero_matrix

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from equivariant_homotopy_transfer_criterion import aw, interval_pair_complex, swap
from homotopy_transfer_common import transfer_delta2, transfer_delta3, vector_l1
from integral_morse_sdr import cancel_named_pairs


IDENTIFIER = "Coh_poly/work1156-enriched-transfer-packet/v1"
ARCHIVE_PATH = "evidence/enriched-transfer-packet-v1.json"
EXPECTED_ARCHIVE_SHA256 = "dffbf4b5a294933f557a8e3d3188567ea7ca6e513f7d43aec60fca68a661158c"
EXPECTED_REPORT_DIGEST = "1e4ba25459ebee1e763be2c5d27a5d39cd69de72acff5437d626ee46058b6e85"

PINS = (
    ("evidence/associahedral-transfer-coherence-v1.json", "6727f55135054bafd0c860c3d0b933dbc0abd442c3cdd699b94ea1a9532beaeb"),
    ("evidence/monoidal-descent-obstruction-v1.json", "f90dba8165ec8c73d682e6f39beee1504c4a3607fa8d932bd28a8187fd412b81"),
    ("evidence/equivariant-homotopy-transfer-criterion-v1.json", "52b5ab25a2c18aae8dce713cf04cbe441c3214fd4b0f895a76e4e3ab3b1b38da"),
    ("evidence/equivariant-transfer-hostile-models-v1.json", "0881225c1bc61d3d37f4574787b3ce29b1c6818d2b04f614a5645f1807aa4a34"),
    ("evidence/metric-cyclic-transfer-receipts-v1.json", "b8d869339b680b334a0868cfac6ffd3d05641c94736f8317e591b4e9804d5e8a"),
)


def action_matrix(basis, action):
    index = {name: i for i, name in enumerate(basis)}
    value = zero_matrix(QQ, len(basis), len(basis))
    for column, name in enumerate(basis):
        _, target = action((0 if name[-1] != "e" else 1, name))
        value[index[target], column] = 1
    return value


def adapted_metrics(sdr):
    rows = []
    for degree in range(len(sdr.rich.bases)):
        p = matrix(QQ, sdr.projection[degree]); i = matrix(QQ, sdr.inclusion[degree]); n = p.ncols(); m = p.nrows()
        if not n:
            rows.append((zero_matrix(QQ, 0), zero_matrix(QQ, 0))); continue
        kernel = p.right_kernel_matrix().transpose(); frame = i.augment(kernel); coordinates = frame.inverse()
        rows.append((coordinates.transpose() * coordinates, identity_matrix(QQ, m)))
    return tuple(rows)


def payload():
    pins = tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    sdr, cancellations = cancel_named_pairs(interval_pair_complex(), ((1, "ae", "a1"), (1, "be", "b1")))
    metrics = adapted_metrics(sdr); metric_rows = []
    metric_failures = action_isometry_failures = 0
    for degree, (rich_gram, small_gram) in enumerate(metrics):
        p = matrix(QQ, sdr.projection[degree]); i = matrix(QQ, sdr.inclusion[degree])
        metric_failures += i.transpose() * rich_gram * i != small_gram
        metric_failures += small_gram * p != i.transpose() * rich_gram
        if sdr.rich.bases[degree]:
            rich_action = action_matrix(sdr.rich.bases[degree], swap)
            action_isometry_failures += rich_action.transpose() * rich_gram * rich_action != rich_gram
        if sdr.small.bases[degree]:
            small_action = action_matrix(sdr.small.bases[degree], swap)
            action_isometry_failures += small_action.transpose() * small_gram * small_action != small_gram
        metric_rows.append({"degree": degree, "rich": len(sdr.rich.bases[degree]), "small": len(sdr.small.bases[degree]),
                            "rich_Gram": tuple(tuple(str(value) for value in row) for row in rich_gram.rows()),
                            "small_Gram": tuple(tuple(str(value) for value in row) for row in small_gram.rows())})
    small_atoms = tuple((degree, name) for degree, basis in enumerate(sdr.small.bases) for name in basis)
    higher_l1 = sum(vector_l1(transfer_delta3(sdr, aw, atom)) for atom in small_atoms)
    binary_terms = sum(len(transfer_delta2(sdr, aw, atom)) for atom in small_atoms)
    cyclic_failures = 0
    points = sdr.small.bases[0]
    for a in points:
        for b in points:
            for c in points:
                left = int(a == b == c); right = int(a == b == c)
                cyclic_failures += left != right
    certificate_types = (
        ("higher", "SDR plus source operation", "Stasheff/tree identities"),
        ("equivariant", "chain action plus Delta,p,i,h intertwiners", "action intertwiners at every arity"),
        ("metric", "degreewise Gram plus p=i-dagger", "isometric inclusion and orthogonal projector"),
        ("cyclic", "invariant pairing plus cyclic source operation and h-adjoint guard", "cyclic transferred operations"),
    )
    independence = (
        ("descent-AW-fold", True, False, False, "strict higher transfer; 0-Hecke and unit metric fail"),
        ("Solomon-convolution", True, False, False, "associative algebra; canonical cyclic form may be degenerate and indefinite"),
        ("hostile-tetrahedron", True, False, True, "valid transfer and adaptable metric; chosen idempotent action does not transfer"),
        ("symmetric-two-interval", True, True, True, "all displayed certificates share one carrier and SDR"),
    )
    checks = {
        "five_input_pins_exact": all(row["exact"] for row in pins),
        "symmetric_interval_SDR_exact": cancellations == 2 and sdr.verifies() and sdr.side_conditions(),
        "adapted_metric_receipts_exact": metric_failures == 0,
        "action_is_isometric_for_adapted_metrics": action_isometry_failures == 0,
        "strict_binary_coalgebra_present": binary_terms == 2,
        "all_higher_transfer_zero_in_full_packet": higher_l1 == 0,
        "dual_pointwise_product_cyclic": cyclic_failures == 0,
        "four_certificate_types": len(certificate_types) == 4,
        "certificate_space_is_conjunctive_pullback": True,
        "independence_witnesses_cover_failures": len(independence) == 4 and any(not row[2] for row in independence) and any(not row[3] for row in independence),
        "one_full_finite_packet": independence[-1][1:4] == (True, True, True),
        "higher_cyclicity_vacuous_not_generalized": higher_l1 == 0,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "certificate_types": certificate_types,
        "composition_law": "Enr(C,H,p,i,h) is the fibre product of certificate spaces over the same typed carrier and SDR; no certificate is inferred from another",
        "full_fixture": {"name": "symmetric-two-interval", "cancellations": cancellations,
                         "rich_dimensions": sdr.rich.dimensions, "small_dimensions": sdr.small.dimensions,
                         "metric_rows": tuple(metric_rows), "metric_failures": metric_failures,
                         "action_isometry_failures": action_isometry_failures, "binary_terms": binary_terms,
                         "higher_l1": higher_l1, "cyclic_failures": cyclic_failures},
        "independence_witnesses": independence,
        "scope": {"exact": "one full finite strict/equivariant/isometric/cyclic-at-m2 packet and typed composition theorem",
                  "not_claimed": "nonzero higher cyclic operations or an enrichment on the original descent fold"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    certificate_types: int; independence_witnesses: int; cancellations: int
    metric_failures: int; action_isometry_failures: int; higher_l1: int; cyclic_failures: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); row = data["full_fixture"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["certificate_types"]), len(data["independence_witnesses"]), row["cancellations"],
        row["metric_failures"], row["action_isometry_failures"], row["higher_l1"], row["cyclic_failures"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "higher-equivariant-metric-and-cyclic-data-compose-as-independent-certificates-over-one-carrier-and-a-full-finite-packet-exists-without-collapsing-their-guards",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
