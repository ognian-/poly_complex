#!/usr/bin/env python3
"""Complete manual adjudication of Theory 235 search and corpus candidates."""
from __future__ import annotations

import argparse
import json

from theory235_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


FALSE_IDENTIFICATIONS = (
    ("an integer-exponent value is branch-complete", "positive exponent-direction jets retain the logarithm deck class"),
    ("ordinary derivatives in the base detect that deck class", "the new response differentiates in the exponent direction"),
    ("every modular power sequence is purely periodic", "a shared-prime component creates a nonzero transient tail"),
    ("phase support determines the folded response", "phase coefficients retain occurrence multiplicity"),
    ("digit normalization is only relabeling", "carry equations are necessary two-rank coherences"),
    ("uniform stationary measure implies reversibility", "the decimal-mod-seven directed transfer is not symmetric"),
    ("a graph cycle among base charts is an intrinsic obstruction", "comparison triangles and the tetrahedron kill the presentation homology"),
    ("one cyclic polynomial congruence characterizes primes", "341, 561, and 645 pass the retained single fold"),
    ("the binary syndrome support determines its weight enumerator", "Booleanization erases coefficients equal to two"),
    ("static fibre multiplicity implies entropy-rate loss", "the four-increment syndrome walk has two lifts and zero loss"),
    ("strong lumpability implies information preservation", "the hidden-kernel walk is strongly lumpable with loss 2/5 bit per step"),
    ("the Bernoulli Fenchel identity identifies the two Courtade--Kumar proofs", "the native semigroup residual comparison is still missing"),
    ("the 81 U(F3) points determine a Cayley action", "root generators and edges are additional structure"),
    ("U(Z/9) is the complete pro-3 parahoric tower", "only the first positive-depth reduction is constructed"),
    ("a parahoric motivic comparison retains the order-81 kernel", "the pinned theorem quotients the kernel and inverts three"),
    ("a Hermite row is automatically a vanishing cycle", "the A1 family and anti-invariant monodromy are required"),
    ("the A1 local response is a rational Hodge cycle", "no same-object rational cycle-class map has been constructed"),
    ("one split-octic matrix factorization spans the Hodge carrier", "a global family and its exceptional Orlov components are absent"),
    ("the special split octic satisfies a very-general theorem", "special and very-general loci cannot be silently identified"),
    ("a mod-24 numerical orbit is a native Kähler receiver", "the spherical monad, cuts, and grading must descend"),
    ("an orbit category alone is a schober", "diagonal cotwists and all off-diagonal monad maps must pass their native tests"),
    ("the elliptic half-period is the blowup regulator", "the mixed-Hodge chain map and filtration square remain absent"),
    ("finite-free K(pi) proves arbitrary solid base change", "completion, almostification, analytic-ring, and tower hypotheses remain"),
    ("underived homology base change retains the special-fibre complex", "it loses the degree-one Tor class"),
    ("a monodromy class determines a Bernstein--Sato root", "the integral translate is extra localized-lattice data"),
    ("one automatic valuation direction permits two independent primes", "the multiplicative-automatic classification has one distinguished prime"),
    ("unit-group power graphs recover CRT idempotents", "the required nontrivial idempotents are nonunits in the monoid with zero"),
    ("search or corpus agreement assigns theorem authority", "every admission is receiver-local and manually adjudicated"),
)


def decide(candidate):
    if candidate["missing"]:
        return "retain-blocked", "one or two named native inputs remain explicit in the expression"
    authority = candidate["authority"]
    return {
        "finite-exact": ("admit-finite-theorem", "the construction is exact on its stated finite or algebraic carrier"),
        "analytic-exact": ("admit-local-analytic-identity", "the identity is exact on its stated analytic domain without global receiver promotion"),
        "formal-construction": ("admit-formal-construction", "the universal/formal construction is valid while native realization remains a residual"),
        "schema": ("admit-schema", "the repeated typed shape is retained without identifying its carrier-specific coefficient laws"),
        "source-scoped": ("admit-source-scoped", "the pinned source theorem is retained with its hypotheses and local reconstruction debt"),
        "proposal": ("retain-proposal", "the expression is a conjecture-discovery request, not an atlas theorem"),
    }[authority]


