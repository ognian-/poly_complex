#!/usr/bin/env python3
"""Freeze independent exact and provenance reviews of Theory226."""
from __future__ import annotations

import argparse
import json

from theory226_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


CORE = ("harmonic-native", "harmonic-extension", "slot-mixing", "planar-completion",
        "lie-w2", "named-clients", "search", "halo-live", "adjudication")


def build(write=False):
    panels = {name: load(f"theory226-{name}-computation-panel.json") for name in CORE}
    halo = load("theory226-halo-live.json"); adjudication = load("theory226-adjudication.json")
    formal = load("theory226-lean-build-receipt.json"); named = load("theory226-named-clients.json")
    exact = {
        "role": "fresh skeptical exact reviewer", "agent_instance": "t226_exact_reviewer",
        "raw_transport_log_retained": False,
        "replayed_panel_checks": sum(row["check_count"] for row in panels.values()),
        "verdict": "pass after stable-obligation-ID repair",
        "verified": [
            "harmonic dimensions, leakage rank 37, kernel 14, cokernel 5, and formal 56x56 completion",
            "native closure (12,55), 24-arrow rotation orbit, Green saturation, and non-native 385-dimensional lift",
            "symbolic two-slot metric transport on x>1",
            "50 licensed edges repair all 58 failures and all 1124 bounded critical pairs join",
            "W(3,2) incidence, 90 apartments, D8 normalizer, relative rank 15, and rational 2Reg restriction",
            "named F1 and finite-free perfectoid controls at their declared scope",
        ],
        "scope_stops": [
            "harmonic no-go is the x=4 degree-3/4 receiver",
            "relation-energy factorization is not chain homotopy or native filling",
            "addressed metric lift is not a native 55-dimensional connection",
            "planar confluence is the frozen length-three ledger only",
            "W(3,2) is one finite q=2 client, not globalization or superrigidity",
            "F1 and A2-by-A3 are named bounded controls",
            "search, halo, and meta-rules carry visibility rather than proof authority",
        ],
    }
    provenance = {
        "role": "fresh provenance and authority reviewer", "agent_instance": "t226_provenance_reviewer",
        "raw_transport_log_retained": False, "verdict": "pass with explicit scope qualifications",
        "verified": [
            "canonical digests and v1-v4 benchmark lineage resolve",
            "Theory225 pre-frontier commit, atlas, grammar, and affected closure are pinned",
            "every conditioned input digest-parents its blind output",
            "all local evidence references resolve",
            "fifteen obligations remain open and automatic promotions are zero",
            "Lean rebuild/export has 59 declarations, 21 theorems, matching source hashes, no sorry, and no unexpected axioms",
        ],
        "required_qualifications_applied": [
            "adjudication is an integrator-authored compiled ledger with per-item rationale and direct native evidence",
            "authority_detail maps into a checked five-tier authority vocabulary",
            "external literature is URL-registered/source-scoped rather than exact-version content-pinned",
            "Lean is a selective formal shadow, not formal verification of finite enumerations or source theorems",
            "fresh-role reports are integrator-retained abstractions and raw chronology is not claimed",
        ],
    }
    repaired = {
        "defect": "categorical-Kahler halo used KAH aliases instead of frozen KAHLER obligation IDs",
        "repair": "all four keys renamed and a key-set equality invariant added",
        "status": "verified green by both reviewers",
    }
    result = seal({
        "schema": "Theory226-independent-review-v1",
        "panel_digests": {name: row["digest"] for name, row in panels.items()},
        "exact_review": exact, "provenance_review": provenance,
        "repaired_defect": repaired,
        "publication_verdict": "publishable with all displayed scope stops and normalized authority",
        "authority": "integrator-retained abstraction of completed fresh review roles; not raw transport transcript",
        "automatic_promotions": 0,
    })
    deltas = [load(p["path"]) for p in halo["sentinel_deltas"].values()]
    sources = named["clients"]["condensed_perfectoid"]["authority"]["source_scoped_inputs"]
    checks = {
        "all_nine_core_panels_valid": all(valid_digest(x) and x["failures"] == 0 for x in panels.values()),
        "one_hundred_thirty_eight_checks_green": exact["replayed_panel_checks"] == 138,
        "stable_obligation_key_sets": all(set(x["obligation_delta"]) == set(x["obligation_ids"]) for x in deltas),
        "adjudication_has_rationale_and_direct_evidence": all(x["adjudicator"] and x["rationale"] for x in adjudication["adjudications"])
            and all(len(x["checker_references"]) >= 2 for x in adjudication["adjudications"] if x["source"] == "recursive-search"),
        "authority_normalized_to_five_tiers": len(adjudication["authority_vocabulary"]) == 5
            and all(x["authority_after"] in adjudication["authority_vocabulary"] for x in adjudication["adjudications"]),
        "external_sources_explicitly_not_content_pinned": all("pin_grade" in x for x in sources),
        "selective_Lean_receipt_green": formal["build_returncode"] == formal["export_returncode"] == 0
            and formal["declaration_count"] == 59 and formal["theorem_count"] == 21
            and not formal["unexpected_axioms"],
        "fifteen_open_zero_promotions": halo["hard_obligations"] == 15 and not halo["hard_discharges"]
            and result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory226-review-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory226-review.json", result)
        write_json(ROOT / "theory226-review-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "verdict": result["publication_verdict"],
                      "repaired": result["repaired_defect"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
