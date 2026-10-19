"""Freeze advisory-only Theory436 blind halo from the pinned Theory435 status."""
from __future__ import annotations

import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def pin(path: str) -> dict:
    data = (ROOT / path).read_bytes()
    historical = subprocess.check_output(["git", "show", f"HEAD:{path}"], cwd=ROOT)
    return {"path": path, "bytes": len(data), "sha256": digest(data),
            "matches_baseline_commit": data == historical}


CLIENTS = ["classical-hodge", "categorical-kahler", "discrete-lie", "condensed-perfectoid"]
paths = ["AGENTS.md", "benchmark-halo-protocol.md", "benchmark-clients/manifest.json",
         "campaign-code/theory435/root/conditioned-halo-v1.json",
         "campaign-code/theory435/blind-halo/advisory-v1.json",
         "atlas-deltas/theory435/atlas/manifest.json",
         "atlas-deltas/theory435/grammar-manifest.json",
         "theory435-search-current-v2.json", "theory435-synthesis-v1.md",
         "theory290-etp.md", "theory253-hpl-etp-advisory.md"]
paths += [f"benchmark-clients/{client}-v31.json" for client in CLIENTS]
specs = {client: json.loads((ROOT / f"benchmark-clients/{client}-v31.json").read_text())
         for client in CLIENTS}
status = json.loads((ROOT / paths[3]).read_text())
config = json.loads((ROOT / "theory435-search-current-v2.json").read_text())

analysis = {
    "classical-hodge": {
        "hypothesis": "The admitted actual octic cycle classes and rational K3 Chow summand can support a receiver-specific span or filtered-comparison question once the target rational subspace and its marked comparison are fixed.",
        "manual_probe": "Compare three admitted inputs in the Theory435 status (degree128 surface class, rank4 rational K3 summand on every smooth fibre, degree896 signed moving cycle) to the three required outputs. An actual cycle gives a source object for a cycle-class route; neither a primitive self-pairing nor the rank4 summand supplies an executable comparison square or an exhaustion theorem for all targeted rational Hodge classes.",
        "hostile_checks": [
            "A nonzero primitive self-pairing and exclusion of fifteen plane families do not identify the original marked24 receiver or exhaust its target class space.",
            "A rational Chow projector on a specified K3 family does not imply an integral marked comparison or algebraicity on another carrier.",
            "A signed primitive cycle is not an effective cycle merely because its square is positive."
        ],
        "local_residuals": ["Original24 comparison", "General algebraicity", "Integral marking", "Global all-direction deformation and semiregularity"],
        "deep_trigger": "A supplied target class or target subspace with an explicit same-object rational cycle-class/period comparison, or a strictly narrowed original24 residual, warrants a focused Hodge attack. A new cycle alone triggers only its local image/span question.",
        "falsifier": "An admitted receiver-valid CycleClassMap, full targeted AlgebraicCycleFamily, or FilteredPeriodComparison discharge certificate contradicts the corresponding no-change gate receipt.",
    },
    "categorical-kahler": {
        "hypothesis": "The new algebraic correspondences could feed categorical reconstruction only through an additional native geometric-to-categorical adapter preserving the actual carrier and higher composition data.",
        "manual_probe": "Type-check the new cycle/Chow outputs against OffDiagonalResponse, GeometricMorphism, SameObjectComparison and NonlinearMomentCorrespondence. None of those native categorical outputs is asserted in the Theory435 status; no geometric-to-Floer or categorical descent adapter is present in that bounded status packet.",
        "hostile_checks": [
            "A Chow idempotent or equality of cohomological dimensions does not give the named native categorical arrow.",
            "The sixteen Ext2 lines and their q1 vanishing in inherited status do not imply q2 vanishing, Ext1 integration, or a nonlinear identity.",
            "A local finite jet cannot replace all-arity coherence on the same carrier."
        ],
        "local_residuals": ["Native geometric-to-Floer/categorical descent adapter", "Full higher compositions and Ext1 integration", "Same-carrier nonlinear naturality"],
        "deep_trigger": "An actual same-carrier geometric-to-categorical map, with compatible higher products and off-diagonal response, is a structural trigger; cycle-rank similarity is not.",
        "falsifier": "A named native map or full response on the benchmark carrier passing its coherence/naturality checks falsifies the corresponding unchanged residual.",
    },
    "discrete-lie": {
        "hypothesis": "An algebraic or integral lattice comparison can enter the standing action-globalization route only after its source action, target boundary/building and complete intertwining data are identified.",
        "manual_probe": "Compare finite characteristic-zero cycle and Chow data with EquivariantChainMap, MeasurableBoundaryMap, GlobalBuildingMorphism and RigidityRealization. The Theory435 status contains no boundary/building map or lattice-arithmeticity producer. Its finite cycle pairings supply none of the incidence, measurable, panel or covolume guards.",
        "hostile_checks": [
            "Finite group or polarized-lattice data cannot replace the original registered coefficient action.",
            "The inherited symmetrizer shortcut fails two registered compact-generator squares, so rank or kernel matching is insufficient.",
            "A relation valid on a finite local presentation does not certify all global building overlap/opposition relations."
        ],
        "local_residuals": ["Original-action chain map preserving every registered square", "Measurable boundary realization", "Panel/opposition globalization", "Field, lattice and covolume hypotheses"],
        "deep_trigger": "A source producer with the original action and verified incidence/intertwining squares, or a genuine global panel/opposition relation producer, warrants deep attack.",
        "falsifier": "A receiver-valid original-action map together with the relevant measurable or global coherence certificate falsifies that unchanged gate.",
    },
    "condensed-perfectoid": {
        "hypothesis": "A characteristic-zero geometric correspondence could contribute after a coefficient- and topology-correct realization in the named solid/condensed tower; finite-stage computations do not make that adapter automatic.",
        "manual_probe": "Compare the finite cycle/Chow outputs against FiniteFreeCondensedComparison, SolidBaseChange, TensorLimitExchange and PerfectoidRealization. The Theory435 status supplies none of these types and expressly retains tower uniformity and solid tensor-limit comparison debt.",
        "hostile_checks": [
            "A finite-rank rational summand does not imply continuous completed base change or extension to an infinite tower.",
            "Pointwise annulus vanishing without a uniform common annulus does not establish tensor/limit exchange.",
            "Pairwise ordinary gluing does not erase the inherited higher Cech/Tor obstruction or prove effective derived descent."
        ],
        "local_residuals": ["Named finite-free condensed comparison", "Solid completed base change", "Uniform tensor-limit exchange", "Effective descent on the actual tower/site"],
        "deep_trigger": "An actual compatible F/R/V or period-sheaf producer plus a uniform completed base-change/descent argument is a typed trigger; finite rational cycle identities are not.",
        "falsifier": "A natural comparison in the named solid/condensed category with checked completeness, uniformity and descent hypotheses falsifies the corresponding no-change gate.",
    },
}

