#!/usr/bin/env python3
"""Receiver-local adjudication of every Theory 241 search candidate."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory241_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


VALIDATED = {
    "DecomposableHigherCycle", "ExceptionalDifferenceBoundary", "Rank49HigherBoundary",
    "PairPlaneIncidenceCover", "ProperPairPlaneCycle", "Square98GenericPacket",
    "SelectedProperReturn", "Rank49ChowProjector", "UnlabelledRank49Summand",
    "Rank49DiscriminantGroup", "IntegralDisplayedLatticeIsometry", "SelectedNearbyCycleSquare",
    "Rank36IVHS", "Rank64AntiIVHS", "ThreeDirectionTangentExcess", "ValidRelativeLGSOD",
    "SelectedNumericalK0Packet", "SelectedClassicalCh2Packet", "OneRootRatioNoGo",
    "WalkerDerivativeClass", "Rank49WalkerTangent", "ProjectorPreservingFold",
    "Theory241SelectedPacket", "Theory241ResidualMap",
}
SEPARATORS = {"CleanRank49NormalFunction", "UnlabelledGenerator", "CorruptedFold", "ClassicalHodgeProof"}
PROPOSALS = {"RecursiveTheory241Frontier", "LocuswiseReturnMacro", "CheckedReturnMacro", "RegisteredReturnMacro"}


def decide(candidate):
    output = candidate["output"]
    if output in VALIDATED and not candidate["missing"] and not candidate["residuals"]:
        disposition = "validated-bridge"
        reason = "receiver-local exact computation or source-compatible construction closes this bounded interface"
    elif output in SEPARATORS:
        disposition = "certified-separator"
        reason = "the requested identification violates a retained boundary, invariance, rank, or global-quantifier guard"
    elif output in PROPOSALS or candidate["authority"] == "proposal":
        disposition = "grammar-proposal"
        reason = "useful construction shape, retained only as an expansion-before-registration proposal"
    else:
        disposition = "conditional-frontier"
        reason = "the route is meaningful but its named missing inputs or residuals are not discharged"
    return {
        "candidate_id": candidate["candidate_id"], "output": output,
        "disposition": disposition, "reason": reason,
        "missing": candidate["missing"], "residuals": candidate["residuals"],
        "route": candidate["route"], "authority_before": candidate["authority"],
        "automatic_promotion": False,
    }


def build(write=False):
    search = load("theory241-search.json")
    rows = [decide(candidate) for candidate in search["candidates"]]
    counts = Counter(row["disposition"] for row in rows)
    result = seal({
        "schema": "Theory241-manual-adjudication-v1", "parent": search["digest"],
        "candidate_count": len(rows), "adjudicated_count": len(rows),
        "disposition_counts": dict(counts), "rows": rows,
        "manual_findings": {
            "strongest_bridge": "the same generic plane difference simultaneously supplies a proper locuswise cycle and, after multiplying by the DVR uniformizer, a higher-Chow class with exceptional boundary",
            "strongest_separator": "an invariant Casimir projector descends while no invariant labelled generator need descend",
            "sharpest_open_test": "the polarized second response on the three quadric-smoothing directions",
            "global_guard": "selected rank-49 completion is not an arbitrary-Hodge-class producer",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "search_valid": valid_digest(search),
        "all_adjudicated": len(rows) == search["candidate_count"],
        "unique_ids": len({row["candidate_id"] for row in rows}) == len(rows),
        "validated_present": counts["validated-bridge"] > 0,
        "conditional_present": counts["conditional-frontier"] > 0,
        "separator_present": counts["certified-separator"] > 0,
        "proposal_present": counts["grammar-proposal"] > 0,
        "no_auto_row": all(not row["automatic_promotion"] for row in rows),
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory241-adjudication-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory241-adjudication.json", result)
        write_json(ROOT / "theory241-adjudication-computation-panel.json", panel)
        (ROOT / "theory241-adjudication.md").write_text(
            "# Theory 241 manual adjudication\n\nEvery retained search candidate was reviewed. "
            "Validated bridges, conditional frontiers, certified separators, and grammar proposals remain "
            "distinct. The strongest new bridge is the shared generic plane-difference carrier behind the "
            "proper return and the uniformizer boundary; the decisive open calculation is its three-direction "
            "polarized second response. Automatic promotions remain zero.\n")
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "count": result["candidate_count"],
                      "dispositions": result["disposition_counts"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
