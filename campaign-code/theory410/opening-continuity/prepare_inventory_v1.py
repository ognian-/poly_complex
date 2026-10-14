"""Theory410 read-only continuity extraction; writes only this directory.

No mathematical execution, corpus reading, disposition or promotion occurs.
References preserve complete records instead of projecting away obligations.
"""
from __future__ import annotations

import gzip
import hashlib
import json
import subprocess
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASELINE = "e75655eaac64d1431cc09ae1f9b03b33b9396e29"


def read(path):
    path = ROOT / path
    raw = path.read_bytes()
    return json.loads(gzip.decompress(raw) if path.suffix == ".gz" else raw)


def pin(path):
    path = Path(path)
    if path.is_absolute():
        path = path.relative_to(ROOT)
    raw = (ROOT / path).read_bytes()
    return dict(path=str(path), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


def write(name, value):
    raw = (json.dumps(value, sort_keys=True, ensure_ascii=False, indent=2) + "\n").encode()
    if name.endswith(".gz"):
        raw = gzip.compress(raw, mtime=0)
    (OUT / name).write_bytes(raw)
    return pin(OUT / name)


def ref(manifest, pointer):
    return dict(manifest=manifest, json_pointer=pointer, full_record_preserved=True)


def collect_pins(value, target):
    if isinstance(value, dict):
        if {"path", "sha256", "bytes"} <= value.keys():
            value_pin = {k: value[k] for k in ("path", "sha256", "bytes")}
            prior = target.setdefault(value["path"], value_pin)
            assert prior == value_pin, value["path"]
        for item in value.values():
            collect_pins(item, target)
    elif isinstance(value, list):
        for item in value:
            collect_pins(item, target)


def main():
    scope_pin = pin("planning/after-theory409/scope-v1.json")
    portfolio_pin = pin("campaign-code/theory409/root/successor-test-portfolio-v1.json")
    scope, portfolio = read(scope_pin["path"]), read(portfolio_pin["path"])
    pointer_name = "baseline-frontier-pointer-v1.json"
    pointer_raw = subprocess.check_output(["git", "show", f"{BASELINE}:research-frontier-current.json"], cwd=ROOT)
    (OUT / pointer_name).write_bytes(pointer_raw)
    pointer = json.loads(pointer_raw)
    config = read("theory409-search-current-v1.json")
    bindings = read(portfolio["complete_binding_handoff"]["path"])
    routing = read(portfolio["complete_receiver_routing"]["path"])
    discoveries = read(portfolio["new_discovery_handoff"]["path"])
    sources = read(portfolio["source_followups"]["path"])
    source_pairs = read(portfolio["source_consumer_probes"]["path"])
    contexts = read(bindings["context_inventory"]["path"])
    variants_pin = pin("campaign-code/theory409/review-continuity/literal-variant-adjudications-v2.json")
    variants = read(variants_pin["path"])
    selected = read(portfolio["current_root_qualified_records"]["path"])
    qualification_pin = config["reviewed_frontier"]["current_receiver_qualifications"]
    qualifications = read(qualification_pin["path"])
    assert len(qualifications["qualifications"]) == 26
    qualified_by_id = {q["record_id"]: (i, q) for i, q in enumerate(qualifications["qualifications"])}
    thorin_ordinals = [8, 13, 14, 41, 49, 64]
    assert all(any(q.get("ordinal") == n and "epsilon" in q["current_statement"] for q in qualifications["qualifications"]) for n in thorin_ordinals)
    allocation = {role: [r["ordinal"] for r in selected["records"] if r["lane"] == role] for role in sorted({r["lane"] for r in selected["records"]})}
    tests = portfolio["tests"]
    assert [t["ordinal"] for t in tests] == list(range(1, 90))
    assert sorted(n for values in allocation.values() for n in values) == list(range(1, 90))
    completed_pairs = {(r["commitment_id"], r["facet_id"]) for r in portfolio["completed_literal_inputs"]}
    # Current 409 handoff already projects exactly 2299 pending rows;
    # no new whole-binding completions were admitted in409.
    original_binding_rows = bindings["rows"]
    original_routing_rows = routing["rows"]
    active_indices = [i for i, b in enumerate(original_binding_rows)
                      if (b["commitment_id"], b["facet_id"]) not in completed_pairs]
    removed_indices = sorted(set(range(len(original_binding_rows))) - set(active_indices))
    assert removed_indices == []
    bindings["rows"] = [original_binding_rows[i] for i in active_indices]
    routing["rows"] = [original_routing_rows[i] for i in active_indices]
    pending_pairs = {(r["commitment_id"], r["facet_id"]) for r in bindings["rows"]}
    pending_contexts = {i for row in bindings["rows"] for i in row["all_context_indices"]}
    completed_contexts = {i for i, row in enumerate(contexts["contexts"]) if (row["commitment_id"], row["facet_id"]) in completed_pairs}
    assert pending_pairs.isdisjoint(completed_pairs)
    assert pending_contexts.isdisjoint(completed_contexts)
    assert pending_contexts | completed_contexts == set(range(len(contexts["contexts"])))
    assert len(routing["rows"]) == len(bindings["rows"]) == len(pending_pairs) == 2299
    for index, (route, binding) in enumerate(zip(routing["rows"], bindings["rows"])):
        assert route["binding_index"] == binding["binding_index"]
        assert route["current_array_index"] == binding["current_array_index"] == active_indices[index]
        assert (route["commitment_id"], route["facet_id"]) == (binding["commitment_id"], binding["facet_id"])
        assert binding["original_question"] and binding["original_completion_test"]
        assert binding["original_question_ref"] and binding["literal_question_and_guard_input"]
        assert route["current_changed_producer_test_ordinals"]
        assert all((contexts["contexts"][i]["commitment_id"], contexts["contexts"][i]["facet_id"]) ==
                   (binding["commitment_id"], binding["facet_id"]) for i in binding["all_context_indices"])
    discovery_pairs = [(i, n) for i, q in enumerate(discoveries["questions"]) for n in q["tests"]]
    assert len(discovery_pairs) == len(set(discovery_pairs)) == 2920
    assert all(str(n) in discoveries["questions"][i]["declared_primary_next_questions_by_consumer"] for i, n in discovery_pairs)
    assert all(set(map(int, q["declared_primary_next_questions_by_consumer"])) == set(q["tests"]) for q in discoveries["questions"])
    source_pair_keys = {(r["source_id"], r["consumer_test_ordinal"]) for r in source_pairs["rows"]}
    assert len(source_pair_keys) == len(source_pairs["rows"]) == 432
    source_ids = {r["source_id"] for r in source_pairs["rows"]}
    assert len(source_ids) == 123
    counts = dict(tests=89, pending_pairs=2299, completed_input_pairs=131, all_historical_pairs=2430,
                  contexts=len(contexts["contexts"]), pending_contexts=len(pending_contexts),
                  completed_contexts=len(completed_contexts),
                  pending_facets=len({r["facet_id"] for r in bindings["rows"]}),
                  pending_parents=len({r["commitment_id"] for r in bindings["rows"]}),
                  discovery_groups=len(discoveries["questions"]), discovery_consumer_pairs=len(discovery_pairs),
                  literal_sources=len(sources["source_actions"]), supplemental_sources=len(sources["additional_source_followups"]),
                  active_sources=len(source_ids), source_consumer_pairs=len(source_pair_keys), literal_variants=len(variants["rows"]))
    assert counts == dict(tests=89, pending_pairs=2299, completed_input_pairs=131, all_historical_pairs=2430,
                         contexts=5353, pending_contexts=5168, completed_contexts=185, pending_facets=562,
                         pending_parents=63, discovery_groups=568, discovery_consumer_pairs=2920,
                         literal_sources=46, supplemental_sources=77, active_sources=123,
                         source_consumer_pairs=432, literal_variants=601)
    assert not pointer["pending_discussion_supplements"] and not scope["pending_discussion_supplements"]
    complete_inputs = dict(
        complete_successor_scope=scope_pin, successor_test_portfolio=portfolio_pin,
        baseline_frontier_pointer=pin(OUT / pointer_name),
        complete_context_inventory=bindings["context_inventory"],
        complete_discovery_handoff=portfolio["new_discovery_handoff"],
        complete_literal_binding_handoff=portfolio["complete_binding_handoff"],
        complete_literal_routing=portfolio["complete_receiver_routing"],
        complete_literal_variants=variants_pin,
        complete_receiver_coverage=scope["complete_current_inputs"]["current_coverage"],
        complete_source_consumer_probes=portfolio["source_consumer_probes"],
        complete_source_followups=portfolio["source_followups"],
        current_root_qualified_records=portfolio["current_root_qualified_records"],
        active_search_configuration=pin("theory409-search-current-v1.json"),
        active_search_manual=pin("theory409-search-manual-v1.md"),
        mandatory_current_receiver_qualifications=qualification_pin,
        mandatory_current_qualification_extension=config["current_qualification_extension_admission"],
        binding_completion_admission=pin("campaign-code/theory407/root/binding-completion-admission-v1.json"),
        local_debt_lifecycle=pointer["current_local_debt_lifecycle"],
        full134_marking=pin("campaign-code/theory407/root/marking/compact-original-marking-data-v1.json"),
        actual_integral_gluing=pin("campaign-code/theory408/root/marking/integral-gluing-output-v1.json"),
        actual_full_integral40_coordinates=pin("campaign-code/theory409/root/marking/integral40-coordinate-output-v1.json"),
        actual_full_integral40_cycle_catalog=pin("campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json"),
        actual_second_conic=pin("campaign-code/theory409/root/marking/second-conic-actual-output-v2.json"),
        actual_second_conic_orbit=pin("campaign-code/theory409/root/marking/second-conic-orbit-output-v2.json"),
        actual_retained_target_recipes=pin("campaign-code/theory409/root/marking/retained-target-integral-recipes-v1.json"),
        actual_missing_conic_targets=pin("campaign-code/theory408/root/marking/conic-census-output-v1.json"),
        current_polarized_product=pin("campaign-code/theory408/root/marking/polarized-product-output-v1.json"),
        typed_result_consumer_annotations=pin("campaign-code/theory409/review-continuity/typed-result-consumer-annotations-v2.json"),
        crosslane_original_interface_qualifications=pin("campaign-code/theory409/review-continuity/crosslane-original-interface-qualifications-v2.json"),
        marking_target_qualification=pin("campaign-code/theory409/review-continuity/marking-target-qualification-v2.json"),
        recorder_uniformity_qualification=pin("campaign-code/theory409/review-continuity/recorder-uniformity-qualification-v2.json"),
        inherited_peer_proof_pin_qualification=pin("campaign-code/theory409/review-continuity/peer-proof-pin-qualification-v2.json"),
        current_terminology_qualification=selected["current_terminology_qualification"],
        current_written_atlas=config["current_written_atlas"],
        current_written_grammar=config["current_written_grammar"],
        current_written_coordinates=config["current_written_coordinates"],
        source_context_authority=pointer["current_source_context_authority"],
        count_qualification=pointer["current_count_semantics_qualification"],
        operative_binding_view=pin("campaign-code/theory409/root/operative-successor-view-v1.json"),
        runtime_observation=pointer["current_runtime_successor_observation"],
        completed_public_validation=pin("campaign-code/theory409/root/public-validation/review-v1.json"),
        campaign_label_adoption=pointer["current_work_label_adoption"],
        campaign_label_qualification=pointer["current_work_label_qualification"],
        actual_clean_closure=pointer["actual_Theory409_clean_closure"],
        predecessor_next_campaign=pin("next-campaign-after-theory409-v1.md"),
        question_resolver=scope["question_resolver"],
    )
    complete_inputs["governing_protocols"] = [pin(p) for p in ("AGENTS.md", "research-continuity-protocol.md", "benchmark-halo-protocol.md", "corpus-observatory.md", "atlas-trajectory-synthesis-protocol.md", "mechanism-discovery-protocol.md")]
    complete_inputs.update({"scope_current_" + k: v for k, v in scope["complete_current_inputs"].items()})
    verification_pins = {}
    for obj in (portfolio, complete_inputs, sources, variants, qualifications):
        collect_pins(obj, verification_pins)
    corpus_metadata_pins = {k: v for k, v in verification_pins.items() if k.startswith("../poly-assist") or "/poly-assist/" in k}
    verification_pins = {k: v for k, v in verification_pins.items() if k not in corpus_metadata_pins}
    for expected in verification_pins.values():
        actual = pin(expected["path"])
        assert all(actual[k] == expected[k] for k in ("bytes", "sha256")), expected["path"]
    variant_indices = defaultdict(list)
    for i, row in enumerate(variants["rows"]):
        variant_indices[row["facet_id"]].append(i)
    pending_facet_indices = defaultdict(list)
    for i, row in enumerate(bindings["rows"]):
        pending_facet_indices[row["facet_id"]].append(i)
    completed_facet_indices = defaultdict(list)
    for i, row in enumerate(portfolio["completed_literal_inputs"]):
        completed_facet_indices[row["facet_id"]].append(i)
    assert all(row["facet_id"] in variant_indices for row in bindings["rows"])
    assert all(row["facet_id"] in pending_facet_indices or row["facet_id"] in completed_facet_indices for row in variants["rows"])
    literal_map = dict(schema="Theory410ExactLiteralMapping-v1", automatic_promotions=0,
        full_bindings=portfolio["complete_binding_handoff"], full_routing=portfolio["complete_receiver_routing"],
        full_variants=variants_pin, full_contexts=bindings["context_inventory"],
        active_original_row_indices=active_indices, newly_completed_original_row_indices=removed_indices,
        row_index_semantics="current_array_index indexes this 2299-row pending projection; predecessor_array_index indexes original 2299-row 409 manifests. Historical binding_index is stable.",
        context_index_semantics="Array index is globally unique; historical occurrence_index is parent-local.",
        rows=[dict(binding_index=b["binding_index"], current_array_index=i,
                   predecessor_array_index=active_indices[i],
                   commitment_id=b["commitment_id"], facet_id=b["facet_id"],
                   execution_owner=r["execution_owner"], all_context_indices=b["all_context_indices"],
                   current_changed_producer_test_ordinals=r["current_changed_producer_test_ordinals"],
                   literal_variant_indices=variant_indices[b["facet_id"]],
                   full_binding=ref(portfolio["complete_binding_handoff"], f"/rows/{active_indices[i]}"),
                   full_routing=ref(portfolio["complete_receiver_routing"], f"/rows/{active_indices[i]}"),
                   original_question_ref=b["original_question_ref"],
                   literal_question_and_guard_input=b["literal_question_and_guard_input"])
              for i, (b, r) in enumerate(zip(bindings["rows"], routing["rows"]))],
        variants=[dict(variant_index=i, facet_id=v["facet_id"],
                       pending_binding_row_indices=pending_facet_indices[v["facet_id"]],
                       completed_input_row_indices=completed_facet_indices[v["facet_id"]],
                       exact_variant=ref(variants_pin, f"/rows/{i}")) for i, v in enumerate(variants["rows"])],
        completed_input_pairs=sorted(completed_pairs), completed_context_indices=sorted(completed_contexts))
    literal_map_pin = write("literal-mapping-v1.json.gz", literal_map)
    source_index = []
    for kind, key in (("literal", "source_actions"), ("supplemental", "additional_source_followups")):
        for i, row in enumerate(sources[key]):
            source_id = row["source_action_ordinal"] if kind == "literal" else row["id"]
            indices = [j for j, pair in enumerate(source_pairs["rows"]) if pair["source_id"] == source_id]
            assert indices
            consumers = sorted(source_pairs["rows"][j]["consumer_test_ordinal"] for j in indices)
            candidates = sorted(row.get("candidate_successor_test_ordinals", row.get("consumer_test_ordinals", [])))
            assert set(candidates) <= set(consumers)
            metadata_pins = {}
            collect_pins(row, metadata_pins)
            source_index.append(dict(source_id=source_id, source_kind=kind,
                exact_source_followup=ref(portfolio["source_followups"], f"/{key}/{i}"),
                consumer_test_ordinals=consumers, source_consumer_row_indices=indices,
                inherited_candidate_successor_test_ordinals=candidates,
                current_consumers_missing_from_candidate_list=sorted(set(consumers) - set(candidates)),
                pinned_source_record_manifests=list(metadata_pins.values())))
    source_index_pin = write("source-index-v1.json", dict(schema="Theory410OpeningSourceIndex-v1",
        automatic_promotions=0, source_reading_credit=0, rows=source_index,
        exact_consumer_records=portfolio["source_consumer_probes"], source_context_authority=complete_inputs["source_context_authority"]))
    discovery_index_pin = write("discovery-index-v1.json", dict(schema="Theory410OpeningDiscoveryIndex-v1",
        automatic_promotions=0, exact_complete_handoff=portfolio["new_discovery_handoff"],
        rows=[dict(question_index=i, id=q["id"], consumer_test_ordinals=q["tests"],
                   exact_question=ref(portfolio["new_discovery_handoff"], f"/questions/{i}"),
                   exact_consumer_map=ref(portfolio["new_discovery_handoff"], f"/questions/{i}/declared_primary_next_questions_by_consumer"))
              for i, q in enumerate(discoveries["questions"])]))
    complete_inputs.update(exact_literal_mapping=literal_map_pin, exact_source_index=source_index_pin,
                           exact_discovery_index=discovery_index_pin)
    notes = [
        "Advisory opening extraction only: zero mathematical/source execution credit, no dispositions or promotions, root alone freezes the execution scope.",
        "Use the root Theory409 successor portfolio. Earlier current_execution_test_portfolio and role views embedded in the scope are historical opening inputs.",
        "All 89 tests have one inherited primary role. Every full literal variant, parent completion predicate, context and consumer remains mandatory; primary roles and shared producers do not partition away compound obligations.",
        "All 131 completed local bindings remain inputs and all 2299 pending bindings remain pending. No new whole-binding completion was admitted in409; no broader parent closure is claimed.",
        "Completed C4x16/kernel12/projector, original64 adapter, actual anti8, compact integral22, primitiveNS18, positiveHodge40, both rank4 markings, and original134 rational constructor remain inputs. Theory409 additionally completed actual174-divisor primitive NS index1 and full fixed integral Hodge40 signed cycle equations, actual nonequivariant open curve-to-original-Work2 H1-surjective map and compact deck chain homotopy. These existence/generation predicates must not be reopened. Both retained conic classes have signed recipes; their individual irreducible ideals, original cochain/cup/deRham and Work2 markmatrix P, common complex place and compatible family/relative18/special84 transport, global same-W obstruction and original octic24 comparisons remain distinct.",
        "All 26 current receiver qualifications from the Theory409 configuration are mandatory, including six Thorin clauses: finite observers and separation depend on K and epsilon, and the inverse obstruction requires a fixed bounded Laplace window. No single finite injective parameter map or unrestricted no-inverse theorem is imported.",
        "Historical test87 prepublication wording is qualified by the completed Theory409 public validation. New trajectory contracts, changed requests and equal measured budgets remain live.",
        "Current DPP and Witt summaries include all secondary consumers. Source Plateau mislabel, Thorin general-domain qualification and Eomega erratum persist through pinned source/qualification records.",
        "No mirrored corpus was read. Source pins and inherited source obligations are metadata, not fresh exact-source execution.",
        "The inherited successor protected-budget prose mentioning117sources/387consumers is historical metadata. The actual complete source tables contain123sources/432consumers. Root prospectively proposes320 estimated substantive units with105 paper-to-execution units (geometry90/30, integral-history90/30, analytic90/30, root comparisons50/15); actual effort and eligibility must be reconciled at closure.",
        "Ten analytic typed-result annotations are inherited outcomes, not ten additional pending questions; all nine distinct analytic new questions remain among568discoverygroups. Root terminology qualification identifies completed nonnormal image rings and the normalization pushforward correctly. Request-specialized finite recorder controls do not yet supply a request-independent dispatcher. The PF semigroup is CP; its positive-sign operatorQ is not itself a CP map.",
        "A watched producer, shared calculation or source proximity does not satisfy a receiver. Each consumer requires local work and precise remaining inputs.",
    ]
    mandatory = ["complete_literal_binding_obligations", "inherited_discovery_consumer_followups", "additional_discovery_questions",
        "source_specific_consumer_followups", "new_source_co_consumers", "required_current_qualification_refs",
        "inherited_hostile_controls", "reopening_conditions", "opening_execution_test", "success_criteria"]
    keep = ["ordinal", "id", "actual_receiver", "next_exact_test", "current_exact_residuals", "current_qualified_guards",
        "cheapest_falsifier", "missing_registered_producer", "success_criteria", "current_scoped_input_ref", "full_inherited_question_and_guards_ref"]
    # Advisory scheduling families; compound literal receivers and consumers
    # remain mandatory regardless of their primary test bucket.
    family_groups = {
        "Work2 sectors and multiparameter chambers": [1, 54],
        "Relative cellular tensor chains and puncture comparisons": [2, 3, 16, 38, 46, 60],
        "Integral arithmetic Q8 products and filtered extensions": [4, 73],
        "Integral signed syzygies": [5],
        "Prescribed force and initialized cylinder equations": [6, 36],
        "Original geometric cochain and marked metric comparison": [7, 39, 53],
        "Building arithmetic and state-preserving dissipators": [25, 28, 58, 66, 67],
        "Dynamic cable Green kernels and covariance": [37, 55, 61],
        "Retained finite-machine normalization and native recorder": [40, 44, 56, 63, 75],
        "Marked AS3 polarized crystalline comparison": [42],
        "Finite ordinary Witt and nonsplit Nygaard extension": [48],
        "Conditional DPP derived transfer": [72],
        "Integral SNC excess and boundary multiplicity": [79],
        "Thorin cumulants, Mellin and guarded native law": [8, 13, 14, 41, 49, 64],
        "Correlated entropy, support and complete constants": [9, 35, 45],
        "AF and measurable M81 to original smooth action core": [10, 34, 62, 70, 71, 74],
        "Conditioned CIR and retained physical clock": [11, 30, 65],
        "Heisenberg smooth core and original force": [12, 59],
        "Canonical PD, Galois and solid completed comparison": [26, 27],
        "Certified geometric periods and cochain transport": [52, 84, 85],
        "Actual crystalline derived fibres and coefficient variance": [15, 22, 31, 43, 51],
        "CM15 non-tautological surfaces and mixed supports": [17, 68],
        "CM19 donor field, polarization and mixed cycles": [18],
        "Cubic329 nonplanar classes outside the old span": [19],
        "Moment Lagrangian Floer and physical insertion": [20, 33],
        "Genus-two conductor and global boundary comparison": [21, 86],
        "K3 conics, common embedding and original family marking": [23, 29, 78],
        "Same-object obstruction, Cech and Mukai comparisons": [24, 32, 80, 81],
        "Twisted finite-field isogenies and Rosati maps": [47, 69],
        "CM11 higher-cycle boundary and Bockstein": [50, 57],
        "Octic24, exceptional charts and relative family cycles": [76, 77, 82],
        "Actual integral Hodge40 input, conic ideals and original comparisons": [83, 88, 89],
        "Changed runtime contracts and verifier-constrained trajectories": [87],
    }
    assert sorted(n for ns in family_groups.values() for n in ns) == list(range(1, 90))
    family_by_ordinal = {n: family for family, ns in family_groups.items() for n in ns}
    family_pin = write("primary-family-routing-v1.json", dict(
        schema="Theory410AdvisoryPrimaryFamilyRouting-v1", automatic_promotions=0,
        scheduling_only=True, mathematical_execution_credit=0,
        families=[dict(primary_mathematical_family=family, test_ordinals=ns,
                       exact_tests=[ref(portfolio_pin, f"/tests/{n - 1}") for n in ns])
                  for family, ns in family_groups.items()],
        guard="Primary families sequence work only. Every literal original predicate, compound consumer, changed-producer watch and current qualification remains mandatory."))
    role_pins, role_counts, ordinal_rows = {}, {}, []
    for role, ordinals in allocation.items():
        ordinal_set = set(ordinals)
        owned = [i for i, row in enumerate(routing["rows"]) if row["execution_owner"] == role]
        watched = [i for i, row in enumerate(routing["rows"]) if ordinal_set.intersection(row["current_changed_producer_test_ordinals"])]
        d_pairs = [(i, n) for i, n in discovery_pairs if n in ordinal_set]
        s_rows = [i for i, row in enumerate(source_pairs["rows"]) if row["consumer_test_ordinal"] in ordinal_set]
        compact_tests = []
        for ordinal in ordinals:
            t = tests[ordinal - 1]
            current = selected["records"][ordinal - 1]
            assert current["ordinal"] == ordinal
            row = {k: t[k] for k in keep}
            qualifier = qualified_by_id.get(current["id"])
            effective_statement = qualifier[1]["current_statement"] if qualifier else current["statement"]
            local_source_rows = [i for i in s_rows if source_pairs["rows"][i]["consumer_test_ordinal"] == ordinal]
            row.update(lane=role, primary_mathematical_family=family_by_ordinal[ordinal], last_result_consumed=effective_statement,
                last_result_historical_statement_ref=ref(portfolio["current_root_qualified_records"], f"/records/{ordinal - 1}/statement"),
                mandatory_current_record_qualification=ref(qualification_pin, f"/qualifications/{qualifier[0]}") if qualifier else None,
                mandatory_current_record_guards=qualifier[1]["current_guards"] if qualifier else [],
                last_result_title=current["title"], last_result_authority=current["authority_class"],
                last_result_evidence=current["evidence"],
                full_test=ref(portfolio_pin, f"/tests/{ordinal - 1}"), mandatory_full_test_fields=mandatory,
                literal_binding_ref_count=len(t["complete_literal_binding_obligations"]),
                literal_binding_row_indices=[i for i, r in enumerate(routing["rows"]) if ordinal in r["current_changed_producer_test_ordinals"]],
                predecessor_literal_binding_row_indices=[active_indices[i] for i, r in enumerate(routing["rows"]) if ordinal in r["current_changed_producer_test_ordinals"]],
                exact_remaining_clause_refs={k: ref(portfolio_pin, f"/tests/{ordinal - 1}/{k}") for k in mandatory},
                discovery_question_index_and_consumer_ordinal=[pair for pair in d_pairs if pair[1] == ordinal],
                source_consumer_row_indices=local_source_rows,
                source_ids=[source_pairs["rows"][i]["source_id"] for i in local_source_rows],
                automatic_promotions=0)
            compact_tests.append(row)
            ordinal_rows.append(row)
        role_counts[role] = dict(tests=len(ordinals), owned_pending_pairs=len(owned), watched_producer_pairs=len(watched),
                                discovery_consumers=len(d_pairs), source_consumers=len(s_rows))
        role_pins[role] = write(role + "-portfolio-v1.json", dict(schema="Theory410AdvisoryRolePortfolio-v1",
            role=role, baseline_commit=BASELINE, automatic_promotions=0, root_adoption_required=True,
            authority_notes=notes, complete_inputs=complete_inputs, test_ordinals=ordinals, tests=compact_tests,
            owned_literal_binding_row_indices=owned, watched_producer_literal_binding_row_indices=watched,
            owned_predecessor_literal_binding_row_indices=[active_indices[i] for i in owned],
            watched_predecessor_literal_binding_row_indices=[active_indices[i] for i in watched],
            discovery_question_index_and_consumer_ordinal=d_pairs, source_consumer_row_indices=s_rows,
            literal_variant_indices=sorted({v for i in owned for v in literal_map["rows"][i]["literal_variant_indices"]}),
            full_parent_questions=ref(scope_pin, "/questions"), completed_inputs=ref(portfolio_pin, "/completed_literal_inputs"),
            counts=role_counts[role]))
    assert sum(v["tests"] for v in role_counts.values()) == 89
    assert sum(v["owned_pending_pairs"] for v in role_counts.values()) == 2299
    assert sum(v["discovery_consumers"] for v in role_counts.values()) == 2920
    assert sum(v["source_consumers"] for v in role_counts.values()) == 432
    ordinal_rows.sort(key=lambda r: r["ordinal"])
    ordinal_pin = write("ordinal-routing-v1.json", dict(schema="Theory410ExactOrdinalRouting-v1", rows=ordinal_rows,
                                                       automatic_promotions=0, mathematical_execution_credit=0))
    def cell(value):
        return str(value).replace("|", "\\|").replace("\n", " ")
    summary = ["# Theory410 opening routing inventory", "", "Advisory inventory only; full completion predicates and all consumers remain mandatory. No new mathematical results or closure dispositions are asserted.", "",
        f"Baseline: `{BASELINE}`. 89 tests; 2299 pending bindings / 131 completed inputs; 601 literal variants; 5353 contexts; 568 discoveries / 2920 consumer pairs; 123 sources / 432 pairs. Pending discussion supplements: none.", "",
        "The table preserves exact next-test wording. Exact targets, prior result statements, source pins and complete literal/consumer indices are in `ordinal-routing-v1.json` and the five lane packets. Historical test87 public-validation wording is qualified by the completed409 public-validation receipt; it is not new410 research debt.", "",
        "| Ordinal | Lane | Receiver | Last result consumed | Exact next test |", "|---:|---|---|---|---|"]
    for row in ordinal_rows:
        summary.append("| " + " | ".join(map(cell, [row["ordinal"], row["lane"], row["actual_receiver"], row["last_result_title"], row["next_exact_test"]])) + " |")
    (OUT / "ordinal-frontier-v1.md").write_text("\n".join(summary) + "\n")
    annotations = read(complete_inputs["typed_result_consumer_annotations"]["path"])
    assert annotations["typed_result_count"] == len(annotations["rows"]) == 10
    assert annotations["pending_questions_added"] == 0
    watches = []
    for current in selected["records"]:
        n = current["ordinal"]
        literal = [i for i, r in enumerate(routing["rows"]) if n in r["current_changed_producer_test_ordinals"]]
        d_pairs = [(i, k) for i, k in discovery_pairs if k == n]
        source_rows = [i for i, r in enumerate(source_pairs["rows"]) if r["consumer_test_ordinal"] == n]
        annotation_rows = [i for i, r in enumerate(annotations["rows"]) if n in r["consumer_test_ordinals"]]
        watches.append(dict(producer_record_id=current["id"], producer_test_ordinal=n,
            execution_role=current["lane"], exact_producer=ref(portfolio["current_root_qualified_records"], f"/records/{n-1}"),
            completed_local_statement_is_input=True, pending_compound_binding_rows=literal,
            inherited_discovery_consumer_pairs=d_pairs, source_consumer_rows=source_rows,
            mandatory_typed_result_annotation_rows=annotation_rows,
            remaining_receiver_test=ref(portfolio_pin, f"/tests/{n-1}"),
            trigger_rule="On any material change in this producer or guard, revisit every listed receiver locally; propagation is not automatic mathematical closure."))
    watch_pin = write("changed-producer-watch-index-v1.json", dict(schema="Theory410ChangedProducerWatchIndex-v1",
        automatic_promotions=0, mathematical_execution_credit=0, current_producer_count=89, rows=watches,
        literal_mapping=literal_map_pin, exact_discovery_index=discovery_index_pin, exact_source_index=source_index_pin,
        typed_result_annotations=complete_inputs["typed_result_consumer_annotations"],
        exact_ordinal_routing=ordinal_pin, broad_parent_closures_claimed=0))
    frontier_qualification_pin = write("current-input-qualification-v1.json", dict(
        schema="Theory410OpeningCurrentInputQualification-v1", authority="advisory routing; root adoption required",
        automatic_promotions=0, mathematical_execution_credit=0, source_execution_credit=0,
        completed_local_operands=[
            dict(name="primitive NS18 index1 and full fixed integralHodge40 cycle equations", tests=[23,24,29,83,88,89],
                 exact_sources=[complete_inputs["actual_full_integral40_coordinates"], complete_inputs["actual_full_integral40_cycle_catalog"]],
                 residual="Individual irreducible ideals for the two named conics; cochain/cup/deRham/Work2P; compatible common complex place and family/monodromy transport; original relative18/special84 and octic24 remain."),
            dict(name="actual nonequivariant open curve-to-Work2 H1-surjective map and compact deck chain homotopy", tests=[39,52,53,83,84,85,88,89],
                 exact_sources=[ref(portfolio["current_root_qualified_records"], "/records/38"), ref(portfolio["current_root_qualified_records"], "/records/52")],
                 residual="The original geometric Hodge40 marking P, cup and period compatibility and strict equivariance for other actions are separate questions. The fixed-point obstruction is specific to the stated puncture-preserving affine action."),
            dict(name="six same-W completed image stalks and normalization-pushforward local self-Ext", tests=[21,24,32,80,81,86],
                 exact_sources=[complete_inputs["current_terminology_qualification"], ref(portfolio["current_root_qualified_records"], "/records/23")],
                 residual="No exhaustive singularity census or global Ext dimension follows. Global overlaps, local-to-global differentials, reduced obstruction image and full Atiyah cocycle remain."),
            dict(name="four registered Theory409 callable services and completed public validation", tests=[87,89],
                 exact_sources=[complete_inputs["completed_public_validation"], complete_inputs["active_search_configuration"]],
                 residual="New changed contracts and native-composition debts remain; old prepublication wording does not reopen already passed public validation.")],
        all_89_current_results_are_scoped_inputs=portfolio["current_root_qualified_records"],
        historical_completed_bindings=ref(portfolio_pin, "/completed_literal_inputs"),
        unchanged_completed_binding_count=131, pending_compound_binding_count=2299,
        typed_result_annotations=dict(pin=complete_inputs["typed_result_consumer_annotations"], count=10, new_pending_questions=0),
        inherited_receiver_qualifications=dict(pin=qualification_pin, count=26),
        recorder_guard=complete_inputs["recorder_uniformity_qualification"],
        inherited_source_count_prose_qualification=dict(old_prose_counts=[117,387], current_table_counts=[123,432],
            authority=portfolio["source_followups"], full_pair_authority=portfolio["source_consumer_probes"]),
        provisional_root_effort_allocation=dict(status="root communicated prospective allocation; final root scope controls", effort_units="estimated substantive research and implementation units", total=320, paper_to_execution=105,
            roles={"geometry":{"total":90,"paper":30}, "integral-history":{"total":90,"paper":30}, "analytic":{"total":90,"paper":30}, "root-comparisons":{"total":50,"paper":15}},
            administrative_reading_only_and_duplicate_consumer_receipts_excluded=True, reconcile_at_closure=True)))
    inventory_pin = write("inventory-v1.json", dict(schema="Theory410OpeningContinuityInventory-v1", status="PASS-ADVISORY",
        baseline_commit=BASELINE, automatic_promotions=0, root_adoption_required=True,
        complete_inputs=complete_inputs, counts=counts, roles=role_pins, role_test_ordinals=allocation,
        changed_producer_watch_index=watch_pin, current_input_qualification=frontier_qualification_pin,
        role_counts=role_counts, primary_mathematical_family_routing=family_pin, authority_notes=notes, mathematical_execution_credit=0,
        corpus_source_reading_performed=False, no_context_payload_replication=True,
        protected_paper_to_execution_floor="1/4", actual_effort_to_be_set_and_reconciled_by_root=True,
        pending_discussion_supplements=[], pending_discussion_mandatory_question_ids=pointer["pending_discussion_mandatory_question_ids"],
        incorporated_discussion_supplements=pointer["incorporated_discussion_supplements"],
        preserved_completed_inputs=ref(portfolio_pin, "/completed_literal_inputs"),
        preserved_full_parent_questions=ref(scope_pin, "/questions"), exact_ordinal_routing=ordinal_pin,
        readable_ordinal_table=pin(OUT / "ordinal-frontier-v1.md"),
        helpers=dict(previous_extraction="campaign-code/theory409/opening-continuity/prepare_inventory_v1.py",
            complete_question_resolver="campaign-code/theory409/publication-prep/compact_questions_v1.py",
            previous_root_scope_opener="campaign-code/theory409/root/open_scope_v1.py",
            commitment_checker="apoly/research_commitments.py")))
    write("input-map-v1.json", read(inventory_pin["path"]))
    verification_pin = write("verification-v1.json", dict(schema="Theory410OpeningContinuityVerification-v1", status="PASS",
        inventory=inventory_pin, baseline_commit=BASELINE, input_files_verified=len(verification_pins),
        verified_input_bytes=sum(p["bytes"] for p in verification_pins.values()), verified_pins=list(verification_pins.values()),
        inherited_corpus_pins_preserved_without_reading=list(corpus_metadata_pins.values()),
        corpus_pin_status="Metadata preserved from pinned repository records; external corpus bytes not read or reverified in opening inventory.",
        counts=counts, role_counts=role_counts, all_tests_assigned_exactly_once=True,
        pending_and_completed_contexts_disjoint_and_complete=True, complete_original_question_and_completion_refs_present=True,
        all_discovery_consumer_declarations_present=True, all_source_candidate_pairs_are_preserved_current_consumer_pairs=True,
        source_candidate_list_omissions=[dict(source_id=r["source_id"], omitted_current_consumers=r["current_consumers_missing_from_candidate_list"])
            for r in source_index if r["current_consumers_missing_from_candidate_list"]],
        all_432_source_consumer_pairs_preserved=True,
        all_601_literal_variants_mapped_to_preserved_binding_facets=True,
        inherited_literal_binding_primary_owner_preserved=True, root_marking_shared_producer_role_explicit=True,
        all89_producer_watch_maps_preserved=True, ten_typed_result_annotations_preserved_without_new_questions=True,
        mathematical_execution_credit=0, automatic_promotions=0, source_reading_credit=0, global_mutations_performed=False))
    artifacts = [pin(path) for path in sorted(OUT.iterdir()) if path.is_file() and path.name != "seal-v1.json"]
    assert all(p["bytes"] < 100_000_000 for p in artifacts)
    write("seal-v1.json", dict(schema="Theory410OpeningInventorySeal-v1", status="PASS-SEALED-ADVISORY",
        baseline_commit=BASELINE, inventory=inventory_pin, verification=verification_pin,
        artifacts=artifacts, counts=counts, mathematical_execution_credit=0, source_reading_credit=0,
        automatic_promotions=0, root_adoption_required=True, authoritative_root_files_modified=False))
    print(json.dumps(dict(status="PASS-ADVISORY", counts=counts, role_counts=role_counts,
                         inventory=inventory_pin, seal=pin(OUT / "seal-v1.json")), indent=2))


if __name__ == "__main__":
    main()
