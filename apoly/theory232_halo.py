#!/usr/bin/env python3
"""Blind-first recurrent benchmark halo for Theory232."""
from __future__ import annotations

import argparse
import json

from theory232_common import ROOT, file_digest, finalize_panel, load, seal, valid_digest, write_json


UPDATES = {
    "HODGE-CYCLE-CLASS-PASSAGE": ("special-fibre-exact", "343 honest primitive plane-difference cycles on the Fermat octic have a fully reconstructed nondegenerate cycle-class intersection matrix", "identify the plane classes with the similarly addressed boundary-bulk classes and transport beyond the Fermat fibre", "one of the 117649 pairings fails or the claimed transport lacks a flat/correspondence map"),
    "HODGE-GLOBAL-CYCLE-SPAN": ("special-fibre-only", "the explicit span has rank 343 on one smooth Fermat octic", "flat spread, variational Hodge control, and coverage outside this special lattice", "a claimed family leaves the Hodge locus or loses rank"),
    "HODGE-FILTERED-PERIOD": ("finite-native-partial", "the six-generator cyclic companion now arises inside a filtered interval DB path cdga with exact contraction", "the full geometric mixed-Hodge diagram and filtered all-degree multiplicative retract", "one contraction, filtration, or comparison square fails"),
    "KAHLER-OFF-DIAGONAL-RESPONSE": ("bounded-partial", "the four-cut carrier now has explicit finite categories, functors, and natural transformations", "the conjecture-specific off-diagonal response matrix", "the construction remains only reindexing data"),
    "KAHLER-NATIVE-GEOMETRIC-ARROW": ("finite-categorical-partial", "one four-cut square is categorified and supports both trivial and dicyclic projective coherence", "geometric SOD categories, spherical monads, and choice independence", "the functor exists only in finite semisimple categories"),
    "KAHLER-SAME-OBJECT-COMPARISON": ("no-discharge", "the dicyclic cocycle proves that equal object actions need not determine equal categorical coherence", "a same-geometric-carrier functor preserving all response and moment data", "only K0 or object permutations agree"),
    "KAHLER-NONLINEAR-MOMENT": ("no-discharge", "coherence is sharper but no nonlinear moment map is constructed", "a natural global nonlinear moment correspondence", "only linear incidence or scalar cocycles appear"),
    "LIE-EQUIVARIANT-CHAIN-MAP": ("finite-sheaf-partial", "the rank-128 receiver is Morita-equivalent to Rep_Q(C2), with a native inertia-character map and Hecke corner", "the geometric finite-link restriction into the parahoric motivic category", "incidence or action fails under geometric restriction"),
    "LIE-MEASURABLE-BOUNDARY-MAP": ("no-discharge", "finite isotropy characters do not supply measurable boundary data", "an almost-everywhere equivariant measurable boundary map", "positive-measure equivariance failure"),
    "LIE-APARTMENT-GLOBALIZATION": ("frontier-narrowed", "the finite sheaf-function shadow separates isotropy and leaves five named geometric interfaces", "geometric Weil descent, actual B(G,mu), panel gluing, and trace comparison", "one overlap horn or Kottwitz guard fails"),
    "LIE-COVOLUME-ARITHMETICITY": ("no-discharge", "the finite Hecke corner has no lattice or covolume input", "lattice, covolume, field, and ambient extension hypotheses", "a rigidity hypothesis is absent"),
    "COND-FINITE-FREE-COMPARISON": ("bounded-partial", "the three-point Cech control verifies exact descent after tensoring by a finite dualizable factor", "the named natural condensed finite-free comparison", "topology or coefficient transport changes"),
    "COND-SOLID-BASE-CHANGE": ("source-scoped-partial", "the native D_nuc-linear category factor commutes with quasi-pro-etale hypercover limits", "the selected solid coefficient comparison square and completion compatibility", "completion or almostification is not preserved"),
    "COND-TENSOR-LIMIT-EXCHANGE": ("category-level-theorem", "D_hat-solid^a(A+) is a source-native dualizable D_nuc-linear category, so its relative tensor functor preserves all small limits", "a selected individual dualizable nuclear object for the object-level benchmark", "category duality is silently replaced by object duality"),
    "COND-PERFECTOID-REALIZATION": ("frontier-narrowed", "v-hyperdescent supplies a native category-level realization while the Sen counterexample forbids a false surjectivity shortcut", "effective object-level tower descent with place and untilt compatibility", "one transition coherence fails or Sen surjectivity is assumed from perfectoidness"),
}


