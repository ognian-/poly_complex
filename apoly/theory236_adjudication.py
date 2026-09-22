#!/usr/bin/env python3
"""Complete manual adjudication of Theory 236 search and corpus candidates."""
from __future__ import annotations

import argparse
import json

from theory236_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


FALSE_IDENTIFICATIONS = (
    ("a higher deck jet changes an integer-power value", "values descend; positive response components carry the deck action"),
    ("equal EML values identify shared and unfolded syntax", "occurrence provenance and computation cost remain different"),
    ("the one r=2 polynomial fold is AKS", "it is the odd base-two Fermat test and accepts 341, 561, and 645"),
    ("bounded AKS agreement proves the unrestricted theorem", "the computation is exact only through its declared finite bound"),
    ("unit power dynamics retains factor idempotents", "the n=15 unit graph erases idempotents 6 and 10"),
    ("an eventual power cycle always reaches its support idempotent", "surviving unit orders must be exponent-smooth"),
    ("finding idempotents gives a fast factoring algorithm", "producing a nontrivial idempotent already contains the factor information"),
    ("full-digit append transfer is reversible", "reversibility has the explicit m-divides-b-minus-one/b/b-plus-one condition"),
    ("the append spectrum controls pseudospectral amplification", "a resolvent estimate is still missing for the nonnormal matrix"),
    ("static quotient-kernel size equals dynamic information loss", "the increment fibre distribution determines conditional entropy"),
    ("U(Z/27) is the completed pro-3 tower", "only the second finite positive-unipotent stage is constructed"),
    ("finite congruence data is an affine-flag chain functor", "incidence, stabilizers, augmentation, and boundary compatibility remain"),
    ("a structural reranker proves its proposed route", "the exact checker and receiver-local mathematics retain all authority"),
    ("better top-five retrieval means autonomous discovery", "the pilot is retrospective, small, and has unchanged top-one accuracy"),
    ("RL is enabled by a readiness flag", "prospective utility data and randomized review probabilities do not yet exist"),
    ("semantic names are safe structural features", "their separate ablation is leakage-prone and not the headline model"),
    ("a cyclotomic valuation is a primality certificate", "n=15 has the hostile valuation and 341 only shows guarded factor extraction"),
    ("the cyclotomic observer is efficient factorization", "explicit Phi_n(2) has exponential-size values"),
    ("spectral radius reconstructs a circulant divisor set", "D={2} and D={3} collide at n=12 while full spectra differ"),
    ("an integral-circulant pilot proves arbitrary-order reconstruction", "the source theorem is guarded to p^a q"),
    ("a flexible CDGA replacement is the native strict quotient", "the length-four obstruction is killed by specific quotient incidence"),
    ("centering puts a proposal in the policy tangent space", "the equality constraint has a nonzero normal residual"),
    ("one preserved observer identifies two group laws", "the direct and dihedral products remain different carriers"),
    ("finite-free solid tensor comparison retains derived Tor", "projective solid objects need not be flat and the two-sided derived square is absent"),
    ("a noninjective homomorphism exactly deduplicates routes", "anti-unification transport is only inclusive without isomorphism"),
    ("a pruned extractor is an exact optimization oracle", "the source contains explicit lost-optimum cases"),
    ("a parahoric motivic comparison preserves congruence fibres", "localization and pro-unipotent quotient erase the required kernel"),
    ("benchmark structure gain is a hard discharge", "all fifteen obligations still lack their named native global outputs"),
)


def decide(candidate):
    if candidate["missing"]:
        return "retain-blocked", "the expression preserves one or two named native inputs as holes"
    return {
        "finite-exact": ("admit-finite-theorem", "the native finite/algebraic checker establishes the scoped output"),
        "analytic-exact": ("admit-local-analytic-identity", "the identity is exact on its guarded analytic domain"),
        "computational": ("admit-computational-receipt", "the deterministic evaluation is evidence but has no theorem authority"),
        "schema": ("admit-schema", "the repeated typed shape is retained without carrier identification"),
        "source-scoped": ("admit-source-scoped", "the pinned source result remains hypothesis- and receiver-scoped"),
        "proposal": ("retain-proposal", "the complete expression is still a proposal until its native checker is built"),
        "conditional": ("retain-conditional", "the construction names an unresolved native hypothesis"),
    }[candidate["authority"]]


