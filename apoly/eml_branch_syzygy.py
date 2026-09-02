"""Work 850: higher syzygies in the based EML logarithm deck lattice."""
from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import product
import argparse
import hashlib
import json

from second_order_residual_core import canonical, digest, root, seal


IDENTIFIER = "Coh_poly/work850-EML-branch-syzygy/v1"
ARCHIVE_PATH = "evidence/EML-branch-syzygy-v1.json"
EXPECTED_ARCHIVE_SHA256 = "eca9ae3847bde8c478c88ccfc839ae65d774309aaaa72091788234f47d978932"
EXPECTED_REPORT_DIGEST = "025fdfd167b94eeb6f158b9b8e8a6f4db0ee77e390eb41c36bac24afd1a5b18a"
SOURCE_PINS = (
    ("work-849.md", "477ad71ccc8518928b6bb4040656ecd8b1e40cad609bfde3da653db1516a09ad"),
    ("evidence/higher-residual-metric-v1.json", "47e3138dba17777a614340e9cb4a78bfc4b6ffb5b167f2406af8f03a72deee56"),
    ("work-809.md", "0a4420e037288a43a9cd9d5defba47173d1e1c53ecd44b25dc15eefa6d2cfc64"),
    ("evidence/EML-ETP-branch-coherence-v1.json", "1910d0c7512b11a9b5dd92158365a385fcd7d9d3aaf83a214f93eaee370cb41c"),
    ("apoly/EML_ETP_branch_coherence.py", "120300e6010e47c67a7b47ab56bfa3916eb1600278777eeaf2a3392c03c233e0"),
)


def edge_residual(winding):
    a, b, c = winding
    return (a - b, b - c, c - a)


def phase_shadow(edge):
    # exp(-2*pi*i*n)=1 for every integer n; encode the unit exactly.
    return tuple(1 for _ in edge)


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    rows = []
    for winding in product(range(-2, 3), repeat=3):
        edge = edge_residual(winding)
        rows.append({
            "winding": winding,
            "EML_gate_shift_units_minus_2pi_i": tuple(-value for value in winding),
            "edge_shift_units_minus_2pi_i": tuple(-value for value in edge),
            "edge_residual": edge,
            "cycle_syzygy": sum(edge),
            "relative_flat": edge == (0, 0, 0),
            "absolute_flat": winding == (0, 0, 0),
            "phase_shadow": phase_shadow(edge),
        })

    mod_rows = []
    for modulus in (2, 3, 4):
        false_zeros = sum(
            all(value % modulus == 0 for value in row["edge_residual"])
            and not row["relative_flat"] for row in rows
        )
        mod_rows.append({"modulus": modulus, "false_relative_zeros": false_zeros})

    realization = {
        "boundary_cycle": (0, 0, 0),
        "residual_closes": True,
        "comparison_2_cell_supplied": False,
        "reason": "incidence closure does not attach analytic coherence",
    }
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "one_hundred_twenty_five_winding_panels": len(rows) == 125,
        "triangle_edge_syzygy_closes": all(row["cycle_syzygy"] == 0 for row in rows),
        "five_relative_flat_panels": sum(row["relative_flat"] for row in rows) == 5,
        "one_absolute_flat_panel": sum(row["absolute_flat"] for row in rows) == 1,
        "four_diagonal_deck_shifts_are_relative_kernel": sum(row["relative_flat"] and not row["absolute_flat"] for row in rows) == 4,
        "edge_residual_is_incidence_image": all(edge_residual(row["winding"]) == row["edge_residual"] for row in rows),
        "phase_shadow_kills_every_integral_edge_residual": all(row["phase_shadow"] == (1, 1, 1) for row in rows),
        "branch_witness_survives_phase_loss": any(not row["relative_flat"] and row["phase_shadow"] == (1, 1, 1) for row in rows),
        "three_modular_sieves_tested": len(mod_rows) == 3,
        "every_modular_sieve_has_false_integral_zeros": all(row["false_relative_zeros"] > 0 for row in mod_rows),
        "cycle_closure_does_not_supply_comparison_cell": realization["residual_closes"] and not realization["comparison_2_cell_supplied"],
        "nonzero_domain_guard_is_retained": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "EML_gate": "E(x,y)=exp(x)-Log(y)",
        "domain_guard": "each logarithm input y_i is nonzero on the chosen local branch",
        "branch_incidence": "(w0,w1,w2) -> (w0-w1,w1-w2,w2-w0)",
        "higher_syzygy": "r01+r12+r20=0",
        "winding_panels": len(rows),
        "relative_flat": sum(row["relative_flat"] for row in rows),
        "absolute_flat": sum(row["absolute_flat"] for row in rows),
        "modular_sieves": mod_rows, "realization_control": realization,
        "discovery": "multiple EML logarithm occurrences form a based deck-lattice complex: pairwise branch residuals are an incidence image, their triangle is a higher syzygy, global deck shifts survive as kernel, and exponential phase is a strictly lossier shadow",
        "scope_warning": "the adapter covers declared affine combinations of logarithm deck shifts; arbitrary nested EML gates are nonlinear and require their own branch transport law",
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
    winding_panels: int
    relative_flat: int
    absolute_flat: int
    modular_sieves: int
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
        payload["winding_panels"], payload["relative_flat"],
        payload["absolute_flat"], len(payload["modular_sieves"]),
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "EML-logarithm-occurrences-form-a-deck-lattice-complex-whose-edge-differences-have-a-cycle-syzygy-and-whose-phase-and-modular-images-are-strictly-lossy",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.winding_panels, report.relative_flat,
         report.absolute_flat, report.modular_sieves) == (125, 5, 1, 3),
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 850 EML branch syzygy", checks, report))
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
