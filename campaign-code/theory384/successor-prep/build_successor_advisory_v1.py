"""Prepare complete Theory385 sequencing without mutating research authority.

Draft mode consumes sealed candidates and the exact inherited Adapter. Final
mode additionally requires root-supplied mathematical input pins. Neither
mode executes a successor experiment or promotes a mathematical result.
"""
from pathlib import Path
from hashlib import sha256
import argparse
import json
import sys

R = Path(__file__).resolve().parents[3]
O = Path(__file__).resolve().parent
D = 'campaign-code/theory384/'
sys.path.insert(0, str(R/'campaign-code/theory381-385/continuation-prep'))
from read_inventory_v1 import Adapter, LANES
from specs_v1 import SPECS
from parent_passes_v1 import PASSES

def read(path):
    return json.loads((R/path).read_bytes())

def pin(path):
    path = str(path)
    raw = (R/path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())

def verify_pin(p):
    assert pin(p['path']) == p, ('changed pin', p['path'])
    return p

def dump(name, value, immutable=False):
    raw = (json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(',', ':'), allow_nan=False)+'\n').encode()
    assert len(raw) < 100_000_000, (name, len(raw))
    target = O/name
    assert not immutable or not target.exists() or target.read_bytes() == raw, \
        ('immutable output already differs', name)
    target.write_bytes(raw)
    return pin(str(target.relative_to(R)))

def ref(manifest, pointer):
    return dict(manifest=manifest, json_pointer=pointer, full_record_preserved=True)

def pairs_of(record):
    return {(b['commitment_id'], b['facet_id'])
            for b in record.get('existing_bindings', [])}

