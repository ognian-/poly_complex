#!/usr/bin/env python3
"""Append-only blind advisory freeze; no atlas/grammar/backend initialization."""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json
import shutil

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
COMMIT = "5b2af526b365d28151e7edc3e0c809cad55ec84a"
CLIENTS = ["classical-hodge", "categorical-kahler", "discrete-lie", "condensed-perfectoid"]

OPERANDS = {
    "HODGE-CYCLE-CLASS-PASSAGE": ["named smooth projective complex X and codimension p", "native CH^p(X)_Q and rational Hodge receiver", "same-X cycle-class comparison morphism and commuting square"],
    "HODGE-GLOBAL-CYCLE-SPAN": ["full declared rational Hodge target and span criterion", "actual guarded algebraic cycle family", "coverage certificate; effectivity separately when required"],
    "HODGE-FILTERED-PERIOD": ["actual cycles and selected Hodge classes on the same X", "filtered coefficient-correct comparison square", "proper-push/flat-pull variance and filtration certificate"],
    "KAHLER-OFF-DIAGONAL-RESPONSE": ["same named categorical Kahler carrier and full response matrix", "off-diagonal entries and named identity certificate", "declared coefficients, response order, analytic branches"],
    "KAHLER-NATIVE-GEOMETRIC-ARROW": ["actual conjecture receiver and source/target objects", "native geometric arrow", "receiver-valid coherence and declared variance"],
    "KAHLER-SAME-OBJECT-COMPARISON": ["both constructions on the same specified carrier", "comparison preserving all object data and coefficients", "naturality squares for named arrows"],
    "KAHLER-NONLINEAR-MOMENT": ["native nonlinear correspondence and domain", "full nonlinear identity beyond a finite jet", "naturality and receiver-validity certificate"],
    "LIE-EQUIVARIANT-CHAIN-MAP": ["named group/lattice action and coefficient module", "source/target complexes with incidence, augmentation and stabilizers", "native chain map commuting with every registered action"],
    "LIE-MEASURABLE-BOUNDARY-MAP": ["specified boundary and measure class", "actual measurable map", "almost-everywhere equivariance and controlled exceptional sets"],
    "LIE-APARTMENT-GLOBALIZATION": ["native apartment maps on all required charts", "overlap/panel and opposition coherences", "global building morphism retaining actions and stabilizers"],
    "LIE-COVOLUME-ARITHMETICITY": ["ambient algebraic/rigidity receiver and global map", "lattice, field/place, chamber and covolume hypotheses", "receiver-local rigidity conclusion certificate"],
    "COND-FINITE-FREE-COMPARISON": ["named condensed/solid coefficient ring and finite-free generating class", "both native functors and natural comparison", "comparison isomorphism with all source hypotheses"],
    "COND-SOLID-BASE-CHANGE": ["named solid coefficient transport and completed tensor", "topology-compatible base-change arrow", "comparison preservation certificate"],
    "COND-TENSOR-LIMIT-EXCHANGE": ["specified tower, completed tensor and actual exchange morphism", "named completeness and continuity hypotheses", "equivalence certificate controlling the infinite limit"],
    "COND-PERFECTOID-REALIZATION": ["specified perfectoid tower/site and untilt/place choices", "effective descent and all tower/limit coherences", "global section realizing the comparison"],
}

def sha(path): return sha256(path.read_bytes()).hexdigest()
def canonical(value): return sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
def dump(path, value): path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")
def ref(rel):
    p = ROOT / rel
    return {"path": rel, "bytes": p.stat().st_size, "sha256": sha(p)}