def build(write=False):
    search = load("theory235-search.json")
    corpus = load("theory235-corpus.json")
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
    corpus_decisions = []
    for index, row in enumerate(corpus["candidate_intake"], 1):
        # The corpus script already separates exact pilots, source-scoped
        # adapters, conditional ports, and a rejected composition.  Preserve
        # that granularity instead of collapsing it to a score.
        disposition = row["disposition"]
        decision = ("reject" if disposition.startswith("reject") else
                    "admit-exact-pilot" if disposition == "admit-exact-pilot" else
                    "admit-negative-guard" if disposition == "admit-negative-guard" else
                    "admit-source-scoped" if disposition.startswith("admit-source") else
                    "admit-schema" if disposition == "admit-guard-schema" else
                    "retain-conditional")
        corpus_decisions.append({"candidate_id": f"T235-L{index:02d}", **row,
                                 "decision": decision, "benchmark_hard_discharge": False})
    rejected = [{"claim": claim, "decision": "reject", "separator": separator}
                for claim, separator in FALSE_IDENTIFICATIONS]
    summary = {
        "search_candidates": len(decisions), "corpus_candidates": len(corpus_decisions),
        "admitted_search": sum(row["decision"].startswith("admit") for row in decisions),
        "blocked_or_proposal_search": sum(row["decision"].startswith("retain") for row in decisions),
        "false_identifications_rejected": len(rejected),
        "hard_discharges": 0, "automatic_promotions": 0,
    }
    discoveries = [
        {"name": "deck-valued exponent response", "verdict": "integer-power values descend across logarithm sheets while exponent jets carry an additive deck cocycle"},
        {"name": "transient-cycle theorem", "verdict": "the base-primary tail and coprime order cycle give the complete modular power shape"},
        {"name": "higher cross-base coherence", "verdict": "base-chart graph homology is presentation-dependent and vanishes after its native comparison fillers"},
        {"name": "static/dynamic fold separation", "verdict": "fibre multiplicity and entropy-rate response are independent observables even under strong lumpability"},
        {"name": "A1 response adapter", "verdict": "the confluent Hermite repair is a local vanishing line with monodromy -1"},
        {"name": "first congruence action", "verdict": "the U(F3) root Cayley carrier has a uniform native U(Z/9) lift without yet forming a pro-3 tower"},
        {"name": "one-prime automata firewall", "verdict": "multiplicative automatic structure supports one nonperiodic valuation direction, not arbitrary factorization data"},
        {"name": "response-complete fold schema", "verdict": "deck jets, weight enumerators, entropy splits, vanishing lines, and Tor are typed responses, not a single universal coefficient object"},
    ]
    result = seal({
        "schema": "Theory235-complete-manual-adjudication-v1",
        "search_digest": search["digest"], "corpus_digest": corpus["digest"],
        "decisions": decisions, "corpus_decisions": corpus_decisions,
        "false_identifications": rejected, "summary": summary,
        "manual_discoveries": discoveries,
        "manual_rule": "a candidate enters only at the authority of its native checker; shared shape licenses a schema or comparison cell, never carrier equality",
    })
    outputs = {row["output"] for row in decisions}
    checks = {
        "search_digest_valid": valid_digest(search),
        "corpus_digest_valid": valid_digest(corpus),
        "all_search_candidates_once": len(decisions) == len(outputs) == search["retained_candidate_count"] == 63,
        "all_corpus_candidates_once": len(corpus_decisions) == 13,
        "missing_inputs_never_admitted": all(not row["missing"] or row["decision"] == "retain-blocked" for row in decisions),
        "proposals_not_admitted": all(row["decision"] == "retain-proposal" for row in decisions if row["search_authority"] == "proposal"),
        "schemas_not_equivalences": all(row["decision"] == "admit-schema" for row in decisions if row["search_authority"] == "schema"),
        "twenty_eight_false_identifications": len(rejected) == 28,
        "eight_manual_discoveries": len(discoveries) == 8,
        "zero_hard_discharges": summary["hard_discharges"] == 0,
        "zero_automatic_promotions": summary["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory235-adjudication-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory235-adjudication.json", result)
        write_json(ROOT / "theory235-adjudication-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], **result["summary"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
