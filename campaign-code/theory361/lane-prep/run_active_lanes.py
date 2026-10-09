#!/usr/bin/env python3
"""Bounded read-only active Theory361 runtime, halo and trajectory advice.

No activation, verifier bypass, authoritative writes, training, or promotion.
The root-ready manifest is deliberately explicit; unresolved schema choices
are errors, not inferred evidence. All outputs are append-only in this lane.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
from datetime import datetime, timezone
import gzip
from hashlib import sha256
import importlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "apoly"))


def require(test, message):
    if not test:
        raise ValueError(message)


def read(path):
    return json.loads((ROOT / path).read_text())


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def digest(value):
    return sha256(canonical(value)).hexdigest()


def pin(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    data = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), sha256=sha256(data).hexdigest(), bytes=len(data))


def strict_zero(value):
    return type(value) is int and value == 0


class Writer:
    def __init__(self, run_id):
        require(re.fullmatch(r"[a-z0-9][a-z0-9_-]*", run_id), "safe new run ID required")
        self.out = OWN / "runs" / run_id
        require(not self.out.exists(), "run already exists; preserve history and choose a new run ID")
        self.out.mkdir(parents=True)
        self.refs = []

    def write(self, name, value, raw=False):
        target = self.out / name
        require(not target.exists(), "append-only receipt already exists: " + name)
        target.parent.mkdir(parents=True, exist_ok=True)
        data = canonical(value) if raw else (json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n").encode()
        target.write_bytes(gzip.compress(data, mtime=0) if raw else data)
        ref = pin(target)
        if raw:
            ref.update(uncompressed_sha256=sha256(data).hexdigest(), uncompressed_bytes=len(data))
        self.refs.append(ref)
        return ref


def verify_ready(freeze):
    require(freeze.get("schema") == "Theory361ActiveLaneReady-v1", "explicit active-lane readiness schema required")
    require(freeze.get("root_ready") is True, "root active-readiness decision required")
    require(strict_zero(freeze.get("automatic_promotions")), "strict integer zero promotions required")
    refs = {row["path"]: row for row in freeze["pins"]}
    required = [freeze[key] for key in ("config", "profiles", "scope", "blind_sentinels", "blind_inventory")]
    required += [str(Path(__file__).relative_to(ROOT))]
    require(set(required) <= set(refs), "readiness pins omit a direct lane input or runner")
    for ref in refs.values():
        actual = pin(ref["path"])
        require(actual["sha256"] == ref["sha256"] and actual["bytes"] == ref["bytes"], "changed root-ready input: " + ref["path"])
    config = read(freeze["config"])
    require(config["backend"].startswith("theory361_"), "actual Theory361 backend required")
    require(config["entrypoint"] == "apoly/theory361_search.py", "canonical actual Theory361 CLI required")
    require(strict_zero(config["automatic_promotions"]), "configuration promotion boundary changed")
    require((ROOT / "search-current.json").read_bytes() == (ROOT / freeze["config"]).read_bytes(), "Theory361 configuration is not actual current")
    for path in [config["entrypoint"], "apoly/" + config["backend"] + ".py", "apoly/" + freeze["bindings_module"] + ".py",
                 config["retained_question_context"]["manifest"], config["current_root_adjudication"],
                 config["manual_receiver_bindings"]["manifest"], *config["data"].values()]:
        require(path in refs, "active dependency omitted from readiness pins: " + path)
    profiles = [row["native_binding"] for row in read(freeze["profiles"])["profiles"]]
    require(len(profiles) == freeze["expected_profiles"] == 11, "eleven supplied profiles required")
    require(len({row["profile"] for row in profiles}) == 11, "duplicate profile identity")
    require(len({row["interface"] for row in profiles}) == freeze["expected_new_ports"] == 8, "eight new supplied ports required")
    groups = freeze["family_groups"]
    require(set(groups) == {row["profile"] for row in profiles}, "all companions require explicit root-reviewed family grouping")
    for row in profiles:
        for key in ("input_path", "request_path", "goal_path"):
            require(row[key] in refs, "profile input omitted from readiness pins: " + row[key])
    return config, profiles


def rejected(fn):
    try:
        result = fn()
    except (ValueError, TypeError, KeyError) as error:
        return dict(rejected=True, exception=type(error).__name__, reason=str(error))
    return dict(rejected=False, result=result)


def binding_summary(result):
    return dict(status=result["status"], matches=[row["id"] for row in result["matches"]],
                registry_record_count=result["registry_record_count"], native_checker_calls=result["native_checker_calls"],
                retained_sibling_refs=sum(len(row["profiles"]) for row in result.get("retained_family_profiles", [])),
                declared_intent=result.get("declared_intent"), automatic_promotions=result["automatic_promotions"])


def halo(live, config, freeze, out):
    from theory253_global_index import grammar_chain
    before = read(freeze["blind_inventory"])
    rules = [dict(name=row.name, input_sorts=list(row.inputs), output_sort=row.output, contract_id=row.contract_id)
             for row in live.native._rules.values()]
    interfaces = [dict(name=row.name, input_sorts=list(row.input_types), output_sort=row.output_type,
                       templates=list(row.templates), question_patterns=list(row.question_patterns))
                  for row in live.native._interfaces.values()]
    byrule, byinterface = {row["name"]: row for row in rules}, {row["name"]: row for row in interfaces}
    require(all(byrule[row["name"]] == {key: row[key] for key in byrule[row["name"]]} for row in before["rules"]), "inherited rule signature changed")
    require(all(byinterface[row["name"]] == row for row in before["interfaces"]), "inherited interface signature changed")
    newrules = set(byrule) - {row["name"] for row in before["rules"]}
    newinterfaces = set(byinterface) - {row["name"] for row in before["interfaces"]}
    profiles = [row["native_binding"] for row in read(freeze["profiles"])["profiles"]]
    require(newrules == newinterfaces == {row["interface"] for row in profiles}, "exact eight-port increment differs from reviewed supplied profiles")
    require(set(before["raw_sorts"]) <= set(live.native.registry.raw_types), "inherited raw sort dropped")
    grammar, handles = grammar_chain(ROOT, config["data"]["grammar"])
    inventory = out.write("native-inventory.json", dict(rules=rules, interfaces=interfaces,
        raw_sorts=sorted(live.native.registry.raw_types), newports=sorted(newrules), automatic_promotions=0))
    reachable = set()
    while True:
        added = {row["output_sort"] for row in rules if set(row["input_sorts"]) <= reachable}
        if added <= reachable:
            break
        reachable |= added
    clients = []
    for old in read(freeze["blind_sentinels"])["clients"]:
        require(pin(old["spec_ref"]["path"])["sha256"] == old["spec_ref"]["sha256"], "standing specification changed without separate adjudication")
        spec = read(old["spec_ref"]["path"])
        require(digest(spec["type_guards"]) == old["guards_sha256"], "standing guard bytes changed")
        require(digest(spec["normalized_residuals"]) == old["residual_before_sha256"], "standing residual bytes changed")
        targets = [(row["id"], row["expected_type"], "hard-gate") for row in spec["hard_obligations"]]
        targets += [(spec["client_id"] + ":global-target", spec["target_interface"], "global-target")]
        results = []
        for identity, sort, kind in targets:
            found = live.interfaces(sort, limit=64)
            require(found["checker_calls"] == 0, "sentinel unexpectedly executed a constructor")
            native = [row for row in rules if row["output_sort"] == sort]
            declarations = [row for row in grammar if row.get("output_sort") == sort]
            old_target = next(row for row in old["blind_results"] if row["obligation_id"] == identity)
            old_receipt = read(old_target["receipt"]["path"])
            oldids = set(old_receipt["grammar"]["all_matched_ids"])
            newids = {row["id"] for row in declarations}
            require(oldids <= newids, "inherited standing declaration removed")
            newproducer = [row for row in native if row["name"] in newrules]
            newinterface = [name for name in found["matched_interfaces"] if name in newinterfaces]
            results.append(dict(obligation_id=identity, output_sort=sort, kind=kind,
                current_interfaces=found, matching_native_rules=native, new_matching_native_producers=newproducer,
                new_matching_interfaces=newinterface, grammar_match_ids_before=sorted(oldids),
                new_grammar_match_ids=sorted(newids-oldids), declaration_changes_are_native_constructions=False,
                typed_trigger=bool(newproducer or newinterface), reachable_from_empty_input=sort in reachable,
                actual_typed_inputs=0, checker_calls=0, hard_discharge=False))
        clients.append(dict(client_id=spec["client_id"], spec_ref=old["spec_ref"],
            guards_sha256=old["guards_sha256"], residual_before_sha256=old["residual_before_sha256"],
            residual_after_sha256=digest(spec["normalized_residuals"]), results=results,
            typed_trigger=any(row["typed_trigger"] for row in results), hard_discharges=0,
            reopening_condition=spec["reopening_policy"],
            bounded_conclusion="Exact signature/grammar sentinel with empty inputs; local intermediate outputs are not casts to standing targets."))
        print("PASS conditioned " + spec["client_id"], flush=True)
    require(len(clients) == 4, "four standing clients required")
    return out.write("conditioned-halo.json", dict(schema="Theory361AdvisoryConditionedHalo-v1", automatic_promotions=0,
        clients=clients, native_inventory=inventory, hard_gates=sum(row["kind"] == "hard-gate" for client in clients for row in client["results"]),
        global_targets=4, native_checker_calls=0, actual_typed_client_inputs=0,
        all_inherited_signatures_unchanged=True, unchanged_client_spec_guard_and_residual_bytes=True,
        current_rules=len(rules), current_interfaces=len(interfaces), current_grammar_declarations=len(grammar),
        atlas=pin(config["data"]["atlas"]), grammar=pin(config["data"]["grammar"]), model=None,
        bounds=dict(empty_inputs=True, interface_limit=64, checker_budget=0, exact_signature_fixed_point=True),
        inventory_absence_is_impossibility=False,
        deep_attack_requirement="New exact native output is only a trigger; supplied same-carrier operands and root receiver-local adjudication remain required."))


def profiles_lane(config, profiles, freeze, out):
    cls = importlib.import_module(config["backend"]).AtlasObjectBoundSearch
    receipts, controls, trajectories = [], [], []
    for profile in profiles:
        given, request, goal = (read(profile[key]) for key in ("input_path", "request_path", "goal_path"))
        live = cls(given=given, use_catalogue=False, config=config["data"])
        try:
            discovered = live.interfaces(profile["output_sort"], limit=64)
            require(profile["interface"] in discovered["matched_interfaces"] and discovered["checker_calls"] == 0, "reviewed interface not visible")
            envelope = live.propose(request, max_steps=2)
            require(envelope["translation"]["status"] == "bound" and envelope["translation"]["goal"] == goal, "literal goal convention changed")
            stopped = live.run(envelope, goal=goal, reviewer="Theory361 fresh trajectory advisor", evidence="zero budget boundary", checker_budget=0)
            require(stopped["status"] == "budget-stop" and stopped["checker_calls"] == 0 and stopped["certificate"] is None, "zero budget performed construction")
            result = live.run(envelope, goal=goal, reviewer="Theory361 fresh trajectory advisor", evidence="supplied literal input; root mathematical adjudication separate", checker_budget=1)
            require(result["status"] == "constructed" and result["checker_calls"] == 1 and result["certificate"] is not None, "positive supplied profile failed")
            terminal = result["result"]["analysis"]["result"]
            require(terminal["accepted"] is True and terminal["output_sort"] == profile["output_sort"] and strict_zero(terminal["automatic_promotions"]), "strict native output boundary failed")
            raw = out.write("profiles/" + profile["profile"] + ".json.gz", dict(profile=profile, input=given,
                interfaces=discovered, envelope=envelope, zero_budget=stopped, result=result), raw=True)
            receipts.append(dict(profile=profile["profile"], status=result["status"], checker_calls=1, raw=raw))
            ast = dict(rule=profile["interface"], inputs=[dict(slot=number, input_sort=row["type"]) for number, row in enumerate(given)])
            state = dict(source_sorts=[row["type"] for row in given], target_sort=profile["output_sort"],
                supplied_operand_sha256=[digest(row["value"]) for row in given], construction_ast=ast,
                atlas=pin(config["data"]["atlas"]), grammar=pin(config["data"]["grammar"]),
                checker_budget=1, all_literal_guards_and_coefficients_retained_in_raw=True)
            trajectories.append(dict(schema="AtlasTrajectory-v1", campaign="Theory361", profile=profile["profile"],
                mathematical_family=freeze["family_groups"][profile["profile"]], origin_class="root-supplied-literal-profile",
                state_hash=digest(state), canonical_state=state, canonical_construction_ast=ast,
                dependency_partial_order=[], action_steps=1, checker_calls=1, terminal_class="useful-partial",
                scoped_terminal="validated supplied local construction; broader parent and benchmark residuals remain separate",
                authority_before="root-reviewed literal interface", authority_after="advisory exact operational reconstruction",
                learned_proposal=False, blindness=False, raw_derivation_and_all_guards=raw, automatic_promotions=0))
            wrong_goal = deepcopy(goal); wrong_goal["output_type"] = "GlobalAlgebraicCycleRealization"
            changed = deepcopy(envelope); changed["automatic_promotions"] = 1
            for name, action in [
                ("external-goal-cast", lambda: live.run(envelope, goal=wrong_goal, reviewer="review", evidence="hostile", checker_budget=1)),
                ("mutated-envelope", lambda: live.run(changed, goal=goal, reviewer="review", evidence="hostile", checker_budget=1)),
                ("output-as-raw-input", lambda: live.native.registry.__class__([dict(id="cast", type=profile["output_sort"], value=terminal)], extra_raw_types=live.native.registry.raw_types))]:
                control = rejected(action)
                require(control["rejected"], "hostile boundary admitted: " + name)
                controls.append(dict(profile=profile["profile"], case=name, **control))
            fake = [dict(id="source-card", type=profile["input_sort"], value=dict(schema="SourceCard", authority="source-scoped", automatic_promotions=0))]
            hostile = cls(given=fake, use_catalogue=False, config=config["data"])
            try:
                fake_request = dict(interface=profile["interface"], inputs=["source-card"])
                fake_envelope = hostile.propose(fake_request, max_steps=1)
                fake_goal = fake_envelope["translation"]["goal"]
                response = hostile.run(fake_envelope, goal=fake_goal, reviewer="review", evidence="source card relabelled as operand", checker_budget=1)
                require(response["certificate"] is None and response["checker_calls"] == 1 and response["events"][0]["result"]["status"] == "rejected", "source-card cast produced a certificate")
                controls.append(dict(profile=profile["profile"], case="source-card-payload", rejected=True,
                    raw=out.write("hostiles/" + profile["profile"] + ".json.gz", response, raw=True)))
            finally:
                hostile.close()
        finally:
            live.close()
        print("PASS literal/hostile " + profile["profile"], flush=True)
    trajectory_ref = out.write("canonical-literal-trajectories.json", dict(schema="Theory361AdvisoryCanonicalTrajectoryExport-v1",
        trajectories=trajectories, raw_records=len(trajectories), canonical_records=len(trajectories),
        mathematical_family_upper_bound=len(set(freeze["family_groups"].values())), action_steps=len(trajectories),
        independent_training_effective_sample_size=0, independent_training_labels_created=False,
        companion_profiles_sources_and_proof_ancestry_grouped=True, trained_model=False, readiness_gate="closed",
        temporal_holdout_gain_claimed=False, whole_lineage_holdout_gain_claimed=False,
        model_features_created=False, excluded_future_features=["campaign numbers", "work IDs", "profile names", "filenames", "benchmark verdicts", "successor rankings"],
        canonicalization_boundary="Object and generated step labels normalized; actual operands, native addresses, coefficients, branches, orientations and all guards retained by hash/raw receipt. No uncertified commuting orders quotiented.",
        automatic_promotions=0))
    return out.write("profiles-receipt.json", dict(schema="Theory361AdvisoryLiteralProfiles-v1", profiles=receipts,
        controls=controls, positive_checker_calls=len(receipts), hostile_checker_calls=len(receipts),
        old_positive_constructors_executed=0, canonical_trajectories=trajectory_ref, automatic_promotions=0))


def questions_policy(live, config, freeze, out):
    bindings = importlib.import_module(freeze["bindings_module"])
    rows, manifest = bindings.records()
    questions = read(freeze["scope"])["questions"]
    contexts = read(config["retained_question_context"]["manifest"])["rows"]
    adjudication = read(config["current_root_adjudication"])["rows"]
    parents = {row["commitment_id"]: row for row in adjudication}
    require(len(questions) == len(parents) == 63 and set(parents) == {row["commitment_id"] for row in questions}, "complete 63-question current parent view required")
    oldmanifest = read(freeze.get("previous_binding_manifest", "adjudication/theory360/manifest.json"))
    oldbytes = (ROOT / oldmanifest["records"]["path"]).read_bytes()
    newbytes = (ROOT / manifest["records"]["path"]).read_bytes()
    require(newbytes.startswith(oldbytes), "inherited literal registry byte prefix changed")
    require(len(rows) == config["manual_receiver_bindings"]["records"], "configuration registry count changed")
    family = {row["id"]: (row["native_binding"]["interface"], row["native_binding"]["input_sort"], row["native_binding"]["output_sort"]) for row in rows}
    def baseline(question, limit):
        terms = set(re.findall(r"[a-z0-9]+", question.lower()))
        scored = [(len(terms & set(re.findall(r"[a-z0-9]+", " ".join((row["title"], row["receiver"], *row["tags"])).lower()))), row) for row in rows]
        return [row["id"] for score, row in sorted(scored, key=lambda pair: (-pair[0], pair[1]["id"])) if score][:limit]
    coverage, comparisons = [], []
    for question in questions:
        identity, text = question["commitment_id"], question["question"]
        parent = parents[identity]
        require(parent["opening_record"] == question, "full original record/facets/source context not conserved: " + identity)
        require(parent["question"] == text and parent["completion_test"] == question["completion_test"], "parent question narrowed: " + identity)
        source = live.source.query(text, limit=4)
        direct = bindings.query(text, limit=4)
        require(source["current_manual_receiver_bindings"] == direct, "active source not querying the actual current registry")
        require(source["literature_candidates"]["question"] == text and source["literature_candidates"]["native_checker_calls"] == 0, "original source query changed or executed constructor")
        retained = source["retained_question_context"]["rows"]
        expected = [row for row in contexts if row["question"] == text]
        require(retained == expected, "current exact-question contexts differ")
        context = next(row for row in retained if row["commitment_id"] == identity)
        require(context["historical_source_context"] == question["source_context_refs"], "historical source associations changed: " + identity)
        require(context["original_registered_next_action"] == question["original_registered_next_action"], "original registered next action dropped")
        current_sources = {row["source_id"]: row for row in context["source_context"]}
        require(set(question["source_ids"]) <= set(current_sources), "inherited source identities dropped")
        for old in question["source_context_refs"]:
            now = current_sources[old["source_id"]]
            require(now["physical_source"]["sha256"] == old["physical_source"]["sha256"] and (ROOT / now["physical_source"]["path"]).resolve() == (ROOT / old["physical_source"]["path"]).resolve(), "physical source identity moved or relabelled")
        raw = out.write("questions/" + identity + ".json.gz", dict(original=question, source=source, direct_adjudication=direct), raw=True)
        coverage.append(dict(commitment_id=identity, original_question=text, question_sha256=digest(text), raw=raw,
            full_opening_record_preserved=True, source_identity_conserved=True, binding=binding_summary(direct)))
        episodes = []
        for limit in (1, 4, 16):
            old, new = baseline(text, limit), bindings.query(text, limit=limit)
            require(new["native_checker_calls"] == 0 and strict_zero(new["automatic_promotions"]), "ranking executed or promoted mathematics")
            current = [row["id"] for row in new["matches"]]
            episodes.append(dict(limit=limit, lexical_baseline=old, current_family_ranking=current,
                baseline_interface_slots=len({family[key] for key in old}), current_interface_slots=len({family[key] for key in current}),
                row_input_budget_per_arm=len(rows), checker_calls_per_arm=0, source_budget_per_arm=0,
                manual_adjudication_budget_per_arm=0, retained_sibling_refs=sum(len(group["profiles"]) for group in new["retained_family_profiles"])))
        comparisons.append(dict(commitment_id=identity, question_sha256=digest(text), episodes=episodes))
        print("PASS current original " + identity, flush=True)
    coverage_ref = out.write("original-questions-receipt.json", dict(schema="Theory361AdvisoryCurrentQuestionConservation-v1",
        current_backend=config["backend"], original_full_questions=63, queries=coverage, full_parent_closure_claimed=False,
        original_records_facets_sources_retained=True, inherited_binding_prefix_retained=True, native_checker_calls=0, automatic_promotions=0))
    policy_ref = out.write("equal-budget-policy-receipt.json", dict(schema="Theory361AdvisorySymbolicRankingComparison-v1",
        comparisons=comparisons, equal_limit_episodes=189, registry_records_per_arm=len(rows), limits=[1, 4, 16],
        row_input_budget_per_arm=len(rows), checker_budget_per_arm=0, source_budget_in_ranking_per_arm=0,
        manual_adjudication_budget_per_arm=0, native_constructor_calls=0, expected_ids_used_in_ranking=False,
        benchmark_verdicts_used_in_ranking=False, source_cards_used_in_ranking=False, learned_training=False, fitted_model=None,
        baseline_features=["question tokens", "title", "receiver", "tags"], current_ranker="frozen deterministic receiver-family retrieval",
        mathematical_independent_sample_size_claimed=False, independent_training_effective_sample_size=0,
        family_slot_counts_are_semantic_scores=False, first_origin_discovery_claimed=False,
        companion_quotient="Three limits, parameter profiles, guards, source/proof ancestry and receipts stay grouped; 189 episodes are not independent labels.",
        temporal_holdout=dict(evaluated=False, gain_claimed=False, reason="No fitted policy or independent temporal labels"),
        whole_lineage_holdout=dict(evaluated=False, gain_claimed=False, reason="No independent whole-lineage labels"),
        useful_partial_constructions="Supplied literal profile episode receipts retain scoped constructions; retrieval episodes construct no mathematics.",
        hostile_abstention="Exact literal source-card, output, goal, envelope and zero-budget rejection receipts; no calibrated learned abstention score.",
        readiness_gate="closed", return_conditioned_training=False, reinforcement_training=False,
        automatic_atlas_mutation=False, automatic_promotions=0))
    return [coverage_ref, policy_ref]


def metadata(live, config, freeze, out):
    require("current_publication" in freeze, "root current-publication receipt required for metadata lane")
    require(freeze["current_publication"] in {row["path"] for row in freeze["pins"]}, "current-publication input omitted from readiness pins")
    publication = read(freeze["current_publication"])
    expected = publication["root_current_fields"]
    atlas = live.source.global_index.atlas
    overlay = atlas.chain[-1]["data"]["top_level_overlay"]
    require(atlas.latest == config["data"]["atlas"], "runtime reads stale atlas manifest")
    require(all(overlay[key] == value for key, value in expected.items()), "root current metadata is stale")
    require(expected["active_search"] == dict(backend=config["backend"], entrypoint=config["entrypoint"]), "active atlas search pointer stale")
    for key, path in [("current_literal_goal_revision", config["manual_receiver_bindings"]["manifest"]),
                      ("current_original_question_context", config["retained_question_context"]["manifest"]),
                      ("current_root_adjudication", config["current_root_adjudication"])]:
        require(overlay[key]["path"] == path and pin(path)["sha256"] == overlay[key]["sha256"], "current root pointer stale: " + key)
    return out.write("current-metadata-receipt.json", dict(schema="Theory361AdvisoryActualCurrentMetadata-v1",
        actual_backend=config["backend"], atlas=config["data"]["atlas"], global_counts=atlas.counts,
        root_current_fields=expected, native_constructor_calls=0, automatic_promotions=0))


def facet_probes(live, config, freeze, out):
    """Post-change bounded search passes retain every newly attached facet.

    This is prospective receiver/source investigation, never retrospective
    first-origin credit or a substantive construction merely by retrieval.
    The root separately adjudicates missing producers and successor duties.
    """
    facets = read(config["current_root_adjudication"])["new_parent_attached_facets"]
    require(len({row["facet_id"] for row in facets}) == len(facets), "facet IDs duplicated")
    parents = {row["commitment_id"] for row in read(freeze["scope"])["questions"]}
    receipts = []
    for facet in facets:
        require(set(facet["parents"]) <= parents, "facet parent absent from complete scope")
        question = facet.get("remaining_obligation") or facet.get("next_action") or facet["hypothesis"]
        require(type(question) is str and bool(question.strip()), "actual facet probe question required")
        result = live.source.query(question, limit=4)
        binding = result["current_manual_receiver_bindings"]
        require(binding["native_checker_calls"] == 0 and result["literature_candidates"]["native_checker_calls"] == 0,
                "facet retrieval unexpectedly constructed mathematics")
        require(strict_zero(result["automatic_promotions"]) and strict_zero(binding["automatic_promotions"]), "facet promotion boundary changed")
        ref = out.write("facets/" + facet["facet_id"] + ".json.gz",
                        dict(full_root_facet=facet, question=question, actual_source_query=result), raw=True)
        receipts.append(dict(facet_id=facet["facet_id"], parents=facet["parents"], watch_inputs=facet.get("watch_inputs", []),
            question=question, question_sha256=digest(question), raw=ref, native_checker_calls=0,
            atlas_disposition="prospective guarded receiver/source probe; root existing typed result and unresolved debt retained",
            first_origin_discovery_claimed=False, broader_parents_closed=False))
        print("PASS postchange facet " + facet["facet_id"], flush=True)
    return out.write("postchange-facet-probes.json", dict(schema="Theory361AdvisoryPostChangeFacetProbes-v1",
        root_facet_manifest=pin(config["current_root_adjudication"]), facets=receipts,
        facet_count=len(receipts), parent_incidences=sum(len(row["parents"]) for row in receipts),
        all_current_facets_probed=True, generated_companion_receipts_are_training_labels=False,
        native_checker_calls=0, automatic_promotions=0, first_origin_discovery_claimed=False,
        no_path_boundary="Current atlas, grammar, context, source libraries, no inferred input, top4 retrieval and zero constructor budget; new producer/receiver/guard/source reopens."))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ready-freeze", required=True)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--lane", choices=["preflight", "halo", "profiles", "questions", "facets", "metadata", "all"], default="all")
    args = parser.parse_args()
    freeze = read(args.ready_freeze)
    config, profiles = verify_ready(freeze)
    out = Writer(args.run_id)
    out.write("execution-inputs.json", dict(schema="Theory361AdvisoryActiveLaneExecution-v1", root_ready=pin(args.ready_freeze),
        runner=pin(__file__), actual_config=pin(freeze["config"]), started_utc=datetime.now(timezone.utc).isoformat(),
        repository_head=subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        lane=args.lane, automatic_promotions=0, draft_override=False, no_authoritative_writes=True))
    if args.lane in ("profiles", "all"):
        profiles_lane(config, profiles, freeze, out)
    if args.lane in ("halo", "questions", "facets", "metadata", "all"):
        cls = importlib.import_module(config["backend"]).AtlasObjectBoundSearch
        live = cls(given=(), use_catalogue=False, config=config["data"])
        try:
            live.verify()
            if args.lane in ("halo", "all"):
                halo(live, config, freeze, out)
            if args.lane in ("questions", "all"):
                questions_policy(live, config, freeze, out)
            if args.lane in ("facets", "all"):
                facet_probes(live, config, freeze, out)
            if args.lane in ("metadata", "all"):
                metadata(live, config, freeze, out)
        finally:
            live.close()
    verify_ready(freeze)
    out.write("completion.json", dict(schema="Theory361AdvisoryActiveLaneCompletion-v1", status="PASS", lane=args.lane,
        receipts=list(out.refs), root_ready=pin(args.ready_freeze), automatic_promotions=0,
        mathematical_authority="Advisory runtime/checker evidence only; root alone integrates", trained_model=False))
    print(json.dumps(dict(status="PASS", lane=args.lane, run_id=args.run_id, automatic_promotions=0), sort_keys=True))


if __name__ == "__main__":
    main()