def main():
    if (HERE / "freeze-v1.json").exists():
        raise SystemExit("existing freeze retained")
    timestamp = datetime.now(timezone.utc).isoformat()
    readable = ["AGENTS.md", "benchmark-halo-protocol.md", "benchmark-clients/manifest.json", "benchmark-clients/manifest-v31.json"]
    readable += [f"benchmark-clients/{c}-v{v}.json" for c in CLIENTS for v in [1,31]]
    readable += [
        "apoly/theory315_services.py", "apoly/theory315_hodge.py", "apoly/theory315_interfaces.py",
        "apoly/theory331_services.py", "apoly/theory331_completion.py", "apoly/theory331_interfaces.py",
        "apoly/theory347_services.py", "apoly/theory347_actions.py", "apoly/theory347_interfaces.py",
        "apoly/theory357_policy.py", "apoly/theory367_interfaces.py", "apoly/theory368_live_search_current.py",
        "campaign-code/theory357/mechanisms/policy-resolution.json",
        "theory315-runtime-dependencies.json", "theory331-runtime-dependencies-v1.json", "theory347-runtime-dependencies.json",
        "search-examples/t315-supplied-isogeny-cycle-inputs.json", "search-examples/t347-actions-moment-inputs.json",
        "search-examples/t347-actions-lattice-inputs.json", "search-examples/t331-completion-finite-free-sections-inputs.json",
    ]
    inputs=[]
    for rel in readable:
        target = HERE / "frozen" / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / rel, target)
        inputs.append({**ref(rel), "frozen_path": str(target.relative_to(ROOT)), "visibility": "permitted standing client or supplied-native operational interface evidence"})

    config = json.loads((ROOT / "search-current.json").read_text())
    metadata = {k:config[k] for k in ["schema", "backend", "entrypoint", "data", "bindings_module", "literal_profiles", "immutable_configuration", "manual_receiver_bindings", "automatic_promotions", "current_written_atlas", "current_written_grammar", "current_written_coordinates"]}
    dump(HERE / "operational-configuration-projection-v1.json", {"source":ref("search-current.json"), "projection":metadata,
        "visibility":"selected operational/version metadata only; atlas/grammar/coordinate contents not parsed"})
    for rel in set(config["data"].values()) | {config[k]["path"] for k in ["current_written_atlas", "current_written_grammar", "current_written_coordinates"]} | {config["immutable_configuration"]}:
        inputs.append({**ref(rel), "visibility":"opaque byte pin only; mathematics/source discovery contents not read"})
    inputs.append({**ref("search-current.json"), "visibility":"operational metadata projection; nonselected content not model-read"})

    policy = json.loads((ROOT / "campaign-code/theory357/mechanisms/policy-resolution.json").read_text())
    old315 = next(r for r in policy["affected_runtime_manifests"] if r["module"]=="theory315_services")
    assert old315["sha256"] == sha(ROOT/old315["path"])
    assert sha(ROOT/policy["historical_policy"]["physical_snapshot"]) == policy["historical_policy"]["expected_historical_sha256"]
    assert sha(ROOT/policy["current_policy"]["path"]) == policy["current_policy"]["sha256"]
    dispatch = {
        "schema":"Theory370BlindHistoricalDispatchDistinction-v1",
        "observed_direct_call":"unbridged theory315_services.hodge rejected historical AGENTS.md occurrence before mathematics",
        "static_installed_route":["apoly/current_atlas_search.py -> theory368_search dispatch", "theory368_live_search_current preserves legacy native427rules439interfaces", "theory367_interfaces.engine -> theory357_policy.engine", "theory357_policy.engine maps inherited callback closures through DetachedServices", "policy-resolution.json explicitly covers theory315_services"],
        "historical_policy":policy["historical_policy"], "current_policy":policy["current_policy"], "theory315_manifest":old315,
        "physical_snapshot_bytes_verified":True, "current_policy_bytes_verified":True,
        "current_route_regression_established":False, "full_current_dispatch_executed":False,
        "reopening_question":"Does the actual sealed current backend's supplied-isogeny-cycle callback preserve the reviewed DetachedServices historical occurrence resolution on the literal fixture? Root may audit after blind freeze.",
        "mathematical_hard_gate_trigger":False, "operational_audit_trigger":True,
        "no_dependency_guards_changed_or_bypassed":True, "automatic_promotions":0,
    }
    dump(HERE / "dispatch-distinction-v1.json", dispatch)

    registry = json.loads((ROOT/"benchmark-clients/manifest-v31.json").read_text())
    packets=[]
    for c in CLIENTS:
        p=ROOT/f"benchmark-clients/{c}-v31.json";spec=json.loads(p.read_text())
        v1=json.loads((ROOT/f"benchmark-clients/{c}-v1.json").read_text())
        assert spec["hard_obligations"]==v1["hard_obligations"]
        assert next(r["digest"] for r in registry["clients"] if r["client_id"]==c)==spec["digest"]
        probe=json.loads((HERE/(c+"-native-probe-v1.json")).read_text())
        residuals=spec["normalized_residuals"]
        assert len(residuals)==len(spec["hard_obligations"])
        for o,r in zip(spec["hard_obligations"],residuals):
            assert r["obligation_id"]==o["id"]
            assert r["ast"]=={"op":"missing-native-output", "expected_type":o["expected_type"], "test":o["discharge_test"]}
        packets.append({
            "client_id":c, "spec_version":31, "spec_raw_byte_pin":ref(str(p.relative_to(ROOT))), "spec_declared_digest":spec["digest"],
            "original_hard_obligations_unchanged_from_v1":True,
            "literal_full_gate_ASTs":residuals,
            "hard_obligations":[{**o,"native_operand_debt":OPERANDS[o["id"]]} for o in spec["hard_obligations"]],
            "residual_before":residuals, "residual_after":residuals,
            "residual_canonical_sha256":canonical(residuals),
            "type_guards":spec["type_guards"], "forbidden_relaxations":spec["forbidden_relaxations"],
            "falsifiers":spec["hostile_controls"], "receiver_local_probe":ref(str((HERE/(c+"-native-probe-v1.json")).relative_to(ROOT))),
            "supplied_output_sort":probe["declared_output_sort"], "exact_standing_type_matches":[],
            "status":"unchanged-open", "native_client_changed":False,
            "deep_mathematical_trigger":{"fired":False,"reason":"no campaign delta or exact named hard-gate output/adapter supplied"},
            "reopening_condition":spec["reopening_policy"]+"; supply an actual named native output and every receiver-local operand above",
            "bounded_conclusion":"No native hard-gate change in the frozen supplied-native/client slice; no exhaustive atlas no-path claim.",
            "new_native_discharges":0, "automatic_promotions":0,
        })

    surprise={
        "schema":"Theory370BlindOrthogonalObservation-v1", "authority":"exact payload/type separator; advisory only",
        "observation":"The same registered output sort NativeHamiltonianAndLatticeCorrespondenceTests wraps two different receiver-native variants. The moment fixture returns NativeHamiltonianMomentGroupoid; the lattice fixture returns NativeTwistedLatticeCorrespondence. Outer-sort agreement supplies neither same-carrier comparison nor a common cross-client native adapter.",
        "evidence":[ref(str((HERE/(c+"-native-probe-v1.json")).relative_to(ROOT))) for c in ["categorical-kahler","discrete-lie"]],
        "guard":"retain mode, native_output_sort, actual receiver, coefficient and action/variance data when comparing payloads",
        "falsifier":"an alleged common adapter uses only the outer wrapper sort and erases the moment/lattice variant or actual carrier",
        "reopening_question":"If a later construction supplies an explicit receiver-local map between the declared variants with all actions/coefficients preserved, evaluate it locally; do not cast by shared wrapper type.",
        "new_native_discharges":0, "automatic_promotions":0,
    }
    dump(HERE/"orthogonal-observation-v1.json", surprise)
    visibility={
        "role":"fresh sentinel/skeptical surprise", "blind_to_campaign_Theory370_expected_scope":True,
        "Theory369_mathematical_discoveries_read":False,
        "campaign_conditioned_packets_read":False, "corpus_or_primary_sources_read":False,
        "historical_source_pointer_exposure":True,
        "incidents":[
            "A broad operational-identifier rg output surfaced pre-Theory369 scope fragments (Theory364 etc.); no Theory369/370 scope or expected result read.",
            "An operational source slice around theory331_completion.receive_packet printed adjacent certificate.source_contrast historical pointers 2609.28141v2 and 2403.08472v3. No source was opened and no pointer influenced sentinel checks.",
            "Earlier Theory368 blind freeze/control code was read as operational packet precedent; its conclusion fields were not used as evidence of Theory370 client status.",
        ],
        "blindness_qualification":"blind to current campaign conclusions with disclosed historical-context/pointer caveats; do not relabel as zero literature-pointer exposure",
    }
    pins={"schema":"Theory370BlindPins-v1", "campaign":"Theory370", "opening_commit":COMMIT,
          "frozen_at_utc":timestamp,"inputs":inputs,"visibility":visibility,
          "search_bounds":{"full_atlas_searches":0,"current_backend_initializations":0,"corpus_reads":0,"deep_attacks":0,
              "native_probe_fixtures":4,"direct_receiver_positive_acceptances":3,"historical_direct_fail_stops":1,
              "native_malformed_operand_or_type_label_checks":12,"hard_gate_AST_checks":15,
              "authoritative_mutations":0,"Git_mutations":0},"automatic_promotions":0}
    dump(HERE/"pins-v1.json", pins)
    advisory={
        "schema":"Theory370FreshBlindHaloAdvisory-v1", "campaign":"Theory370", "run_id":"theory370-blind-four-client-v1",
        "opening_commit":COMMIT,"frozen_at_utc":timestamp,"role":"fresh sentinel/skeptical surprise",
        "pins":ref(str((HERE/"pins-v1.json").relative_to(ROOT))),"clients":packets,
        "portfolio":{"clients":4,"hard_targets":15,"literal_ASTs_unchanged":15,"unchanged_open":15,"new_native_discharges":0,
                     "mathematical_deep_triggers":0,"operational_audit_questions":1},
        "dispatch_distinction":ref(str((HERE/"dispatch-distinction-v1.json").relative_to(ROOT))),
        "orthogonal_observation":ref(str((HERE/"orthogonal-observation-v1.json").relative_to(ROOT))),
        "visibility":visibility,"authority":"advisory; exact literal AST/contracts and bounded receiver executions; root-only adjudication",
        "nonclaims":["no hard benchmark discharge","no current frontend regression conclusion","no exhaustive no-path theorem","no receiver cast from shared outer sort","no source or written analytic/geometric proof revalidation"],
        "freeze_before_conditioning_or_literature":True,"automatic_promotions":0,
    }
    dump(HERE/"advisory-v1.json", advisory)
    files=sorted(p for p in HERE.rglob("*") if p.is_file() and p.name!="freeze-v1.json")
    frozen={"schema":"Theory370BlindFreeze-v1","campaign":"Theory370","opening_commit":COMMIT,"frozen_at_utc":timestamp,
            "files":[ref(str(p.relative_to(ROOT))) for p in files], "all_four_clients_received_fresh_sentinel":True,
            "original_literal_hard_ASTs_preserved":15,"new_native_discharges":0,"automatic_promotions":0,
            "gate":"frozen before current campaign conditioned/literature intake; disclosed historical visibility caveats retained"}
    dump(HERE/"freeze-v1.json",frozen)
    print(json.dumps({"packet":ref(str((HERE/"advisory-v1.json").relative_to(ROOT))),"freeze":ref(str((HERE/"freeze-v1.json").relative_to(ROOT))),"hard_targets":15,"new_native_discharges":0}))

if __name__=="__main__":main()
