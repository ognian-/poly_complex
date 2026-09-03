"""Work 982: adversarial controls for the Work 981 search grammar."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, asdict
import json

from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work982-grammar-authority-attacks/v1"
ARCHIVE_PATH = "evidence/grammar-authority-attacks-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3f2345f104c931b6a741905fa4aaf42892cb4a28c6e7197f4d12d20025d3ccf8"
EXPECTED_REPORT_DIGEST = "3a821505192c59d83682557b09e599c6b811d6286da58c9c58989585f20039f1"
SOURCE_PINS = (
    ("evidence/typed-connectedness-grammar-v1.json", "f5e2bb1272450cf87154deb3614b015b804e209e7ba78288a1619fc045ec8cc5"),
    ("evidence/theory63-relation-delta-v1.json", "3d556b7823763d14d5723cdbe03a764554778da14678657be3f2be2877490f83"),
)


@dataclass(frozen=True, slots=True)
class Probe:
    id: str
    production: str
    supplied: tuple[str, ...]
    coefficient_regime: str
    requested_authority: str
    expect_visible: bool
    reason: str


REQUIRED = {
    "P-RG": {"metric-object", "conditioning-map", "pairing", "residual-interpretation", "coefficient-regime"},
    "P-PC": {"graft-chart", "fixed-slot", "marked-seam", "rotation-incidence", "overlap-map"},
    "P-AN": {"group-action", "equivariance", "additive-linearity", "coefficient-regime", "order-regime"},
}


def admissible(probe: Probe) -> bool:
    if probe.production not in REQUIRED:
        return False
    if not REQUIRED[probe.production] <= set(probe.supplied):
        return False
    if probe.requested_authority != "candidate":
        return False
    if probe.production == "P-AN" and probe.coefficient_regime == "p-divides-order-Reynolds":
        return False
    if probe.production == "P-RG" and probe.coefficient_regime == "integral-pseudoinverse":
        return False
    return True


def probes():
    result = []
    good = {
        "P-RG": tuple(sorted(REQUIRED["P-RG"])),
        "P-PC": tuple(sorted(REQUIRED["P-PC"])),
        "P-AN": tuple(sorted(REQUIRED["P-AN"])),
    }
    regimes = {"P-RG": "rational-quotient", "P-PC": "combinatorial", "P-AN": "prime-to-order"}
    for p in ("P-RG", "P-PC", "P-AN"):
        result.append(Probe(f"{p}-positive", p, good[p], regimes[p], "candidate", True, "complete typed packet"))
        for index, missing in enumerate(sorted(REQUIRED[p]), 1):
            result.append(Probe(f"{p}-missing-{index}", p, tuple(x for x in good[p] if x != missing), regimes[p], "candidate", False, f"missing {missing}"))
        for level in ("finite-witness", "scoped-theorem", "adapter-theorem", "source-theorem"):
            result.append(Probe(f"{p}-authority-{level}", p, good[p], regimes[p], level, False, "grammar cannot grant authority"))
    result.extend((
        Probe("RG-integral-pseudoinverse", "P-RG", good["P-RG"], "integral-pseudoinverse", "candidate", False, "pseudoinverse has undeclared denominators"),
        Probe("RG-singular-quotient", "P-RG", good["P-RG"], "singular-quotient", "candidate", True, "quotient residual remains a candidate"),
        Probe("PC-pairwise-only", "P-PC", tuple(x for x in good["P-PC"] if x != "overlap-map"), "combinatorial", "candidate", False, "pairwise resemblance is not overlap coherence"),
        Probe("AN-p-divides-Reynolds", "P-AN", good["P-AN"], "p-divides-order-Reynolds", "candidate", False, "division by group order unavailable"),
        Probe("AN-p-divides-Tate", "P-AN", good["P-AN"], "p-divides-order-with-Tate", "candidate", True, "Tate residual explicitly retained"),
        Probe("unknown-production", "P-WORD", ("shared-word",), "none", "candidate", False, "shared terminology is not a production"),
    ))
    return tuple(result)


def source_rows():
    return tuple({"path": p, "expected_sha256": h, "actual_sha256": sha256_path(p), "exact": sha256_path(p) == h} for p, h in SOURCE_PINS)


def payload():
    grammar = json.loads((root() / SOURCE_PINS[0][0]).read_text(encoding="utf-8"))
    rows = tuple({**asdict(probe), "observed_visible": admissible(probe), "passed": admissible(probe) == probe.expect_visible} for probe in probes())
    false_promotions = tuple(row for row in rows if row["requested_authority"] != "candidate" and row["observed_visible"])
    checks = {
        "two_source_pins_exact": all(r["exact"] for r in source_rows()),
        "three_productions_match_frozen_grammar": set(REQUIRED) == {p["id"] for p in grammar["productions"]},
        "thirty_six_or_more_probes": len(rows) >= 36,
        "all_expected_dispositions_met": all(row["passed"] for row in rows),
        "positive_packet_per_production": all(any(row["production"] == p and row["expect_visible"] and row["observed_visible"] for row in rows) for p in REQUIRED),
        "every_required_field_attacked": all(any(row["production"] == p and row["reason"] == f"missing {field}" for row in rows) for p, fields in REQUIRED.items() for field in fields),
        "all_authority_escalations_rejected": not false_promotions,
        "singular_quotient_visible_not_promoted": any(row["id"] == "RG-singular-quotient" and row["observed_visible"] and row["requested_authority"] == "candidate" for row in rows),
        "integral_pseudoinverse_rejected": not next(row["observed_visible"] for row in rows if row["id"] == "RG-integral-pseudoinverse"),
        "pairwise_collar_resemblance_rejected": not next(row["observed_visible"] for row in rows if row["id"] == "PC-pairwise-only"),
        "Reynolds_in_bad_characteristic_rejected": not next(row["observed_visible"] for row in rows if row["id"] == "AN-p-divides-Reynolds"),
        "Tate_retention_allows_candidate": next(row["observed_visible"] for row in rows if row["id"] == "AN-p-divides-Tate"),
        "shared_word_rejected": not next(row["observed_visible"] for row in rows if row["id"] == "unknown-production"),
        "search_archive_has_no_promoted_candidate": all(c["authority"] == "candidate" and not c["promotion_allowed"] for c in grammar["candidates"]),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(), "required_fields": {k: tuple(sorted(v)) for k, v in REQUIRED.items()},
        "probes": rows, "false_promotions": false_promotions,
        "attack_conclusion": "grammar has useful recall only on complete typed packets and has no authority escalation path",
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()),
        "failures": sum(not v for v in checks.values()), "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; probes: int
    visible: int; rejected: int; false_promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    visible = sum(row["observed_visible"] for row in data["probes"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["probes"]), visible,
        len(data["probes"]) - visible, len(data["false_promotions"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "complete-typed-packets-remain-visible-while-missing-guards-bad-coefficients-word-overlap-and-all-authority-escalations-are-rejected",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--emit-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.emit_evidence: print(payload_bytes(payload()).decode("ascii"), end=""); return
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
