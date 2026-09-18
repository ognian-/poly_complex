#!/usr/bin/env python3
"""Theory 189, Claims 1--16: effective-witness campaign governance."""
from __future__ import annotations

import argparse
from pathlib import Path

from theory189_common import ROOT, file_digest, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory189-governance-panel.json"
CHARTER = ROOT / "theory189-campaign-charter.json"
BASELINE = ROOT / "theory189-baseline-commitment.json"
SOURCE = ROOT / "theory189-source-ledger.json"
AUTHORITY = ROOT / "theory189-authority-contract.json"
PARENT_HEAD = "6838167c9eba9a559c3ddde77a0bf0b6a778a781"
ASSIST = Path("/home/ogi-agent/github/poly-assist")

ROWS = (
    (14577, "campaign-charter", "Theory 189 campaign charter", "The campaign turns Wave26's negative boundary and six Theory188 residuals into one effective-witness research program."),
    (14578, "baseline-freeze", "Theory 189 baseline freeze", "Theory188 remains an immutable append-only parent; no historical Work is replayed or silently strengthened."),
    (14579, "wave26-source-scope", "Wave26 source scope", "Four Wave26 reports enter with fixed digests and source-authorized empirical status."),
    (14580, "primality-source-scope", "Primality source scope", "Digit-local similarity is separated from exact binomial, Lucas-Pratt, and factor certificates."),
    (14581, "effective-witness-scope", "Effective-witness source scope", "Carrier, residual, candidate filler, native verifier, provenance, and authority are mandatory packet fields."),
    (14582, "categorical-cusp-scope", "Categorical cusp source scope", "A perfect Koszul mixed shadow and finite same-object envelope do not imply a native categorical Kahler receiver."),
    (14583, "hodge-source-scope", "Filtered regulator source scope", "Principal-divisor and cellular regulator squares are exact clients, not the classical Hodge conjecture."),
    (14584, "lie-source-scope", "Equivariant lattice source scope", "Additive Lie lattices supply genuine finite-covolume clients without proving semisimple arithmeticity."),
    (14585, "perfectoid-source-scope", "Uniform comparison source scope", "Localization-product cones are exact arithmetic models, not unrestricted perfectoid comparison theorems."),
    (14586, "search-source-scope", "Reflective-search source scope", "Abductive multiscale routes may prioritize work but only receiver-local checkers may promote claims."),
    (14587, "primality-success-gate", "Primality success gate", "Success requires an iff theorem, least-factor support, independent finite validation, and explicit complexity nonclaims."),
    (14588, "certificate-success-gate", "Certificate geometry success gate", "Success requires recursive Pratt verification, shifted N-minus-one incidence, and positive/composite adjacent witnesses."),
    (14589, "benchmark-success-gate", "Benchmark success gate", "Each standing front must gain a native small client or a strictly narrower named obstruction."),
    (14590, "foundry-success-gate", "Foundry success gate", "Every promoted adapter must separate a positive client from a hostile control under the same interface."),
    (14591, "phase-plan", "Theory 189 phase plan", "Three hundred twelve Works are partitioned into twelve mathematical, discovery, publication, and closure phases."),
    (14592, "governance-synthesis", "Theory 189 governance synthesis", "The campaign tests whether exact certificates are a reusable bridge from heuristic visibility to native effectivity."),
)

PHASES = (
    ("governance", 14577, 14592, 16),
    ("effective-witness", 14593, 14616, 24),
    ("frobenius-defect", 14617, 14656, 40),
    ("shifted-certificates", 14657, 14696, 40),
    ("categorical-cusp", 14697, 14736, 40),
    ("filtered-regulator", 14737, 14768, 32),
    ("equivariant-lattice", 14769, 14792, 24),
    ("uniform-comparison", 14793, 14816, 24),
    ("receiver-search", 14817, 14840, 24),
    ("integration", 14841, 14856, 16),
    ("publication", 14857, 14864, 8),
    ("independent-closure", 14865, 14888, 24),
)


