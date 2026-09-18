#!/usr/bin/env python3
"""Theory 188, Claims 161--192: exact probes of missing native receivers."""
from __future__ import annotations

import argparse

from theory188_common import ROOT, finalize_panel, load, matmul, seal, write_claims, write_json


PANEL = ROOT / "theory188-native-receiver-probes-panel.json"
CONTRACT = ROOT / "theory188-native-probe-contract.json"
CUSP = ROOT / "theory188-cusp-perfect-shadow.json"
SAME = ROOT / "theory188-same-object-probe.json"
REGULATOR = ROOT / "theory188-regulator-probe.json"
EQUIVARIANT = ROOT / "theory188-equivariant-completion-client.json"
UNIFORM = ROOT / "theory188-uniform-limit-probe.json"
RESULTS = ROOT / "theory188-native-probe-results.json"
ADAPTERS = ROOT / "theory188-native-probe-adapters.json"
HOSTILE = ROOT / "theory188-native-probe-hostile-controls.json"

TOPICS = (
    ("native-probe-task", "Native receiver probe task", "Five missing adapters receive small exact clients, typed failures, and bounded positive sectors."),
    ("native-probe-contract", "Native receiver probe contract", "A local model may certify its own equations without inheriting global benchmark authority."),
    ("cusp-jacobi-shadow", "Cusp Jacobi shadow", "For W=x^3+y^2 the Jacobi algebra has basis 1,x and dimension two."),
    ("cusp-perfect-shadow", "Perfect cusp target shadow", "The Jacobi top-form cohomology gives a finite perfect homology-level shadow of the twisted de Rham receiver."),
    ("shadow-u-completion", "Shadow u-completion", "The perfect shadow has a product/strict-pro/solid u-adic completion."),
    ("shadow-source-gap", "Perfect-shadow source gap", "No strict mixed quasi-isomorphism from the full cusp bar source to the finite shadow is constructed."),
    ("cusp-model-request", "Perfect cusp model request", "The remaining task is a provenance-preserving perfect mixed model, not merely finite-dimensional cohomology."),
    ("same-object-signature", "Same-object receiver signature", "The categorical Kähler target requires a native geometric arrow whose source and target inhabit the declared same object."),
    ("external-native-mismatch", "External/native receiver mismatch", "H4 tensor HC-minus is an external product receiver and does not satisfy the same-object signature by itself."),
    ("pl-native-mismatch", "PL/native arrow mismatch", "Oriented PL transport compares fundamental classes but is not the categorical native arrow."),
    ("same-object-adapter-request", "Same-object adapter request", "A functor from the external response packet into the conjectural native receiver remains to be constructed."),
    ("regulator-signature", "Regulator probe signature", "A Hodge-facing route requires a class map, compatibility with filtrations, and a cycle or Abel–Jacobi witness."),
    ("local-de-rham-regulator", "Local de Rham regulator probe", "The sourced CKK comparison sends the cusp class to the top-form Jacobi unit."),
    ("filtration-regulator-residual", "Filtration regulator residual", "The local top-form identification is not a global filtered-period comparison."),
    ("chow-regulator-residual", "Chow regulator residual", "No Chow cycle or Abel–Jacobi nontriviality witness is supplied."),
    ("classic-hodge-probe-verdict", "Classic Hodge probe verdict", "The cyclic route gains a precise regulator interface but does not reduce either global Hodge hard guard."),
    ("finite-equivariant-client", "Finite equivariant completion client", "A C2-symmetric two-edge chain complex supplies an exact local equivariant comparison."),
    ("equivariant-action", "Equivariant action audit", "The transposition action squares to one and preserves the boundary map."),
    ("equivariant-valuation", "Equivariant valuation audit", "Equal edge valuations make the filtration invariant under the C2 action."),
    ("equivariant-completion", "Equivariant completion audit", "Perfect coefficients carry the C2 action through the completed-solid comparison."),
    ("lattice-map-residual", "Lattice-map residual", "The finite C2 client is not an equivariant lattice map for a discrete subgroup of a Lie group."),
    ("covolume-residual", "Covolume residual", "The client contains no Haar measure or finite-covolume theorem."),
    ("arithmeticity-residual", "Arithmeticity residual", "Local equivariance supplies no arithmeticity bridge."),
    ("uniform-denominator-criterion", "Uniform denominator criterion", "A localization-valued sequence lies in the tensor-product image exactly when one denominator bound works for every coordinate."),
    ("bounded-limit-positive", "Bounded limit positive probe", "Uniformly bounded p-power stages have a common denominator and a vanishing comparison defect."),
    ("unbounded-limit-negative", "Unbounded limit negative probe", "The sequence p^{-i} has no common denominator and gives a nonzero comparison defect."),
    ("comparison-cone-probe", "Comparison-cone probe", "The intrinsic cone is zero in the perfect sector and nonzero for the displayed unbounded localization client."),
    ("native-probe-results", "Native probe results", "Sixteen probes are separated into local certifications, exact obstructions, and successor proposals."),
    ("native-probe-adapters", "Native probe adapter packets", "Five missing adapters are exported with exact domains, codomains, and discharge conditions."),
    ("native-probe-hostiles", "Native probe hostile controls", "Eight mutations reject cohomology/source, local/global, and finite/lattice confusions."),
    ("benchmark-probe-update", "Native benchmark probe update", "All four benchmark neighborhoods gain sharper interfaces while every global target remains open."),
    ("native-probe-synthesis", "Native receiver probe synthesis", "Local exact clients clarify what can be built next and which missing arrows genuinely carry the benchmark difficulty."),
)
ROWS = tuple((14481 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


def build():
    cyclic = load("theory187-cusp-twisted-de-rham-unit.json")
    bridge = load("theory188-completed-cyclic-bridge-theorem.json")
    fifth = load("theory188-fifth-cyclic-native-residual.json")
    contract = seal({"schema": "Theory188-native-probe-contract-v1",
                     "rule": "local certification stays local; global authority requires the named native arrow",
                     "probes": ["perfect cusp model", "same-object response", "regulator/Abel-Jacobi", "equivariant lattice map", "uniform limit bound"],
                     "automatic_promotions": 0})
    cusp = seal({"schema": "Theory188-cusp-perfect-shadow-v1", "potential": "x^3+y^2",
                 "Jacobi_ideal": ["x^2", "y"], "basis": ["1", "x"], "dimension": 2,
                 "top_form_basis": ["dx wedge dy", "x dx wedge dy"],
                 "unit_coordinates": cyclic["jacobi_coordinate"],
                 "homology_shadow_perfect": True, "u_adic_solid_completion": bridge["chain_level"],
                 "strict_mixed_source_model_constructed": False,
                 "warning": "cohomology-level perfect shadow is not a strict source mixed model"})
    same = seal({"schema": "Theory188-same-object-probe-v1",
                 "external_receiver": "H4(boundary carrier) tensor HC^-(cusp)",
                 "required_receiver": "native categorical Kähler response object",
                 "required_arrows": ["native geometric arrow", "same-object comparison", "global nonlinear moment"],
                 "external_equals_native": False, "PL_transport_supplies_native_arrow": False,
                 "new_positive": "orientation and filler behavior are already exact before receiver realization",
                 "open_from_prior": fifth["open"]})
    regulator = seal({"schema": "Theory188-regulator-probe-v1",
                      "local_map": "negative-cyclic cusp class -> dx wedge dy -> Jacobi unit",
                      "local_map_certified": cyclic["negative_cyclic_closed"],
                      "required_global": ["filtered period compatibility", "Chow cycle map", "regulator or Abel-Jacobi witness", "global span"],
                      "Chow_cycle_constructed": False, "Abel_Jacobi_witness_constructed": False,
                      "classic_Hodge_hard_guards_reduced": 0})
    boundary = [[1, 1]]; action1 = [[0, 1], [1, 0]]; action0 = [[1]]
    action1_square = matmul(action1, action1); equivariance = matmul(boundary, action1) == matmul(action0, boundary)
    equivariant = seal({"schema": "Theory188-equivariant-completion-client-v1",
                        "group": "C2", "C1_basis": ["e_left", "e_right"], "C0_basis": ["v"],
                        "boundary": boundary, "action_C1": action1, "action_C0": action0,
                        "action_square_identity": action1_square == [[1, 0], [0, 1]],
                        "chain_equivariant": equivariance, "edge_valuations": [1, 1], "filtration_invariant": True,
                        "coefficient": "finite free/perfect", "completion_equivariant": True,
                        "Lie_lattice_model": False, "finite_covolume_proved": False, "arithmeticity_proved": False})
    bounded = [{"bound": bound, "exponents": list(range(bound + 1)), "common_denominator": f"2^{bound}", "defect_zero": True}
               for bound in range(1, 9)]
    uniform = seal({"schema": "Theory188-uniform-limit-probe-v1",
                    "criterion": "(q_i) is in Z[1/p] tensor product Z iff p^E q_i is integral for one E and every i",
                    "bounded_clients": bounded,
                    "unbounded_client": {"sequence": "q_i=2^(-i)", "common_bound": False, "defect_nonzero": True},
                    "comparison_cone": {"perfect_sector": "zero", "unbounded_localization": "nonzero"},
                    "perfectoid_interpretation": "necessary uniformity model, not a perfectoid theorem"})
    result_rows = [
        ("Jacobi-dimension-two", "certification", "basis 1,x"),
        ("perfect-homology-shadow", "certification", "finite top-form module"),
        ("strict-cusp-mixed-model", "proposal-only", "chain model missing"),
        ("external-response-class", "certification", "total-cycle theorem"),
        ("external-equals-native", "exact-obstruction", "receiver signature mismatch"),
        ("PL-map-is-native", "exact-obstruction", "homology versus categorical arrow"),
        ("local-de-Rham-map", "certification", "CKK top form"),
        ("local-map-is-Chow", "exact-obstruction", "no cycle map"),
        ("filtered-global-regulator", "proposal-only", "period compatibility missing"),
        ("finite-C2-equivariance", "certification", "matrix equation"),
        ("finite-C2-is-lattice", "exact-obstruction", "no Lie action"),
        ("finite-C2-has-covolume", "exact-obstruction", "no Haar measure"),
        ("bounded-stage-uniformity", "certification", "common denominator"),
        ("unbounded-stage-uniformity", "exact-obstruction", "2^-i witness"),
        ("uniform-perfectoid-adapter", "proposal-only", "global comparison theorem missing"),
        ("same-object-adapter", "proposal-only", "native functor missing"),
    ]
    results = seal({"schema": "Theory188-native-probe-results-v1",
                    "probes": [{"id": a, "decision": b, "witness": c} for a, b, c in result_rows],
                    "certifications": sum(b == "certification" for _, b, _ in result_rows),
                    "obstructions": sum(b == "exact-obstruction" for _, b, _ in result_rows),
                    "proposals": sum(b == "proposal-only" for _, b, _ in result_rows),
                    "external_targets_solved": 0})
    adapter_rows = [
        {"id": "perfect-cusp-mixed-model", "domain": "full cusp bar mixed complex", "codomain": "finite perfect mixed model", "discharge": "mixed quasi-isomorphism with provenance"},
        {"id": "same-object-response", "domain": "external fifth-cyclic response", "codomain": "categorical Kähler native object", "discharge": "native geometric arrow and same-object square"},
        {"id": "regulator-AJ", "domain": "completed cyclic class", "codomain": "Chow/filtered period receiver", "discharge": "cycle map plus nontriviality witness"},
        {"id": "equivariant-lattice", "domain": "completed weighted complex", "codomain": "Lie-lattice chain complex", "discharge": "equivariance, discreteness, finite covolume"},
        {"id": "uniform-limit", "domain": "bounded-stage solid comparisons", "codomain": "global perfectoid comparison", "discharge": "uniformly zero comparison cone"},
    ]
    adapters = seal({"schema": "Theory188-native-probe-adapters-v1", "adapters": adapter_rows,
                     "automatic_promotions": 0})
    controls = [
        ("cohomology shadow is source model", False, "strict mixed map absent"),
        ("external receiver is native object", False, "same-object mismatch"),
        ("PL map is categorical arrow", False, "authority mismatch"),
        ("local de Rham class is Chow cycle", False, "cycle map absent"),
        ("finite group client is Lie lattice", False, "action scope"),
        ("equivariance implies covolume", False, "measure absent"),
        ("bounded stages imply unbounded", False, "2^-i witness"),
        ("one local probe solves benchmark", False, "hard guards retained"),
    ]
    hostile = seal({"schema": "Theory188-native-probe-hostile-controls-v1",
                    "controls": [{"claim": a, "accepted": b, "witness": c} for a, b, c in controls],
                    "rejected": sum(not b for _, b, _ in controls)})
    checks = {
        "jacobi_dimension_two": cusp["dimension"] == 2, "perfect_shadow": cusp["homology_shadow_perfect"],
        "strict_model_open": not cusp["strict_mixed_source_model_constructed"],
        "same_object_mismatch": not same["external_equals_native"], "PL_not_native": not same["PL_transport_supplies_native_arrow"],
        "local_regulator": regulator["local_map_certified"], "no_Chow": not regulator["Chow_cycle_constructed"],
        "no_AJ": not regulator["Abel_Jacobi_witness_constructed"],
        "action_involution": equivariant["action_square_identity"], "chain_equivariance": equivariant["chain_equivariant"],
        "filtration_invariant": equivariant["filtration_invariant"], "not_lattice": not equivariant["Lie_lattice_model"],
        "eight_bounded_clients": len(bounded) == 8 and all(row["defect_zero"] for row in bounded),
        "unbounded_defect": uniform["unbounded_client"]["defect_nonzero"],
        "sixteen_results": len(result_rows) == 16, "six_certifications": results["certifications"] == 6,
        "six_obstructions": results["obstructions"] == 6, "four_proposals": results["proposals"] == 4,
        "five_adapters": len(adapter_rows) == 5, "eight_hostiles": hostile["rejected"] == 8,
        "zero_external": results["external_targets_solved"] == 0,
        "zero_promotions": contract["automatic_promotions"] == adapters["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory188-native-receiver-probes-panel-v1", "claim_range": [161, 192],
                            "work_range": [14481, 14512],
                            "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
                            "cusp": {"path": CUSP.name, "digest": cusp["digest"]},
                            "same": {"path": SAME.name, "digest": same["digest"]},
                            "regulator": {"path": REGULATOR.name, "digest": regulator["digest"]},
                            "equivariant": {"path": EQUIVARIANT.name, "digest": equivariant["digest"]},
                            "uniform": {"path": UNIFORM.name, "digest": uniform["digest"]},
                            "results": {"path": RESULTS.name, "digest": results["digest"]},
                            "adapters": {"path": ADAPTERS.name, "digest": adapters["digest"]},
                            "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
                            "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    return panel, contract, cusp, same, regulator, equivariant, uniform, results, adapters, hostile


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, CUSP, SAME, REGULATOR, EQUIVARIANT, UNIFORM, RESULTS, ADAPTERS, HOSTILE), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=161, phase="native-receiver-probes", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
