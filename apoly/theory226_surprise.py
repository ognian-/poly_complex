#!/usr/bin/env python3
"""Orthogonal source/surprise lane for Theory226."""
from __future__ import annotations

import argparse
import json

from theory226_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


def build(write=False):
    harmonic = load("theory226-harmonic-extension.json")
    planar = load("theory226-planar-completion.json")
    building = load("theory226-lie-w2.json")
    named = load("theory226-named-clients.json")
    squier = load("theory211-four-cell.json")
    solomon = load("theory166-thick-building-panel.json")
    source_ledger = load("theory182-source-ledger.json")

    sources = [
        {
            "id": "Squier-coherent-completion-port",
            "local_pin": {"path": "theory211-four-cell.json", "digest": squier["digest"]},
            "pin_grade": "immutable local lineage artifact; not a primary-source content hash",
            "consumed": (
                "critical branchings of a terminating/confluent presentation suggest generating "
                "higher coherence cells; Theory226 consumes this only on its frozen bounded ledger"),
            "withheld": ["context closure", "unbounded termination", "finite derivation type"],
        },
        {
            "id": "Solomon-Tits-Steinberg-port",
            "local_pin": {"path": "theory166-thick-building-panel.json", "digest": solomon["digest"]},
            "pin_grade": "immutable local lineage artifact; external theorem remains source-scoped",
            "consumed": "apartment top cycles and building top homology provide the representation-theoretic reading",
            "withheld": ["affine building", "lattice superrigidity", "global Langlands"],
        },
        {
            "id": "solid-dualizable-limit-port",
            "local_pin": {"path": "theory182-source-ledger.json", "digest": source_ledger["digest"]},
            "pin_grade": "immutable local ledger; referenced external URLs are not exact-version content pins",
            "consumed": "finite-free coordinates are a bounded solid/analytic-module client",
            "withheld": ["unbounded products", "unspecified v-descent", "arbitrary perfect modules"],
        },
    ]

    result = seal({
        "schema": "Theory226-orthogonal-source-surprise-lane-v1",
        "parents": {"harmonic": harmonic["digest"], "planar": planar["digest"],
                    "building": building["digest"], "named": named["digest"]},
        "source_ports": sources,
        "exact_surprises": [
            {
                "id": "T226-SURPRISE-GREEN-ROTATION",
                "statement": (
                    "The native Green inverse has rotation-commutator ranks (2,2), while "
                    "rotation saturation preserves both harmonic kernels and makes the Green inverse equivariant."),
                "authority": "bounded exact", "evidence": "theory226-harmonic-extension.json",
            },
            {
                "id": "T226-SURPRISE-D8-REGULAR",
                "statement": (
                    "The 16-dimensional building H1 restricts to the apartment normalizer D8 as "
                    "two regular representations; the relative character is 2Reg minus orientation."),
                "authority": "bounded exact", "evidence": "theory226-lie-w2.json",
            },
            {
                "id": "T226-SURPRISE-THREE-COMPLETION-SHAPES",
                "statement": (
                    "Fifty licensed normal-form edges repairing 58 peaks anti-unify into exactly "
                    "three cup/cap/rotation higher-cell shapes."),
                "authority": "bounded exact", "evidence": "theory226-planar-completion.json",
            },
        ],
        "proposed_meta_rule": {
            "name": "SaturateSymmetryBeforeCompletionOrQuotient",
            "shape": (
                "register the addressed action orbit -> saturate relations/overlaps -> form "
                "inverse, completion, quotient, or fold -> retain the action residual"),
            "supporting_clients": [
                "rotation-saturated Green transgression",
                "rotation-critical planar completion",
                "normalizer-equivariant apartment inclusion",
            ],
            "status": "three-client abductive schema; not a universal theorem",
            "counterfactuals": [
                "unsaturated Green commutator ranks are (2,2)",
                "deleting cup-rotation completion leaves 28 unjoinable peaks",
                "bare building quotient changes orbifold Euler by 49/48",
            ],
        },
        "cross_lineage_candidate": {
            "shape": "equivariant completion envelope",
            "shared_data": ["occurrence addresses", "finite action orbit", "local defect", "completion residual"],
            "nonidentifications": [
                "relation-energy ideal is not a rewriting congruence",
                "Squier cell is not a building apartment",
                "finite group action is not measurable globalization",
            ],
            "search_use": "high-value heuristic for ordering constructors and generating hostile controls",
            "authority": "manual proposal",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "four_parent_digests_valid": all(valid_digest(row) for row in (harmonic, planar, building, named)),
        "three_source_ports": len(sources) == 3,
        "every_source_withholds_scope": all(row["withheld"] for row in sources),
        "three_exact_surprises": len(result["exact_surprises"]) == 3
            and all(row["authority"] == "bounded exact" for row in result["exact_surprises"]),
        "Green_hostile_exact": harmonic["Green_transgression_theorem"]["identities"][
            "native_Green_commutator_ranks"] == [2, 2],
        "planar_hostile_exact": next(row for row in planar["hostile_schema_deletions"]
            if row["deleted_completion_family"] == "derived-cup-rotation-prism")[
                "unjoinable_critical_pairs"] == 28,
        "building_hostile_exact": building["hostile_controls"]["erase_stabilizers"]["defect"] == "49/48",
        "three_nonidentifications": len(result["cross_lineage_candidate"]["nonidentifications"]) == 3,
        "meta_rule_not_promoted": result["proposed_meta_rule"]["status"].endswith("not a universal theorem"),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory226-surprise-lane-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory226-surprise.json", result)
        write_json(ROOT / "theory226-surprise-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "surprises": [row["id"] for row in result["exact_surprises"]],
                      "meta_rule": result["proposed_meta_rule"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
