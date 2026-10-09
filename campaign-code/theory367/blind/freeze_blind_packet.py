"""Freeze a cheap, read-only, receiver-specification Theory367 sentinel.

This is a static operand and sort check. It never loads the search backend,
executes an inherited constructor, reads literature, or promotes a claim.
"""
from pathlib import Path
from datetime import datetime, timezone
import copy
import hashlib
import json
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
COMMIT = "f6c172ddf59afee0c76f26f56192ca279e084904"


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def canonical(d):
    return hashlib.sha256(json.dumps(d, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=False).encode()).hexdigest()


def read(p):
    return json.loads((ROOT / p).read_text())


def dump(p, d):
    p.write_text(json.dumps(d, indent=2, sort_keys=True) + "\n")


def operand(input_path, goal_path, interface_path, meaning, debt, boundary=None):
    rows, goal = read(input_path), read(goal_path)
    assert type(rows) is list and rows and all(type(r) is dict for r in rows)
    assert all({"id", "type", "value"} <= r.keys() for r in rows)
    assert all(type(r["value"]) is dict for r in rows)
    return {
        "input_path": input_path, "goal_path": goal_path,
        "interface_definition": interface_path,
        "input_sorts": [r["type"] for r in rows],
        "actual_operands": rows,
        "declared_output_sort": goal["output_type"],
        "scope": meaning, "missing_standing_operands": debt,
        "existing_authority_boundary": boundary,
        "constructor_replayed": False,
        "evidence_class": "literal existing operands and interface declarations",
    }


