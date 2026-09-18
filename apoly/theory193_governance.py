#!/usr/bin/env python3
"""Theory 193, Claims 1--20: higher-cycle/completion/induction governance."""
from __future__ import annotations

import argparse

from theory193_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory193-governance-panel.json"
CHARTER = ROOT / "theory193-campaign-charter.json"
BASELINE = ROOT / "theory193-baseline-commitment.json"
SOURCES = ROOT / "theory193-source-ledger.json"
AUTHORITY = ROOT / "theory193-authority-contract.json"
PARENT_HEAD = "3606d9e21e7edf1553fb4055636574d6109e394b"
PARENT_DIGEST = "b447f3e9b67e7d106b8138faad48b02bf800149c5b41ad3b622769053e681a8b"

ROWS = (
    (15849, "higher-cycle-charter", "Theory 193 higher-cycle charter", "Twelve phases turn Theory192 codimension-one and local-limit bridges into higher-cycle, completed, and induced structures."),
    (15850, "theory192-baseline-freeze", "Theory 192 baseline freeze", "Theory192 remains an immutable append-only parent with zero historical Work replay."),
    (15851, "promise-observer-contract", "Promised observer contract", "Coordinate count, coordinate construction, aggregate arithmetic, and unrestricted lower bounds remain separate cost models."),
    (15852, "prefix-worst-case-gate", "Prefix worst-case gate", "Prime-square clients may establish prefix-query lower bounds without being promoted to arbitrary adaptive observers."),
    (15853, "recursive-certificate-contract", "Recursive certificate contract", "Every factor-prime leaf is recursively justified or declared a base case while factor acquisition remains priced."),
    (15854, "governance-spatial-rdic-contract", "Spatial RDIC contract", "Cubical incidence, valuation weights, scalar completion, and real cell dimension remain distinct structures."),
    (15855, "completion-contract", "Completion contract", "A completion theorem names its metric, coefficient domain, dense subobject, and newly added points."),
    (15856, "iwasawa-contract", "Iwasawa completion contract", "Finite group rings, inverse limits, augmentation gradings, and perfection are not identified without explicit maps."),
    (15857, "perfectoid-firewall", "Perfectoid firewall", "Failure or success of characteristic-p Frobenius is recorded before any perfectoid or solid promotion."),
    (15858, "koszul-facet-contract", "Koszul facet contract", "Associahedral incidence orientation and input-degree Koszul coefficients are independently addressed."),
    (15859, "receiver-exact-contract", "Receiver-exact contract", "A filled K7 carrier annihilates a transferred boundary only through a declared A-infinity receiver evaluation."),
    (15860, "stable-tree-contract", "Stable-tree atlas contract", "Every boundary stratum of Mbar_0,8 is represented by a compatible stable-split family and reconstructed dual tree."),
    (15861, "all-codimension-cycle-gate", "All-codimension cycle gate", "Algebraic boundary-stratum classes settle the scoped Tate benchmark but not the classic Hodge conjecture."),
    (15862, "induction-contract", "Finite induction contract", "Coset conventions, inducing subgroup, central character, and action formula are checked before representation promotion."),
    (15863, "weil-port-gate", "Weil port gate", "Symplectic covariance and source-authorized Stone-von Neumann intertwiners do not imply global SL3 automorphy."),
    (15864, "benchmark-contract", "Benchmark contract", "Classic Hodge, categorical Kahler, condensed/perfectoid, discrete-Lie, Work2, and RDIC gains retain their remaining debts."),
    (15865, "search-retention-contract", "Search retention contract", "Exact paths, exact negatives, guarded ports, and open residuals all enter the atlas without automatic promotion."),
    (15866, "phase-plan", "Theory 193 phase plan", "Three hundred twenty Works are partitioned into twelve contiguous construction, integration, publication, and closure phases."),
    (15867, "nonclaim-ledger", "Theory 193 initial nonclaim ledger", "Fast general factoring, intrinsic fractional cells, perfectoid descent, motivic K7, general Hodge, categorical conjectures, and global automorphy remain unclaimed."),
    (15868, "governance-synthesis", "Theory 193 governance synthesis", "Higher structure is promoted only when incidence, topology, coefficients, evaluation, and provenance survive reconstruction."),
)

PHASES = (
    ("governance", 15849, 15868, 20),
    ("promise-observer", 15869, 15896, 28),
    ("recursive-lucas", 15897, 15924, 28),
    ("spatial-divisor-rdic", 15925, 15960, 36),
    ("iwasawa-completion", 15961, 15988, 28),
    ("operadic-koszul-k7", 15989, 16024, 36),
    ("stable-tree-mbar08", 16025, 16064, 40),
    ("all-codimension-chow-hodge", 16065, 16104, 40),
    ("heisenberg-induction-weil", 16105, 16140, 36),
    ("search-benchmark-integration", 16141, 16152, 12),
    ("publication", 16153, 16160, 8),
    ("independent-closure", 16161, 16168, 8),
)


