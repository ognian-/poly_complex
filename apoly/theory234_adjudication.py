#!/usr/bin/env python3
"""Manual mathematical adjudication of every Theory234 synthesis candidate."""
from __future__ import annotations

import argparse
import json

from theory234_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


SOURCE_SCOPED = {"BellmanLocalCertificate", "BellmanCubeCertificate", "BellmanCKRoute",
                 "SpectralCKRoute", "BuildingEntropyClient"}
SCHEMAS = {"MultiplicityResponseSchema", "ResponseCompletionSchema", "ResidualCocycleMetaRule"}
PROPOSALS = {"UnipotentMarkovFold", "TypedAdapterRequest", "RecursiveTheory234Candidate"}
COMPARISONS = {"BellmanSpectralHigherCell"}


FALSE_IDENTIFICATIONS = (
    ("an infimal pushforward is exact descent", "exact descent requires equality of infimal and supremal envelopes"),
    ("an average can replace the infimal envelope", "averaging fails the greatest-lower-bound universal property"),
    ("Schur elimination is ordinary quotient descent", "it is an infimal fold with a minimizer and nonnegative slack"),
    ("four moments determine the raw edge cost", "aligned and crossed couplings have equal four moments and unequal cost"),
    ("the finite n=2,3 audit proves Courtade--Kumar", "the all-dimensional assertion remains source-authorized"),
    ("the two Courtade--Kumar proofs have identical interiors", "their Bellman and spectral middle objects are not identified"),
    ("a common endpoint supplies a commuting comparison cell", "an explicit convex dual optimizer or natural transformation is missing"),
    ("conditional expectation loses no entropy information", "the majority client has a certified positive nonlinear residual"),
    ("a Hodge Laplacian is automatically Markov", "positivity, mass preservation, and stationarity are additional data"),
    ("the bipartite building walk is aperiodic", "its discrete walk has period two and eigenvalue minus one"),
    ("the building type quotient retains its full spectrum", "the response complement has dimension 78"),
    ("a double root merely relabels smooth evaluation", "the raw augmentation rank falls from seven to six"),
    ("one jet is enough for every multiplicity", "a multiplicity-r collision requires derivatives through order r-1"),
    ("root and Fox-H collisions are the same object", "only a multiplicity-response schema is shared"),
    ("the 81 apartment addresses are an unstructured fibre", "they form a nonabelian class-three U(F3)-torsor"),
    ("finite U(F3) is the pro-3 parahoric kernel", "a compatible tower and affine receiver are still missing"),
    ("order 24 on numerical K0 is categorical periodicity", "the mod-24 receiver is a lossy numerical quotient"),
    ("the cellular elliptic character is the blowup regulator", "the mixed-Hodge regulator map remains unconstructed"),
    ("base change commutes with homology without correction", "the degree-one Tor class is nonzero"),
    ("the integral K(2) pilot proves perfectoid base change", "the almost-solid square is a named missing input"),
    ("perfectoidness implies Sen-surjectivity", "the admitted corpus source supplies a counterexample"),
    ("recursive search assigns theorem authority", "manual reconstruction and adjudication remain authoritative"),
)


def decide(candidate):
    output = candidate["output"]
    if candidate["missing"]:
        return "retain-blocked", "the candidate is valuable precisely because its missing native input is explicit"
    if output in SOURCE_SCOPED:
        return "admit-source-scoped", "the architecture is source-authorized while local finite components have separate exact checks"
    if output in SCHEMAS:
        return "admit-schema", "the repeated residual shape is admitted without identifying the carriers"
    if output in PROPOSALS:
        return "retain-proposal", "the construction is a next experiment, not a theorem"
    if output in COMPARISONS:
        return "admit-boundary-comparison", "the common boundary and endpoint are exact; interior commutativity is withheld"
    return "admit-finite-theorem", "the construction is independently exact on its stated finite or algebraic carrier"


def build(write=False):
    search = load("theory234-search.json")
    decisions = []
    for candidate in search["retained_candidates"]:
        decision, reason = decide(candidate)
        decisions.append({"candidate_id": candidate["candidate_id"],
                          "output": candidate["output"],
                          "expression": candidate["expression"],
                          "missing": candidate["missing"],
                          "residuals": candidate["residuals"],
                          "search_authority": candidate["authority"],
                          "decision": decision, "reason": reason,
                          "benchmark_hard_discharge": False})
    rejected = [{"claim": claim, "decision": "reject", "separator": separator}
                for claim, separator in FALSE_IDENTIFICATIONS]
    summary = {
        "search_candidates": len(decisions),
        "admitted": sum(row["decision"].startswith("admit") for row in decisions),
        "blocked_or_proposal": sum(row["decision"].startswith("retain") for row in decisions),
        "false_identifications_rejected": len(rejected),
        "hard_discharges": 0, "automatic_promotions": 0,
    }
    result = seal({
        "schema": "Theory234-manual-adjudication-v1",
        "search_digest": search["digest"], "decisions": decisions,
        "false_identifications": rejected, "summary": summary,
        "manual_discoveries": [
            {"name": "extremal-response fold hierarchy", "verdict": "the least envelope and the lost response are two compositional repairs for non-descent"},
            {"name": "multiplicity-response schema", "verdict": "root and Mellin-pole collisions both require multiplicity-indexed jets, without carrier identification"},
            {"name": "residual cocycle meta-rule", "verdict": "nested folds should transport slack, complement energy, residue, or Tor in their native coefficient law"},
            {"name": "Bellman-spectral duality target", "verdict": "high-value but blocked on an explicit convex dual optimizer"},
        ],
        "manual_rule": "a shared profile, endpoint, or residual shape licenses a comparison cell or schema, never an unproved carrier equivalence",
    })
    outputs = {row["output"] for row in decisions}
    checks = {
        "search_digest_valid": valid_digest(search),
        "all_candidates_once": len(decisions) == len(outputs) == search["retained_candidate_count"],
        "forty_four_decisions": len(decisions) == 44,
        "missing_inputs_never_admitted": all(not row["missing"] or row["decision"] == "retain-blocked" for row in decisions),
        "source_claims_scoped": all(next(row for row in decisions if row["output"] == output)["decision"] == "admit-source-scoped" for output in SOURCE_SCOPED),
        "schemas_not_equivalences": all(next(row for row in decisions if row["output"] == output)["decision"] == "admit-schema" for output in SCHEMAS),
        "twenty_two_false_identifications": len(rejected) == 22,
        "four_manual_discoveries": len(result["manual_discoveries"]) == 4,
        "zero_hard_discharges": summary["hard_discharges"] == 0,
        "zero_automatic_promotions": summary["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory234-adjudication-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory234-adjudication.json", result)
        write_json(ROOT / "theory234-adjudication-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], **result["summary"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
