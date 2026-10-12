"""Build a complete advisory Theory387 handoff without executing or opening it."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import argparse
import gzip
import json
import sys

R = Path(__file__).resolve().parents[3]
O = Path(__file__).resolve().parent
D = 'campaign-code/theory386/'
sys.path.insert(0, str(R/(D+'continuity-prep')))
from read_inventory_v1 import Adapter, LANES
from specs_v1 import SPECS
from source_passes_v1 import PASSES, OTHER_PARENT_PASSES

def read(path):
    b = (R/path).read_bytes()
    return json.loads(gzip.decompress(b) if str(path).endswith('.gz') else b)

def pin(path):
    path = str(path)
    b = (R/path).read_bytes()
    return dict(path=path, bytes=len(b), sha256=sha256(b).hexdigest())

def ref(manifest, pointer):
    return dict(manifest=manifest, json_pointer=pointer, full_record_preserved=True)

def dump(name, obj):
    b = (json.dumps(obj, sort_keys=True, ensure_ascii=False,
                    separators=(',', ':'), allow_nan=False)+'\n').encode()
    assert len(b)<100_000_000
    p = O/name
    if (O/'seal-v1.json').exists():
        assert p.exists() and p.read_bytes()==b, ('Frozen advisory artifact changed; use a versioned amendment',name)
    p.write_bytes(b)
    return pin(p.relative_to(R))

def main(root_inputs=None):
    desc_path = D+'continuity-prep/adapter-input-v2.json'
    a = Adapter(R/desc_path)
    desc = read(desc_path)
    invpin = a.bundle['inventory']
    opening_operative = {pair for pair,r in a.entries.items() if r['operative_assignment_required']}
    completion_path = D+'root/local-normalization-completion-v1.json'
    completion = read(completion_path)
    assert completion['root_adjudicated'] and not completion['full_parent_closed']
    newly_done = {(x['commitment_id'],x['facet_id']) for x in completion['completed_bindings']}
    assert len(newly_done)==8 and newly_done<=opening_operative
    assert {f for _,f in newly_done}=={'370-frontier-certified-Gamma-normalization-DAG'}
    operative = opening_operative-newly_done
    assert len(operative)==2290 and len({f for _,f in operative})==556

    roles = dict(selected_records=D+'root/selected-records-input-v3.json',
        complete_coverage=D+'root/complete-receiver-coverage-v1.json',
        residual_decisions=D+'root/root-residual-decisions-v1.json',
        residual_handoff=D+'root/residual-handoff-v1.json',
        reviewed_mathematics=D+'root/reviewed-mathematics-freeze-v3.json',
        local_debt_lifecycle=D+'root/local-debt-lifecycle-v1.json',
        record_assembly=D+'root/record-assembly-input-v1.json',
        root_mathematical_adjudication=D+'root/mathematical-adjudication-v1.md')
    if root_inputs:
        for key,p in read(root_inputs).get('inputs',{}).items():
            if key in roles:
                assert pin(p['path'])=={k:p[k] for k in ('path','bytes','sha256')}
                roles[key]=p['path']
    missing=[p for p in roles.values() if not(R/p).exists()]
    selected_path = roles['selected_records'] if (R/roles['selected_records']).exists() else D+'root/selected-records-draft-v1.json'
    selected_pin = pin(selected_path)
    records = read(selected_path)['records']
    assert len(records)==48
    assert records[0]['id']=='t386-geometry-cm11-A2-42-integral'
    assert records[-1]['id']=='t386-CM11-integral-signed-curve-polarization-retraction'
    coverage_path = roles['complete_coverage'] if (R/roles['complete_coverage']).exists() else D+'continuity-integration/normalized-binding-coverage-draft-v1.json.gz'
    coverage_pin = pin(coverage_path)
    coverage_doc = read(coverage_path)
    coverage_rows = coverage_doc['rows']
    coverage_indices={(r['commitment_id'],r['facet_id']):i for i,r in enumerate(coverage_rows)}
    assert len(coverage_indices)==2298 and opening_operative<=coverage_indices.keys()

    reviews={}
    review_pins=[]
    for lane in ['geometry','integral','analytic','prismatic']:
        path=D+'review-'+lane+'/review-v1.json'
        p=pin(path); review_pins.append(p)
        for i,r in enumerate(read(path)['records']):
            rid=r.get('id',r.get('record_id'))
            reviews[rid]=(r,ref(p,'/records/'+str(i)))
    assert set(reviews)=={r['id'] for r in records}
    seals=[pin(D+p) for p in ['review-geometry/seal-v1.json',
        'review-integral/review-seal-v1.json','review-analytic/seal-v1.json',
        'review-prismatic/seal-v1.json']]
    qualifier_pin=pin(D+'review-analytic/binding-source-qualifications-v1.json')
    qualifiers=read(qualifier_pin['path'])['qualifications']
    qmap={(r['commitment_id'],r['facet_id']):(i,r) for i,r in enumerate(qualifiers)}
    assert len(qmap)==165 and set(qmap)<=operative
    assert Counter(q['retained_source_action_ordinal'] for q in qualifiers)=={6:97,39:68}
    override_pin=pin(D+'review-geometry/root-coverage-overrides-v1.json')
    overrides=read(override_pin['path'])['rows']
    special_pin=pin(D+'review-analytic/special-facet-qualifications-v1.json')
    adjunct_pin=pin(D+'root/separately-scoped-source-adjuncts-v1.json')
    adjuncts=read(adjunct_pin['path'])['rows']
    adjunct_by_action={r['inventory_ordinal']:(i,r) for i,r in enumerate(adjuncts)}
    assert set(adjunct_by_action)=={13,16,20,22,34}
    postchange_pin=pin(D+'root/postchange-peer-applications-v1.json')
    postchange_rows=read(postchange_pin['path'])['rows']
    parent_owner={cid:lane for lane in LANES for cid in a.assignment(lane)['primary_parent_ids']}
    binding_owner={i:lane for lane in LANES for i in a.assignment(lane)['owned_incidence_indices']}
    action_owner={i:lane for lane in LANES for i in a.assignment(lane)['owned_source_action_indices']}

    tests=[]
    for raw in SPECS:
        s=dict(raw)
        ris=s.pop('record_indices'); pis=s.pop('predecessor_test_indices')
        oldpairs={(b['commitment_id'],b['facet_id']) for i in pis for b in a.portfolio['tests'][i]['existing_bindings']}
        pairs=oldpairs & operative
        for pair,(_,q) in qmap.items():
            if q['retained_source_action_ordinal'] in s['source_action_ordinals']:
                pairs.add(pair)
        watched=s.pop('direct_facet_watches')
        pairs|={pair for pair in operative if pair[1] in watched}
        parents={c for c,_ in pairs}
        parents|={c for i in ris for c in records[i].get('parents',[])}
        parents|={a.actions[i]['commitment_id'] for i in s['source_action_ordinals']}
        assert parents<=set(a.parents)
        bindings=[]
        for pair in sorted(pairs):
            cid,fid=pair; e=a.entries[pair]
            b=dict(commitment_id=cid,facet_id=fid,
                original_question_ref=a.parents[cid]['question_record'],
                inherited_binding_ref=e['inherited_operative_record'],
                current_theory385_receiver_ref=ref(a.documents['latest_complete_coverage'],'/rows/'+str(a.coverage_indices[pair])),
                current_theory386_receiver_ref=ref(coverage_pin,'/rows/'+str(coverage_indices[pair])),
                current_theory386_coverage_authority='root-adjudicated' if coverage_doc.get('root_adjudicated') else 'advisory coverage; current independent review and later root admission control',
                all_historical_context_indices=e['context_indices'])
            if pair in qmap:
                b['additive_source_qualifications']=[ref(qualifier_pin,'/qualifications/'+str(qmap[pair][0]))]
            if fid=='t361-source-stein-flat-test': b['special_facet_qualification']=special_pin
            bindings.append(b)
        reviewed_inputs=[]
        for i in ris:
            r,rref=reviews[records[i]['id']]
            reviewed_inputs.append(dict(record_id=records[i]['id'],independent_review=rref,
                reviewed_statement=r['reviewed_statement'],
                retained_residual=r['retained_residual'],
                reviewed_current_guards=r['reviewed_current_guards'],
                qualification=r['qualification'],authority='independent advisory review; root alone admits'))
        tests.append(dict(**s,consumes_record_ids=[records[i]['id'] for i in ris],
            original_selected_clause_refs=[ref(selected_pin,'/records/'+str(i)) for i in ris],
            current_independent_reviewed_inputs=reviewed_inputs,
            predecessor_test_ids=[a.portfolio['tests'][i]['id'] for i in pis],
            carries_inherited_test_ids=[a.portfolio['tests'][i]['id'] for i in pis],
            predecessor_tests=[ref(a.documents['latest_successor_test_portfolio'],'/tests/'+str(i)) for i in pis],
            declared_parent_question_refs=[a.parents[c]['question_record'] for c in sorted(parents)],
            contextual_parent_ids=sorted(parents),existing_bindings=bindings,
            consumed_newly_completed_binding_pairs=[list(pair) for pair in sorted(oldpairs & newly_done)],
            consumed_completed_bindings_are_not_pending=True,
            completed_binding_use_rule='The exact Gamma-DAG existential completion is an input; native lowering, original-law/core and geometric questions are separate retained bindings. Never fabricate a residual on the completed test.',
            direct_additive_facet_watches=[f for f in watched if f in {x[1] for x in operative}],
            completed_facet_input_watches=[f for f in watched if f in {x[1] for x in newly_done}],
            hostile_controls=s['cheapest_falsifier'],watched_producer=s['missing_producer_and_reopening_trigger'],
            completed_clauses_are_inputs=True,broader_parents_remain_open=True,
            original_source_hypotheses_and_all_historical_guards_retained=True,
            separately_scoped_source_adjunct_inputs=[ref(adjunct_pin,'/rows/'+str(adjunct_by_action[i][0]))
                for i in s['source_action_ordinals'] if i in adjunct_by_action],
            source_adjuncts_preserve_their_own_parent_proof_and_residual=True,
            consumed_record_does_not_identify_different_receivers=True,
            review_qualifications_override_unqualified_primary_or_draft_wording=True,
            status='advisory-next-attempt-not-executed',automatic_promotions=0))
    assert len(tests)==54
    assert {r for t in tests for r in t['consumes_record_ids']}=={r['id'] for r in records}
    assert {p for t in tests for p in t['predecessor_test_ids']}=={t['id'] for t in a.portfolio['tests']}
    explicit_parent_context={
        't356-true-recorder':['initialized-history-conditional-law-and-fourth-route','fold-history-inverse-and-poly-higher-relation-bridge'],
        't356-source-affine-preimage':['ruled-chart-jet-metric-and-original-law-variance','spacetime-original-prescribed-force-and-seam-gluing'],
        'semigroup-difference-regularity':['original-psi-numerical-doeblin-and-core-transport','cir-zero-parameter-interfaces-and-conditioned-height'],
        'compiler-general-five-fillers':['weight12-new-block-and-weight11-ambient-comparison'],
        'recorder-native-chain-forcing-observer':['spacetime-original-prescribed-force-and-seam-gluing','original-object-metric-gamma-normalizer-crossline-square'],
        'affine-pochhammer-full-period-producer':['affine-log-local-model-full-period-columns','signed-power-natural-extensions-and-original-attaching-map']}
    for cid,tids in explicit_parent_context.items():
        assert cid in a.parents
        for tid in tids:
            t=next(t for t in tests if t['id']==tid)
            if cid not in t['contextual_parent_ids']:
                t['contextual_parent_ids'].append(cid)
                t['contextual_parent_ids'].sort()
                t['declared_parent_question_refs'].append(a.parents[cid]['question_record'])
            t.setdefault('explicit_parent_context_is_not_automatic_binding_execution',[]).append(cid)

    actions=[]
    action_parents={x['commitment_id'] for x in a.actions}
    assert action_parents|set(OTHER_PARENT_PASSES)==set(a.parents)
    assert not action_parents & set(OTHER_PARENT_PASSES)
    for i,x in enumerate(a.actions):
        literal=x['literal_action']['full_root_retained_source_action']['action']
        guard,attempt,producer=PASSES[i]
        contexts=[t['id'] for t in tests if i in t['source_action_ordinals']]
        assert contexts
        actions.append(dict(inventory_ordinal=i,commitment_id=x['commitment_id'],
            primary_lane=action_owner[i],original_action_ref=x['full_action_ref'],
            literal_source_action_preserved=ref(a.inventory['literal_source_actions'],'/source_actions/'+str(i)),
            current_source_specific_guard=guard,concrete_changed_source_pass=attempt,
            precise_missing_producer=dict(registered_commitment_id=x['commitment_id'],exact_required_input=producer,
                producer_status='pending-to-construct-or-test-in-successor'),
            original_literal_falsifier=literal.get('falsifier',literal.get('falsifier_next_actual_test')),
            original_literal_next_action=literal.get('next_action',literal.get('action')),
            proposed_test_context=contexts,success_requires_direct_literal_source_application=True,
            adjacent_family_or_parent_context_is_not_execution=True,
            a_failed_attempt_must_pursue_this_producer_or_another_implementation_while_retaining_debt=True,
            source_hypotheses_and_exact_literal_action_remain_mandatory=True,
            status='pending-prospective-literal-source-pass',automatic_promotions=0))
        if i in adjunct_by_action:
            ai,ar=adjunct_by_action[i]
            assert ar['literal_parent']==x['commitment_id'] and not ar['whole_action_closed']
            actions[-1].update(current_separately_scoped_source_adjunct=ref(adjunct_pin,'/rows/'+str(ai)),
                current_adjunct_statement=ar['statement'],current_adjunct_qualification=ar['qualification'],
                current_source_specific_remaining_operand=ar['remaining_operand'],
                adjunct_does_not_enlarge_carrier_record_theorem=True,
                source_action_closed=False)
    parents=[]
    for cid,p in a.parents.items():
        ais=[i for i,x in enumerate(a.actions) if x['commitment_id']==cid]
        changed='\n'.join(PASSES[i][1] for i in ais) if ais else OTHER_PARENT_PASSES[cid]
        parents.append(dict(commitment_id=cid,primary_lane=parent_owner[cid],
            original_question_ref=p['question_record'],concrete_changed_input_pass=changed,
            complete_operative_incidence_indices=[i for i,e in enumerate(a.inventory['incidences']) if e['commitment_id']==cid and a.pair(e) in operative],
            all_source_action_ordinals=ais,
            proposed_test_context=[t['id'] for t in tests if cid in t['contextual_parent_ids']],
            context_is_not_a_binding_application=True,every_operative_binding_requires_substantive_receiver_pass=True,
            no_contextual_test_drops_the_literal_question=True,
            parent_completion_requires_original_question_not_only_local_pass=True))
    assert all(p['proposed_test_context'] for p in parents)
    pi={r['commitment_id']:i for i,r in enumerate(parents)}
    direct={pair:[] for pair in operative}
    for t in tests:
        for b in t['existing_bindings']: direct[a.pair(b)].append(t['id'])
    bindings=[];done=[]
    for i,e in enumerate(a.inventory['incidences']):
        pair=a.pair(e);cid,fid=pair
        if e['completed_local_input_only'] or pair in newly_done:
            done.append(dict(operative_incidence_index=i,commitment_id=cid,facet_id=fid,
                input_ref=ref(invpin,'/incidences/'+str(i)),consume_as_input=True,
                completed_in_theory386=pair in newly_done,
                completion_adjudication=pin(completion_path) if pair in newly_done else a.documents['local_debt_lifecycle'],
                replay_required=False,replay_only_on_changed_dependency_schema_failure_or_new_proof_need=True))
            continue
        assert pair in operative
        row=dict(commitment_id=cid,facet_id=fid,primary_lane=binding_owner[i],
            operative_incidence_index=i,full_literal_binding_ref=ref(invpin,'/incidences/'+str(i)),
            exact_parent_question_ref=a.parents[cid]['question_record'],
            all_historical_context_indices=e['context_indices'],
            current_receiver_review_ref=ref(coverage_pin,'/rows/'+str(coverage_indices[pair])),
            current_residual_ref=ref(coverage_pin,'/rows/'+str(coverage_indices[pair])+'/current_residual'),
            current_residual_campaign=386,
            current_residual_authority='root-adjudicated' if coverage_doc.get('root_adjudicated') else 'advisory; root admission and independent qualifications are mandatory',
            direct_new_test_context=direct[pair],
            parent_new_test_context=parents[pi[cid]]['proposed_test_context'],
            parent_construction_pass_pointer='/parent_assignments/'+str(pi[cid]),
            required_receiver_pass=dict(literal_operand_ref=ref(invpin,'/incidences/'+str(i)),
                new_input_choice_context=direct[pair] or parents[pi[cid]]['proposed_test_context'],
                new_input_context_scope='literal-binding' if direct[pair] else 'parent-context-requires-literal-binding-specialization',
                instruction='Resolve the original literal operand, all historical contexts and latest root residual before selecting a changed producer. Execute its exact guarded application or a prospective search/probe pursuing its registered missing producer. Neither parent context nor a generated row is execution; use completed clauses as inputs.'),
            every_literal_completion_test_and_residual_must_receive_a_substantive_pass=True,
            parent_or_family_context_does_not_count_as_binding_execution=True,
            postchange_revisit_required_when_any_watched_producer_or_guard_changes=True)
        if pair in qmap:
            qi,q=qmap[pair]
            row.update(additive_source_qualifications=[ref(qualifier_pin,'/qualifications/'+str(qi))],
                mandatory_additive_source_obligation=q['mandatory_qualification'],
                current_reviewed_source_scope=q['reviewed_source_scope'],
                original_family_and_literal_residual_preserved=True)
        oi=[j for j,q in enumerate(overrides) if q['facet_id']==fid]
        if oi: row['additive_geometry_review_qualifications']=[ref(override_pin,'/rows/'+str(j)) for j in oi]
        peer_indices=[j for j,p in enumerate(postchange_rows) if p['facet_id']==fid]
        if peer_indices:
            row['root_postchange_receiver_applications']=[ref(postchange_pin,'/rows/'+str(j)) for j in peer_indices]
            row['root_postchange_original_receiver_guards_remain_mandatory']=True
        if fid=='t361-source-stein-flat-test': row['special_facet_qualification']=special_pin
        bindings.append(row)
    assert len(bindings)==2290 and len(done)==94 and len(parents)==63 and len(a.contexts)==5307
    assert sum(len(p['complete_operative_incidence_indices']) for p in parents)==2290
    facets=[dict(facet_id=fid,binding_assignment_indices=[i for i,b in enumerate(bindings) if b['facet_id']==fid],
        every_binding_requires_individual_literal_application=True,shared_mathematical_family_counts_once=True)
        for fid in sorted({f for _,f in operative})]
    assert len(facets)==556
    role_pins={k:pin(p) for k,p in roles.items() if(R/p).exists()}
    if 'local_debt_lifecycle' in role_pins:
        final_done={a.pair(r) for r in read(role_pins['local_debt_lifecycle']['path'])['completed_bindings']}
        assert final_done=={a.pair(r) for r in done}
    whole=dict(schema='Theory386SuccessorWholeViewAssignment-v1',
        authority='Advisory future assignments only; exact local completion is already root-adjudicated. No Theory387 execution.',
        complete_assignment_bundle=desc['bundle'],inventory=invpin,reference_documents=a.documents,
        complete_current_receiver_coverage=coverage_pin,root_authority_inputs_pending=missing,
        parent_assignments=parents,operative_binding_assignments=bindings,facet_assignments=facets,
        source_action_assignments=actions,
        completed_whole_inputs=dict(count=94,inherited_count=86,newly_completed_count=8,
            inherited_lifecycle=a.documents['local_debt_lifecycle'],
            current_lifecycle=role_pins.get('local_debt_lifecycle'),new_completion=pin(completion_path),
            assignments=done,replay_required=False),
        all5307_historical_contexts=a.inventory['context_occurrences'],
        additive_analytic_source_qualifications=qualifier_pin,
        additive_geometry_review_qualifications=override_pin,special_stein_facet_qualification=special_pin,
        independent_review_inputs=review_pins,
        separately_scoped_source_adjuncts=adjunct_pin,root_postchange_peer_applications=postchange_pin,
        additive_qualification_rule='Keep all165 analytic source obligations, every original family residual and the current corrected guards. Eight exactly completed Gamma-DAG bindings are inputs, not pending. New broader questions remain on their existing live bindings.',
        assignment_rule='All63 parents,556 operative facets,2290 operative bindings,46 literal actions and5307 historical contexts remain mandatory.54 tests sequence this complete scope.94 completed whole bindings and48 current scoped clauses are inputs. Every changed producer triggers a later actual receiver pass; generated assignments are not experiments.',
        automatic_promotions=0,root_adjudicated=False)
    whole_pin=dump('whole-view-assignment-v1.json',whole)
    baseline_pin=pin('theory386-baseline.json'); baseline=read(baseline_pin['path'])
    evidence_paths=[D+'root/mathematical-scope-v1.md',D+'execution-scope-v1.json',
        D+'root/retraction-transport/proof-v1.md',D+'root/retraction-transport/formal-receipt-v1.json',
        D+'review-prismatic/surprise-proof-v1.md',D+'review-prismatic/surprise-feedback-v1.json',
        D+'review-integral/chart-domain-correction-v1.md',
        D+'review-analytic/normalization-repair-v1.json',
        D+'root/reviewed-record-receiver-qualifications-v1.json',
        D+'root/checked-service-receiver-qualifications-v1.json']
    evidence_paths += [adjunct_pin['path'],postchange_pin['path'],D+'root/source-association-completion-v1.json',
        D+'root/coverage-field-precedence-v1.json']
    inputs=[pin(p) for p in evidence_paths]+review_pins+seals+[selected_pin,coverage_pin,pin(completion_path),baseline_pin,pin(desc_path)]
    inputs+=list(role_pins.values())
    if root_inputs: inputs.append(pin(root_inputs))
    counts=dict(parents=63,operative_facets=556,operative_bindings=2290,literal_source_actions=46,
        historical_contexts=5307,completed_whole_inputs=94,new_completed_scoped_clauses=48,
        new_root_successor_tests=54,newest_root_successor_tests=54,successor_execution_claimed=False)
    portfolio=dict(schema='Theory386AdvisorySuccessorTests-v1',proposed_campaign='Theory387',
        authority='Complete future handoff after the authorized Theory386 campaign. Root adoption sequences research; it does not execute Theory387 or automatically admit mathematics.',
        inputs=inputs,pending_root_inputs=missing,pending_review_inputs=[],
        handoff_baseline=dict(theory386_opening_baseline=baseline_pin,repository_commit=baseline['repository_commit'],
            written_atlas_at_opening=baseline['written_atlas'],written_grammar_at_opening=baseline['written_grammar'],
            exact_executed_theory386_scope=pin(D+'execution-scope-v1.json'),
            future_opening_requirement='A separately authorized Theory387 must pin the actual committed closure, current atlas/grammar/search/source digests and fresh blind packet. This handoff creates no new baseline.'),
        complete_shared_scope=a.documents['opening_scope'],complete_assignment_bundle=desc['bundle'],
        reference_documents=a.documents,whole_view_assignments=whole_pin,opening_inventory_counts=a.counts(),
        counts=counts,current_handoff_counts=dict(new_completed_scoped_clauses=48,successor_tests=54),
        complete_frontier_required=dict(parents=63,facets=556,bindings=2290,literal_source_actions=46,
            historical_contexts=5307,completed_whole_inputs=94,new_scoped_clause_inputs=48),
        theory386_executed_counts=dict(parents=63,facets=557,bindings=2298,literal_source_actions=46,
            historical_contexts=5307,old_completed_whole_inputs=86),
        tests=tests,new_parent_ids=[],new_facet_ids=[],whole_binding_closures=8,
        exact_whole_binding_completion=pin(completion_path),new_full_parent_closures=0,
        additive_analytic_source_qualifications=qualifier_pin,
        source_qualification_counts=dict(weak_star=97,entropy_energy=68,total=165),
        additive_geometry_review_qualifications=override_pin,special_stein_facet_qualification=special_pin,
        sequencing_is_not_scope_reduction=True,all_other_literal_obligations_remain_mandatory=True,
        no_unbounded_absence_claim_from_failed_bounded_test=True,
        independently_scoped_source_adjunct_rule='Each exact source action retains its own original parent, mechanism, hypotheses, proof and residual. Shared test context is not a proof inference across receivers; global literal ordinals remain those of the conserved inventory.',
        separately_scoped_source_adjuncts=adjunct_pin,source_adjunct_action_ordinals=[13,16,20,22,34],
        root_postchange_peer_applications=postchange_pin,
        root_input_roles=role_pins,
        recurring_lane_requirements=dict(
            blind='Fresh source-free sentinel for all four standing clients before expected conclusions or literature suggestions; freeze compact no-change receipts and typed deep-attack triggers.',
            corpus='Fresh exact-source and atlas-adapter readers, plus an orthogonal-surprise/historical-reopening role after blind freeze. Mirrors are read-only. Every46 literal action needs its own actual changed mechanism application or prospective missing-producer attempt.',
            search='Freeze question, proposal, probe and feedback before constructor choice; query both source-to-receiver and receiver-to-source directions. Preserve current receiver qualifications and native/checked/written authority. Test changed manuals against actual current backend.',
            trajectory='Deduplicate companion receipts by mathematical family; evaluate temporal and whole-lineage holdouts, leakage, effective sample size, hostile abstention, useful partials and equal-checker symbolic baselines. No RL/return training without a local readiness gate.',
            review='Fresh skeptical receiver-local reconstruction, exact source and public-runtime guards; root alone admits. Run official full commitment coverage/closure checks; selective Lean supports reusable kernels and honest authority boundaries.'),
        protected_effort=dict(minimum_fraction='1/4',actual_implementation_required=True,
            proposed_substantive_effort_units=72,proposed_paper_implementation_units=26,proposed_fraction='13/36',
            unit='Estimated predeclared substantive work units; count concurrent agent effort separately, shared work once.',
            allocation=[dict(lane='integral-history',substantive=14,implementation=6),
                dict(lane='geometry',substantive=17,implementation=7),
                dict(lane='analytic',substantive=14,implementation=6),
                dict(lane='root-prismatic-and-adjudication',substantive=9,implementation=4),
                dict(lane='fresh-independent-reviews',substantive=11,implementation=3),
                dict(lane='trajectory-runtime-halo-synthesis',substantive=7,implementation=0)],
            candidate_portfolio=[t['id'] for t in tests if t['protected_implementation_candidate']],
            source_receiver_portfolio=[dict(test_id=t['id'],source_action_ordinals=t['source_action_ordinals'],
                live_receiver_binding_count=len(t['existing_bindings']),required_producer=t['missing_producer_and_reopening_trigger'])
                for t in tests if t['protected_implementation_candidate']],
            accounting='Only actual changed source-to-live-receiver constructor/checker implementation attempts count. Reading, written contracts, index growth, planning, unchanged replay and administration receive zero protected credit. A blocked mechanism requires pursuing its precise missing producer or another eligible implementation while preserving its debt. Reconcile all actual substantive effort and increase implementation if needed.',
            outcome_classes=['native composable constructors after actual typed admission','separately callable guarded checkers','written mathematical results and recipes'],
            no_promotion_quota=True,current_handoff_implementation_credit=0),
        priority_order=[
            'Do not open Theory387 under the present goal. A later authorized opening pins the actual closure and runs fresh blind sentinels.',
            'Consume all48 current clauses and94 completed whole inputs. Build actual receiver maps between the integral, stochastic, geometric and retained-choice producers; do not replay the solved weight11 quotient or exact Gamma-DAG completion.',
            'Pursue CM15 odd-input nonvanishing/common-coverH1, CM11 producer-span/descent and actual K3 graph/object maps alongside Work2 metric transitions, signed higher relations and history/fold-native maps.',
            'Pursue originalPsi geometric minorization and receiver cores, entropy beyond all finiteLp, new positive Thorin/FoxH laws, corrected Gamma/ruled metric maps and a Clifford return mechanism that survives the Pauli obstruction.',
            'Give every2290 live binding and46 exact source actions an actual substantive pass, preserve all165 additive qualifications and revisit affected bindings after producer changes;54 tests are sequencing only.',
            'Independently adjudicate, reconcile protected effort, publish typed append-only results and close only with complete residual handoff and actual clean pushed evidence.'
        ],automatic_promotions=0,successor_opened=False,successor_execution_claimed=False,root_adjudicated=False)
    portfolio_pin=dump('next-tests-v1.json',portfolio)
    qualifications=dict(schema='Theory386SuccessorRootAdoptionQualifications-v1',
        authority='Mandatory advisory current-guard corrections; final root mathematics and exact local completion control.',
        base_portfolio=portfolio_pin,required_test_overrides={},top_level_overrides={},
        original_test_ids_preserved=True,inherited_test_lineages_carried=50,new_successor_tests=54,new_bindings_added=0,
        mandatory_current_guards=[
            'Exactly eight local Gamma-DAG bindings are complete:2290 live bindings,556 live facets,94 completed inputs. Broader native/law/CM questions remain on their existing bindings; do not manufacture a residual for the completed existential test.',
            'Actual cyclic E has rank27 and ker(E) dimension54; its generatorA=lambda(I-E) has fixed/kernel dimension27. Historical depolarizing9/72 and angularE outputs remain qualified; originalPsi expectation and same-reference guards control current use.',
            'OriginalPsi full-algebra sector/resolvent is now established. Numerical eta,tau remain conditional until actually certified for the geometric metric.',
            'Diffuse productionUI is proved for an unbounded all-finite-Lp family, not arbitrary finite entropy. Tr9 states correspond to9rho,9sigma for normalizedtau9.',
            'Use reviewed normalization_dag_v2.py; the final reciprocal is counted and outward-rounded. eta2/7 and literal event6/25 are distinct unless matched.',
            'The actual ruled chart isU-prime with real upper bound9/64; old7/64 covers the coded rectangle only. Retain tangent/cotangent variance and discrete history.',
            'Full weight11 quotient is zero and a completed input. New weights or actual ambient maps justify new work; identical replay does not.',
            'Sevenary and bilinear source characters, merged block characters and all Koszul/source bar terms remain explicit.',
            'CM11 now has three accepted finite integral blocks. Signed curve correspondences retract TateH2 only, preserve parallel choices and supply noH1 map or effective/canonical cycle.',
            'The C5 invariant degree image5Z and H1(C5,I)=Z/5 obstruction concern the generated retained curve-functional lattice only. SumZ_k=C is cohomological/functional, not a Chow rational-equivalence identity.',
            'CM15 historical even/even theta input iszero. Odd/odd four-coset input is a candidate until certified gradient/nonvanishing/common-cover/rationalH1 maps exist.',
            'Rees cusp BettiH1=0 and coherenth1(O)=1 are different invariants. K3 abstract index does not supply an entrywise graph or controlled object.',
            'Witt target twist isphi(g(xi)/xi)^r; finite solid layers do not identify an unspecified analyticAinf completion. The flat ideal isM_n, not(3).',
            'The ring retraction Lean kernel checks formal algebraic hypotheses only. Geometric Chow, Galois, metric and native realization hypotheses need separate proofs.',
            'Current root postchange Gamma/371-jet applications must be read with their exact historical receiver guards; adjacent-family coverage alone is not a literal receiver pass.'
        ],review_refs=seals,exact_local_completion=pin(completion_path),
        root_adoption_requirements=['Pin current admitted records, complete386coverage, exact residual decisions and lifecycle before authority publication.',
            'Replace advisory coverage authority with root coverage refs; preserve every historical and independent-review namespace.',
            'Verify lifecycle has94 completed pairs and operative view2290/556; retain all5307 historical contexts.',
            'Include root postchange Gamma/371-jet evidence if produced after this seal. Its new residuals override advisory family wording without changing the literal historical questions.'],
        no_advisory_selection_promotes_a_candidate=True,automatic_promotions=0)
    qualifications['current_source_adjuncts']=adjunct_pin
    qualifications['root_postchange_peer_applications']=postchange_pin
    qualpin=dump('root-adoption-qualifications-v1.json',qualifications)
    validation=dict(schema='Theory386SuccessorValidation-v1',status='ADVISORY-PASS',
        tests=54,all50_inherited_tests_have_successors=True,all48_current_clauses_consumed=True,
        full_parent_assignments=63,full_operative_binding_assignments=2290,unique_facets=556,
        theory386_binding_passes=2298,literal_source_actions=46,source_specific_changed_passes=46,
        historical_contexts=5307,completed_whole_inputs=94,new_exact_whole_closures=8,
        additive_analytic_qualifications=165,geometry_override_facets=len(overrides),
        exact_existing_binding_refs=sum(len(t['existing_bindings']) for t in tests),
        distinct_direct_test_bindings=len({a.pair(b) for t in tests for b in t['existing_bindings']}),
        all_other_bindings_have_literal_parent_and_receiver_assignments=True,
        full_frontier_carried_by_pin=True,protected_fraction='26/72=13/36 >=1/4',
        no_scope_file_copied=True,pending_root_inputs=missing,pending_review_inputs=[],
        mathematical_execution_claimed=False,root_adjudicated=False,automatic_promotions=0,
        portfolio=portfolio_pin,assignment=whole_pin,qualifications=qualpin)
    dump('validation-v1.json',validation)
    paras=['# Theory387 complete successor design — advisory, unopened',
        'The frontier is now the actual maps between newly proved integral, stochastic, geometric and retained-choice producers. The atlas remains the main deliverable; all four benchmarks stress these same maps. This handoff opens and executes no campaign.',
        'All48 current clauses and all50 inherited test lineages feed54 changed proposals. The complete successor retains63 original parents,556 operative facets,2290 operative bindings,46 literal source actions and5307 historical contexts. Exactly8 Gamma-DAG bindings have met their original finite existential test, increasing completed whole inputs from86 to94. They are reusable inputs, not invented residuals; broader native lowering, law/core and CM questions remain on their existing live bindings.',
        'The coherent discovery front has three coupled parts: actual producer span and descent for the geometric compiler; original receiver maps for metric, law, history and integral-chain constructions; and coefficient/domain-sensitive composition of those maps. CM15 needs odd-input nonvanishing and common-cover rationalH1, CM11 needs outside-lattice producers and genuine Chow descent, and K3 needs entrywise graphs and actual controlled objects. Work2 metric walls, signed higher coherence, history/fold inverses, Gamma/RDIC core maps and finite-Witt analytic comparison remain equally binding parts of this front.',
        'All165 additive analytic qualifications survive. OriginalPsi sector mathematics is now an input, while a concrete geometric Doeblin pair is not certified by a supplied numerical parameter. Actual pinchingE has rank27 and kernel54; its generator has fixed/kernel dimension27, distinct from the historical depolarizing generator with fixed dimension9. EntropyUI is known for an unbounded all-finite-Lp family; arbitrary finite entropy remains open. Use the repaired outward-rounded normalizer and exact event-mass equality.',
        'The fresh C5 surprise becomes an explicit producer-span test: invariant degrees are5Z in the generated retained curve-functional lattice, with a nonzeroZ/5 torsor obstruction. It is neither a no-cycle theorem nor a Chow descent criterion. Integral retraction transport preserves choices and retracts TateH2, notH1. CM15 even-input parityzero, the corrected ruled chart, cusp Betti/coherent distinction and finite-solid/analytic boundary remain mandatory guards.',
        'Every literal source action has a changed source-specific experiment and precise missing producer. Every2290 live binding has its own historical question, all contexts, current receiver reference and mandatory substantive-pass instruction. A parent/family test does not count as its execution. The54 tests sequence the complete view and cannot replace it.',
        'A future authorized opening pins its actual committed baseline and runs fresh blind benchmark sentinels before source suggestions. Fresh exact-source/adapter/surprise readers, independent skeptics and the verifier-constrained trajectory lane follow. The planned paper implementation allocation is26 of72 substantive units, with actual work reconciled to at least25%. This preparation itself has zero paper-to-execution credit. Native composition, separately callable checkers and written results remain distinct.',
        'Root must adopt final admitted records, current residual decisions/coverage/lifecycle and any later root postchange cross-line applications. The exact advisory pins and pending authority roles are in next-tests-v1.json; no unconstructed map or candidate statement becomes a theorem through this plan.']
    for i,t in enumerate(tests,1):
        paras += ['## '+str(i)+'. '+t['id'],
            '**Lane:** '+t['primary_lane']+'. **Current guard:** '+t['exact_current_guard'],
            t['experiment'], '**Falsifier:** '+t['cheapest_falsifier'],
            '**Bounded success:** '+t['bounded_success']+' **Non-claim:** '+t['broader_nonclaim'],
            '**Missing producer/reopening:** '+t['missing_producer_and_reopening_trigger'],
            '**Current clause inputs:** '+', '.join(t['consumes_record_ids'])+'.',
            '**Inherited lineages:** '+', '.join(t['predecessor_test_ids'])+'.']
    frontier='\n\n'.join(paras)+'\n'
    if (O/'seal-v1.json').exists():
        assert (O/'next-frontier-v1.md').read_text()==frontier,'Frozen frontier changed; use a versioned amendment'
    (O/'next-frontier-v1.md').write_text(frontier)
    print(json.dumps(validation,sort_keys=True))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root-inputs')
    args=p.parse_args()
    main(args.root_inputs)
