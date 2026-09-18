#!/usr/bin/env python3
"""Theory 194, Claims 1--20: explicit-kernel/non-Tate/completion governance."""
from __future__ import annotations

import argparse

from theory194_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory194-governance-panel.json"
CHARTER = ROOT / "theory194-campaign-charter.json"
BASELINE = ROOT / "theory194-baseline-commitment.json"
SOURCES = ROOT / "theory194-source-ledger.json"
AUTHORITY = ROOT / "theory194-authority-contract.json"
PARENT_HEAD = "21bea91cf1064a28274ecee5f525c9fa93e1deca"
PARENT_DIGEST = "c1a177b34813e4eee0c3bdb3d620d05f65fcfbb597f01a96f7dac5151d5ca16a"

ROWS = (
    (16169, "explicit-kernel-charter", "Theory 194 explicit-kernel charter", "Eleven phases turn Theory193 rank debts and guarded ports into explicit quotient, non-Tate, completion, wall-crossing, induction, and spectral packets."),
    (16170, "theory193-baseline-freeze", "Theory 193 baseline freeze", "Theory193 remains an immutable append-only parent with zero historical Work replay."),
    (16171, "keel-presentation-contract", "Keel presentation contract", "Boundary generators, linear four-label relations, incompatible products, quotient normal forms, and external Chow authority remain separately typed."),
    (16172, "kernel-basis-contract", "Kernel basis contract", "A claimed higher relation basis must provide explicit rows, independence, spanning, coefficient field, and reconstructible pivots."),
    (16173, "lefschetz-contract", "Lefschetz matrix contract", "The ample class, chosen quotient bases, multiplication matrices, pairing matrices, and primitive kernels remain explicit."),
    (16174, "non-tate-contract", "Non-Tate control contract", "Off-diagonal Hodge summands and odd cohomology are retained rather than silently projected into a Tate cycle pass."),
    (16175, "hodge-firewall", "Classic Hodge firewall", "An elliptic non-Tate control tests typing but proves neither new rational Hodge classes nor the classic Hodge conjecture."),
    (16176, "fractional-root-contract", "Fractional root tower contract", "Algebraic perfection, adic topology, completion, uniformity, tilt, untilt, and perfectoid status require distinct checks."),
    (16177, "perfectoid-firewall", "Perfectoid firewall", "A bijective Frobenius on a characteristic-p completion does not manufacture a mixed-characteristic untilt or solid comparison."),
    (16178, "k7-wall-contract", "K7 contraction-wall contract", "Carrier incidence, contraction data, transferred operations, coefficient signs, receiver values, and Work2 native fillers are compared componentwise."),
    (16179, "receiver-invariance-gate", "Receiver invariance gate", "One receiver identity is not contraction-independent until an explicit intertwiner or homotopy comparison is supplied."),
    (16180, "higher-jacobi-contract", "Higher Jacobi contract", "Polarization, inducing subgroup, central character, symplectic rank, parabolic action, and Weil authority remain named."),
    (16181, "global-automorphy-firewall", "Global automorphy firewall", "Finite higher-rank Jacobi covariance is not promoted to an automorphic representation or Langlands correspondence."),
    (16182, "infinite-spectrum-contract", "Infinite divisor spectrum contract", "Hilbert space, quadratic form, operator domain, closure, finite truncations, resolvents, and fold action remain distinct."),
    (16183, "search-contract", "Theory 194 search contract", "Exact routes, partial analogies, negative controls, and open residuals all remain searchable with hard guards."),
    (16184, "benchmark-contract", "Theory 194 benchmark contract", "Classic Hodge, categorical Kahler, condensed/perfectoid, discrete-Lie, Work2, RDIC, and global-atlas gains retain explicit debts."),
    (16185, "phase-plan", "Theory 194 phase plan", "Three hundred twenty Works are partitioned into eleven contiguous construction, integration, publication, and closure phases."),
    (16186, "cost-contract", "Theory 194 construction-cost contract", "Sage elimination, basis materialization, finite-field checks, truncation depth, and external theorem use are priced separately from verification."),
    (16187, "nonclaim-ledger", "Theory 194 initial nonclaim ledger", "General Hodge, canonical non-Tate algebraicity, perfectoid untilts, contraction invariance, global automorphy, and a complete infinite spectrum remain unclaimed."),
    (16188, "governance-synthesis", "Theory 194 governance synthesis", "Only reconstructible quotient, Hodge, completion, receiver, representation, and operator packets may enter the global atlas as exact arrows."),
)

PHASES = (
    ("governance", 16169, 16188, 20),
    ("keel-normal-forms", 16189, 16236, 48),
    ("lefschetz-primitive", 16237, 16272, 36),
    ("non-tate-elliptic", 16273, 16308, 36),
    ("iwasawa-root-completion", 16309, 16340, 32),
    ("k7-contraction-wall", 16341, 16376, 36),
    ("higher-jacobi-induction", 16377, 16412, 36),
    ("infinite-divisor-spectrum", 16413, 16440, 28),
    ("search-benchmark-integration", 16441, 16472, 32),
    ("publication", 16473, 16480, 8),
    ("independent-closure", 16481, 16488, 8),
)


