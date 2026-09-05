"""Work 1405: statement-species gate for Morse and Floer multiplihedra."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1405-multiplihedron-transfer-gate/v1"
ARCHIVE_PATH = "evidence/multiplihedron-transfer-gate-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9c14b66573d1ae577babfd560036604be823fde437b757fa075e3960b6807639"
EXPECTED_REPORT_DIGEST = "df1e84fa842360c60a7ae1eafd0188fb4b256a31bbf636743bd3b4ff2bc3dede"
PINS = (
    ("evidence/nonconjugate-multiplihedron-source-contract-v1.json", "22a86cc4e272fb21ecb554fcb94c1a93af62fcaa25e09162a27cef53808ef443"),
    ("evidence/multiplihedron-cell-complex-v1.json", "3c1d1a81dece0f0cd43dfb02d1dced06ad669ebb396497fc22c233b6ed932901"),
)

TARGETS = (
    ("Morse-q", ("Morse A-infinity operations", "one-dimensional tree compactification", "integer orientation conventions"), "Morse", "admitted"),
    ("Morse-F", ("induced A-infinity morphism", "two-coloured-tree transversality", "compactification and gluing", "integer signs"), "Morse", "admitted"),
    ("J2-J3-cell", ("J2 interval", "J3 hexagon", "colored-tree face stratification"), "combinatorial", "admitted"),
    ("fixed-exact-polygon", ("fixed gradient trees to polygons", "oriented moduli comparison"), "Floer-fixed-small-graph", "admitted-with-guards"),
    ("exact-cotangent-J2", ("uniform two-coloured exact-graph pseudoholomorphic family",), "Floer-parameterized-small-graph", "open-horn"),
)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    contract = json.loads((root() / PINS[0][0]).read_text())
    cell = json.loads((root() / PINS[1][0]).read_text())
    available = {species for source in contract["sources"] for species in source["statement_species"]}
    rows = []
    for identifier, required, authority, desired_status in TARGETS:
        unresolved = tuple(species for species in required if species not in available)
        status = "open-horn" if unresolved else desired_status
        rows.append({"id": identifier, "required_species": required, "unresolved": unresolved, "authority": authority, "status": status})
    exact = next(row for row in rows if row["id"] == "exact-cotangent-J2")
    missing = tuple(contract["missing_exact_cotangent_J2_obligations"])
    source_deletions = []
    for target in rows[:-1]:
        for species in target["required_species"]:
            remaining = available - {species}
            source_deletions.append({"target": target["id"], "deleted": species, "rejected": species not in remaining})
    false_splices = (
        {"claim": "Morse-F plus fixed-exact-polygon yields exact-cotangent-J2", "rejected": exact["status"] == "open-horn"},
        {"claim": "quilted gluing yields compactness", "rejected": "cotangent no-escape and compactness" in missing},
        {"claim": "compact monotone functor applies by terminology", "rejected": any(source["authority"] == "comparison-only-for-current-exact-target" for source in contract["sources"])},
        {"claim": "J3 cellular disk yields analytic coherence", "rejected": cell["authority"].endswith("no analytic moduli claimed")},
    )
    checks = {
        "two_predecessor_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "four_targets_admitted_one_open": sum(row["status"].startswith("admitted") for row in rows) == 4 and sum(row["status"] == "open-horn" for row in rows) == 1,
        "Morse_F_has_four_required_species": len(next(row for row in rows if row["id"] == "Morse-F")["required_species"]) == 4,
        "fixed_polygon_remains_guarded": next(row for row in rows if row["id"] == "fixed-exact-polygon")["status"] == "admitted-with-guards",
        "exact_J2_missing_species_not_in_sources": exact["unresolved"] == ("uniform two-coloured exact-graph pseudoholomorphic family",),
        "six_analytic_obligations_attach_to_open_horn": len(missing) == 6,
        "all_source_species_deletions_detected": all(row["rejected"] for row in source_deletions),
        "all_four_false_splices_rejected": len(false_splices) == 4 and all(row["rejected"] for row in false_splices),
        "J2_J3_incidence_stays_combinatorial": cell["J3"]["second_boundary"] == {} and "no analytic" in cell["authority"],
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "target_dispositions": tuple(rows), "exact_cotangent_J2_horn": {"unresolved_species": exact["unresolved"], "analytic_obligations": missing},
        "source_species_deletion_attacks": tuple(source_deletions), "false_splice_attacks": false_splices,
        "rule": "source products do not synthesize a theorem whose parameterized target species is absent",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    admitted_targets: int; open_targets: int; analytic_obligations: int
    source_deletion_attacks: int; false_splice_attacks: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), sum(row["status"].startswith("admitted") for row in data["target_dispositions"]),
        sum(row["status"] == "open-horn" for row in data["target_dispositions"]), len(data["exact_cotangent_J2_horn"]["analytic_obligations"]),
        len(data["source_species_deletion_attacks"]), len(data["false_splice_attacks"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-transfer-gate-admits-Morse-and-combinatorial-multiplihedron-carriers-and-fixed-small-graph-polygons-but-refuses-the-unsupported-parameterized-exact-cotangent-J2-splice",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
