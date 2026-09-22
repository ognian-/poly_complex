#!/usr/bin/env python3
"""Mathematical synthesis and successor boundary for Theory239."""
from __future__ import annotations

import argparse
import json

from theory239_common import ROOT, finalize_panel, load, seal, write_json


DISCOVERIES = (
    "The 343 difference-of-plane classes extend as relative algebraic cycles on the smooth ordered-root split-octic family and therefore define horizontal Betti and de Rham classes.",
    "Their Gram matrix is 64(I7+J7)^tensor3, their lattice rank is 343, and its determinant is 2^2499.",
    "The S8-cubed root action preserves the Gram form and descends the rank-343 lattice equivariantly to the unordered split family.",
    "The triple augmentation representation has no nonzero S8-cubed invariant, so equivariant descent cannot be replaced by a global flat labelled basis.",
    "On a very-general smooth split octic, exact Gram injectivity combined with the pinned arXiv:2609.03784v1 primitive-rank theorem makes the named same-object Q(2) cycle-class map an isomorphism onto the 343-dimensional primitive rational Hodge target; target exhaustion retains mixed exact/source authority.",
    "Adjoining the hyperplane square gives the full 344-dimensional middle rational Hodge span on that restricted locus.",
    "The Tate-normalized Betti-de Rham comparison commutes generatorwise and horizontally for all 343 relative cycles on the smooth split family.",
    "Octics containing a literal plane occupy a locus of codimension at least 36 in the full octic parameter space.",
    "The codimension-36 wall proves that the 512 literal plane supports cannot be transported to a generic octic; any globalization needs replacement cycles, correspondences, or another Hodge locus.",
    "The blow-up of P3 along P1 provides an orthogonal exact Tate client with Chow and Hodge profiles (1,2,2,1) and a full cycle-class comparison.",
    "Equal connection rank and equal Hodge rank do not identify a block: the cubic and curve quantum residue polynomials differ by constant term -1/9 and discriminants 4/9 versus 0.",
    "A pointed-curve normal function supplies a source-scoped rank-g versus rank-(g-1) wall detector, but no octic normal function yet exists.",
    "A fixed-rank A-hypergeometric construction can have unbounded intrinsic span cokernel, making explicit manufacture debt a necessary search coordinate.",
    "Derived Bott-Chern blow-up comparison, local nearby traces, restricted transposition monodromy, Schubert mixed-Hodge modules, and flag Hodge atoms enter as guarded adapters or clients.",
    "The cyclic-prime-power equivariant Gabber result admits a possible local C2 collision chart but supplies no global S8-cubed moving lemma.",
    "All 32 mirrored sources were pinned and adjudicated; 13 provided useful adapters, clients, hostiles, or methods and 12 were explicit current rejections.",
    "Bounded recursive search exposed 49 constructions and all five desired interfaces while retaining concrete debt on four of them.",
    "The remaining interface holes are RelativeChowSpecialization, GlobalOrlovFamily, AdmissibleHigherChowCycle, and ProperRelativeCycleCorrespondence, plus their named naturality residuals.",
    "Complete manual adjudication admitted 13 positive restricted/exact routes, retained five negative or separating results, and censored 31 conditional/proposal routes.",
    "Ten Lean theorems and a separate stdlib reconstruction certify the stable arithmetic kernels without granting authority to the geometric source claims.",
)

CONSEQUENCES = (
    "The split-octic Hodge lane is no longer blocked by an anonymous rank coincidence: it has a same-object cycle-class map, a horizontal family carrier, and explicit descent data.",
    "The main globalization obstacle has moved from linear independence to geometric cycle replacement and specialization across walls.",
    "Search should seek spans, residual-corrected maps, and relative correspondences rather than only direct equality arrows.",
    "Monodromy invariants and equivariant local systems must remain separate atlas coordinates.",
    "Normal functions can become obstruction detectors only after a same-family Abel-Jacobi construction is supplied.",
    "Nearby Euler traces are useful local checks but cannot stand in for filtered mixed-Hodge or algebraic-cycle specialization.",
    "Full lattice, residue, cokernel, filtration, and effectivity coordinates should accompany every future rank match.",
    "The codimension-36 plane wall is a reusable negative theorem and a strong hostile control for proposed full-moduli transport.",
    "The blow-up client shows the entire Chow-to-Hodge-to-filtered pipeline can be represented exactly on a nontrivial named object.",
    "The source corpus enriched the atlas around the benchmark but did not contain the missing global cycle mechanism.",
    "The prior-trained review policy remains an effort allocator; stratified reservoirs are needed to retain rare target interfaces and separators.",
    "No standing benchmark obligation closes, so later campaigns must preserve the restricted/universal boundary verbatim.",
)

