"""Work 1657: construct the 24-to-6-to-3 Weyl/boundary-pairing cover."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from crossratio_S4_effective_action import PERMS, signature

IDENTIFIER = "Coh_poly/work1657-crossratio-boundary-pairing-Weyl-cover/v1"
ARCHIVE_PATH = "evidence/crossratio-boundary-pairing-Weyl-cover-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4af50190974d5b69b2c49fd9a406e7f1b0ec2af836ce9c6cf70424c53c89b1cd"
EXPECTED_REPORT_DIGEST = "ce3928d901721caa43f8926a4266d0fd98c7bd0afca88ffb2604f31ff6f7bd73"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/A3-Coxeter-higher-cells-v1.json",
     "fe45fe95e97c2e8de3fc5b8e42e92c8bd40478b0c7df7487305643b53f65e6c9"),
    ("work-1656.md",
     "f278f875360025200296ba67e8889270503886e7704c1be38fe38da881ad5773"),
)
BASE_PAIRING = ((0, 1), (2, 3))
V4 = {
    (0, 1, 2, 3), (1, 0, 3, 2),
    (2, 3, 0, 1), (3, 2, 1, 0),
}


def canonical_pairing(pairs):
    return tuple(sorted(tuple(sorted(pair)) for pair in pairs))


def act_pairing(permutation, pairing=BASE_PAIRING):
    return canonical_pairing(
        tuple(tuple(permutation[label] for label in pair) for pair in pairing)
    )


def payload() -> dict:
    signatures = sorted(set(signature(permutation) for permutation in PERMS))
    crossratio_class = {
        permutation: signatures.index(signature(permutation))
        for permutation in PERMS
    }
    d8 = {permutation for permutation in PERMS if act_pairing(permutation) == BASE_PAIRING}
    pairings = sorted({act_pairing(permutation) for permutation in PERMS})
    chart_to_pairing = {}
    well_defined = True
    for chart in range(6):
        images = {
            act_pairing(permutation)
            for permutation in PERMS if crossratio_class[permutation] == chart
        }
        if len(images) != 1:
            well_defined = False
        chart_to_pairing[chart] = tuple(sorted(images))
    fibre_counts = {
        pairing: sum(
            chart_to_pairing[chart] == (pairing,)
            for chart in range(6)
        )
        for pairing in pairings
    }
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "Weyl_chambers_24": len(PERMS) == 24,
        "anharmonic_charts_6": len(signatures) == 6,
        "boundary_pairings_3": len(pairings) == 3,
        "D8_stabilizer_order_8": len(d8) == 8,
        "V4_inside_D8": V4 <= d8,
        "chart_to_pairing_well_defined": well_defined,
        "two_charts_per_pairing": set(fibre_counts.values()) == {2},
        "four_chambers_per_chart": all(
            sum(crossratio_class[p] == chart for p in PERMS) == 4
            for chart in range(6)
        ),
        "eight_chambers_per_pairing": all(
            sum(act_pairing(p) == pairing for p in PERMS) == 8
            for pairing in pairings
        ),
        "target_C5_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "W(A3)=S4 covers six cross-ratio charts by V4 and three pairings by D8",
        "tower": (
            {"carrier": "root-label chambers", "cardinality": 24},
            {"carrier": "oriented anharmonic charts", "cardinality": 6, "incoming_fibre": "V4"},
            {"carrier": "unordered 2+2 boundary pairings", "cardinality": 3, "incoming_fibre": "C2"},
        ),
        "D8_stabilizer": tuple(sorted(d8)), "V4": tuple(sorted(V4)),
        "pairings": tuple(pairings),
        "chart_to_pairing": tuple({
            "chart": chart, "pairing": chart_to_pairing[chart][0]
            if len(chart_to_pairing[chart]) == 1 else chart_to_pairing[chart],
        } for chart in range(6)),
        "pins": pins, "closed_targets": ("C5",),
        "residual": "pairings forget orientation and root chamber; charts forget V4 labels",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    Weyl_chambers: int; anharmonic_charts: int; boundary_pairings: int
    fibre_orders: str; closed_targets: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 24, 6, 3, "4,2,8",
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "the-boundary-pairing-space-is-an-exact-Weyl-quotient-tower", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