def build(final=False, root_inputs=None):
    adapter_path=D+'continuity-prep/adapter-input-v1.json'
    a=Adapter(str(R/adapter_path))
    descriptor=read(adapter_path)
    old={t['id']:t for t in a.portfolio['tests']}
    assert len(old)==33
    for spec in SPECS:
        spec['predecessor_test_ids']=[a.portfolio['tests'][i]['id'] for i in spec.pop('predecessor_test_indices')]
    assert {p for s in SPECS for p in s['predecessor_test_ids']}==set(old)
    assert len(SPECS)==38
    assert set(PASSES)==set(a.parents), (set(a.parents)-set(PASSES),set(PASSES)-set(a.parents))
    assert len({s['id'] for s in SPECS})==len(SPECS)

    role_paths={
        'selected_records':D+'root/selected-records-input-v1.json',
        'complete_coverage':D+'root/complete-receiver-coverage-v1.json',
        'residual_decisions':D+'root/root-residual-decisions-v1.json',
        'residual_handoff':D+'root/residual-handoff-v1.json',
        'local_debt_lifecycle':D+'root/local-debt-lifecycle-v1.json',
        'adjudication':D+'root/mathematical-adjudication-v1.md',
        'reviewed_mathematics':D+'root/reviewed-mathematics-freeze-v1.json',
    }
    root_manifest=None
    if root_inputs:
        root_manifest=read(root_inputs)
        assert root_manifest.get('root_adjudicated') is True and root_manifest.get('adjudicated_by')=='root'
        all_root_inputs=root_manifest['inputs']
        for item in all_root_inputs.values():verify_pin(item)
        name_map={'selected_records':'selected-records-input-v1','complete_coverage':'complete-receiver-coverage-v1','residual_decisions':'root-residual-decisions-v1','residual_handoff':'residual-handoff-v1','local_debt_lifecycle':'local-debt-lifecycle-v1','adjudication':'mathematical-adjudication-v1','reviewed_mathematics':'reviewed-mathematics-freeze-v1'}
        root_manifest['roles']={role:all_root_inputs[name] for role,name in name_map.items()}
        assert set(role_paths)<=root_manifest['roles'].keys()
        for role in role_paths:
            p=verify_pin(root_manifest['roles'][role])
            role_paths[role]=p['path']
    assert not final or root_manifest is not None, 'Final mode requires explicit root mathematical input pins'
    pending=[{'role':role,'path':path} for role,path in role_paths.items() if not (R/path).exists()]
    assert not final or not pending,pending
    record_path=role_paths['selected_records']
    if not (R/record_path).exists():
        record_path=D+'root/selected-records-draft-v1.json'
    selected=read(record_path)
    records=selected['records']
    assert len(records)==32,len(records)
    original_order=[r['id'] for r in read(D+'root/selected-records-draft-v1.json')['records']]
    assert [r['id'] for r in records]==original_order, 'Record ordering changed; use explicit revised specifications'
    assert not final or selected.get('root_adjudicated') is True
    selected_pin=pin(record_path)
    coverage_path=role_paths['complete_coverage']
    coverage=read(coverage_path) if (R/coverage_path).exists() else None
    rows=[] if coverage is None else coverage['rows']
    current_indices={(r['commitment_id'],r['facet_id']):i for i,r in enumerate(rows)}
    coverage_pin=pin(coverage_path) if rows else None
    assert not final or coverage.get('root_adjudicated') is True
    operative={pair for pair,entry in a.entries.items() if entry['operative_assignment_required']}
    assert not final or operative<=current_indices.keys()
    old_indices={t['id']:i for i,t in enumerate(a.portfolio['tests'])}

    # Canonical source/review authority pins are inputs; none are rewritten.
    evidence_paths=[
        D+'geometry/primary-seal-v1.json',
        D+'integral-history/primary-seal-v1.json',
        D+'analytic/complete-seal-v1.json',
        D+'root/prismatic/primary-seal-v1.json',
        D+'review-geometry/seal-v1.json',
        D+'review-analytic/seal-v1.json',
        D+'review-integral/review-seal-v1.json',
        D+'review-prismatic/seal-v1.json',
        D+'geometry/successor-tests-v1.json',
        D+'analytic/residual-handoff-v1.json',
        D+'review-analytic/successor-qualifications-v1.json',
        D+'review-geometry/independent-cm11-v1.json',
        D+'review-geometry/review.md',
        D+'review-integral/reconstruction-v1.md',
        D+'review-prismatic/fullmathreview.md',
        D+'review-analytic/binding-source-qualifications-v1.json',
        D+'review-analytic/fullreview-v1.md',
    ]
    if root_manifest:
        evidence_paths += [p['path'] for p in root_manifest['inputs'].values()]
        for p in root_manifest.get('additional_review_inputs',[]):
            evidence_paths.append(verify_pin(p)['path'])
    evidence_paths=list(dict.fromkeys(evidence_paths))
    pending_reviews=[p for p in evidence_paths[:8] if not (R/p).exists()]
    assert not final or not pending_reviews,pending_reviews
    evidence_pins=[pin(p) for p in evidence_paths if (R/p).exists()]
    inventory_pin=pin(D+'continuity-prep/generated/operative-inventory-v1.json')
    context_pin=a.inventory['context_occurrences']

    qualifier_path=D+'review-analytic/binding-source-qualifications-v1.json'
    qualifier_doc=read(qualifier_path)
    qualifier_pin=pin(qualifier_path)
    qualifiers={(q['commitment_id'],q['facet_id']):q for q in qualifier_doc['qualifications']}
    qualifier_indices={(q['commitment_id'],q['facet_id']):i for i,q in enumerate(qualifier_doc['qualifications'])}
    assert len(qualifiers)==165 and set(qualifiers)<=operative
    assert sum(q['retained_source_action_ordinal']==6 for q in qualifiers.values())==97
    assert sum(q['retained_source_action_ordinal']==39 for q in qualifiers.values())==68
    tests=[]
    for spec in SPECS:
        s=dict(spec)
        indices=s.pop('record_indices')
        assert indices and all(0<=i<len(records) for i in indices), (s['id'],indices)
        pairs={pair for i in indices for pair in pairs_of(records[i])}
        pairs|={ (b['commitment_id'],b['facet_id'])
                 for ident in s['predecessor_test_ids'] for b in old[ident]['existing_bindings'] }
        if s['id']=='original-weakstar-complex-sector-source-action6':
            pairs|={pair for pair,q in qualifiers.items() if q['retained_source_action_ordinal']==6}
        if s['id']=='original-entropy-production-energy-source-action39':
            pairs|={pair for pair,q in qualifiers.items() if q['retained_source_action_ordinal']==39}
        assert pairs<=operative, (s['id'],pairs-operative)
        bindings=[]
        for pair in sorted(pairs):
            cid,fid=pair
            entry=a.entries[pair]
            r=dict(commitment_id=cid,facet_id=fid,
                original_question_ref=a.parents[cid]['question_record'],
                inherited_binding_ref=entry['inherited_operative_record'],
                current_theory383_receiver_ref=ref(a.documents['latest_complete_coverage'],
                    '/rows/'+str(a.coverage_indices[pair])),
                all_context_refs=[a.contexts[i] for i in entry['context_indices']])
            if pair in qualifiers:
                r['additive_source_qualifications']=[ref(qualifier_pin,'/qualifications/'+str(qualifier_indices[pair]))]
                r['qualification_operation']='Append only; preserve original literal residual, family and completion test.'
            if coverage_pin:
                r['current_theory384_receiver_ref']=ref(coverage_pin,'/rows/'+str(current_indices[pair]))
            bindings.append(r)
        parents=sorted({c for c,f in pairs}|{c for i in indices for c in records[i]['parents']})
        tests.append(dict(**s,consumes_record_ids=[records[i]['id'] for i in indices],
            original_selected_clause_refs=[ref(selected_pin,'/records/'+str(i)) for i in indices],
            predecessor_tests=[ref(a.documents['latest_successor_test_portfolio'],
                '/tests/'+str(old_indices[t])) for t in s['predecessor_test_ids']],
            declared_parent_question_refs=[a.parents[c]['question_record'] for c in parents],
            contextual_parent_ids=parents,existing_bindings=bindings,
            hostile_controls=s['cheapest_falsifier'],
            watched_producer=s['missing_producer_and_reopening_trigger'],
            review_qualifications_override_unqualified_primary_or_draft_wording=True,
            completed_clauses_are_inputs=True,broader_parents_remain_open=True,
            status='advisory-next-attempt-not-executed',automatic_promotions=0))
    assert {r for t in tests for r in t['consumes_record_ids']}=={r['id'] for r in records}

    parent_owner={cid:lane for lane in LANES for cid in a.assignment(lane)['primary_parent_ids']}
    assert len(parent_owner)==63
    binding_owner={i:lane for lane in LANES for i in a.assignment(lane)['owned_incidence_indices']}
    action_owner={i:lane for lane in LANES for i in a.assignment(lane)['owned_source_action_indices']}
    assert len(binding_owner)==2298 and sorted(action_owner)==list(range(46))
    direct_tests={pair:[] for pair in operative}
    for t in tests:
        for b in t['existing_bindings']:
            direct_tests[b['commitment_id'],b['facet_id']].append(t['id'])
    binding_assignments=[]
    for i,entry in enumerate(a.inventory['incidences']):
        if not entry['operative_assignment_required']:
            continue
        pair=a.pair(entry)
        cid,fid=pair
        row=dict(commitment_id=cid,facet_id=fid,primary_lane=binding_owner[i],
            operative_incidence_index=i,full_literal_binding_ref=ref(inventory_pin,'/incidences/'+str(i)),
            exact_parent_question_ref=a.parents[cid]['question_record'],
            all_historical_context_indices=entry['context_indices'],
            current_residual_ref=ref(coverage_pin,'/rows/'+str(current_indices[pair])+'/current_residual') if coverage_pin else
                ref(a.documents['latest_complete_coverage'],'/rows/'+str(a.coverage_indices[pair])+'/current_residual'),
            current_residual_campaign=384 if coverage_pin else 383,
            direct_new_test_context=direct_tests[pair],
            every_literal_completion_test_and_residual_must_receive_a_substantive_pass=True,
            parent_or_family_context_does_not_count_as_binding_execution=True,
            postchange_revisit_required_when_any_watched_producer_or_guard_changes=True)
        if pair in qualifiers:
            row['additive_source_qualifications']=[ref(qualifier_pin,'/qualifications/'+str(qualifier_indices[pair]))]
            row['mandatory_additive_source_obligation']=qualifiers[pair]['mandatory_qualification']
            row['original_family_and_literal_residual_preserved']=True
        binding_assignments.append(row)
    parent_assignments=[]
    for cid,parent in a.parents.items():
        owned=[i for i,e in enumerate(a.inventory['incidences'])
               if e['commitment_id']==cid and e['operative_assignment_required']]
        parent_assignments.append(dict(commitment_id=cid,primary_lane=parent_owner[cid],
            original_question_ref=parent['question_record'],
            concrete_changed_input_pass=PASSES[cid],
            complete_operative_incidence_indices=owned,
            all_source_action_ordinals=[i for i,x in enumerate(a.actions) if x['commitment_id']==cid],
            proposed_test_context=[t['id'] for t in tests if cid in t['contextual_parent_ids']],
            context_is_not_a_binding_application=True,
            every_operative_binding_requires_substantive_receiver_pass=True,
            no_contextual_test_drops_the_literal_question=True))
    actions=[dict(inventory_ordinal=i,commitment_id=x['commitment_id'],primary_lane=action_owner[i],
        original_action_ref=x['full_action_ref'],
        concrete_changed_parent_pass_ref='/parent_assignments/'+str(next(j for j,p in enumerate(parent_assignments) if p['commitment_id']==x['commitment_id'])),
        proposed_test_context=[t['id'] for t in tests if x['commitment_id'] in t['contextual_parent_ids']],
        source_hypotheses_and_exact_literal_action_remain_mandatory=True,
        required_work='Read the literal mechanism against the new receiver, freeze its hypothesis checklist before a changed executable attempt, and return source-specific residual/falsifier. A title, catalogue hit or unchanged replay is insufficient.',
        complete_source_action_manifest=a.inventory['literal_source_actions']) for i,x in enumerate(a.actions)]
    done=[dict(operative_incidence_index=i,commitment_id=e['commitment_id'],facet_id=e['facet_id'],
        input_ref=ref(inventory_pin,'/incidences/'+str(i)),
        consume_as_input=True,replay_only_on_changed_dependency_schema_failure_or_new_proof_need=True)
        for i,e in enumerate(a.inventory['incidences']) if e['completed_local_input_only']]
    assert len(done)==86
    assert len(binding_assignments)==2298
    assert len({r['facet_id'] for r in binding_assignments})==557
    assert sum(len(p['complete_operative_incidence_indices']) for p in parent_assignments)==2298
    assert len(a.contexts)==5307

    suffix='v1' if final else 'draft-v1'
    assignment=dict(schema='Theory384SuccessorWholeViewAssignment-v1',
        additive_analytic_source_qualifications=qualifier_pin,
        additive_qualification_rule='Exactly165 source qualifications are appended by binding identity; none replaces its original family, literal residual or historical completion test.',
        authority='Advisory complete addressing and substantive experiment sequencing; no executed receiver pass.',
        complete_assignment_bundle=descriptor['bundle'],inventory=inventory_pin,
        complete_current_receiver_coverage=coverage_pin,
        parent_assignments=parent_assignments,operative_binding_assignments=binding_assignments,
        source_action_assignments=actions,
        completed_whole_inputs=dict(count=86,
            inherited_lifecycle=a.documents['local_debt_lifecycle'],
            current_lifecycle=pin(role_paths['local_debt_lifecycle']) if (R/role_paths['local_debt_lifecycle']).exists() else None,
            assignments=done,replay_required=False),
        all5307_historical_contexts=context_pin,
        reference_documents=a.documents,
        assignment_rule='All 63 parents,557 facets,2298 operative bindings,46 literal actions and5307 historical contexts are mandatory. The frontier tests sequence work and each parent also receives its explicit changed-input pass. Every binding requires a receiver-local response to its literal question and newest residual; parent contexts and generated companion receipts are not independent experiments. All 86 whole completions are consumed as inputs. New producer/guard changes trigger later passes.',
        automatic_promotions=0)
    assignment_pin=dump('whole-view-assignment-'+suffix+'.json',assignment,final)
    current_inputs=[pin(path) for role,path in role_paths.items() if (R/path).exists()]
    if not any(p['path']==record_path for p in current_inputs):current_inputs.append(selected_pin)
    current_inputs+=evidence_pins
    if root_inputs: current_inputs.append(pin(root_inputs))
    out=dict(schema='Theory384AdvisorySuccessorTests-v1',proposed_campaign='Theory385',
        authority='Complete successor sequencing advice. Root adopts final reviewed qualifications; no future execution or promotion is claimed.',
        inputs=current_inputs,pending_root_inputs=pending,pending_review_inputs=pending_reviews,
        complete_shared_scope=a.documents['opening_scope'],complete_assignment_bundle=descriptor['bundle'],
        reference_documents=a.documents,
        whole_view_assignments=assignment_pin,opening_inventory_counts=a.counts(),
        counts=dict(a.counts(),new_completed_scoped_clauses=32,new_root_successor_tests=38,newest_root_successor_tests=38,successor_execution_claimed=False),
        current_handoff_counts=dict(new_completed_scoped_clauses=32,successor_tests=38),
        additive_analytic_source_qualifications=qualifier_pin,
        source_qualification_counts=dict(weak_star=97,entropy_energy=68,total=165),
        complete_frontier_required=dict(parents=63,facets=557,bindings=2298,literal_source_actions=46,
            historical_contexts=5307,completed_whole_inputs=86,new_scoped_clause_inputs=len(records)),
        tests=tests,new_parent_ids=[],new_facet_ids=[],whole_binding_closures=0,
        sequencing_is_not_scope_reduction=True,all_other_literal_obligations_remain_mandatory=True,
        no_unbounded_absence_claim_from_failed_bounded_test=True,
        root_input_roles={role:pin(path) for role,path in role_paths.items() if (R/path).exists()},
        recurring_lane_requirements=dict(
            blind='Fresh source-free four-standing-client sentinel before expected conclusions, selected candidates or corpus suggestions are disclosed. Freeze all bounded no-change/trigger receipts.',
            corpus='Fresh exact-source/adapter readers and an orthogonal-surprise or historical-reopening role; mirror read-only. All46 literal actions plus actual new mechanisms are checked on their precise receivers, and implementation effort remains protected.',
            search='Question→proposal→probe→feedback frozen before constructor choice; current backend and reviewed portable contracts. Native executable, checked service and written result stay distinct; update and literally test the manual/configuration when interfaces change.',
            trajectory='Canonical version-pinned independent mathematical families, useful partials and hostile rejections; temporal and whole-lineage holdouts, leakage audit, effective sample size, equal-checker-budget symbolic comparisons. Learned proposals never prove, promote or mutate. No return/RL training without an explicit readiness gate.',
            review='Fresh independent receiver-local mathematics, exact source checks and public runtime/guard review; selective formal proof only for a stable reusable kernel. Root alone admits and complete continuity/closure checks must pass.'),
        protected_effort=dict(minimum_fraction='1/4',actual_implementation_required=True,
            proposed_substantive_effort_units=58,proposed_paper_implementation_units=18.5,
            proposed_fraction='37/116',unit='Predeclared estimated substantive research/implementation unit; concurrent agents counted separately.',
            allocation=[
                dict(role='geometry',substantive=12,protected_implementation=5),
                dict(role='integral-history',substantive=11,protected_implementation=5),
                dict(role='analytic',substantive=11,protected_implementation=5),
                dict(role='root-mathematical-integration-and-prismatic',substantive=6,protected_implementation=2),
                dict(role='fresh-independent-mathematical-reviews',substantive=12,protected_implementation=1.5),
                dict(role='verifier-constrained-trajectory-and-runtime',substantive=3,protected_implementation=0),
                dict(role='fresh-blind-benchmark-halo',substantive=0.5,protected_implementation=0),
                dict(role='complete-successor-and-five-campaign-synthesis',substantive=2.5,protected_implementation=0)],
            candidate_portfolio=[t['id'] for t in tests if t['protected_implementation_candidate']],
            accounting='Implement actual changed source-to-receiver constructors/checkers or pursue their precise missing operands. Reading, contracts, planning, record assembly and unchanged replay have zero protected credit. Reconcile actual effort and expand protected implementation if additional substantive work lowers the ratio.',
            native_composition_credit='Only installed typed ports with actual changed valid and hostile composition tests. Separately callable checked instances and written results retain distinct authority.',
            administrative_preparation_credit=0),
        priority_order=[
            'Fresh blind four-client sentinel and frozen prospective questions before conditioned source disclosure.',
            'Consume all32 reviewed clauses and86 whole completions as inputs. Begin actual K3 perfect-complex/Clifford/deformation operands, new CM11 blocks, physical control gaps, full boundary image and changed analytic constructors.',
            'Run all2298 literal binding passes and46 source actions with full context, fresh receiver probes and all165 additive analytic qualifications; execute all63 changed parent passes without treating parent contexts as binding applications.',
            'After changed producers revisit every affected facet, especially initialized analytic histories, solid/topological CM comparison and source perfect-complex deformation maps.',
            'Fresh reviews, exact public runtime, trajectory evaluation, literal manual and complete continuity/closure; preserve every unresolved operand in Theory386 and complete the five-campaign chain audit. Do not open a sixth campaign.'
        ],
        automatic_promotions=0)
    portfolio_pin=dump('next-tests-'+suffix+'.json',out,final)
    validation=dict(schema='Theory384SuccessorValidation-v1',
        status='PASS' if final else 'DRAFT-PASS-WITH-PENDING-ROOT-PINS',tests=len(tests),
        all_current_root_clauses_consumed=True,current_record_count=len(records),
        all33_inherited_tests_have_successors=True,
        exact_existing_binding_refs=sum(len(t['existing_bindings']) for t in tests),
        full_parent_assignments=63,concrete_changed_parent_passes=len(PASSES),
        full_operative_binding_assignments=2298,unique_facets=557,literal_source_actions=46,
        historical_contexts=5307,completed_whole_inputs=86,new_parent_or_facet_ids=0,
        full_frontier_carried_by_pin=True,pending_root_inputs=pending,pending_review_inputs=pending_reviews,
        no_scope_file_copied=True,protected_fraction='18.5/58 = 37/116 >= 1/4',additive_analytic_qualifications=165,
        mathematical_execution_claimed=False,root_adjudicated=False,automatic_promotions=0,
        portfolio=portfolio_pin,assignment=assignment_pin)
    dump('validation-'+suffix+'.json',validation,final)
    print(json.dumps(validation,sort_keys=True))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--final',action='store_true')
    parser.add_argument('--root-inputs')
    args=parser.parse_args()
    build(args.final,args.root_inputs)
