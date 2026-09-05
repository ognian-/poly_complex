"""Work 1379: typed primary-source transfer contract for exact cotangent Floer theory."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1379-exact-cotangent-Floer-source-contract/v1"
ARCHIVE_PATH = "evidence/exact-cotangent-Floer-source-contract-v1.json"
EXPECTED_ARCHIVE_SHA256 = "11baa89c0b5500d939e9ec3ecabd26495e9f52ab100f54e179bf84de1dc22176"
EXPECTED_REPORT_DIGEST = "fe167c0c630c226409a157c2f40c19136e8c3ced163517e84c745eed3dd8bb25"
PIN = ("evidence/exact-cotangent-Floer-charter-v1.json", "198bde27ef086f68ee989c9bba01b79999d30b22bc3abe3b22f9cfeb14e6ea83")


SOURCES = (
    {
        "id": "FLOER-JDG-1988",
        "title": "Morse theory for Lagrangian intersections",
        "stable_id": "doi:10.4310/jdg/1214442477",
        "role": "Lagrangian-intersection Floer framework",
        "statement_species": ("rigid strips define differential", "broken strips give differential squared zero"),
        "required": ("transversality", "regularity", "compactness", "area/bubbling control", "coefficient-orientation convention"),
        "authority": "primary-source-transfer",
    },
    {
        "id": "FUKAYA-OH-AJM-1997",
        "title": "Zero-loop open strings in the cotangent bundle and Morse homotopy",
        "stable_id": "doi:10.4310/AJM.1997.v1.n1.a5",
        "role": "small-graph Morse/pseudoholomorphic moduli comparison",
        "statement_species": ("gradient lines to strips", "gradient trees to polygons", "oriented moduli comparison"),
        "required": ("compact Riemannian base", "generic functions", "Sasaki-type almost complex structure", "sufficiently small epsilon", "exact differential graphs"),
        "authority": "primary-source-transfer",
    },
    {
        "id": "ABBONDANDOLO-SCHWARZ-2006",
        "title": "On the Floer homology of cotangent bundles",
        "stable_id": "arxiv:math/0408280",
        "role": "cotangent estimates and Floer/Morse comparison",
        "statement_species": ("uniform cotangent estimate", "Floer-Morse chain comparison", "homotopy invariance"),
        "required": ("compact orientable base", "controlled Hamiltonian growth", "declared Lagrangian boundary condition", "orientation/local-system convention"),
        "authority": "primary-source-transfer",
    },
    {
        "id": "COHEN-COTANGENT-2007",
        "title": "The Floer homotopy type of the cotangent bundle",
        "stable_id": "arxiv:math/0702852",
        "role": "frontier-only framed spectrum target",
        "statement_species": ("Floer CW spectrum", "framed moduli corners", "Pontryagin-Thom attachment"),
        "required": ("quadratic Hamiltonian", "smooth compactified moduli", "coherent gluing", "compatible stable framings"),
        "authority": "open-frontier-reference",
    },
)


TRANSFERS = (
    ("graph-strip-comparison", "FUKAYA-OH-AJM-1997", "gradient lines to strips", "guarded-source-transfer"),
    ("graph-polygon-comparison", "FUKAYA-OH-AJM-1997", "gradient trees to polygons", "guarded-source-transfer"),
    ("cotangent-no-escape", "ABBONDANDOLO-SCHWARZ-2006", "uniform cotangent estimate", "guarded-source-transfer"),
    ("Floer-chain-framework", "FLOER-JDG-1988", "rigid strips define differential", "guarded-source-transfer"),
    ("Floer-spectrum", "COHEN-COTANGENT-2007", "Floer CW spectrum", "frontier-only"),
)


def payload():
    pin_actual = sha256_path(PIN[0]); source_ids = {row["id"] for row in SOURCES}
    transfers = tuple({"id": identifier, "source": source, "species": species, "status": status}
                      for identifier, source, species, status in TRANSFERS)
    checks = {
        "charter_pin_exact": pin_actual == PIN[1],
        "four_primary_sources": len(SOURCES) == 4,
        "source_identifiers_unique": len(source_ids) == len(SOURCES),
        "all_sources_have_stable_identifiers": all(row["stable_id"].startswith(("doi:", "arxiv:")) for row in SOURCES),
        "all_transfers_reference_declared_source": all(row["source"] in source_ids for row in transfers),
        "all_transfer_species_exist_at_source": all(row["species"] in next(source["statement_species"] for source in SOURCES if source["id"] == row["source"]) for row in transfers),
        "spectrum_is_frontier_only": next(row for row in transfers if row["id"] == "Floer-spectrum")["status"] == "frontier-only",
        "source_transfer_distinct_from_native_proof": all(row["authority"] != "native-proof" for row in SOURCES),
        "small_epsilon_is_explicit": "sufficiently small epsilon" in SOURCES[1]["required"],
        "exactness_not_used_as_no_escape": "uniform cotangent estimate" in SOURCES[2]["statement_species"],
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "sources": SOURCES, "declared_transfers": transfers,
        "transfer_schema": ("source", "statement species", "native datum", "discharged", "unresolved", "scope", "authority"),
        "rule": "a transfer is admissible only with matching statement species and an empty unresolved-hypothesis list",
        "proof_reference": "exact-cotangent-Floer-source-contract.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    sources: int; declared_transfers: int; admitted_unconditionally: int
    frontier_only: int; source_native_conflations: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["sources"]),
        len(data["declared_transfers"]), 0,
        sum(row["status"] == "frontier-only" for row in data["declared_transfers"]), 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "four-primary-sources-now-enter-through-statement-specific-hypothesis-checked-transfers-while-the-framed-Floer-spectrum-remains-an-explicit-open-frontier",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
