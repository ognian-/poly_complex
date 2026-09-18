#!/usr/bin/env python3
"""Theory 192, Claims 1--20: local-to-global campaign governance."""
from __future__ import annotations

import argparse

from theory192_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory192-governance-panel.json"
CHARTER = ROOT / "theory192-campaign-charter.json"
BASELINE = ROOT / "theory192-baseline-commitment.json"
SOURCES = ROOT / "theory192-source-ledger.json"
AUTHORITY = ROOT / "theory192-authority-contract.json"
PARENT_HEAD = "edd411533e83f148d57ffa50d3988d6423fea9a1"
PARENT_DIGEST = "f52328f4933e6f9c89a1c9764e1425010efcec6b0f9c47897798e5d0d957a6d4"

ROWS = (
    (15529, "local-global-charter", "Theory 192 local-to-global charter", "Twelve phases test whether exact local charts glue while preserving information, orientation, topology, and native realization."),
    (15530, "theory191-baseline-freeze", "Theory 191 baseline freeze", "Theory191 remains an immutable append-only parent with zero historical Work replay."),
    (15531, "observer-lower-bound-contract", "Observer lower-bound contract", "Compression claims must name the carrier, observer class, adaptivity, and construction cost."),
    (15532, "proof-depth-work-separation", "Proof-depth/work separation", "Logarithmic opening depth is never conflated with the work required to construct trustworthy summaries."),
    (15533, "lucas-certificate-contract", "Lucas certificate contract", "Lucas N+1 verification, witness acquisition, factorization, and recursion are distinct costs."),
    (15534, "adelic-rdic-contract", "Adelic RDIC contract", "Prime-valued charts glue through finite-support divisor vectors and normalized places without claiming arbitrary spatial dimension."),
    (15535, "profinite-duality-contract", "Profinite duality contract", "Finite cyclic characters may pass to a Pontryagin limit only with explicit inverse and direct systems."),
    (15536, "orientation-chain-contract", "Orientation chain contract", "Face-poset duality is upgraded only after signed boundary cancellation is checked on every shared face."),
    (15537, "moduli-globalization-contract", "Moduli globalization contract", "One K7 chamber is distinguished from its S8 orbit and from the full complex moduli space."),
    (15538, "cycle-pass-contract", "Cycle-pass contract", "A boundary divisor is an algebraic codimension-one cycle; this does not settle higher-codimension classic Hodge."),
    (15539, "same-object-response-contract", "Same-object response contract", "Real chamber, complex moduli space, divisor class, and response observer must share a declared comparison object."),
    (15540, "higher-rank-lie-contract", "Higher-rank Lie contract", "The SL3 unipotent radical supplies a nonabelian local cusp model, not a global automorphic decomposition."),
    (15541, "finite-heisenberg-contract", "Finite Heisenberg contract", "Stone-von Neumann packets retain central character, representation dimension, and noncommutative convolution."),
    (15542, "classic-hodge-gate", "Classic Hodge gate", "An exact divisor-class cycle pass advances only the Hodge (1,1) sector on the scoped moduli carrier."),
    (15543, "categorical-kahler-gate", "Categorical Kahler gate", "A same-object geometric client is benchmark progress but not a proof of the external categorical conjectures."),
    (15544, "condensed-perfectoid-gate", "Condensed-perfectoid gate", "A compact profinite LCA comparison is condensed-compatible but does not establish perfectoid or solid-tensor descent."),
    (15545, "search-retention-contract", "Search retention contract", "Exact paths, exact negatives, guarded analogies, and unresolved residuals all remain searchable without automatic promotion."),
    (15546, "phase-plan", "Theory 192 phase plan", "Three hundred twenty Works are partitioned into twelve contiguous construction, integration, publication, and closure phases."),
    (15547, "nonclaim-ledger", "Theory 192 initial nonclaim ledger", "Sublinear unrestricted separation, fast certificate acquisition, intrinsic spatial RDIC, full Hodge, full Kahler, perfectoid comparison, and global SL3 spectrum remain unclaimed."),
    (15548, "governance-synthesis", "Theory 192 governance synthesis", "Local-to-global gluing is accepted only when the transported structure and the residual debt are both reconstructible."),
)

PHASES = (
    ("governance", 15529, 15548, 20),
    ("observer-compression", 15549, 15580, 32),
    ("lucas-n-plus-one", 15581, 15612, 32),
    ("adelic-divisor-rdic", 15613, 15652, 40),
    ("profinite-duality", 15653, 15684, 32),
    ("oriented-type-a-k7", 15685, 15720, 36),
    ("mbar08-chow", 15721, 15760, 40),
    ("same-object-hodge-kahler", 15761, 15784, 24),
    ("heisenberg-higher-rank", 15785, 15820, 36),
    ("search-benchmark-integration", 15821, 15832, 12),
    ("publication", 15833, 15840, 8),
    ("independent-closure", 15841, 15848, 8),
)


