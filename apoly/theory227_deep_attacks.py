#!/usr/bin/env python3
"""The two structurally triggered Theory227 deep-attack packets."""
from __future__ import annotations

import argparse
import json

from theory227_common import ROOT, finalize_panel, load, seal, write_json


def build(write=False):
    harmonic = load("theory227-harmonic-receiver.json")
    building = load("theory227-building-overlap.json")
    attacks = [
        {
            "attack_id": "T227-DEEP-KAHLER",
            "client": "categorical-kahler", "trigger": "exact obstruction sharpens target",
            "construction": "full 24-address rotation orbit, curved relation-Dirac, leakage factor, moment audit, and native closure/pruning",
            "positive": {
                "address_orbit": 24, "curvature_ranks": [6, 4],
                "leakage_profile": [51, 144, 39, 12, 105],
                "formal_completion_dimension": 156,
            },
            "obstruction": (
                "No same-carrier native harmonic receiver survives all cups, caps, and rotation: "
                "native closure is (12,55), strict harmonic pruning is (0,3), and a projector-natural "
                "cap-cup repair would have to inject six correction directions into four."),
            "source_license": "absent; occurrence and formal-cone alternatives are not source DG generators",
            "unresolved": ["source doubled-quiver presentation", "fixed theta and star",
                           "native auxiliary action", "positive/universal completion descent",
                           "target nonlinear moment asymmetry"],
            "authority": "bounded exact obstruction",
        },
        {
            "attack_id": "T227-DEEP-LIE",
            "client": "discrete-lie", "trigger": "new output type matches equivariant-chain and apartment-overlap obligations",
            "construction": "Ind_C4^D8 source span composed with the complete finite W(3,3) apartment census",
            "positive": {
                "building_counts": [40, 40, 160, 1620], "homology_ranks": [81, 80],
                "normalizer_extension": [4, 32, 8], "apartment_nerve_connected": True,
            },
            "obstruction": (
                "The apartment normalizer is a nonsplit extension by C2^2; its pointwise kernel acts "
                "nontrivially on ambient H1. Replacing it by visible D8 destroys globalization data."),
            "source_change": "the induced source has two components and retains the frozen source only as one addressed coset",
            "unresolved": ["measurable boundary datum", "all-apartment analytic compatibility",
                           "ambient building morphism", "covolume/arithmeticity"],
            "authority": "finite exact construction and obstruction",
        },
    ]
    result = seal({
        "schema": "Theory227-deep-attack-packets-v1",
        "parents": {"harmonic": harmonic["digest"], "building": building["digest"]},
        "budget": {"cap": 2, "used": 2, "clients": [row["client"] for row in attacks]},
        "attacks": attacks,
        "independent_scratch_receipts": {
            "harmonic_audit_sage_sha256": "d48df5cc9d2b3cac23bcaf78e45f40892b6fe2f940ec75a04ddb276462560d27",
            "harmonic_audit_json_sha256": "20f8984a2754bc79fcf9c91cf19145d236941fbf9e3ec4cfbaa8288797212963",
            "building_exact_json_sha256": "562298e14dae5e32a312d9688670b00e0223e4198371a2fc1bfe4778f13e2975",
            "planar_exact_json_sha256": "f74707c7a9f80e3991a52ebaccad2268aacb12f478e93d3e212c9a362f57b39c",
            "authority": "fresh-agent independent reconstruction; scratch hashes are provenance receipts, not repository dependencies",
        },
        "hard_discharges": [], "automatic_promotions": 0,
    })
    checks = {
        "exactly_two_attacks": len(attacks) == result["budget"]["cap"] == result["budget"]["used"] == 2,
        "distinct_clients": len(set(result["budget"]["clients"])) == 2,
        "harmonic_profile_current": harmonic["exact"]["cap_safe_core"]["leakage_rank"] == 39
            and harmonic["exact"]["strict_native_subreceiver"]["terminal_dimensions"] == [0, 3],
        "harmonic_source_debt_explicit": harmonic["source_license_verdict"]["status"] == "not supplied",
        "building_profile_current": building["combinatorics"]["apartments"] == 1620
            and building["exact"]["relative"]["homology"] == ["0", "Z^80", "0", "0"],
        "building_nonsplit": not building["exact"]["D8_complement_exists"],
        "all_attacks_retain_unresolved": all(row["unresolved"] for row in attacks),
        "no_discharges_or_promotions": not result["hard_discharges"] and result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory227-deep-attacks-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory227-deep-attacks.json", result)
        write_json(ROOT / "theory227-deep-attacks-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "attacks": result["budget"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
