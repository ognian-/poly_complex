#!/usr/bin/env python3
"""Synthesis and successor boundary for Theory 238."""
from __future__ import annotations

import argparse
import json

from theory238_common import finalize_panel, load, seal, write_json, ROOT


DISCOVERIES = [
    "Search guidance is materially stronger when it chooses relaxations, review order, and continuation depth after exact checks rather than predicting a completed proof.",
    "At equal per-client checker budget, adaptive residual feedback recovers all 59 held-out clients with 171 checker calls; the flat baseline recovers 31 with 956 calls.",
    "The adaptive result separates 24 debt-free exact routes from 35 conditional routes instead of counting both as proofs.",
    "A profuse one- and two-axis pool contains 14,278 candidates, yet deterministic checking and diverse reservoirs reduce the manual portfolio without erasing the random tail.",
    "The learned post-check ordering recovers 56 of 59 held-out clients, but its retrospective manual-utility advantage over random portfolios is only weak and mixed.",
    "Label shuffling sharply worsens holdout error, whereas normalized clone duplication leaves the policy invariant; neither test grants theorem authority.",
    "A three-axis hostile remains outside the declared relaxation cap, making bounded incompleteness explicit.",
    "The frozen Theory237 deck remains byte-identical and yields seven exact local recoveries, one guarded local recovery, one negative control, six conditional routes, and one unrecovered client.",
    "Bounded Simon factorization forests certify all 510 binary words through length eight with height at most three, while an occurrence-sensitive action separates equal-product words.",
    "For a symmetric spectral fold, the four blocks PTP, PTQ, QTP, and QTQ reconstruct the full operator; vanishing off-blocks characterize exact compression in the audited setting.",
    "The even/odd C6 fold is lossless, while the consecutive-half fold has exact off-block norm square 2/9.",
    "Sixteen exact append resolvents across bases two and three expose eleven nonnormal clients, separating row-sum data from resolvent geometry.",
    "The WPR K(3) two-term complex retains one-dimensional H0 and H1 after special fibre; the underived shadow erases the degree-one Tor witness.",
    "The finite C2(F3) residue has 40 points, 40 lines, 160 flags, boundary rank 79, H1 rank 81, a chordless apartment, and exact transvection actions.",
    "The weighted n=1 disk-like receiver satisfies the dagger-Frobenius identities while its nonspecial handle records normalization loss.",
    "Component-resolved forest activity distinguishes forests collapsed by global activity counts.",
    "Reduced-resolvent pinching identifies off-block coupling as an exact equality obstruction for the finite symmetric positive client.",
    "Residual completion recurs across factorization, spectral folding, derived base change, disk-like trace, and rank-two quotients, but remains a typed schema rather than an object identification.",
    "On the very-general separated-variable octic locus, the explicit 343 primitive cycle classes span every primitive rational Hodge class; adjoining the hyperplane square spans the 344-dimensional middle Hodge group.",
    "The split-octic result is an explicit restricted-family proof composition, not a proof of the classical Hodge conjecture outside that locus.",
    "The solid-syntomic object K_syn(3)=cofib(3:O->O) supplies a native perfect receiver-local base-change square whose special fibre is O plus O[1].",
    "Dualizability makes tensor by K_syn(3) preserve limits in the named complete receiver, giving a scoped tower-exchange construction.",
    "The common rich-state grammar retains 83 new candidates and eight checked macro proposals while keeping exact, conditional, proposal, analogy, and source authority distinct.",
    "Post-blind corpus intake produced guarded Connes-fusion, smooth-Rees, braid-deck, phylogenetic-rank, affine-Schur-Weyl, building, and octahedral-obstruction reopenings without automatic promotion.",
]

CONSEQUENCES = [
    "The ML lane should optimize exposure and checker allocation, not mathematical truth.",
    "Named checker residuals are useful continuation state and should be fed back before asking a model for deeper hops.",
    "Exact and conditional recovery must remain separate headline coordinates in every future policy comparison.",
    "Diverse review reservoirs are required because the measured learned filtering gain is modest.",
    "Multi-axis relaxation can grow only with explicit debt accounting and hostile controls.",
    "Four-block operator packets provide a reusable loss-preserving fold adapter for symmetric spectral clients.",
    "Derived degree and receiver provenance are mandatory coordinates for any condensed or perfectoid comparison.",
    "Finite rank-two residue data now has an exact carrier, but affine overlap, measurable boundary, and covolume data remain absent.",
    "The restricted Hodge bridge gives a real benchmark advance and an explicit basis theorem, while isolating global moduli and filtered-period debt.",
    "The solid-syntomic construction upgrades the condensed line from an algebraic sentinel to a named native local receiver.",
    "Residual completion can guide cross-lineage candidate generation only after each residual language is typed independently.",
    "Source-backed macro-rules such as smooth Rees relift and Connes fusion are productive reopenings but still require native local clients.",
    "Manual adjudication remains the ingestion authority for all 83 candidates and eight macro proposals.",
    "All fifteen standing benchmark obligations remain open despite six strict local advances.",
]

