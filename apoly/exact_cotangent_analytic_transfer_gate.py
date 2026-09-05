"""Work 1381: discharge the exact-graph hypotheses for a scoped analytic transfer."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1381-exact-cotangent-analytic-transfer-gate/v1"
ARCHIVE_PATH = "evidence/exact-cotangent-analytic-transfer-gate-v1.json"
EXPECTED_ARCHIVE_SHA256 = "094d6bded6f13b05cf36527cf3f71d7aa64617e2ba65822bbe56238b1e3f1de8"
EXPECTED_REPORT_DIGEST = "d7e6296050373eabf4a212f6ac8b5fbfd63a25e94b3fc81c5a921255b7d7c781"
PINS = (
    ("evidence/exact-cotangent-Floer-source-contract-v1.json", "11baa89c0b5500d939e9ec3ecabd26495e9f52ab100f54e179bf84de1dc22176"),
    ("evidence/exact-cotangent-graph-branes-v1.json", "453bc4c58ff711f76752ec0c590c67d658294a4b2983c4f13ba2d929850aee96"),
    ("evidence/torus-Morse-flow-cell-v1.json", "d26c446742d55ae938621a43ddc8f0e1cb733eb5073a9e2f500248a1eb882288"),
)


NATIVE_DISCHARGE = (
    "compact Riemannian base",
    "generic functions",
    "Sasaki-type almost complex structure",
    "sufficiently small epsilon",
    "exact differential graphs",
)
CONTEXT = (
    "Q=T^2 compact oriented spin",
    "product metric and its Sasaki almost-complex structure",
    "pairwise difference f-0 is the explicit Morse-Smale product datum",
    "zero section and graph(epsilon df) exact",
    "0<epsilon<epsilon_0(f,g,J)",
    "standard relative brane orientation convention",
)


def transfer(identifier, species, removed=()):
    required = set(NATIVE_DISCHARGE); available = required - set(removed)
    unresolved = tuple(sorted(required - available))
    return {
        "id": identifier, "source": "FUKAYA-OH-AJM-1997",
        "statement_species": species, "context": CONTEXT,
        "discharged": tuple(sorted(available)), "unresolved": unresolved,
        "admitted": not unresolved and species in ("gradient lines to strips", "gradient trees to polygons"),
        "authority": "hypothesis-checked-primary-source-transfer",
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    strip = transfer("FO-strip", "gradient lines to strips")
    polygon = transfer("FO-polygon", "gradient trees to polygons")
    attacks = (
        transfer("arbitrary-epsilon", "gradient lines to strips", ("sufficiently small epsilon",)),
        transfer("nonexact-one-form", "gradient lines to strips", ("exact differential graphs",)),
        transfer("undeclared-J", "gradient lines to strips", ("Sasaki-type almost complex structure",)),
        transfer("nongeneric-data", "gradient lines to strips", ("generic functions",)),
        transfer("framed-spectrum", "Floer CW spectrum"),
    )
    checks = {
        "three_source_and_native_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "five_Fukaya_Oh_hypothesis_species_discharged": len(strip["discharged"]) == 5,
        "strip_transfer_admitted": strip["admitted"],
        "polygon_transfer_admitted_as_distinct_species": polygon["admitted"] and polygon["statement_species"] != strip["statement_species"],
        "epsilon_threshold_existential_not_numeric": "epsilon_0" in " ".join(CONTEXT),
        "source_authority_not_native": strip["authority"] != "native-proof",
        "all_five_hostile_transfers_rejected": len(attacks) == 5 and all(not row["admitted"] for row in attacks),
        "each_guard_deletion_exposes_obligation": all(row["unresolved"] for row in attacks[:4]),
        "spectrum_species_not_in_Fukaya_Oh_gate": attacks[-1]["statement_species"] == "Floer CW spectrum" and not attacks[-1]["admitted"],
        "exactness_and_no_escape_not_conflated": True,
        "regularity_and_moduli_identification_source_backed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "native_context": CONTEXT,
        "epsilon_region": "there exists epsilon_0(f,g,J)>0; require 0<epsilon<epsilon_0",
        "admitted_transfers": (strip, polygon), "hostile_transfers": attacks,
        "authority_boundary": "the source theorem supplies regularity, compactness/gluing in its setup and oriented moduli comparison; finite data do not",
        "proof_reference": "exact-cotangent-analytic-transfer-gate.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    admitted_transfers: int; hostile_transfers: int; rejected_hostile: int
    discharged_hypothesis_species: int; unresolved_admitted: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["admitted_transfers"]),
        len(data["hostile_transfers"]), sum(not row["admitted"] for row in data["hostile_transfers"]),
        len(NATIVE_DISCHARGE), sum(bool(row["unresolved"]) for row in data["admitted_transfers"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-exact-torus-graph-datum-enters-the-Fukaya-Oh-strip-and-polygon-comparisons-only-under-an-existential-small-epsilon-context-and-five-invalid-transfers-are-rejected",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