def main():
    if (OUT / "freeze-manifest-v1.json").exists():
        raise SystemExit("Append-only freeze already exists; use a new version.")
    assert subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT).decode().strip() == COMMIT
    registry_path = "benchmark-clients/manifest.json"
    registry = read(registry_path)
    c = copy.deepcopy(registry); declared = c.pop("digest")
    assert canonical(c) == declared
    specs = {}
    paths = ["AGENTS.md", "benchmark-halo-protocol.md", registry_path,
             "benchmark-clients/manifest-v31.json", "search-current.json",
             "atlas-deltas/theory366/atlas/manifest-v2.json",
             "atlas-deltas/theory366/grammar-manifest.json",
             "campaign-code/theory361/native-profiles.json",
             "campaign-code/theory365/runtime-prep/operational-contract-v1.json"]
    for entry in registry["clients"]:
        d = read(entry["path"])
        c = copy.deepcopy(d); declared = c.pop("digest")
        assert canonical(c) == declared == entry["digest"]
        specs[entry["client_id"]] = d
        paths.append(entry["path"])

    h = operand("search-examples/t315-supplied-isogeny-cycle-inputs.json",
                "search-examples/t315-supplied-isogeny-cycle-goal.json",
                "apoly/theory315_interfaces.py",
                "N2222 supplied maps with beta=(2,2,2,2), Q coefficients, plus/minus channels, explicit degree-one/degree-three isogeny operands and native degree64",
                ["same-object Chow carrier and selected rational target Hodge class",
                 "executable filtered comparison square for that class",
                 "a family covering the declared full rational Hodge space"],
                "NativeCertificateParametricNonTateCycleRecipe is a supplied-map scoped recipe; its name alone does not meet any standing discharge test.")
    k = operand("search-examples/t347-actions-moment-inputs.json",
                "search-examples/t347-actions-moment-goal.json",
                "apoly/theory347_interfaces.py",
                "Named S1/S2 Hamiltonian action groupoid with real coefficients, minus-height moment, negative generator and +omega_can cotangent sign",
                ["conjecture-specific categorical Kahler carrier",
                 "typed same-object comparison to the target categorical receiver",
                 "native off-diagonal response matrix and nonlinear naturality square"],
                "apoly/theory347_actions.py declares categorical_receiver_comparison_supplied=False and floer_unobstructedness_proved=False.")
    k2 = operand("search-examples/t300-response-inputs.json",
                 "search-examples/t300-response-goal.json",
                 "apoly/theory300_interfaces.py",
                 "Unit-base independent triangle family over Q, with three literal apices (-1,1/2),(0,1/2),(1,1/2)",
                 ["native categorical/geometric receiver realizing this finite response",
                  "same-carrier conjecture arrows and nonlinear moment comparison"],
                 "MultiApexResponseCertificate is a finite triangle response; no receiver cast to OffDiagonalResponse is declared here.")
    l = operand("search-examples/t347-actions-lattice-inputs.json",
                "search-examples/t347-actions-lattice-goal.json",
                "apoly/theory347_interfaces.py",
                "SL3Z diag(2,1,1) finite-index correspondence, unnormalized trace and explicit-coboundary cocycle declaration",
                ["named incidence chain complex and action-compatible chain map",
                 "boundary measurable spaces and almost-everywhere equivariant map",
                 "panel overlap/opposition coherences for the full building",
                 "ambient field/lattice rigidity hypotheses and conclusion"],
                "apoly/theory347_actions.py declares boundary_or_building_comparison_supplied=False, arithmetic_exhaustion_proved=False and nontrivial_cocycle_cohomology_produced=False.")
    d = operand("search-examples/t331-completion-finite-free-sections-inputs.json",
                "search-examples/t331-completion-finite-free-sections-goal.json",
                "apoly/theory331_interfaces.py",
                "Rank-one continuous adic sections, k=F2, A=k[[x]], profinite omega+1, ordinary abstract section tensor, finite orders1,3,8, slope1 and shift0",
                ["named condensed/solid coefficient ring and completed tensor functor",
                 "finite-free condensed comparison natural transformation",
                 "solid base-change topology and tensor/limit equivalence guards",
                 "specified perfectoid tower/site, untilt/place and effective descent"],
                "apoly/theory331_completion.py finite_free_analysis declares tensor_map_surjective=False and solid_tensor_or_perfectoid_identification=False.")
    operands = {"classical-hodge": [h], "categorical-kahler": [k, k2],
                "discrete-lie": [l], "condensed-perfectoid": [d]}
    for rows in operands.values():
        for o in rows:
            paths.extend([o["input_path"], o["goal_path"], o["interface_definition"]])
    paths.extend(["apoly/theory347_actions.py", "apoly/theory331_completion.py",
                  "apoly/theory365_interfaces.py", "apoly/theory366_search.py"])

    falsifiers = {
        "classical-hodge": [
            "A C-only period witness cannot supply a Q cycle-class passage.",
            "A local period/positivity match without an actual same-object Chow cycle fails the receiver guard.",
            "The displayed N2222 recipe does not certify exhaustion of a different full rational Hodge space."],
        "categorical-kahler": [
            "Equal dimensions or a matching finite response on different carriers fail the same-object comparison.",
            "Changing minus-height to plus-height or changing +omega_can changes the signed symplectic pullback; the existing receiver explicitly stores these hostile residuals.",
            "A finite triangle response or freely adjoined filler supplies no native categorical arrow."],
        "discrete-lie": [
            "Erasing the SL3Z finite-index stabilizers destroys the declared correspondence data.",
            "A one-apartment map supplies no panel/global opposition coherence.",
            "The existing SL3Z receiver retains a wrong product/ratio cocycle phase hostile and an outside-A conjugate with entry21=1/2; neither can be silently accepted as integral transport."],
        "condensed-perfectoid": [
            "h(n)=x^n,h(infinity)=0 is A-adically continuous but not locally constant; the ordinary tensor C(T,k) tensor_k A has locally constant image. Replacing this tensor with completed/solid tensor without a map fails the coefficient/category guard.",
            "Finite orders1,3,8 do not certify arbitrary tensor/limit exchange.",
            "A cocycle without effective gluing does not produce a perfectoid global section."],
    }
    triggers = {
        "classical-hodge": [
            "An actual same-object Q Chow cycle-class map and filtered comparison square matches HODGE-CYCLE-CLASS-PASSAGE or HODGE-FILTERED-PERIOD.",
            "A guarded algebraic family demonstrably spans the declared full rational Hodge target space.",
            "An exact obstruction or pinned primary theorem changes one of those named hypotheses."],
        "categorical-kahler": [
            "A producer supplies native off-diagonal response in the named categorical Kahler receiver.",
            "A geometric/categorical arrow with same-carrier comparison and fixed naturality direction becomes executable.",
            "An exact nonlinear identity or counterexample changes the receiver-local moment obligation."],
        "discrete-lie": [
            "A named equivariant chain map with incidence, augmentation and all registered actions is supplied.",
            "A measurable boundary map or full panel/opposition coherent building map is supplied with its native lattice/place guards.",
            "A source theorem matches the actual lattice/field hypotheses, or an exact overlap obstruction sharpens the normalized residual."],
        "condensed-perfectoid": [
            "A finite-free condensed comparison isomorphism is supplied in a named completed/solid category.",
            "A guarded solid base-change or tensor/limit exchange natural transformation matches the hard type.",
            "A specified perfectoid tower admits effective descent with retained untilt/place and all limit coherences."],
    }
    atlas = read("atlas-deltas/theory366/atlas/manifest-v2.json")
    grammar = read("atlas-deltas/theory366/grammar-manifest.json")
    current = read("search-current.json")
    frozen_at = datetime.now(timezone.utc).isoformat()
    receipts = []
    checks = []
    for name, spec in specs.items():
        hard_types = {x["expected_type"] for x in spec["hard_obligations"]}
        scoped_types = {x["declared_output_sort"] for x in operands[name]}
        assert not hard_types.intersection(scoped_types)
        assert spec["target_interface"] not in scoped_types
        checks.append({"client_id": name, "check": "literal selected output sort versus standing hard/target types",
                       "selected_output_sorts": sorted(scoped_types), "hard_expected_types": sorted(hard_types),
                       "intersection": [], "passed": True})
        receipts.append({
            "schema": "Theory367BlindSentinelDelta-v1", "client_id": name,
            "spec_version": spec["spec_version"], "baseline_digest": spec["digest"],
            "authority": "advisory static receiver-local sentinel; no promotion",
            "current_target": spec["target_interface"], "current_subproblem": spec["current_subproblem"],
            "stable_obligations": spec["hard_obligations"],
            "guards": spec["type_guards"], "actual_literal_operands": operands[name],
            "falsifiers_and_hostile_controls": falsifiers[name],
            "forbidden_relaxations": spec["forbidden_relaxations"],
            "residual_before": spec["normalized_residuals"], "residual_after": spec["normalized_residuals"],
            "blind_result": "unchanged-open in the selected literal-port inspection",
            "new_campaign_inputs_seen": [], "deep_attack_trigger_fired": False,
            "typed_deep_attack_triggers": triggers[name],
            "bounded_conclusion": "No change to this client's hard obligations is licensed by the inspected existing operands. This is not an atlas-wide no-path result or impossibility claim.",
            "reopening_condition": spec["reopening_policy"], "hard_discharges": [],
            "automatic_promotions": 0,
        })
    packet = {
        "schema": "Theory367BlindBenchmarkAdvisory-v1", "campaign": "Theory367",
        "role": "fresh blind sentinel over all four standing clients", "frozen_at_utc": frozen_at,
        "repository_commit": COMMIT, "automatic_promotions": 0,
        "blind_scope": {
            "campaign_constructors_or_expected_conclusions_exposed": False,
            "theory366_synthesis_file_read": False, "successor_scope_file_read": False,
            "literature_mirror_read": False, "literature_downloads": 0,
            "allowed_material": "AGENTS, benchmark protocol/specifications, baseline configuration and manifest metadata, selected literal interface declarations and input/goal fixtures",
            "baseline_atlas_overlay": "Current manifest was inspected for baseline pins; it contains prior adjudicated metadata. No new Theory367 frontier or literature packet was available.",
        },
        "pins": {
            "atlas_manifest": current["data"]["atlas"], "atlas_semantic_digest": atlas["target_semantic_digest"],
            "grammar_manifest": current["data"]["grammar"], "grammar_target_digest": grammar["target_digest"],
            "benchmark_registry_semantic_digest": registry["digest"], "benchmark_registry_version": registry["registry_version"],
            "current_config": "search-current.json", "backend_declared": current["backend"],
            "current_literal_profiles": current["literal_profiles"],
        },
        "search_and_check_bounds": {
            "mode": "static literal operand/interface inspection plus exact JSON/sort/digest checks",
            "search_backend_initialized": False, "native_constructor_calls": 0,
            "source_card_queries": 0, "constructor_replays": 0, "candidate_routes_created": 0,
            "selected_literal_fixtures": 5, "standing_clients": 4,
            "no_path_claim": False,
            "reason_for_no_replay": "No changed dependency, requested historical audit, or concrete failure signal was supplied; do not replay old mathematics merely as a trust ritual.",
            "limits": "No exhaustive search over435 interface declarations,423 native rules, the whole atlas, or future campaign delta; no geometric/analytic/formal proof recheck.",
        },
        "sentinels": receipts, "exact_checks": checks,
        "cross_client_observation": {
            "shared_watch": "A declared finite/scoped output needs a typed native adapter before any standing hard receiver can consume it.",
            "anti_unification_promoted": False,
            "guard_warning": "Hodge Q-cycle effectivity, categorical same-carrier naturality, equivariant stabilizer/global coherence, and solid completed descent are distinct obligations; no common adapter is asserted.",
            "existing_three_new365_arithmetic_ports": "MarkedSamplingArithmeticInput365, OriginalGraphLocalMetricArithmeticInput365 and OriginalClockVariationalArgumentsInput365 remain explicit finite rational arithmetic ports without standing-target casts.",
        },
        "total_standing_hard_obligations": sum(len(s["hard_obligations"]) for s in specs.values()),
        "hard_discharges": [], "deep_clients_selected": [],
        "main_agent_adjudication_required": True,
    }
    dump(OUT / "advisory-packet-v1.json", packet)
    inventory = []
    for relative in sorted(set(paths)):
        source = ROOT / relative
        target = OUT / "frozen" / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
        inventory.append({"path": relative, "frozen_path": str(target.relative_to(ROOT)),
                          "bytes": source.stat().st_size, "sha256": sha(source)})
    dump(OUT / "exact-checks-v1.json", {
        "schema": "Theory367BlindStaticCheckReceipt-v1", "all_passed": True,
        "registry_and_four_spec_semantic_digests_validated": True,
        "five_literal_input_goal_packets_well_formed": True,
        "hard_output_sort_matches": 0, "client_checks": checks,
        "native_execution_or_proof_recheck": False, "automatic_promotions": 0,
    })
    (OUT / "advisory-packet-v1.md").write_text(
        "# Theory367 blind benchmark sentinel\n\n"
        f"Frozen {frozen_at} at `{COMMIT}`. Advisory only; `automatic_promotions = 0`. "
        "No Theory367 constructors, expected conclusions, successor-scope file, Theory366 synthesis file, or literature mirror were exposed.\n\n"
        "The pass inspected five actual literal fixtures and their interface declarations. It checked the registry/specification semantic digests and exact output sorts. "
        "It did not initialize the full backend or replay old constructors. The bounds are static receiver inspection, not an atlas-wide no-path claim.\n\n"
        "| Client | Actual available scoped operands | Missing standing receiver data | Blind result |\n"
        "|---|---|---|---|\n"
        "| Classical Hodge | N2222 supplied isogeny maps over Q, explicit rational-function operands | Same-object Chow/class/filtered comparison and full-target cycle family | Three hard gates unchanged-open |\n"
        "| Categorical Kahler | S1/S2 signed moment groupoid; three-apex rational triangle response | Native categorical carrier, off-diagonal response, same-object comparison and nonlinear naturality | Four hard gates unchanged-open |\n"
        "| Discrete-Lie | SL3Z diag(2,1,1), finite-index/coboundary correspondence | Incidence/action chain map, measurable boundary, panel/opposition coherence, rigidity hypotheses | Four hard gates unchanged-open |\n"
        "| Condensed-perfectoid | Rank-one F2[[x]] continuous adic section, ordinary tensor, orders1,3,8 | Solid/condensed completed comparison, base change, tensor/limit equivalence and perfectoid descent | Four hard gates unchanged-open |\n\n"
        "No typed deep-attack trigger fired before the frontier delta exists. Each client retains exact typed triggers and its original normalized residuals in the JSON packet. "
        "The guard controls include coefficient/category mismatch, same-dimension different-carrier response, SL3Z stabilizer/cocycle erasure, and the continuous non-locally-constant section h(n)=x^n.\n\n"
        "The common watch is native adapter availability. The four mathematical debts were not identified with each other, and no common adapter, new theorem, or hard discharge is asserted. "
        "The main agent must compare the frozen packet against any validated frontier delta and adjudicate affected receivers locally.\n")
    files = []
    for p in sorted(OUT.rglob("*")):
        if p.is_file() and p.name != "freeze-manifest-v1.json":
            files.append({"path": str(p.relative_to(ROOT)), "bytes": p.stat().st_size, "sha256": sha(p)})
    manifest = {
        "schema": "Theory367BlindFreezeManifest-v1", "campaign": "Theory367",
        "repository_commit": COMMIT, "frozen_at_utc": frozen_at,
        "automatic_promotions": 0, "packet_authority": "advisory static sentinel",
        "clients": [r["client_id"] for r in receipts], "hard_discharges": 0,
        "source_inventory": inventory, "files": files,
        "literature_intake_may_start_after_this_freeze": True,
        "freeze_mutation_policy": "Append-only; future changes require a new version.",
    }
    dump(OUT / "freeze-manifest-v1.json", manifest)
    print(json.dumps({"frozen_at_utc": frozen_at, "clients": 4, "hard_obligations": 15,
                      "literal_fixtures": 5, "hard_discharges": 0,
                      "manifest": str((OUT / "freeze-manifest-v1.json").relative_to(ROOT)),
                      "manifest_sha256": sha(OUT / "freeze-manifest-v1.json")}, indent=2))


if __name__ == "__main__":
    main()
