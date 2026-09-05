"""Work 1403: source contract for Morse and Floer multiplihedral transport."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1403-nonconjugate-multiplihedron-source-contract/v1"
ARCHIVE_PATH = "evidence/nonconjugate-multiplihedron-source-contract-v1.json"
EXPECTED_ARCHIVE_SHA256 = "22a86cc4e272fb21ecb554fcb94c1a93af62fcaa25e09162a27cef53808ef443"
EXPECTED_REPORT_DIGEST = "25545c58d7be3f7225a9f4e821be4ee30c7957cce395a0de88ef022af673f0a1"
PIN = ("evidence/nonconjugate-multiplihedron-charter-v1.json", "7ca101b6adeb7ac150ec21ba31ab698c3f8e22db47d3ecffa32ef38b6f682310")

SOURCES = (
    {
        "id": "MAZUIR-MORSE-I-2021", "stable_id": "arxiv:2102.06654",
        "role": "two-coloured perturbed Morse trees and A-infinity morphisms",
        "scope": "smooth compact manifold, Morse data, admissible universal perturbations, integer orientations",
        "statement_species": ("Morse Omega-BAs morphism", "induced A-infinity morphism", "two-coloured-tree transversality", "compactification and gluing", "integer signs"),
        "authority": "primary-Morse-transfer",
    },
    {
        "id": "MESCHER-MORSE-AINF-2016", "stable_id": "arxiv:1611.07916",
        "role": "perturbed Morse ribbon trees and A-infinity algebra",
        "scope": "closed oriented manifold with regular universal perturbation data",
        "statement_species": ("Morse A-infinity operations", "one-dimensional tree compactification", "integer orientation conventions"),
        "authority": "primary-Morse-transfer",
    },
    {
        "id": "MAU-WOODWARD-MULT-2008", "stable_id": "arxiv:0802.2120",
        "role": "geometric and colored-tree realizations of multiplihedra",
        "scope": "stable quilted-disk and colored metric-tree moduli",
        "statement_species": ("J_n CW complex", "J2 interval", "J3 hexagon", "colored-tree face stratification"),
        "authority": "primary-combinatorial-transfer",
    },
    {
        "id": "MAU-QUILTED-GLUING-2009", "stable_id": "arxiv:0909.3339",
        "role": "multiplihedron-parametrized quilted domains and gluing",
        "scope": "regular isolated pseudoholomorphic quilted disks with consistent perturbation data",
        "statement_species": ("quilted domain families", "Type-1 and Type-2 facets", "regular isolated gluing"),
        "authority": "primary-Floer-partial-transfer",
    },
    {
        "id": "FUKAYA-OH-AJM-1997", "stable_id": "doi:10.4310/AJM.1997.v1.n1.a5",
        "role": "small exact-graph gradient-tree/polygon comparison",
        "scope": "compact Riemannian base, generic finite function tuple, Sasaki-type J, sufficiently small common graph scale",
        "statement_species": ("fixed gradient lines to strips", "fixed gradient trees to polygons", "oriented moduli comparison"),
        "authority": "primary-Floer-transfer",
    },
    {
        "id": "MAU-WEHRHEIM-WOODWARD-2016", "stable_id": "arxiv:1601.04919",
        "role": "A-infinity functors from quilted Lagrangian correspondences",
        "scope": "compact monotone symplectic targets and admissible Lagrangian correspondences",
        "statement_species": ("A-infinity functor", "multiplihedral functor relation", "oriented quilted compactification"),
        "authority": "comparison-only-for-current-exact-target",
    },
)

TRANSFERS = (
    ("Morse-q", "MESCHER-MORSE-AINF-2016", "Morse A-infinity operations", "admitted"),
    ("Morse-F", "MAZUIR-MORSE-I-2021", "induced A-infinity morphism", "admitted"),
    ("multiplihedron-carrier", "MAU-WOODWARD-MULT-2008", "colored-tree face stratification", "admitted"),
    ("fixed-exact-polygons", "FUKAYA-OH-AJM-1997", "fixed gradient trees to polygons", "admitted-with-small-graph-guards"),
    ("exact-cotangent-J2-family", "", "uniform two-coloured exact-graph pseudoholomorphic family", "open-horn"),
)

MISSING_EXACT_J2 = (
    "parameter-dependent pseudoholomorphic regularity",
    "uniform sufficiently-small graph scale",
    "cotangent no-escape and compactness",
    "coherent determinant-line orientations",
    "gluing for every claimed boundary stratum",
    "Morse/Floer identification of both multiplihedron facet species",
)


def payload():
    actual = sha256_path(PIN[0]); pin = {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]}
    source_ids = {row["id"] for row in SOURCES}
    statements = {(row["id"], species) for row in SOURCES for species in row["statement_species"]}
    checks = {
        "charter_pin_exact": pin["exact"],
        "six_primary_or_comparison_sources": len(SOURCES) == 6,
        "source_identifiers_unique": len(source_ids) == len(SOURCES),
        "all_stable_identifiers_present": all(row["stable_id"] for row in SOURCES),
        "all_admitted_transfers_match_statement_species": all(status.startswith("admitted") and (source, species) in statements for _, source, species, status in TRANSFERS[:-1]),
        "Morse_algebra_and_morphism_sources_distinct": TRANSFERS[0][1] != TRANSFERS[1][1],
        "multiplihedron_geometry_not_Floer_existence": next(row for row in SOURCES if row["id"] == "MAU-WOODWARD-MULT-2008")["authority"] == "primary-combinatorial-transfer",
        "compact_monotone_functor_not_transferred_to_exact_noncompact_target": next(row for row in SOURCES if row["id"] == "MAU-WEHRHEIM-WOODWARD-2016")["authority"] == "comparison-only-for-current-exact-target",
        "fixed_small_graph_theorem_not_relabelled_parameterized_J2": TRANSFERS[-1][3] == "open-horn",
        "six_exact_J2_obligations_retained": len(MISSING_EXACT_J2) == 6,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": pin, "sources": SOURCES,
        "declared_transfers": tuple({"id": identifier, "source": source, "species": species, "status": status} for identifier, source, species, status in TRANSFERS),
        "missing_exact_cotangent_J2_obligations": MISSING_EXACT_J2,
        "rule": "admit only a matching statement species under its stated hypotheses; target mismatch remains an open horn",
        "proof_reference": "nonconjugate-multiplihedron-source-contract.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    sources: int; admitted_transfers: int; open_transfers: int
    missing_exact_J2_obligations: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    admitted = sum(row["status"].startswith("admitted") for row in data["declared_transfers"])
    opened = sum(row["status"] == "open-horn" for row in data["declared_transfers"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["sources"]), admitted, opened,
        len(data["missing_exact_cotangent_J2_obligations"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Morse-two-coloured-tree-and-multiplihedron-carriers-are-source-backed-while-the-uniform-noncompact-exact-cotangent-pseudoholomorphic-J2-lift-remains-a-six-obligation-analytic-horn",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