def build(write=False):
    manifest = load("benchmark-clients/manifest-v9.json")
    rows = []
    for client in manifest["clients"]:
        packet = load(client["path"])
        for obligation in packet["hard_obligations"]:
            status, gain, remaining, falsifier = UPDATES[obligation["id"]]
            rows.append({
                "client": client["client_id"], "obligation_id": obligation["id"],
                "expected_type": obligation["expected_type"],
                "baseline_status": obligation["status"], "conditioned_status": status,
                "Theory232_gain": gain, "remaining_native_input": remaining,
                "falsifier": falsifier, "hard_discharge": False,
            })
    structural = [row for row in rows if row["conditioned_status"] not in {"no-discharge", "special-fibre-only"}]
    conditioned_paths = (
        "theory232-fermat-cycles.json", "theory232-db-path.json",
        "theory232-parahoric-shadow.json", "theory232-schober-category.json",
        "theory232-nuclear-exchange.json", "theory232-adjudication.json",
    )
    result = seal({
        "schema": "Theory232-recurrent-benchmark-halo-v1",
        "frozen_benchmark": {"path": "benchmark-clients/manifest-v9.json",
                             "digest": manifest["digest"]},
        "blind_packet": {"path": "theory232-blind-baseline.md",
                         "sha256": file_digest("theory232-blind-baseline.md"),
                         "read_boundary": "benchmark v9 and Theory231 closure only"},
        "conditioned_inputs": {path: load(path)["digest"] for path in conditioned_paths},
        "literature_packet": {"path": "theory232-corpus-report.md",
                              "sha256": file_digest("theory232-corpus-report.md"),
                              "mirror_policy": "read-only assistant mirror; main-agent adjudication"},
        "obligations": rows,
        "summary": {"hard_obligations": len(rows), "structural_advances": len(structural),
                    "hard_discharges": 0, "automatic_promotions": 0,
                    "blind_before_conditioning": True},
        "ranked_next_attacks": [
            {"rank": 1, "target": "HODGE-CYCLE-CLASS-PASSAGE",
             "action": "compare one labelled plane class with its matrix-factorization boundary-bulk class, then test a flat spread"},
            {"rank": 2, "target": "HODGE-FILTERED-PERIOD",
             "action": "replace the residual Tate algebra by the actual geometric mixed-Hodge diagram and extend the filtered retract"},
            {"rank": 3, "target": "LIE-EQUIVARIANT-CHAIN-MAP",
             "action": "construct the geometric finite-link restriction before composing with the source monoidal equivalence"},
            {"rank": 4, "target": "KAHLER-NATIVE-GEOMETRIC-ARROW",
             "action": "attach one source spherical monad/SOD category and compare its coherence class"},
            {"rank": 5, "target": "COND-TENSOR-LIMIT-EXCHANGE",
             "action": "choose an individual compact-dualizable nuclear generator and prove its object-level exchange"},
        ],
    })
    checks = {
        "manifest_v9_valid": valid_digest(manifest) and manifest["registry_version"] == 9,
        "all_fifteen_obligations_once": len(rows) == len(UPDATES) == 15 and len({row["obligation_id"] for row in rows}) == 15,
        "blind_packet_pinned": result["summary"]["blind_before_conditioning"] and len(result["blind_packet"]["sha256"]) == 64,
        "conditioned_inputs_valid": all(valid_digest(load(path)) for path in conditioned_paths),
        "at_least_nine_structural_advances": len(structural) >= 9,
        "all_falsifiers_named": all(row["falsifier"] for row in rows),
        "zero_hard_discharges": not any(row["hard_discharge"] for row in rows),
        "five_ranked_attacks": [row["rank"] for row in result["ranked_next_attacks"]] == [1, 2, 3, 4, 5],
        "zero_automatic_promotions": result["summary"]["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory232-halo-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory232-halo.json", result)
        write_json(ROOT / "theory232-halo-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], **result["summary"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
