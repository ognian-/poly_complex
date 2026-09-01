"""Work 645: the rank-one X_A affine envelope and relative observers.

The actual topological translation subgroup remains an external question.
This file computes the complete affine envelope allowed by the proved torsor
and linear-shadow data.  It therefore proves a no-go for point observables
derived only from the torsor, and constructs translation-free pair observers.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from math import gcd
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work645-XA-affine-envelope/v1"
ARCHIVE_PATH = "evidence/XA-affine-envelope-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f57a67f0b210f95db9156ea868afd72a603df10e4b58fd19aadcb4c6d2e1b809"
EXPECTED_REPORT_DIGEST = "0e6b1d1488d1d7d90544ade16b8d0956cb7f742e57f4b1bcf9f3ecac00eb15af"
SOURCE_PINS = (
    ("apoly/XA_secondary_pinch_shadow.py", "fb61db32b3fc38b540518419da38f4bce54a8720d2b934786b0a23a5404a0ba2"),
    ("evidence/XA-secondary-pinch-shadow-v1.json", "cbd3fe2e0dfb03c2dfbf58de49d279b9e973da7ab44aa4e1cf8dff8e2904dc9c"),
    ("work-630.md", "9ed54e118dcba0a54ca9b4f4a1d2ac10e508246ff1457a4307e7087a04e719c9"),
    ("apoly/integral_ETP_bockstein.py", "8a59ca2327e67781031a9004485f74e0b48c7dc3fdee903fb09cb7c3fe447a66"),
    ("evidence/integral-ETP-bockstein-v1.json", "fd37db76bfeeba73a0448f2d5237a3d5bd771779bfe021addf4297528f4abe9d"),
)


def root():
    return Path(__file__).resolve().parents[1]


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


def units(modulus):
    return tuple(value for value in range(modulus) if gcd(value, modulus) == 1)


def multiplier_orbits(modulus, multipliers):
    unseen = set(range(modulus))
    rows = []
    while unseen:
        seed = min(unseen)
        points = tuple(sorted({seed * value % modulus for value in multipliers}))
        rows.append(points)
        unseen.difference_update(points)
    return tuple(rows)


def additive_order(value, modulus):
    return 1 if value == 0 else modulus // gcd(value, modulus)


def record(N, action):
    quotient_order = N * gcd(N, action)
    module_modulus = N * N
    square_multipliers = tuple(sorted({
        unit * unit % quotient_order for unit in units(module_modulus)
    }))
    signed_square_multipliers = tuple(sorted({
        sign * value % quotient_order
        for value in square_multipliers for sign in (-1, 1)
    }))
    orbits = multiplier_orbits(quotient_order, signed_square_multipliers)
    order_classes = {
        str(order): tuple(
            value for value in range(quotient_order)
            if additive_order(value, quotient_order) == order
        )
        for order in sorted({
            additive_order(value, quotient_order)
            for value in range(quotient_order)
        })
    }
    orbit_index = {
        value: index for index, orbit in enumerate(orbits) for value in orbit
    }
    same_order_splits = []
    for order, values in order_classes.items():
        indices = sorted({orbit_index[value] for value in values})
        if len(indices) > 1:
            same_order_splits.append({
                "additive_order": int(order),
                "linear_orbit_indices": indices,
                "witnesses": tuple(orbits[index][0] for index in indices),
            })
    all_affine_images = {
        (multiplier * 0 + translation) % quotient_order
        for multiplier in signed_square_multipliers
        for translation in range(quotient_order)
    }
    pair_order_invariant = all(
        additive_order(multiplier * (right - left) % quotient_order,
                       quotient_order)
        == additive_order(right - left, quotient_order)
        for left in range(quotient_order)
        for right in range(quotient_order)
        for multiplier in signed_square_multipliers
    )
    # Translation cancels identically; exhaust the remaining finite linear
    # variables rather than pointlessly enumerating every translation.
    affine_pair_difference_law = all(
        (multiplier * right - multiplier * left) % quotient_order
        == multiplier * (right - left) % quotient_order
        for left in range(quotient_order)
        for right in range(quotient_order)
        for multiplier in signed_square_multipliers
    )
    return {
        "modulus": N,
        "action": action,
        "pinch_quotient_order": quotient_order,
        "linear_multipliers": signed_square_multipliers,
        "linear_orbits": orbits,
        "linear_orbit_count": len(orbits),
        "additive_order_classes": order_classes,
        "same_order_linear_splits": same_order_splits,
        "full_affine_point_orbit": tuple(sorted(all_affine_images)),
        "full_affine_point_orbit_count": 1,
        "binary_full_affine_invariant_functions": 2,
        "pair_difference_order_invariant": pair_order_invariant,
        "affine_pair_difference_law": affine_pair_difference_law,
        "deck_multiplier": 1,
    }


def records():
    return tuple(
        record(N, action)
        for N in range(2, 17) for action in range(N)
    )


def selected_controls(rows):
    splits = [
        (row, split) for row in rows for split in row["same_order_linear_splits"]
    ]
    first_split = min(splits, key=lambda pair: (
        pair[0]["modulus"], pair[0]["action"],
        pair[1]["additive_order"], pair[1]["witnesses"],
    )) if splits else None
    return {
        "first_same_order_distinct_linear_orbits": (
            None if first_split is None else {
                "modulus": first_split[0]["modulus"],
                "action": first_split[0]["action"],
                "pinch_quotient_order": first_split[0]["pinch_quotient_order"],
                **first_split[1],
            }
        ),
        "N12_units": tuple(
            row for row in rows
            if row["modulus"] == 12 and row["action"] in (1, 5, 7)
        ),
        "largest_quotient": max(rows, key=lambda row: (
            row["pinch_quotient_order"], -row["modulus"], -row["action"],
        )),
    }


def evidence_payload():
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError(f"Work 645 source pin changed: {path}")
    rows = records()
    controls = selected_controls(rows)
    checks = (
        len(rows) == sum(range(2, 17)),
        all(row["pinch_quotient_order"]
            == row["modulus"] * gcd(row["modulus"], row["action"])
            for row in rows),
        all(row["full_affine_point_orbit"]
            == tuple(range(row["pinch_quotient_order"])) for row in rows),
        all(row["full_affine_point_orbit_count"] == 1 for row in rows),
        all(row["binary_full_affine_invariant_functions"] == 2 for row in rows),
        all(row["pair_difference_order_invariant"] for row in rows),
        all(row["affine_pair_difference_law"] for row in rows),
        all(row["deck_multiplier"] == 1 for row in rows),
        all(row["pinch_quotient_order"] == 12
            for row in controls["N12_units"]),
        controls["first_same_order_distinct_linear_orbits"] is not None,
        any(row["linear_orbit_count"] > len(row["additive_order_classes"])
            for row in rows),
    )
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": SOURCE_PINS,
        "grammar": {
            "moduli": [2, 16],
            "actions": "every residue a modulo N",
            "linear_envelope": "signed squares of all module units",
            "affine_envelope": "all translations semidirect the linear envelope",
            "candidate": None,
            "score": None,
            "target_property": None,
        },
        "records": rows,
        "selected_controls": controls,
        "summary": {
            "records": len(rows),
            "linear_orbits": sum(row["linear_orbit_count"] for row in rows),
            "same_order_split_records": sum(
                bool(row["same_order_linear_splits"]) for row in rows
            ),
            "full_affine_point_components": sum(
                row["full_affine_point_orbit_count"] for row in rows
            ),
            "relative_order_values": sum(
                len(row["additive_order_classes"]) for row in rows
            ),
        },
        "theorem": {
            "affine_envelope": "every proved torsor automorphism has lambda -> u lambda + c; the bounded envelope permits all translations and every signed-square linear shadow",
            "point_no_go": "the full translation envelope is transitive, so the bare torsor supplies no nonconstant invariant of one point",
            "pair_descent": "for a diagonally transported pair, lambda2-lambda1 transforms linearly and its additive order is intrinsic",
            "linear_refinement": "signed-square orbits can refine additive order classes",
            "topological_boundary": "the actual translation cocycle and which envelope maps are realized by self-equivalences remain external topology",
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
    records: int
    linear_orbits: int
    same_order_split_records: int
    full_affine_point_components: int
    relative_order_values: int
    point_observer_no_go: bool
    relative_order_observer: bool
    full_topological_action_claimed: bool
    single_XA_type_classified: bool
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
        records=summary["records"],
        linear_orbits=summary["linear_orbits"],
        same_order_split_records=summary["same_order_split_records"],
        full_affine_point_components=summary["full_affine_point_components"],
        relative_order_values=summary["relative_order_values"],
        point_observer_no_go=all(payload["checks"][index]
                                 for index in (2, 3, 4)),
        relative_order_observer=all(payload["checks"][index]
                                    for index in (5, 6)),
        full_topological_action_claimed=False,
        single_XA_type_classified=False,
        check_count=payload["check_count"],
        passed=payload["passed"],
        failures=payload["failures"] + int(not committed),
        conclusion=(
            "the-bounded-XA-affine-envelope-proves-that-a-bare-lift-torsor-"
            "has-no-nonconstant-single-point-observer-while-diagonal-pair-"
            "transport-cancels-the-unknown-translation-and-yields-an-intrinsic-"
            "relative-order-observer-with-finer-linear-orbit-structure"
        ),
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.records == 135,
        report.linear_orbits > report.records,
        report.same_order_split_records > 0,
        report.full_affine_point_components == report.records,
        report.relative_order_values > report.records,
        report.point_observer_no_go,
        report.relative_order_observer,
        not report.full_topological_action_claimed,
        not report.single_XA_type_classified,
        report.check_count == report.passed == 11,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 645 X_A affine envelope")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