SUCCESSORS = [
    "collect a genuinely later rich-state deck and prospectively evaluate relaxation choice, triage, and adaptive continuation without retraining on its outcomes",
    "expand from two-axis to guarded three-axis relaxation only on residual combinations nominated by exact checker feedback",
    "replace the weak manual-utility head with calibrated abstention and portfolio-diversity objectives while retaining a random tail",
    "anti-unify successful finite-unary route fragments and test every proposed macro by expansion into checked primitive steps",
    "instantiate the smooth-Rees relax-solve-relift macro on one filtered DGA with all constant-trace and convergence guards",
    "construct a native Connes-fusion versus localized-endomorphism comparison client and retain Hilbert-completion debt",
    "extend component-resolved forest activity and Simon forests to one common occurrence-addressed receiver",
    "generalize four-block spectral reconstruction to typed multi-block partitions and quantify residual energy under approximate invariance",
    "extend append-resolvent families to transient-regime and parameter-wall certificates without asserting a uniform pseudospectral theorem",
    "identify the solid-syntomic K(3) square with the benchmark finite-free comparison and enlarge the permitted perfect coefficient class",
    "construct perfectoid-tower descent with named site, untilt, Sen, and effective-descent data",
    "lift the finite C2 residue into one affine rank-two apartment-overlap sheaf with action and opposition checks",
    "build the split-octic labelled-basis descent square and a filtered-period comparison on the same family",
    "test whether the explicit split-octic basis survives controlled wall motion beyond the very-general separated-variable locus",
    "instantiate the braid deck-correction fixture as an exact quotient-versus-native-equality search test",
    "use affine Schur-Weyl as an authority-sensitive receiver separating faithful action from double-centralizer reconstruction",
    "evaluate phylogenetic factor rank as a diversity coordinate while preserving its induced-C6 anti-pruning counterexample",
    "retain the frozen Theory237 deck and the complete Theory238 adjudication as immutable longitudinal evaluation strata",
]


def build(write=False):
    parent_names = (
        "theory238-governance.json", "theory238-blind.json", "theory238-trajectories.json",
        "theory238-relaxation.json", "theory238-prospective-evaluation.json", "theory238-ablations.json",
        "theory238-mathematics.json", "theory238-crosslineage.json", "theory238-solid-syntomic.json",
        "theory238-corpus.json", "theory238-search.json", "theory238-adjudication.json",
        "theory238-halo.json", "theory238-lean-declarations.json",
        "theory238-independent-reconstruction.json",
    )
    parents = {path: load(path)["digest"] for path in parent_names}
    central = (
        "Across relaxation-controlled search and the exact mathematical clients, a lossy projection becomes useful only when its omitted information is represented as typed, checker-visible residual debt: exact checking can then separate reconstruction from conditional continuation, learned guidance can allocate effort without acquiring theorem authority, and manual proof composition can turn selected residual completions into genuine local theorems."
    )
    relaxation = load("theory238-relaxation.json")
    search = load("theory238-search.json")
    adjudication = load("theory238-adjudication.json")
    halo = load("theory238-halo.json")
    result = seal({
        "schema": "Theory238-synthesis-v1",
        "central_theorem": central,
        "discoveries": DISCOVERIES,
        "consequences": CONSEQUENCES,
        "successor_frontier": SUCCESSORS,
        "parents": parents,
        "quantitative_summary": {
            "trajectory_records": load("theory238-trajectories.json")["statistics"]["records"],
            "generated_relaxations": relaxation["generation"]["total_generated"],
            "adaptive_exact_recoveries": relaxation["equal_budget_policy_comparison"][-1]["debt_free_exact_recoveries"],
            "adaptive_conditional_routes": relaxation["equal_budget_policy_comparison"][-1]["valid_conditional_routes"],
            "search_candidates": search["candidate_count"],
            "macro_proposals": len(search["macro_rule_candidates"]),
            "candidate_adjudications": len(adjudication["candidate_adjudications"]),
            "corpus_sources": len(load("theory238-corpus.json")["source_pins"]),
            "Lean_theorems": load("theory238-lean-build-receipt.json")["theorem_count"],
            "benchmark_local_advances": sum(row["conditioned_status"] != "unchanged-open" for row in halo["obligations"]),
            "benchmark_hard_discharges": halo["hard_discharges"],
        },
        "nonclaims": [
            "adaptive held-out recovery is not a proof of future generalization",
            "conditional recovery is not exact recovery",
            "retrospective manual utility is not prospective model success",
            "the two-axis grammar is not globally complete",
            "the residual-completion pattern does not identify its residual languages",
            "the split-octic theorem is not the global classical Hodge conjecture",
            "the solid-syntomic K(3) pilot is not unrestricted solid base change",
            "the finite C2 residue is not an affine building globalization",
            "source-backed routes are not locally reconstructed unless explicitly marked",
            "no autonomous theorem promotion and no reinforcement learning",
        ],
        "automatic_promotions": 0,
    })
    checks = {
        "fifteen_parents": len(parents) == 15,
        "twenty_four_discoveries": len(DISCOVERIES) == 24,
        "fourteen_consequences": len(CONSEQUENCES) == 14,
        "eighteen_successors": len(SUCCESSORS) == 18,
        "all_parents_pinned": all(len(value) == 64 for value in parents.values()),
        "exact_conditional_separated": result["quantitative_summary"]["adaptive_exact_recoveries"] == 24 and result["quantitative_summary"]["adaptive_conditional_routes"] == 35,
        "complete_adjudication": result["quantitative_summary"]["candidate_adjudications"] == result["quantitative_summary"]["search_candidates"],
        "zero_hard_discharges": result["quantitative_summary"]["benchmark_hard_discharges"] == 0,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory238-synthesis-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory238-synthesis.json", result)
        write_json(ROOT / "theory238-synthesis-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "discoveries": len(result["discoveries"]), "consequences": len(result["consequences"]), "successors": len(result["successor_frontier"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))