def build():
    parent = load("theory193-actual-closure-panel.json")
    baseline = seal({"schema": "Theory194-baseline-commitment-v1", "parent_theory": 193,
                     "parent_work_range": [15849, 16168], "parent_claims": 320,
                     "parent_head": PARENT_HEAD, "parent_closure_digest": PARENT_DIGEST,
                     "observed_parent_digest": parent["digest"], "append_only": True,
                     "historical_work_replays": 0})
    sources = seal({
        "schema": "Theory194-source-ledger-v1",
        "external_sources": [
            {"id": "Keel1992", "url": "https://www.math.colostate.edu/~renzo/teaching/Moduli16/keel.pdf", "role": "Chow presentation and blowup recursion for Mbar_0,n"},
            {"id": "Tavakol2011", "url": "https://arxiv.org/abs/1101.0847", "role": "explicit Chow bases and duality"},
            {"id": "Scholze2011", "url": "https://arxiv.org/abs/1111.4914", "role": "perfectoid definitions and tilting boundary"},
            {"id": "GurevichHadani2007", "url": "https://arxiv.org/abs/0708.0669", "role": "finite Stone-von Neumann and canonical Weil representation"},
        ],
        "internal_sources": [
            {"id": "Theory193", "role": "stable-tree atlas, rank debts, Iwasawa obstruction, K7 receiver, and finite Jacobi packets"},
            {"id": "Theory150-151", "role": "Kummer higher-cycle and non-Tate-adjacent controls"},
            {"id": "Theory172-175", "role": "transferred CDGA contractions, K7 incidence, Work2 fillers, and support complexes"},
            {"id": "Theory182-190", "role": "perfectoid root towers, solid guards, spectral folds, and Hodge adapters"},
        ],
        "not_claimed": [
            "a modular Groebner computation alone proves an integral Chow presentation",
            "an explicit elliptic Hodge decomposition proves a new Hodge class algebraic",
            "completed characteristic-p perfection supplies an untilt canonically",
            "two sampled contractions establish arbitrary contraction invariance",
            "finite Sp(2g) covariance supplies global automorphy",
            "finite-section spectral convergence gives a closed-form infinite spectrum",
            "search proposals are theorem promotions",
            "a scoped benchmark settles its external conjecture",
        ],
    })
    hard_guards = ["carrier", "coefficient", "topology", "orientation", "basis", "receiver",
                   "construction cost", "witness", "residual", "authority", "scope", "zero auto-promotion"]
    authority = seal({
        "schema": "Theory194-authority-contract-v1", "governing_rule": "freeze evidence, not ontology",
        "levels": ["computed exact", "independently reconstructed", "source-authorized theorem", "derived scoped theorem",
                   "guarded adapter", "partial analogy", "negative control", "open residual"],
        "packet_fields": hard_guards,
        "hard_guards": hard_guards,
        "soft_axes": ["novelty", "compression", "connectivity", "computational cost", "generality", "surprise"],
        "promotion_rule": "manual mathematical adjudication after native verification",
        "automatic_promotions": 0,
    })
    charter = seal({
        "schema": "Theory194-campaign-charter-v1", "title": "Explicit kernels, non-Tate controls, completed roots, and higher induction",
        "work_range": [16169, 16488], "claim_range": [1, 320],
        "phases": [{"name": name, "first": first, "last": last, "count": count} for name, first, last, count in PHASES],
        "primary_question": "Can the atlas replace existence/rank shadows by executable matrices while preserving every coefficient, topology, and receiver boundary?",
        "governing_rule": "freeze evidence, not ontology",
    })
    checks = {
        "parent_digest": parent["digest"] == PARENT_DIGEST,
        "parent_green": parent["failures"] == 0,
        "eleven_phases": len(PHASES) == 11,
        "works_320": sum(row[3] for row in PHASES) == 320,
        "contiguous": all(PHASES[i][2] + 1 == PHASES[i + 1][1] for i in range(len(PHASES) - 1)),
        "range_exact": PHASES[0][1] == 16169 and PHASES[-1][2] == 16488,
        "four_external_sources": len(sources["external_sources"]) == 4,
        "four_internal_sources": len(sources["internal_sources"]) == 4,
        "eight_authorities": len(authority["levels"]) == 8,
        "twelve_guards": len(authority["hard_guards"]) == 12,
        "eight_nonclaims": len(sources["not_claimed"]) == 8,
        "zero_replays": baseline["historical_work_replays"] == 0,
        "zero_auto": authority["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory194-governance-panel-v1", "claim_range": [1, 20],
                            "work_range": [16169, 16188],
                            "charter": {"path": CHARTER.name, "digest": charter["digest"]},
                            "baseline": {"path": BASELINE.name, "digest": baseline["digest"]},
                            "sources": {"path": SOURCES.name, "digest": sources["digest"]},
                            "authority": {"path": AUTHORITY.name, "digest": authority["digest"]},
                            "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    return panel, charter, baseline, sources, authority


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CHARTER, BASELINE, SOURCES, AUTHORITY), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=1, phase="governance", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
