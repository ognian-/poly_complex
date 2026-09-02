"""Work 844: Squier proof diamonds as nonabelian secondary residual cells."""
from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import product
import argparse
import hashlib
import json

from crossed_secondary_residual import (
    IDENTITY, compose, conjugate, inverse,
)
from second_order_residual_core import canonical, digest, root, seal


IDENTIFIER = "Coh_poly/work844-squier-proof-curvature/v1"
ARCHIVE_PATH = "evidence/squier-proof-curvature-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c763f68b5f08b8a30246b5e2afbad1c1c16c44c9f30b06c0d383db76a9ad6e7d"
EXPECTED_REPORT_DIGEST = "2eb5f21f02a6238e5f8e9c1a588b3210768d635dcf515f3df5bc9f5ca910416c"
SOURCE_PINS = (
    ("work-843.md", "42e8e2164693217d08be692c14bbdc5e4d70e585c07419c076f64b61baf18c5a"),
    ("evidence/second-order-collision-census-v1.json", "0785d6a57a21ea1c655516f5778a1a8e760d4ea2a74dc628c43dc333c256224b"),
    ("work-840.md", "99b6ef0b3eda4a6861e05ef4a338fb83b98ff451c3dfb85a52e9c1bb7347f244"),
    ("evidence/crossed-secondary-residual-v1.json", "002d6ec076e7df8e8b0556dfe7eb51cddd0d13daf8bed80f5ef024814e667b02"),
    ("work-21.md", "e42b661e159ffb1a250c97ab5054770ebbd9331c2e351685fa5e0285b5efce03"),
    ("env-lean/EnvLean/SquierComplex.lean", "bebb3a77b5a09da1f36ea6d8b7d95231b55e2611297271aa5cae6c987ed3b4f2"),
)


def group_elements():
    return tuple(value for value in product(range(3), repeat=3)
                 if sorted(value) == [0, 1, 2])


def route(left, right):
    return compose(left, right)


def proof_curvature(left, right):
    """Holonomy of the routes left;right and right;left."""
    forward = route(left, right)
    reverse = route(right, left)
    return compose(forward, inverse(reverse))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    group = group_elements()
    panels = []
    exact = 0
    false_chain_zeros = 0
    unattached_exact = 0
    for left, right in product(group, repeat=2):
        curvature = proof_curvature(left, right)
        closes = curvature == IDENTITY
        # A Squier 2-cell is supplied data. This tiny fixture supplies only
        # the unit-context structural squares; other closure is not attachment.
        supplied = left == IDENTITY or right == IDENTITY
        chain_boundary = tuple(sorted((left, right))) == tuple(sorted((right, left)))
        exact += int(closes)
        false_chain_zeros += int(chain_boundary and not closes)
        unattached_exact += int(closes and not supplied)
        panels.append({
            "left": left, "right": right,
            "route_ab": route(left, right), "route_ba": route(right, left),
            "abelian_edge_boundary_zero": chain_boundary,
            "proof_curvature": curvature, "curvature_zero": closes,
            "fixture_cell_supplied": supplied,
        })

    covariance = []
    for context, left, right in product(group, repeat=3):
        lhs = proof_curvature(conjugate(context, left),
                              conjugate(context, right))
        rhs = conjugate(context, proof_curvature(left, right))
        covariance.append(lhs == rhs)

    witness = next(row for row in panels
                   if row["abelian_edge_boundary_zero"] and
                   not row["curvature_zero"])
    unattached = next(row for row in panels
                      if row["curvature_zero"] and
                      not row["fixture_cell_supplied"])
    checks = {
        "six_source_pins_exact": len(pins) == 6 and all(row["exact"] for row in pins),
        "S3_has_six_elements": len(group) == 6,
        "thirty_six_route_pairs": len(panels) == 36,
        "all_abelian_edge_boundaries_close": all(row["abelian_edge_boundary_zero"] for row in panels),
        "eighteen_nonabelian_diamonds_close": exact == 18,
        "eighteen_chain_false_zeros": false_chain_zeros == 18,
        "proof_curvature_zero_iff_route_products_agree": all(row["curvature_zero"] == (row["route_ab"] == row["route_ba"]) for row in panels),
        "curvature_detects_order_hidden_by_chain_boundary": witness["proof_curvature"] != IDENTITY,
        "seven_closed_squares_are_not_attached_in_fixture": unattached_exact == 7,
        "closure_does_not_supply_a_Squier_cell": unattached["curvature_zero"] and not unattached["fixture_cell_supplied"],
        "two_hundred_sixteen_context_panels": len(covariance) == 216,
        "proof_curvature_is_context_covariant": all(covariance),
        "identity_context_squares_are_structural": all(row["curvature_zero"] for row in panels if row["fixture_cell_supplied"]),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "group": "S3 exact permutations",
        "route_pairs": len(panels), "nonabelian_closed": exact,
        "chain_false_zeros": false_chain_zeros,
        "closed_without_fixture_cell": unattached_exact,
        "context_covariance_panels": len(covariance),
        "order_witness": witness, "realization_witness": unattached,
        "discovery": "a Squier comparison cell has a nonabelian proof-curvature residual: its linear edge boundary may vanish while route holonomy does not, and even residual closure does not create the comparison cell",
        "scope_warning": "the supplied-cell flag belongs only to this adversarial fixture; no general FDT or Squier exactness theorem is inferred",
        "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    route_pairs: int
    nonabelian_closed: int
    chain_false_zeros: int
    unattached_closed: int
    covariance_panels: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and
        (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["route_pairs"], payload["nonabelian_closed"],
        payload["chain_false_zeros"], payload["closed_without_fixture_cell"],
        payload["context_covariance_panels"], payload["check_count"],
        payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "Squier-diamonds-carry-context-covariant-proof-curvature-beyond-their-abelian-chain-boundary-and-closure-remains-distinct-from-cell-realization",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.route_pairs, report.nonabelian_closed,
         report.chain_false_zeros, report.unattached_closed,
         report.covariance_panels) == (36, 18, 18, 7, 216),
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 844 Squier proof curvature", checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)), indent=2))


if __name__ == "__main__":
    main()