def build():
    parent = load("theory188-actual-closure-panel.json")
    wave_files = ["wave-26.md", "wave-26-amendment.md", "wave-26-second-amendment.md", "wave-26-third-amendment.md"]
    wave_sources = [{"id": name.removesuffix(".md"), "path": str(ASSIST / name),
                     "sha256": file_digest(ASSIST / name), "authority": "source-authorized report"}
                    for name in wave_files]
    baseline = seal({"schema": "Theory189-baseline-commitment-v1", "parent_theory": 188,
                     "parent_work_range": [14321, 14576], "parent_claims": 256,
                     "parent_head": PARENT_HEAD, "parent_closure_digest": parent["digest"],
                     "historical_work_replays": 0, "append_only": True})
    sources = seal({"schema": "Theory189-source-ledger-v1", "sources": wave_sources + [
        {"id": "Theory188", "authority": ["six open receiver fronts", "external fifth response", "perfect coefficient comparison", "guarded search"]},
        {"id": "binomial-primality", "authority": ["middle-binomial divisibility criterion", "least-prime-divisor first defect"]},
        {"id": "Lucas-Pratt", "authority": ["complete N-1 factorization certificate", "recursive prime certificate"]},
        {"id": "Pocklington", "authority": ["partial N-1 factorization certificate under size bound"]},
        {"id": "Kummer", "authority": ["p-adic binomial valuation equals base-p carry count"]},
        {"id": "Koszul", "authority": ["regular-sequence resolution of a Jacobi quotient"]},
        {"id": "P1-regulator", "authority": ["principal divisors", "cellular boundary", "cycle-class toy client"]},
        {"id": "abelian-Lie-lattice", "authority": ["A Z^d in R^d", "determinant covolume", "torus quotient"]},
        {"id": "localization-product", "authority": ["uniform-denominator image", "comparison cokernel"]},
    ], "not_claimed": [
        "digit-local spectral data predicts primality", "a full binomial vector is an efficient factorization algorithm",
        "the AKS complexity theorem is reproved", "a Pratt tree is a factorization of its root",
        "the Koszul shadow is the native cusp cyclic source", "an internal response envelope is the conjectural Kahler object",
        "a principal-divisor square proves classical Hodge", "an additive lattice proves semisimple arithmeticity",
        "a localization cone proves perfectoid comparison", "search similarity is mathematical implication",
        "a candidate filler is native without a verifier", "any benchmark conjecture is solved",
    ]})
    authority = seal({"schema": "Theory189-authority-contract-v1",
                      "levels": ["native-exact", "exact-scoped", "source-authorized", "checker-certified", "exact-negative", "heuristic", "proposal-only", "external-open"],
                      "effective_witness_fields": ["carrier", "residual", "candidate_filler", "native_verifier", "provenance", "authority"],
                      "soft_axes": ["representation", "scale", "completion model", "receiver analogue", "certificate family"],
                      "hard_axes": ["primality", "same-object identity", "native geometry", "Chow algebraicity", "equivariance", "finite covolume", "uniform limit validity"],
                      "promotion_rule": "all packet fields present, residual discharged, and native verifier passes",
                      "automatic_promotions": 0,
                      "governing_rule": "freeze evidence, not ontology"})
    charter = seal({"schema": "Theory189-campaign-charter-v1", "theory": 189,
                    "work_range": [14577, 14888], "claim_range": [1, 312],
                    "governing_rule": "freeze evidence, not ontology",
                    "fronts": ["Wave26 exact negative boundary", "effective witness architecture", "Frobenius/binomial primality defect",
                               "shifted recursive certificates", "same-object categorical response", "perfect cusp mixed shadow",
                               "filtered Chow/regulator comparison", "equivariant Lie lattice", "uniform condensed/perfectoid cone",
                               "receiver-local foundry", "abductive multiscale search", "append-only global atlas"],
                    "phases": [{"name": name, "work_range": [first, last], "claims": claims}
                               for name, first, last, claims in PHASES]})
    checks = {
        "parent_closed": baseline["parent_work_range"] == [14321, 14576],
        "parent_head_pinned": baseline["parent_head"] == PARENT_HEAD,
        "parent_digest_pinned": len(baseline["parent_closure_digest"]) == 64,
        "wave_sources_present": all(Path(row["path"]).exists() for row in wave_sources),
        "wave_digests_pinned": all(len(row["sha256"]) == 64 for row in wave_sources),
        "work_range_312": charter["work_range"][1] - charter["work_range"][0] + 1 == 312,
        "claim_total_312": sum(row[3] for row in PHASES) == 312,
        "twelve_phases": len(PHASES) == 12,
        "twelve_fronts": len(charter["fronts"]) == 12,
        "six_witness_fields": len(authority["effective_witness_fields"]) == 6,
        "seven_hard_axes": len(authority["hard_axes"]) == 7,
        "twelve_nonclaims": len(sources["not_claimed"]) == 12,
        "zero_replays": baseline["historical_work_replays"] == 0,
        "zero_promotions": authority["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory189-governance-panel-v1", "theory": 189,
                            "claim_range": [1, 16], "work_range": [14577, 14592],
                            "charter": {"path": CHARTER.name, "digest": charter["digest"]},
                            "baseline": {"path": BASELINE.name, "digest": baseline["digest"]},
                            "source": {"path": SOURCE.name, "digest": sources["digest"]},
                            "authority": {"path": AUTHORITY.name, "digest": authority["digest"]},
                            "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    return panel, charter, baseline, sources, authority


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CHARTER, BASELINE, SOURCE, AUTHORITY), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=1, phase="governance", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
