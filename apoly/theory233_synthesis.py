#!/usr/bin/env python3
"""Guarded synthesis of Theory233."""
from __future__ import annotations

import argparse
import json

from theory233_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


INPUTS = (
    "theory233-boundary-bulk.json", "theory233-geometric-db.json",
    "theory233-building-link.json", "theory233-native-receivers.json",
    "theory233-search.json", "theory233-adjudication.json", "theory233-halo.json",
    "theory233-corpus.json", "theory233-independent-reconstruction.json",
    "theory233-lean-build-receipt.json", "theory233-review.json",
)


def build(write=False):
    inputs = {path: load(path) for path in INPUTS}
    discoveries = [
        {"id": "T233-D1", "name": "flat split-octic plane family", "authority": "algebraic-geometric", "statement": "all 512 root-labelled planes extend as flat P2-bundles over the ordered smooth split-octic base"},
        {"id": "T233-D2", "name": "split-family rank-343 cycle theorem", "authority": "algebraic-geometric plus finite-exact", "statement": "every smooth separated-variable octic carries 343 explicit independent primitive algebraic codimension-two classes"},
        {"id": "T233-D3", "name": "monodromy descent correction", "authority": "exact", "statement": "the cycles descend over the unordered base as an S8^3-equivariant local system, not as a globally labelled basis"},
        {"id": "T233-D4", "name": "binary boundary-bulk evaluation theorem", "authority": "source plus kernel", "statement": "normalized evaluations are 8e_r-1 and restrict to multiplication by eight on the augmentation lattice"},
        {"id": "T233-D5", "name": "common augmentation tensor", "authority": "finite-exact", "statement": "matrix-factorization and plane-cycle constructions use the identical 512-by-343 integral coefficient matrix"},
        {"id": "T233-D6", "name": "Gram normalization law", "authority": "kernel-checked", "statement": "the tensor boundary-bulk evaluation Gram is exactly 4096 times the geometric cycle Gram"},
        {"id": "T233-D7", "name": "Koszul plane stabilization", "authority": "exact algebra with conditional convention", "statement": "the tensor factorization is the Koszul stabilization of the plane module; its precise graded Orlov image remains convention-sensitive"},
        {"id": "T233-D8", "name": "geometric DB torsion witness", "authority": "source-scoped plus exact arithmetic", "statement": "an explicit elliptic blowup has zero Betti product and nonzero two-torsion DB/Abel-Jacobi product"},
        {"id": "T233-D9", "name": "plane-DB separator", "authority": "exact negative", "statement": "the analogous odd intermediate-Jacobian observer cannot detect the split-octic plane lattice"},
        {"id": "T233-D10", "name": "native C2 building", "authority": "finite-exact", "statement": "the receiver is attached to the 40-by-40, 160-chamber building of Sp4(F3)"},
        {"id": "T233-D11", "name": "unipotent apartment residual", "authority": "finite-exact BN-pair", "statement": "the 81 apartment addresses over a chamber form the B/T or U(F3) torsor"},
        {"id": "T233-D12", "name": "hyperspecial finite-link interface", "authority": "standard geometric group theory", "statement": "Sp4(Z3) reduces to the finite building while the motivic affine-flag lift remains typed"},
        {"id": "T233-D13", "name": "semisimple spherical no-go", "authority": "exact negative", "statement": "the finite semisimple schober shadow cannot contain a nonzero spherical object"},
        {"id": "T233-D14", "name": "native elliptic spherical cut", "authority": "derived-geometric", "statement": "O_P on an elliptic curve supplies a 1-spherical functor whose twist obeys the local dihedral relation"},
        {"id": "T233-D15", "name": "periodicity obstruction", "authority": "kernel-checked negative", "statement": "the twist has T^24=[[1,0],[24,1]], so the finite 24-periodic shadow needs an orbit or grading-periodic enhancement"},
        {"id": "T233-D16", "name": "perfect solid object exchange", "authority": "standard categorical proof", "statement": "the perfect two-term K(pi) object is dualizable and its tensor functor preserves every small inverse limit"},
        {"id": "T233-D17", "name": "address-cover residual schema", "authority": "guarded analogy", "statement": "root-order monodromy and apartment U-torsors are two distinct instances of information carried by addresses and lost by bare folding"},
        {"id": "T233-D18", "name": "isospectral incidence guard", "authority": "methodological", "statement": "spectral equality is a search feature, never an identification, because isospectral nonisomorphic controls exist"},
        {"id": "T233-D19", "name": "recursive foundry expansion", "authority": "adjudicated", "statement": "356 rules retain 47 candidates, recover six masks, and reject eleven destructive erasures"},
        {"id": "T233-D20", "name": "formal and reconstruction envelope", "authority": "kernel plus independent", "statement": "46 Lean theorems and independent reconstructions protect every stable finite kernel"},
    ]
    consequences = [
        "Classical-Hodge work advances from one Fermat fibre to the entire smooth separated-variable family.",
        "The former matrix-factorization/plane similarity becomes an exact equivariant augmentation-lattice comparison with one named grading residual.",
        "Monodromy is now constructive data: it explains why a family theorem need not provide globally labelled cycles.",
        "The DB line gains a genuinely geometric nonzero observer, while also showing that this particular observer is orthogonal to the octic cycle lattice.",
        "The parahoric shadow is no longer isolated: it is a single-apartment restriction of a complete finite building.",
        "The apartment fold residual acquires a root-theoretic meaning as the unipotent radical, strengthening Langlands/discrete-Lie interfaces.",
        "Categorical Kähler work gains its first native spherical cut and an exact obstruction to naïve periodic identification.",
        "The condensed-perfectoid line closes the selected-object tensor/limit pilot while preserving the universal-object guard.",
        "Addressed folds across geometry and representation theory can now be searched by residual type rather than by bare cardinality.",
        "Spectral search gains a durable anti-overfitting rule: retain incidence and witness matrices alongside spectra.",
        "The recurrent halo records twelve structural advances but correctly grants no benchmark hard discharge.",
        "The atlas can ingest family-level theorems, negative separators, and conditional functor debts without collapsing authority tiers.",
    ]
    successors = [
        {"rank": 1, "name": "graded Orlov plane calculation", "scope": "compute the precise image of one plane Koszul factorization, including grading shift, exceptional projection, and Chern normalization; propagate by S8^3"},
        {"rank": 2, "name": "split-wall and full-moduli transport", "scope": "study degeneration at root collisions and seek a normal-function or correspondence route outside the split locus"},
        {"rank": 3, "name": "U-resolved affine parahoric lift", "scope": "lift the 81-address finite-link torsor to an affine/parahoric sheaf or Hecke client with Mackey and nearby-cycle controls"},
        {"rank": 4, "name": "periodic spherical receiver", "scope": "construct a justified orbit or grading-periodic category, then test four cuts and the dicyclic H2 coherence"},
        {"rank": 5, "name": "geometric DB chain adapter", "scope": "build a concrete mixed-Hodge cdga model of the elliptic blowup and compare it to the finite path contraction"},
        {"rank": 6, "name": "perfect-solid base change", "scope": "transport K(pi) through a nontrivial completion or untilt square and calculate Tor residuals"},
        {"rank": 7, "name": "incidence-resolved spectral search", "scope": "add isospectral hostile pairs and require witness/incidence reconstruction during spectral candidate ranking"},
        {"rank": 8, "name": "condensed cubical receiver", "scope": "reconstruct the corpus cubespaces-to-condensed-simplicial-sets result and test it against the finite-free benchmark"},
        {"rank": 9, "name": "partial trace and p-adic digit adapters", "scope": "separately audit the two corpus proposals before any atlas connection"},
        {"rank": 10, "name": "blind halo and broad corpus continuation", "scope": "retain fresh benchmark attacks and read-only mirrored-corpus intake as orthogonal sources of surprise"},
    ]
    formal = inputs["theory233-lean-build-receipt.json"]
    result = seal({
        "schema": "Theory233-guarded-synthesis-v1",
        "input_digests": {path: value["digest"] for path, value in inputs.items()},
        "campaign_thesis": "one augmentation tensor can carry genuinely different realizations across a family, but its address cover, normalization, categorical receiver, and native descent data determine what comparison is actually valid",
        "discoveries": discoveries, "cross_lineage_consequences": consequences,
        "search_summary": inputs["theory233-adjudication.json"]["summary"],
        "benchmark_summary": inputs["theory233-halo.json"]["summary"],
        "formal_summary": {"declarations": formal["declaration_count"], "theorems": formal["theorem_count"],
                           "unexpected_axioms": formal["unexpected_axioms"]},
        "ranked_successors": successors,
        "not_claimed": [
            "the classical Hodge conjecture for a very-general or arbitrary octic fourfold",
            "a convention-free objectwise equality between every plane sheaf and labelled matrix factorization",
            "a chain-level geometric DB-to-finite-path equivalence",
            "a motivic affine-flag, Satake, or Newton comparison",
            "a 24-periodic four-cut geometric perverse schober",
            "tensor/inverse-limit exchange for every nuclear almost-solid object",
            "a benchmark hard discharge or automatic search promotion",
        ],
        "verdict": "major family-level realization advance: the Hodge lattice propagates across the whole smooth split locus, while three other lineages gain native geometric or categorical clients and exact obstructions",
        "automatic_promotions": 0,
    })
    checks = {
        "all_inputs_valid": all(valid_digest(value) for value in inputs.values()),
        "twenty_discoveries": len(discoveries) == 20,
        "twelve_consequences": len(consequences) == 12,
        "ten_ranked_successors": [row["rank"] for row in successors] == list(range(1, 11)),
        "forty_seven_adjudicated": result["search_summary"]["search_candidates"] == 47,
        "fifteen_benchmarks_open": result["benchmark_summary"]["hard_obligations"] == 15 and result["benchmark_summary"]["hard_discharges"] == 0,
        "forty_six_Lean_theorems": result["formal_summary"]["theorems"] == 46 and not result["formal_summary"]["unexpected_axioms"],
        "seven_claims_withheld": len(result["not_claimed"]) == 7,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory233-synthesis-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory233-synthesis.json", result)
        write_json(ROOT / "theory233-synthesis-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "discoveries": len(result["discoveries"]),
                      "successors": [row["name"] for row in result["ranked_successors"]]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