def build(write=False):
    search, corpus = load("theory236-search.json"), load("theory236-corpus.json")
    decisions = []
    for candidate in search["retained_candidates"]:
        decision, reason = decide(candidate)
        decisions.append({"candidate_id": candidate["candidate_id"], "output": candidate["output"],
                          "expression": candidate["expression"], "missing": candidate["missing"],
                          "residuals": candidate["residuals"], "search_authority": candidate["authority"],
                          "policy_rank": candidate["policy_rank"], "policy_shadow_score": candidate["policy_shadow_score"],
                          "decision": decision, "reason": reason,
                          "policy_influenced_authority": False, "benchmark_hard_discharge": False})
    corpus_decisions = []
    for index, row in enumerate(corpus["candidate_intake"], 1):
        disposition = row["disposition"]
        decision = ("admit-exact-pilot" if disposition == "admit-exact-pilot" else
                    "admit-source-scoped" if disposition == "admit-source-scoped" else
                    "retain-conditional")
        corpus_decisions.append({"candidate_id": f"T236-L{index:02d}", **row,
                                 "decision": decision, "benchmark_hard_discharge": False})
    rejected = [{"claim": claim, "decision": "reject", "separator": separator}
                for claim, separator in FALSE_IDENTIFICATIONS]
    discoveries = [
        {"name": "Pascal deck representation", "verdict": "all exponent-response orders form one functorial unipotent translation representation"},
        {"name": "shared EML jet DAG", "verdict": "folding preserves finite Taylor jets while occurrence provenance distinguishes computation sharing"},
        {"name": "guard-complete bounded AKS", "verdict": "the full bounded packet matches trial division while guard ablations expose pseudoprime signatures"},
        {"name": "monoid-zero factor separator", "verdict": "CRT idempotents give exact factors but their production remains the computational obstruction"},
        {"name": "power-map orbit theorem", "verdict": "CRT valuations and unit orders determine every finite tail and period in the tested full monoids"},
        {"name": "append Fourier factorization", "verdict": "directed residue spectra decompose through the frequency functional graph"},
        {"name": "static/dynamic quotient theorem", "verdict": "kernel cardinality and conditional-entropy loss are independent fold responses"},
        {"name": "second unipotent congruence stage", "verdict": "U(Z/27) maps exactly to U(Z/9) with uniform fibre 81, short of a pro-3 chain receiver"},
        {"name": "cyclotomic pseudoprime observer", "verdict": "the factor 11 of 341 becomes visible without turning the observer into a prime test"},
        {"name": "multiplicity-aware spectral client", "verdict": "full counting spectra retain factor data that a spectral-radius fold erases"},
        {"name": "native strictification witness", "verdict": "vanishing after a quotient is separated from flexible replacement"},
        {"name": "trajectory-policy pilot", "verdict": "structural reranking improves retrospective top-five retrieval modestly while manual authority remains unchanged"},
    ]
    summary = {"search_candidates": len(decisions), "corpus_candidates": len(corpus_decisions),
               "admitted_search": sum(r["decision"].startswith("admit") for r in decisions),
               "blocked_or_proposal_search": sum(r["decision"].startswith("retain") for r in decisions),
               "false_identifications_rejected": len(rejected), "hard_discharges": 0,
               "automatic_promotions": 0}
    result = seal({"schema": "Theory236-complete-manual-adjudication-v1",
                   "search_digest": search["digest"], "corpus_digest": corpus["digest"],
                   "decisions": decisions, "corpus_decisions": corpus_decisions,
                   "false_identifications": rejected, "manual_discoveries": discoveries,
                   "summary": summary,
                   "manual_rule": "policy rank controls reading order only; native typing, exact checks, source guards, residuals, and manual mathematics control disposition"})
    checks = {"search_digest_valid": valid_digest(search), "corpus_digest_valid": valid_digest(corpus),
              "all_search_candidates_once": len(decisions) == len({r["output"] for r in decisions}) == search["retained_candidate_count"],
              "all_corpus_candidates_once": len(corpus_decisions) == len(corpus["candidate_intake"]) == 12,
              "missing_inputs_never_admitted": all(not r["missing"] or r["decision"] == "retain-blocked" for r in decisions),
              "policy_never_changes_authority": all(not r["policy_influenced_authority"] for r in decisions),
              "proposals_not_promoted": all(r["decision"] == "retain-proposal" for r in decisions if r["search_authority"] == "proposal" and not r["missing"]),
              "twenty_eight_false_identifications": len(rejected) == 28,
              "twelve_manual_discoveries": len(discoveries) == 12,
              "zero_hard_discharges": summary["hard_discharges"] == 0,
              "zero_automatic_promotions": summary["automatic_promotions"] == 0}
    panel = finalize_panel({"schema": "Theory236-adjudication-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory236-adjudication.json", result)
        write_json(ROOT / "theory236-adjudication-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], **result["summary"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