sentinels = []
for client in CLIENTS:
    spec = specs[client]
    residuals = spec["normalized_residuals"]
    entry = {
        "client_id": client,
        "spec_version": spec["spec_version"],
        "spec_embedded_digest": spec["digest"],
        "authority": "advisory receiver-local type/guard comparison; no new mathematical theorem",
        "status_basis": status["clients"]["hodge" if client == "classical-hodge" else client],
        "guards": spec["type_guards"],
        "hard_obligations": spec["hard_obligations"],
        "normalized_residuals_before_and_after": residuals,
        "residual_digest_before": digest(canonical(residuals)),
        "residual_digest_after": digest(canonical(residuals)),
        "disposition": "no-change in standing hard gates; conditional watched trigger retained",
        "deep_attack_executed": False,
        "hard_discharges": [],
        **analysis[client],
    }
    sentinels.append(entry)

packet = {
    "schema": "Theory436BlindHaloAdvisory-v1",
    "campaign": "Theory436",
    "run_id": "t436-fresh-blind-four-client-sentinel-v1",
    "frozen_at_utc": datetime.now(timezone.utc).isoformat(),
    "baseline_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
    "role": "fresh blind sentinel plus orthogonal historical-reopening reader",
    "authority": "advisory only; root performs receiver-local adjudication",
    "automatic_promotions": 0,
    "blindness": {
        "theory436_scope_read": False,
        "theory436_goal_read": False,
        "theory436_papers_read": False,
        "theory436_research_outputs_read": False,
        "literature_mirror_read": False,
        "baseline_status_exposure": "Theory435 conditioned and blind status/guard packets, current v31 client contracts and selected runtime metadata; historical ETP guard notes.",
        "baseline_file_listing_exposure": "Theory435 filenames were listed while locating status packets; no Theory435 paper or proof file was read.",
        "synthesis_exposure": "Only rg-matched halo/status lines in Theory435 synthesis; no successor scope or paper suggestions.",
    },
    "input_pins": [pin(p) for p in paths],
    "atlas_pin": config["current_written_atlas"],
    "grammar_pin": config["current_written_grammar"],
    "search_bounds": {
        "method": "Fresh manual type-and-guard comparison of the four current contracts against Theory435's final benchmark-status outputs; inherited hostile guards consulted without replay.",
        "standing_clients": 4,
        "hard_gates": sum(len(specs[c]["hard_obligations"]) for c in CLIENTS),
        "graph_search_calls": 0,
        "checker_replays": 0,
        "new_mathematical_proofs": 0,
        "scope": "No Theory436 delta was visible. This is a baseline sentinel, not an exhaustive search, universal no-path claim or conditioned assessment of Theory436.",
    },
    "native_boundary": {
        "native_interfaces": config["runtime_revision"]["native_interfaces"],
        "native_rules": config["runtime_revision"]["native_rules"],
        "new_native_interfaces_in_theory435": config["runtime_revision"]["new_native_interfaces"],
        "new_native_rules_in_theory435": config["runtime_revision"]["new_native_rules"],
        "written_records_and_separate_checkers_do_not_supply_native_composition": True,
    },
    "sentinels": sentinels,
    "orthogonal_historical_reopening": {
        "candidate_id": "t436-blind-etp-addressed-proof-fibre-reopening",
        "lineage": "ETP proof-memory and model-class calibration, outside the four standing clients",
        "source_records": ["theory253-hpl-etp-advisory.md", "theory290-etp.md"],
        "hypothesis": "A changed action grammar or proof-history quotient could reopen the historical addressed-prefix transfer question on a larger exact proof fibre, while full ETP's finite/general distinction supplies an independent model-class hostile control.",
        "historical_bound": "Theory253 checks one finite fibre ETP-Coh-4-1-4-3-2-0-2 with two complete histories and kernel-stable endpoint quotient. Its path-coheight grade is not an ambient-polynomial difference-gain theorem. Theory290's full external ETP graph supersedes only the older availability limit, not these receiver guards.",
        "proposed_probe": "If a native grammar or quotient changes, freeze one new fibre with unequal route lengths or nontrivial branching, enumerate complete addressed histories, test kernel stability of endpoint forgetting and retention of higher cells, and hold out both an unseeded SCC and a finite/general ETP distinction.",
        "guards": ["No strict magma law from an A-infinity homotopy", "Finite-dimensional Q-space is not a finite magma", "Endpoint equality does not identify proof histories", "No self-supporting theorem from an unseeded SCC", "No global contraction from post-hoc finite path coheight"],
        "falsifiers": ["A new quotient sends distinct histories to a state whose return is not kernel-stable", "A source result true only for finite magmas is transported to an infinite Q-carrier", "A nonzero associator is accepted as strict associativity"],
        "residual": "An actual operation interpretation or exact addressed-fibre construction and receiver-local quotient proof remain required.",
        "trigger_present_in_visible_baseline": False,
        "decision": "Watch for a changed native grammar, quotient or operation interpreter. No replay now: Theory435 adds no native interfaces/rules, and no relevant new producer was exposed in this status-only pass.",
        "authority": "historical reopening candidate; no new ETP theorem or experiment",
    },
    "cross_client_synthesis": {
        "hard_gate_discharges": 0,
        "shared_guard": "Actual same-receiver maps must preserve the client-specific coefficients, markings, higher operations, actions or topology.",
        "anti_unification_limit": "A rational Chow correspondence, categorical arrow, building map and completed descent comparison have different output types; no shared universal adapter is inferred.",
        "next_conditioned_pass": "Compute the affected dependency closure after the Theory436 typed delta exists. Reopen only clients with a named matching producer or strictly changed residual; preserve the other residual digests.",
    },
    "non_claims": ["No standing benchmark solved", "No source theorem imported", "No fresh exact checker or Lean proof run", "No universal nonexistence conclusion", "No automatic promotion"],
    "publication_boundary": "Only campaign-code/theory436/blind-halo files are written; no authoritative atlas, grammar, client specification, current pointer or git commit is changed.",
}

assert all(p["matches_baseline_commit"] for p in packet["input_pins"])
assert packet["search_bounds"]["hard_gates"] == 15
assert all(s["residual_digest_before"] == s["residual_digest_after"] for s in sentinels)
path = OUT / "advisory-v1.json"
if path.exists():
    raise SystemExit("Refusing to overwrite a frozen advisory packet")
raw = (json.dumps(packet, indent=2, ensure_ascii=False) + "\n").encode()
path.write_bytes(raw)
(OUT / "advisory-v1.sha256").write_text(f"{digest(raw)}  campaign-code/theory436/blind-halo/advisory-v1.json\n")
print(json.dumps({"path": str(path.relative_to(ROOT)), "sha256": digest(raw),
                  "clients": len(sentinels), "hard_gates": 15,
                  "hard_discharges": 0, "input_pins": len(paths)}))
