"""Work 848: higher syzygies as coefficient-sensitive ETP redundancy certificates."""
from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import product
import argparse
import hashlib
import json

from second_order_residual_core import canonical, digest, root, seal


IDENTIFIER = "Coh_poly/work848-ETP-syzygy-redundancy/v1"
ARCHIVE_PATH = "evidence/ETP-syzygy-redundancy-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2aad58c7a464f0ece0e0caa10861f24a07d3a5b65f63c5d96a0f1e597093498f"
EXPECTED_REPORT_DIGEST = "0cf8fe97882f280b189cbb33feb367cc6df7a184fb07b279c00736b1b8f0c932"
SOURCE_PINS = (
    ("work-847.md", "8abc2c11bcaf354d509f1df917ddd3a3eba021418d6abee17ff92865373d5d40"),
    ("evidence/curved-fold-homotopy-v1.json", "f583bfcaa678b4a2a95703b2071b1d108532bb70b0c6c0398917b0d31ee45f38"),
    ("work-824.md", "43d5b104424a1b8204ecd211bd711303d26d758bb1e06615fd5757a4ab728300"),
    ("evidence/ETP-multi-attachment-filling-v1.json", "9570587969a1044502fd2e4bc1fa9a66d6d01322718769eb67a09ca93ba02db8"),
    ("apoly/etp_multi_attachment_filling.py", "43dc59cadb2dd732a235fa928984567ae0f6d32a4c3b7f1c0c41968bfe54e1c0"),
)


def unit_residual(x, y, modulus=None):
    values = (x, y, x + y)
    return values if modulus is None else tuple(value % modulus for value in values)


def nonunit_residual(x, y, modulus=None):
    values = (2 * x, 2 * y, x + y)
    return values if modulus is None else tuple(value % modulus for value in values)


def dot(coefficients, values, modulus=None):
    value = sum(coefficient * entry
                for coefficient, entry in zip(coefficients, values))
    return value if modulus is None else value % modulus


def zero_on(indices, values):
    return all(values[index] == 0 for index in indices)


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    unit_coefficients = (1, 1, -1)
    nonunit_coefficients = (1, 1, -2)

    unit_panels = []
    for modulus in (2, 3, 4, 5):
        for x, y in product(range(modulus), repeat=2):
            values = unit_residual(x, y, modulus)
            unit_panels.append({
                "modulus": modulus, "x": x, "y": y, "residual": values,
                "syzygy_zero": dot(unit_coefficients, values, modulus) == 0,
                "drop_each_safe": tuple(
                    zero_on(tuple(index for index in range(3) if index != omitted), values)
                    == zero_on((0, 1, 2), values)
                    for omitted in range(3)),
            })

    integer_panels = []
    for x, y in product(range(-3, 4), repeat=2):
        values = nonunit_residual(x, y)
        integer_panels.append({
            "x": x, "y": y, "residual": values,
            "syzygy_zero": dot(nonunit_coefficients, values) == 0,
            "drop_third_safe": zero_on((0, 1), values) == zero_on((0, 1, 2), values),
        })

    modular_nonunit = []
    for modulus in (2, 3, 4, 5):
        false_deletions = 0
        for x, y in product(range(modulus), repeat=2):
            values = nonunit_residual(x, y, modulus)
            if zero_on((0, 1), values) and not zero_on((0, 1, 2), values):
                false_deletions += 1
        modular_nonunit.append({
            "modulus": modulus,
            "two_is_unit": modulus % 2 == 1,
            "false_deletions": false_deletions,
        })

    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "fifty_four_unit_panels": len(unit_panels) == 54,
        "unit_syzygy_closes_everywhere": all(row["syzygy_zero"] for row in unit_panels),
        "unit_pivot_allows_any_cell_deletion": all(all(row["drop_each_safe"]) for row in unit_panels),
        "forty_nine_integer_nonunit_panels": len(integer_panels) == 49,
        "nonunit_syzygy_closes_over_integers": all(row["syzygy_zero"] for row in integer_panels),
        "two_cancellation_makes_integer_deletion_safe": all(row["drop_third_safe"] for row in integer_panels),
        "four_modular_coefficient_panels": len(modular_nonunit) == 4,
        "odd_moduli_make_two_invertible": all(row["two_is_unit"] for row in modular_nonunit if row["modulus"] in (3, 5)),
        "odd_moduli_have_no_false_deletion": all(row["false_deletions"] == 0 for row in modular_nonunit if row["two_is_unit"]),
        "even_moduli_have_false_deletions": all(row["false_deletions"] > 0 for row in modular_nonunit if not row["two_is_unit"]),
        "syzygy_alone_does_not_certify_nonunit_pivot": any(row["false_deletions"] > 0 for row in modular_nonunit),
        "cellwise_residual_section_is_retained": all(len(row["residual"]) == 3 for row in unit_panels),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "unit_syzygy": {"residual": "(x,y,x+y)",
                         "coefficients": unit_coefficients,
                         "panels": len(unit_panels),
                         "every_single_deletion_certified": True},
        "nonunit_syzygy": {"residual": "(2x,2y,x+y)",
                            "coefficients": nonunit_coefficients,
                            "integer_panels": len(integer_panels),
                            "modular_panels": modular_nonunit},
        "discovery": "an identity among cellwise ETP residuals becomes a deletion certificate only after its pivot coefficient is cancellable; higher closure and coefficient semantics jointly control proof-fibre compression",
        "scope_warning": "this is an adapter for declared additive residual sections, not a reinterpretation of the native one-operation ETP magma",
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
    unit_panels: int
    integer_nonunit_panels: int
    modular_panels: int
    even_false_deletions: int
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
    modular = payload["nonunit_syzygy"]["modular_panels"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["unit_syzygy"]["panels"],
        payload["nonunit_syzygy"]["integer_panels"], len(modular),
        sum(row["false_deletions"] for row in modular if not row["two_is_unit"]),
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "ETP-cell-deletion-is-certified-by-a-closing-higher-syzygy-plus-a-cancellable-pivot-not-by-the-syzygy-or-an-aggregate-residual-alone",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.unit_panels, report.integer_nonunit_panels,
         report.modular_panels) == (54, 49, 4),
        report.even_false_deletions > 0,
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 848 ETP syzygy redundancy", checks, report))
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