SUCCESSORS = (
    "construct an A1-collision relative Chow specialization map and prove its compatibility with nearby cycles, monodromy, Q(2), and the limiting mixed Hodge structure",
    "search for a proper relative Hilbert/Chow correspondence or replacement-cycle family capable of crossing the codimension-36 literal-plane wall",
    "build a same-family octic Abel-Jacobi or normal-function packet and test whether its infinitesimal invariant detects the failure or survival of the split cycle span",
    "construct a global relative Orlov/matrix-factorization family with convention-fixed primitive ch2 and compare it to the named Chow cycle classes",
    "supply one admissible higher-Chow cycle and a filtered Deligne-Beilinson or mixed-Hodge chain map, including boundary and nearby compatibility",
    "verify a pi-generic one-parameter coefficient slice and a transverse simple-ramification point for each degree-eight root cover",
    "use tropical boundary debiting only on a proved finite zero-dimensional cycle-candidate scheme, followed by an exact cycle-class nontriviality check",
    "test local C2 Gabber presentations on an explicit smooth affine collision pair and record the obstruction to gluing two independent involutions",
    "extend the orthogonal client suite with one non-Tate example where ambient, fixed, and vanishing Hodge pieces are all nontrivial",
    "turn the Schubert MHM and flag-Hodge clients into coefficient-, twist-, and filtration-sensitive hostile tests for proposed Hodge adapters",
    "retain residue and intrinsic-cokernel coordinates as mandatory guards in multiscale Hodge candidate generation",
    "evaluate the Theory239 trajectory ranker prospectively on a later unseen deck before changing its architecture",
    "resume the general unified-atlas frontier and recurrent four-client halo after the bounded Hodge detour",
    "continue source ingestion for relative Chow specialization, motivic nearby cycles, admissible normal functions, Hodge loci, and explicit codimension-two cycle manufacture",
    "preserve the mixed exact/source split-family theorem and exact codimension-36 obstruction as immutable future benchmark fixtures",
)


def build(write=False):
    parent_names = (
        "theory239-governance.json", "theory239-blind.json",
        "theory239-hodge-mathematics.json", "theory239-hodge-bridge.json",
        "theory239-corpus.json", "theory239-hodge-obstructions.json",
        "theory239-search.json", "theory239-adjudication.json",
        "theory239-halo.json", "theory239-trajectories.json",
        "theory239-trajectory-policy.json", "theory239-lean-declarations.json",
        "theory239-independent-reconstruction.json", "theory239-review.json",
    )
    parents = {path: load(path)["digest"] for path in parent_names}
    bridge = load("theory239-hodge-bridge.json")
    search = load("theory239-search.json")
    adjudication = load("theory239-adjudication.json")
    corpus = load("theory239-corpus.json")
    halo = load("theory239-halo.json")
    central = (
        "On the smooth separated-variable octic family, the explicit plane-difference lattice is a horizontal S8-cubed-equivariant rank-343 algebraic subvariation. Exact Gram injectivity plus the pinned arXiv:2609.03784v1 primitive-rank theorem shows that its same-object Q(2) cycle classes span the primitive rational Hodge space on a very-general fibre, with mixed exact/source authority. However, the triple augmentation system has no nonzero global labelled invariant and literal plane supports lie behind a codimension-at-least-36 wall in full octic moduli, so a global Hodge advance now requires a new relative specialization or replacement-cycle mechanism rather than further rank matching."
    )
    distance = [
        {"obligation": row["id"], "status": row["status"], "gain": row["gain"], "remaining": row["remaining"], "hard_discharge": False}
        for row in bridge["obligation_delta"]
    ]
    result = seal({
        "schema": "Theory239-Hodge-detour-synthesis-v1",
        "central_theorem": central, "discoveries": list(DISCOVERIES),
        "consequences": list(CONSEQUENCES), "successor_frontier": list(SUCCESSORS),
        "distance_to_classical_Hodge": distance, "parents": parents,
        "quantitative_summary": {
            "corpus_sources": corpus["paper_count"],
            "useful_or_hostile_sources": len(corpus["admitted_or_hostile"]),
            "explicit_source_rejections": len(corpus["explicit_rejections"]),
            "search_rules": search["rule_count"], "search_candidates": search["candidate_count"],
            "macro_proposals": len(search["macro_rule_candidates"]),
            "candidate_adjudications": len(adjudication["candidate_adjudications"]),
            "Lean_theorems": load("theory239-lean-build-receipt.json")["theorem_count"],
            "benchmark_local_advances": 3, "benchmark_hard_discharges": halo["hard_discharges"],
        },
        "nonclaims": [
            "the classical Hodge conjecture is not proved",
            "the split-family span is not a full-moduli span",
            "equivariant descent is not a globally labelled basis",
            "the plane wall does not rule out replacement cycles",
            "filtered comparison on smooth generators is not a nearby-cycle theorem",
            "source-scoped adapters are not receiver-local proofs unless reconstructed",
            "search reachability and learned ranking have no theorem authority",
            "no autonomous promotion and no reinforcement learning",
        ],
        "automatic_promotions": 0,
    })
    checks = {
        "fourteen_parents": len(parents) == 14,
        "twenty_discoveries": len(DISCOVERIES) == 20,
        "twelve_consequences": len(CONSEQUENCES) == 12,
        "fifteen_successors": len(SUCCESSORS) == 15,
        "all_parents_pinned": all(len(value) == 64 for value in parents.values()),
        "three_obligations_assessed": len(distance) == 3,
        "all_advances_bounded": all(not row["hard_discharge"] for row in distance),
        "complete_adjudication": result["quantitative_summary"]["candidate_adjudications"] == result["quantitative_summary"]["search_candidates"],
        "all_32_sources": result["quantitative_summary"]["corpus_sources"] == 32,
        "zero_hard_discharges": result["quantitative_summary"]["benchmark_hard_discharges"] == 0,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory239-synthesis-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory239-synthesis.json", result)
        write_json(ROOT / "theory239-synthesis-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "discoveries": len(result["discoveries"]),
                      "consequences": len(result["consequences"]), "successors": len(result["successor_frontier"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))