def build():
    parent = load("theory191-actual-closure-panel.json")
    baseline = seal({
        "schema": "Theory192-baseline-commitment-v1", "parent_theory": 191,
        "parent_work_range": [15209, 15528], "parent_claims": 320,
        "parent_head": PARENT_HEAD, "parent_closure_digest": PARENT_DIGEST,
        "observed_parent_digest": parent["digest"], "append_only": True,
        "historical_work_replays": 0,
    })
    sources = seal({
        "schema": "Theory192-source-ledger-v1",
        "external_sources": [
            {"id": "Keel1992", "url": "https://www.math.colostate.edu/~renzo/teaching/Moduli16/keel.pdf", "role": "boundary-divisor presentation and Keel relations for Mbar_0,n"},
            {"id": "Devadoss1998", "url": "https://arxiv.org/abs/math/9807010", "role": "associahedral tessellation of real genus-zero moduli"},
            {"id": "GurevichHadani2007", "url": "https://arxiv.org/abs/0708.0669", "role": "finite-field Heisenberg and strong Stone-von Neumann context"},
            {"id": "PomeranceLucas", "url": "https://math.dartmouth.edu/~carlp/lucasprime3.pdf", "role": "Lucas sequence N+1 primality context"},
        ],
        "internal_sources": [
            {"id": "Theory191", "role": "observer towers, certificate ecology, p-valued RDIC, Type-A5/K7, rank-one cusp duality"},
            {"id": "Theory173-175", "role": "addressed K7 face lattice and Work2 native filler distinction"},
            {"id": "Theory186", "role": "psRDIC filtration, curvature, fold, and spectrum"},
            {"id": "Theory190", "role": "benchmark gates and adapter search"},
        ],
        "not_claimed": [
            "the full binomial-defect family has a sublinear exact observer without extra promises",
            "certificate verification solves certificate acquisition or integer factorization",
            "adelic divisor rank is a complete intrinsic theory of arbitrary real-dimensional incidence",
            "a profinite Pontryagin comparison is a perfectoid or solid tensor theorem",
            "oriented face-poset duality is automatically a motivic realization",
            "boundary divisors prove the classic Hodge conjecture in all codimensions",
            "a scoped same-object response proves all categorical Kahler conjectures",
            "finite Heisenberg packets determine the global SL3 automorphic spectrum",
        ],
    })
    authority = seal({
        "schema": "Theory192-authority-contract-v1",
        "levels": ["native-exact", "exact-scoped", "source-authorized", "checker-certified", "exact-negative", "heuristic", "proposal-only", "external-open"],
        "packet_fields": ["carrier", "operation", "hypotheses", "orientation", "topology", "construction_cost", "witness", "residual", "checker", "authority"],
        "hard_guards": [
            "carrier and coefficient ring", "observer family and adaptivity", "query depth versus construction work",
            "orientation convention", "inverse/direct limit topology", "real chamber versus complex variety",
            "cycle codimension", "same-object comparison", "local versus global Lie quotient", "native realization",
        ],
        "soft_axes": ["observer depth", "place set", "chamber orbit", "spectral summary", "receiver analogy"],
        "promotion_rule": "a receiver-local checker discharges every hard residual on the declared carrier",
        "automatic_promotions": 0, "governing_rule": "freeze evidence, not ontology",
    })
    charter = seal({
        "schema": "Theory192-campaign-charter-v1", "theory": 192,
        "work_range": [15529, 15848], "claim_range": [1, 320],
        "governing_rule": "freeze evidence, not ontology",
        "spine": "local-to-global gluing with oriented cycle passes",
        "fronts": [
            "observer lower bounds", "Lucas N+1 certificates", "adelic divisor RDIC", "profinite Pontryagin duality",
            "oriented Type-A5/K7", "Mbar_0,8 Chow geometry", "same-object Hodge/Kahler response",
            "higher-rank Heisenberg cusp", "reflective integration",
        ],
        "phases": [{"name": n, "work_range": [a, b], "claims": c} for n, a, b, c in PHASES],
    })
    checks = {
        "parent_head_pinned": baseline["parent_head"] == PARENT_HEAD,
        "parent_digest_pinned": baseline["observed_parent_digest"] == PARENT_DIGEST,
        "four_external_sources": len(sources["external_sources"]) == 4,
        "four_internal_sources": len(sources["internal_sources"]) == 4,
        "eight_nonclaims": len(sources["not_claimed"]) == 8,
        "twelve_phases": len(PHASES) == 12,
        "three_hundred_twenty_works": charter["work_range"][1] - charter["work_range"][0] + 1 == 320,
        "three_hundred_twenty_claims": sum(row[3] for row in PHASES) == 320,
        "contiguous_phases": all(PHASES[i][2] + 1 == PHASES[i + 1][1] for i in range(len(PHASES) - 1)),
        "nine_fronts": len(charter["fronts"]) == 9,
        "ten_packet_fields": len(authority["packet_fields"]) == 10,
        "ten_hard_guards": len(authority["hard_guards"]) == 10,
        "zero_replays": baseline["historical_work_replays"] == 0,
        "zero_promotions": authority["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory192-governance-panel-v1", "theory": 192,
        "claim_range": [1, 20], "work_range": [15529, 15548],
        "charter": {"path": CHARTER.name, "digest": charter["digest"]},
        "baseline": {"path": BASELINE.name, "digest": baseline["digest"]},
        "sources": {"path": SOURCES.name, "digest": sources["digest"]},
        "authority": {"path": AUTHORITY.name, "digest": authority["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, charter, baseline, sources, authority


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CHARTER, BASELINE, SOURCES, AUTHORITY), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=1, phase="governance", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