def build():
    parent = load("theory192-actual-closure-panel.json")
    baseline = seal({
        "schema": "Theory193-baseline-commitment-v1", "parent_theory": 192,
        "parent_work_range": [15529, 15848], "parent_claims": 320,
        "parent_head": PARENT_HEAD, "parent_closure_digest": PARENT_DIGEST,
        "observed_parent_digest": parent["digest"], "append_only": True,
        "historical_work_replays": 0,
    })
    sources = seal({
        "schema": "Theory193-source-ledger-v1",
        "external_sources": [
            {"id": "Keel1992", "url": "https://www.math.colostate.edu/~renzo/teaching/Moduli16/keel.pdf", "role": "Chow ring, Betti recursion, and boundary-cycle authority for Mbar_0,n"},
            {"id": "Tavakol2011", "url": "https://arxiv.org/abs/1101.0847", "role": "explicit Chow bases and perfect complementary intersection pairing"},
            {"id": "SharifiIwasawa", "url": "https://www.math.ucla.edu/~sharifi/iwasawa.pdf", "role": "completed group rings and O[[Z_p^r]] power-series theorem"},
            {"id": "GurevichHadani2007", "url": "https://arxiv.org/abs/0708.0669", "role": "finite Heisenberg Stone-von Neumann and canonical Weil representation"},
            {"id": "PomeranceLucas", "url": "https://math.dartmouth.edu/~carlp/lucasprime3.pdf", "role": "Lucas N+1 primality context"},
        ],
        "internal_sources": [
            {"id": "Theory192", "role": "observer bounds, Lucas packets, divisor RDIC, profinite duality, K7 orientation, Mbar divisors, Heisenberg packets"},
            {"id": "Theory172", "role": "active transferred CDGA and exact signed K7 receiver"},
            {"id": "Theory173-175", "role": "addressed K7 incidence, Work2 effectivity, support complexes, and constructible presentations"},
            {"id": "Theory186-191", "role": "RDIC filtration, spectral folds, benchmarks, Type-A5, and primality observers"},
        ],
        "not_claimed": [
            "prime-index queries give a polynomial-time unrestricted primality or factoring algorithm",
            "recursive Lucas verification removes factorization or parameter-acquisition cost",
            "weighted cubical valuation rank is an intrinsic theory of fractional-dimensional cells",
            "an Iwasawa inverse limit is already perfectoid or a solid comparison theorem",
            "Koszul coefficient signs are carrier-only holonomy on the contractible associahedron",
            "the Tate cohomology of Mbar_0,8 proves the classic Hodge conjecture",
            "finite Jacobi-Weil covariance determines global SL3 automorphy",
            "a scoped benchmark pass proves the external categorical Kahler conjectures",
        ],
    })
    authority = seal({
        "schema": "Theory193-authority-contract-v1",
        "levels": ["native-exact", "exact-scoped", "source-authorized", "checker-certified", "exact-negative", "heuristic", "proposal-only", "external-open"],
        "packet_fields": ["carrier", "coefficient", "operation", "hypotheses", "incidence", "orientation", "topology", "construction_cost", "witness", "residual", "checker", "authority"],
        "hard_guards": [
            "carrier and coefficient", "promise locus and query model", "verification versus acquisition",
            "metric versus dimension", "inverse-limit topology", "Frobenius status", "incidence versus Koszul sign",
            "receiver evaluation", "stratum codimension", "cycle authority", "induction convention", "local versus global representation",
        ],
        "soft_axes": ["observer prefix", "prime support", "cubical scale", "degree parity", "stable-tree shape", "central character"],
        "promotion_rule": "a receiver-local reconstruction discharges every hard residual on the declared carrier",
        "automatic_promotions": 0, "governing_rule": "freeze evidence, not ontology",
    })
    charter = seal({
        "schema": "Theory193-campaign-charter-v1", "theory": 193,
        "work_range": [15849, 16168], "claim_range": [1, 320],
        "governing_rule": "freeze evidence, not ontology",
        "spine": "higher cycles, completed topology, and induced representation",
        "fronts": [
            "promised binomial observers", "recursive Lucas certification", "spatial divisor RDIC",
            "Iwasawa completion", "operadic Koszul K7", "stable-tree Mbar_0,8",
            "all-codimension Chow-Hodge", "Heisenberg induction and Weil covariance", "reflective integration",
        ],
        "phases": [{"name": n, "work_range": [a, b], "claims": c} for n, a, b, c in PHASES],
    })
    checks = {
        "parent_head_pinned": baseline["parent_head"] == PARENT_HEAD,
        "parent_digest_pinned": baseline["observed_parent_digest"] == PARENT_DIGEST,
        "five_external_sources": len(sources["external_sources"]) == 5,
        "four_internal_sources": len(sources["internal_sources"]) == 4,
        "eight_nonclaims": len(sources["not_claimed"]) == 8,
        "twelve_phases": len(PHASES) == 12,
        "three_hundred_twenty_works": charter["work_range"][1] - charter["work_range"][0] + 1 == 320,
        "three_hundred_twenty_claims": sum(row[3] for row in PHASES) == 320,
        "contiguous_phases": all(PHASES[i][2] + 1 == PHASES[i + 1][1] for i in range(len(PHASES) - 1)),
        "nine_fronts": len(charter["fronts"]) == 9,
        "twelve_packet_fields": len(authority["packet_fields"]) == 12,
        "twelve_hard_guards": len(authority["hard_guards"]) == 12,
        "zero_replays": baseline["historical_work_replays"] == 0,
        "zero_promotions": authority["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory193-governance-panel-v1", "theory": 193,
        "claim_range": [1, 20], "work_range": [15849, 15868],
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
