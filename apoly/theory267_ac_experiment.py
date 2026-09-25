"""Frozen AC masks/exposure/coherence/graph receipt generator, stdout only."""
from __future__ import annotations

from dataclasses import asdict
import hashlib
import json
from pathlib import Path

import theory264_ac_receiver as ac
import theory266_ac_acquisition as aq
from theory265_ac_experiment import audit, pack_arcs, pin
from theory266_ac_experiment import finite_image
import theory267_ac_search as search
import theory267_ac_graph as graph
from test_theory267_ac import mask_conformance

ROOT = Path(__file__).resolve().parents[1]


def certificate(raw):
    return ac.Certificate(raw["spec"], tuple(tuple(w) for w in raw["source"]),
                          tuple(tuple(w) for w in raw["target"]), tuple(raw["moves"]),
                          raw["atomic_length"], raw["peak_total_length"], raw["work"], raw["states_digest"])


def build():
    freeze_path = ROOT / "theory267-ac-freeze.json"
    freeze = json.loads(freeze_path.read_text())
    limits = ac.Limits(**freeze["limits"])
    rows = []
    for case in freeze["cases"]:
        source = tuple(tuple(w) for w in case["source"])
        row = {"id": case["id"], "source": source,
               "initial_unique_occurrence_status": aq.acquire(source).status}
        for arm in ("raw", "masked", "exposing"):
            result = search.run(source, arm=arm, budget=freeze["native_probe_budget"],
                                named_budget=freeze["named_charge_budget"], limits=limits,
                                acquisition_limits=aq.AcquisitionLimits(**freeze["acquisition"]),
                                prefix_depth=freeze["exposure_max_prefix_depth"],
                                prefix_states=freeze["exposure_max_states"])
            result["proof_arcs"] = pack_arcs(result["proof_arcs"])
            if result["certificate"]:
                result["independent_audit"] = audit(certificate(result["certificate"]))
            row[arm] = result
        rows.append(row)
    controls = []
    for item in freeze["controls"]:
        source = tuple(tuple(w) for w in item["source"])
        result = search.run(source, arm="exposing", budget=freeze["native_probe_budget"],
                            named_budget=freeze["named_charge_budget"], limits=limits,
                            prefix_depth=freeze["exposure_max_prefix_depth"],
                            prefix_states=freeze["exposure_max_states"])
        assert result["status"] == "bounded_stop"
        result["proof_arcs"] = pack_arcs(result["proof_arcs"])
        controls.append({"id": item["id"], "result": result,
                         "independent_obstruction": finite_image(source) if "finite" in item["id"] else
                         {"abelianization": "Z/2 x Z/2", "determinant": 4}})
    coherence = graph.coherence()
    # Independent sibling and Fox audits for representative higher cells.
    for name, spec in (("shared_read_square", ac.STABLE),
                       ("same_endpoint_unequal_work_square", ac.ORDINARY),
                       ("critical_overlap", ac.ORDINARY)):
        cell = coherence[name]
        cell["independent_left_audit"] = audit(ac.replay(cell["source"], cell["left_moves"], spec=spec))
        cell["independent_right_audit"] = audit(ac.replay(cell["source"], cell["right_moves"], spec=spec))
        if "repaired_right_moves" in cell:
            cell["independent_repair_audit"] = audit(ac.replay(cell["source"], cell["repaired_right_moves"], spec=spec))
    local = ["theory267-ac-freeze.json", "apoly/theory267_ac_inputs.py", "apoly/theory267_ac_masks.py",
             "apoly/theory267_ac_search.py", "apoly/theory267_ac_graph.py", "apoly/theory267_ac_experiment.py",
             "apoly/test_theory267_ac.py", "apoly/theory264_ac_receiver.py", "apoly/theory265_ac_substitution.py",
             "apoly/theory265_ac_experiment.py", "apoly/theory266_ac_acquisition.py",
             "apoly/theory266_ac_experiment.py", "apoly/presentation_residual_core.py"]
    sibling = ROOT.parent / "Andrews-Curtis"
    external = ["competition/tools/verifier/core.py", "competition/tools/verifier/stable_core.py",
                "competition/tools/verifier/data/move_spec.json", "competition/tools/verifier/data/stable_move_spec.json"]
    return {"schema": "theory267-ac-native-masks-exposure-coherence-spectral-v2",
            "retained_predecessor": "theory267-ac.json",
            "cost_revision": "Count both validate_state/checked_word passes (free reduction and alphabet) in mask and compiler precheck; v1 counted one. No frozen inputs, quotas, mathematical masks, path ordering or successful certificates changed. V2's named totals and capped-stop traces are authoritative; v1's undercounted totals are retained only as a development failure.",
            "baseline": freeze["baseline"], "automatic_promotions": 0,
            "freeze_sha256": hashlib.sha256(freeze_path.read_bytes()).hexdigest(),
            "pins": [pin(ROOT / p) for p in local] + [pin(sibling / p) for p in external],
            "mask_conformance": mask_conformance(), "cases": rows, "controls": controls,
            "coherence": coherence, "move_graph": graph.graph_pilot(),
            "evaluation": {"successes": {arm: sum(r[arm]["status"] == "found" for r in rows)
                                         for arm in ("raw", "masked", "exposing")},
                           "exposure_new_guard_successes": [r["id"] for r in rows if r["initial_unique_occurrence_status"] != "acquired" and r["exposing"]["status"] == "found"],
                           "cost_guard": freeze["comparison"], "holdout_guard": freeze["holdouts"],
                           "independent_success_families_at_most": 1, "trained_models": 0,
                           "RL_return_conditioned_readiness": "not met; not enabled",
                           "comparison_metadata_prepass": "Initial unique-occurrence classification is a disclosed out-of-arm post-freeze evaluation prepass, not a producer input or an uncharged search proposal; each exposing arm repeats and charges its own acquisition."},
            "trajectories": [{"family": "native-prefix-unique-occurrence-acquisition", "instance": r["id"],
                              "receiver": ac.STABLE, "source": r["source"], "target": (),
                              "moves": r["exposing"]["certificate"]["moves"],
                              "states_digest": r["exposing"]["certificate"]["states_digest"],
                              "authority": "exact native certificate, no automatic promotion"}
                             for r in rows if r["exposing"]["status"] == "found"],
            "retained_development_failure": {
                "failure": "Initial exposing implementation enforced 64 expanded outgoing states, not 64 visited acquisition states: depth-limit leaves were acquired without incrementing the counter.",
                "affected_case": "fresh-10", "initial_attempts": 201, "initial_native_probes": 896,
                "initial_named_charge": 13056, "initial_status": "bounded_stop",
                "correction": "Count every popped acquisition state before its scan, including leaves. Frozen inputs, budgets and ordering unchanged; all success outcomes unchanged. Add regression test.",
                "scope": "implementation conformance fix, not outcome-driven input or quota tuning"},
            "remaining_debt": ["full higher-coherence presentation beyond fixed-row squares", "spectral guidance has not been used by proposal search", "row-swap fold carries no native lift", "fresh-10 no returned path under either frozen search grammar", "no general AC or nonreachability conclusion", "no Lean/Python bridge"]}


if __name__ == "__main__":
    print(json.dumps(build(), sort_keys=True, indent=2))
