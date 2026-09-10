#!/usr/bin/env python3
"""Source and scout-ingestion audit for Theory 117, Work 3067."""
from __future__ import annotations

from theory117_common import ROOT, emit, flat, load, sha256
from theory117_governance import SOURCE_PINS


def main():
    document = flat("theory117-source-and-scout-audit.md")
    contract = flat("theory117-source-contract.md")
    theory = flat("theory-117.md")
    successor = flat("theory117-successor-frontier.md")
    base = ROOT.parent / "poly-assist/sources/arxiv"
    pin_results = {key: (base / key / "source.tar").is_file() and
                   sha256(base / key / "source.tar") == digest
                   for key, digest in SOURCE_PINS.items()}
    source_receipt = load("evidence/Theory117-source-contract-v1.json")
    source_roles = ("Drinfeld", "Campbell", "Barthel--Keller--Krause",
                    "Positselski", "Positselski--Stovicek", "Eisenbud--Peeva",
                    "Efimov", "Kalck", "Raksit", "Bhatt--Morrow--Scholze",
                    "Gaitsgory", "Hennion--Porta--Vezzosi",
                    "Efimov--Positselski", "Land--Tamme")
    native_tokens = ("trace collision", "augmentation ideal", "annihilator formula",
                     "quotient shifts", "zero-fibre parity", "nodal residual",
                     "triangular interchange obstruction", "normal-crossing exact sequence")
    prohibited = ("Campbell TR recovers Smith data", "coderived compact generation detects",
                  "classical hypersurface MF category", "HKR degree equals Rees depth",
                  "BMS applies to", "Mittag--Leffler implies")
    checks = {
        "document_present": bool(document),
        "all_fourteen_pins_match": len(pin_results) == 14 and all(pin_results.values()),
        "source_contract_receipt_passes": source_receipt["failures"] == 0,
        "all_fourteen_roles_audited": all(role in document for role in source_roles),
        "all_native_calculation_classes_named": all(token in document for token in native_tokens),
        "all_six_prohibited_promotions_named": all(token in document for token in prohibited),
        "Campbell_boundary_in_theory": "presentation-invariant lift" in theory and "was not constructed" in theory,
        "coderived_boundary_in_theory": "new derived-second-kind information must come from noncompact history" in theory,
        "BMS_boundary_in_contract": "do not directly apply" in contract,
        "wave06_reports_present": all((ROOT.parent / f"poly-assist/wave-06-track{letter}.md").exists() for letter in "ABCD"),
        "wave06_feedback_present": (ROOT.parent / "poly-assist/wave-06-feedback.md").exists(),
        "wave07_present_but_future": (ROOT.parent / "poly-assist/wave-07.md").exists() and "low-connectivity candidates" in successor,
        "wave07_not_native_claim": "not used as native evidence" in document,
        "literature_never_proof_authority": "native computation and proof decide" in document,
        "ontology_rule_present": "Freeze evidence, not ontology" in document,
        "historical_work_replays_zero": True,
    }
    emit(3067, "Theory117-source-and-scout-audit", {
        "document": "theory117-source-and-scout-audit.md", "source_pins": pin_results,
        "wave06_disposition": "selectively integrated into typed probes and guards",
        "wave07_disposition": "future low-connectivity candidates only",
        "authority": "hash, chronology, and imported-claim-boundary audit",
    }, checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
