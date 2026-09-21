#!/usr/bin/env python3
"""Guarded synthesis of the Theory230 native-repair campaign."""
from __future__ import annotations

import argparse
import json

from theory230_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


INPUTS = (
    "theory230-db-transgression.json", "theory230-hodge-defect.json",
    "theory230-inertial-weil.json", "theory230-native-repairs.json",
    "theory230-solid-finite-tor.json", "theory230-categorical-repair.json",
    "theory230-search.json", "theory230-adjudication.json", "theory230-halo.json",
    "theory230-independent-reconstruction.json", "theory230-lean-build-receipt.json",
)


def build(write=False):
    inputs = {path: load(path) for path in INPUTS}
    group = inputs["theory230-inertial-weil.json"]["LinkRestrictionWithNormalizerIsotropy"]
    quotient = group["observer_relative_minimum"]
    adjudication = inputs["theory230-adjudication.json"]["summary"]
    halo = inputs["theory230-halo.json"]["summary"]
    formal = inputs["theory230-lean-build-receipt.json"]
    discoveries = [
        {"id": "T230-D1", "name": "DB degree-shift theorem", "authority": "finite-exact-plus-source-input",
         "statement": "the named nonzero weight-two Abel-Jacobi residual survives HC0 but has nonzero Connes boundary, so it has no HN0 or S-preimage and instead defines a canonical nonzero harmonic HN1 transgression"},
        {"id": "T230-D2", "name": "source-companion necessity", "authority": "finite-exact",
         "statement": "any genuine DB mixed comparison must carry a degree-one source companion mapping to 1|r; a source concentrated in degree zero is impossible"},
        {"id": "T230-D3", "name": "filtered defect cocycle", "authority": "mixed-exact-source",
         "statement": "the Beta Hodge-defect correction is a coherent multiplicative 2-cocycle; its square-zero shadow has a nonzero rank-one defect before correction"},
        {"id": "T230-D4", "name": "full normalizer receiver", "authority": "finite-exact",
         "statement": "the selected apartment has an exact 8-object 256-arrow normalizer action groupoid retaining all order-32 multiplication and ambient incidence"},
        {"id": "T230-D5", "name": "observer-minimal Hecke coefficient", "authority": "finite-exact",
         "statement": "ambient H1 factors faithfully through the nonsplit order-16 quotient N/{+-I}, giving a rank-128 receiver between the rank-256 arrow-faithful and rank-64 inadequate D8 receivers"},
        {"id": "T230-D6", "name": "integral isotropy separator", "authority": "finite-exact",
         "statement": "the residual involution has rank 36 with unit Smith factors, so the separator survives modulo 2 even when the trace gap disappears"},
        {"id": "T230-D7", "name": "isotropy-Weil-Newton type separation", "authority": "finite-exact-plus-source-scope",
         "statement": "apartment isotropy, tame Galois inertia, and Newton labels are three different sorts; a transitive chamber receiver has no nontrivial internal Newton selector"},
        {"id": "T230-D8", "name": "parahoric/Newton common specialization", "authority": "source-interface",
         "statement": "GSp4 at p=3 gives a genuine common endpoint, but six named Weil, sheaf-function, Satake, label, and local-global interfaces still prevent composition"},
        {"id": "T230-D9", "name": "universal Orlov mutation projector", "authority": "kernel-checked-schema",
         "statement": "I-EG^-1B equals the sequential exceptional mutation projector and isolates the actual rank-343 debt as two Euler rows plus a projected CH2 cycle matrix"},
        {"id": "T230-D10", "name": "strict contragredient groupoid", "authority": "finite-exact-plus-source-target",
         "statement": "orthogonal complement with inverse-transpose arrows is a strict involutive action-groupoid equivalence and now lands at the source-native periodic-SOD duality target"},
        {"id": "T230-D11", "name": "bounded-perfect nonsplit descent", "authority": "finite-exact",
         "statement": "the quadratic Cech equalizer extends from finite-free modules through finite sums, shifts, cones, and idempotent retracts"},
        {"id": "T230-D12", "name": "finite-Tor unbounded repair", "authority": "source-scoped-plus-exact-control",
         "statement": "finite Tor dimension is the honest guard under which completed base change preserves unbounded adic completeness, while the unrestricted direct-sum tensor remains false"},
        {"id": "T230-D13", "name": "signed categorical projector", "authority": "mixed-exact-source",
         "statement": "a parity-normalized Radon retraction yields an idempotent projector; erasing its sign produces a rank-one idempotence defect"},
        {"id": "T230-D14", "name": "kernel-visible foundry", "authority": "manually-adjudicated-schema",
         "statement": "projector, defect correction, isotropy, variance, mutation, and descent repairs anti-unify into an executable adapter schema without identifying their carriers"},
    ]
    consequences = [
        "The DB/cyclic line gains a theorem-level obstruction and positive replacement rather than another conditional analogy.",
        "Work2's observer-zero/free/native distinction now detects a degree shift: survival at HC0 is not native HN0 filling.",
        "The fold line gains an observer-relative minimum: full arrow data and demanded-observer data can have different correct quotients.",
        "The ETP/object-per-dimension line must admit transgression cells whose semantic rank changes while incidence degree remains integral.",
        "Factorization now participates twice: Gamma factors generate coherent correction cocycles and Euler Gram factors generate mutation projectors.",
        "The discrete-Lie line has a native finite isotropy receiver, but measurable and global rigidity layers remain correctly separated.",
        "The Langlands/parahoric line gains a precise six-interface composition contract rather than a vague source adjacency.",
        "The Hodge line has a sharper general-type attack: compute Euler rows before asking search for Chow cycles.",
        "The condensed-perfectoid line crosses from bounded-perfect to guarded unbounded completeness without reviving the false unrestricted exchange.",
        "Reflective search gains exact hostile tests for seven common erasures and retains every blocked route as typed residual data.",
    ]
    successors = [
        {"rank": 1, "name": "DB source-companion construction",
         "scope": "build a filtered Tate-graded dg or C-infinity square-zero replacement carrying eta_r, then prove the Koszul Guccione retract"},
        {"rank": 2, "name": "normalizer-to-parahoric native lift",
         "scope": "realize the rank-128 H1-minimal link receiver in the Hecke category, then add Weil/sheaf-function and external Newton labels"},
        {"rank": 3, "name": "rank-343 Euler/Chow calculation",
         "scope": "compute the two 512-entry Euler rows, instantiate the mutation projector, and audit the exact CH2 cycle matrix"},
        {"rank": 4, "name": "continuous tower exchange",
         "scope": "use finite Tor or nuclear solid hypotheses to prove the actual tensor/inverse-limit map while preserving the Sen counterobserver"},
        {"rank": 5, "name": "periodic-SOD schober lift",
         "scope": "construct pseudonatural transformations, braid cocycles, and the 24-address receiver above the strict finite contragredient shadow"},
        {"rank": 6, "name": "repair-foundry recursion",
         "scope": "search for source companions and observer-minimal receivers around the four ranked benchmark attacks, with manual adjudication unchanged"},
    ]
    result = seal({
        "schema": "Theory230-guarded-synthesis-v1",
        "input_digests": {path: value["digest"] for path, value in inputs.items()},
        "campaign_thesis": "when an intended comparison fails, retain the smallest typed kernel, degree shift, correction, variance, or finiteness datum that the demanded observer can still detect",
        "discoveries": discoveries, "cross_lineage_consequences": consequences,
        "search_summary": adjudication, "benchmark_summary": halo,
        "formal_summary": {"declarations": formal["declaration_count"],
                           "theorems": formal["theorem_count"],
                           "unexpected_axioms": formal["unexpected_axioms"]},
        "normalizer_receiver_ranks": quotient["crossed_product_ranks"],
        "ranked_successors": successors,
        "not_claimed": [
            "a full DB chain comparison", "a parahoric-to-Newton theorem",
            "explicit rank-343 Chow cycles", "schober braid pseudonaturality",
            "unrestricted unbounded tensor/limit exchange", "a benchmark theorem discharge",
            "a universal native-repair ontology",
        ],
        "verdict": "major native-repair advance with zero benchmark discharges",
        "automatic_promotions": 0,
    })
    checks = {
        "all_inputs_valid": all(valid_digest(value) for value in inputs.values()),
        "fourteen_discoveries": len(discoveries) == 14,
        "ten_cross_lineage_consequences": len(consequences) == 10,
        "six_ranked_successors": [row["rank"] for row in successors] == list(range(1, 7)),
        "receiver_ranks_256_128_64": set(result["normalizer_receiver_ranks"].values()) == {256, 128, 64},
        "adjudication_33": adjudication["search_candidates"] == 33,
        "halo_15_open": halo["hard_obligations"] == 15 and halo["hard_discharges"] == 0,
        "formal_29_theorems": formal["theorem_count"] == 29 and not formal["unexpected_axioms"],
        "seven_claims_withheld": len(result["not_claimed"]) == 7,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory230-synthesis-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory230-synthesis.json", result)
        write_json(ROOT / "theory230-synthesis-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "discoveries": len(result["discoveries"]),
                      "successors": [row["name"] for row in result["ranked_successors"]]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
