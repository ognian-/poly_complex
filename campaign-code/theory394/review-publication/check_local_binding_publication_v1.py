"""Independent actual-publication conservation audit; writes advisory receipt only.

Uses root's published roles, exact inherited evidence and current compact donor
pointers. It does not run old mathematical proofs or promote/close any binding.
"""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import gzip,json,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
D='campaign-code/theory394/root/'
CACHE={};PINS={};checks=[];resolved=0

def need(ok,why):
    if not ok:raise ValueError(why)
def check(name,ok):
    need(ok,name);checks.append(dict(name=name,status='PASS'))
def pin(path):
    p=Path(path);p=p if p.is_absolute() else ROOT/p
    need(p.resolve().is_relative_to(ROOT) and not p.is_symlink(),'Contained nonsymlink input required')
    raw=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())
def doc(ref):
    ref=ref if isinstance(ref,dict) else pin(ref)
    key=ref['path'];actual=PINS.get(key)
    if actual is None:actual=pin(key);PINS[key]=actual
    need(actual=={k:ref[k] for k in ('path','bytes','sha256')},'Changed evidence '+key)
    if key not in CACHE:
        raw=(ROOT/key).read_bytes();CACHE[key]=json.loads(gzip.decompress(raw) if key.endswith('.gz') else raw)
    return CACHE[key]
def resolve(ref):
    global resolved
    value=doc(ref['manifest']);pointer=ref['json_pointer'];need(pointer=='' or pointer.startswith('/'),'Malformed JSON pointer')
    for part in pointer.split('/')[1:]:
        part=part.replace('~1','/').replace('~0','~');value=value[int(part)] if isinstance(value,list) else value[part]
    resolved+=1;return value

def pair(row):return row['commitment_id'],row['facet_id']
def pairs(rows):
    seq=[pair(x) if isinstance(x,dict) else tuple(x) for x in rows]
    need(len(seq)==len(set(seq)),'Repeated binding');return set(seq)
def partition(oldlife,life,oldview,newview,rows,residual):
    need(life['completed_bindings']==oldlife['completed_bindings'],'Completed evidence changed')
    done=pairs(oldlife['completed_bindings']);live=pairs(oldview['operative_pairs']);allpairs=pairs(oldview['all_historical_pairs'])
    need(not done&live and done|live==allpairs,'Inherited partition differs')
    need(newview['all_historical_pairs']==oldview['all_historical_pairs'],'Historical pair order/content changed')
    need(newview['operative_pairs']==oldview['operative_pairs'],'Operative pair order/content changed')
    need(pairs(newview['completed_local_pairs'])==done,'Completed view differs')
    need(pairs(rows)==live and [(r['commitment_id'],r['facet_id']) for r in rows]==[tuple(x) for x in oldview['operative_pairs']],'Pending coverage differs')
    need(life['new_exact_local_discharges']==life['current_precise_facet_discharges']==[],'Unreviewed whole-binding closure')
    for row in rows:
        need(row['facet_closed'] is False and row['broader_parent_closed'] is False,'False coverage closure')
    for target in residual['residual_targets'].values():
        need(target['full_parent_closed'] is False and target['new_pending_records']==[],'False residual closure')
        touched=pairs(target['existing_bindings'])|pairs(target['cross_line_guard_bindings'])
        need(touched<=live and not touched&done,'Residual targets completed or absent binding')
    return live,done

def check_current_qualifications(records, tests, coverage, sourceaddenda):
    byord={r['ordinal']:r for r in records}
    fourth=byord[4]
    need('Z/10' in fourth['statement'] and 'to9 modulo10' in fourth['statement']
         and 'is an isomorphism' in fourth['statement'] and 'withdrawn' in fourth['statement'],
         'Integral comparison correction absent')
    need('saturated ZZ' in fourth['actual_receiver'] and 'd2' in fourth['remaining_operand'],
         'Saturation or incoming d2 guard absent')
    need('elliptic' in byord[22]['actual_receiver'] and 'not a hyperelliptic cover' in byord[22]['actual_receiver'],
         'Rees base silently changed to P1')
    need('when0<=e<1' in byord[70]['statement'], 'PB lower and upper comparison lacks epsilon guard')
    need('nontracial' in byord[71]['statement'] and any('v2' in g for g in byord[71]['guards']),
         'Withdrawn PF trace assertion promoted')
    need('if and only if alpha=beta=0' in byord[73]['statement'] and 'original B and B^t' in byord[73]['statement'],
         'Original-adjoint metric obstruction absent')
    for n in [4,22,70,71,73]:
        need(tests[n-1]['current_exact_residuals']==[byord[n]['remaining_operand']]
             and tests[n-1]['current_qualified_guards']==byord[n]['guards'],
             'Successor lacks corrected residual or guards')
    parents=doc(coverage['shared_parent_investigations'])['parents']
    for parent in parents:
        text=parent['receiver_local_argument'].replace(' ','').lower()
        need('z/20' not in text and 'cokernelz/2' not in text,
             'Parent level still asserts withdrawn integral obstruction')
        ordinals=parent['reviewed_changed_candidate_ordinals']
        if 4 in ordinals:
            need('z/10' in text and 'isomorph' in text and 'd2' in text,
                 'Parent lacks corrected endpoint or actual residual')
        if 22 in ordinals:need('ellipticbase' in text,'Parent loses actual Rees base')
        if 70 in ordinals:need('epsilon<1' in text,'Parent loses PB multiplicative guard')
    for review in sourceaddenda['rows'][20]['current_reviews']:
        need(review['actual_receiver_pass']==fourth['statement'] and review['source_guard']==fourth['guards'],
             'Current source20 review still carries withdrawn endpoint')
        need(review['historical_full_review_contains_withdrawn_endpoint_result'] is True,
             'Historical source20 failure lost its qualification')
    for row in coverage['rows']:
        probe=resolve(row['prospective_bounded_probe'])
        for part in [probe]+probe['literal_subclause_probes']:
            for producer in part.get('current_output_candidates',[]):
                current=byord[producer['ordinal']]
                need(producer['changed_output']==current['statement'] and
                     producer['unresolved_donor_interface']==current['remaining_operand'] and
                     producer['donor_receiver']==current['actual_receiver'],
                     'Prospective subclause retained a stale producer statement or receiver')
    check('Five independent mathematical corrections propagate through current selection and successor',True)


def main():
    rolesref=pin(D+'input-versions-v1.json');roles=doc(rolesref);inputs=roles['inputs']
    scope=doc('campaign-code/theory394/execution-scope-v1.json');inherited=scope['complete_inputs']
    selectedref=inputs['selected_records'];selected=doc(selectedref);records=selected['records'];ids=[r['id'] for r in records]
    portfolio=doc(inputs['successor_portfolio']);tests=portfolio['tests']
    oldportfolio=doc(inherited['portfolio']);oldlife=doc(inherited['local_debt_lifecycle']);oldview=doc(inherited['operative_binding_view']);oldcoverage=doc(inherited['current_coverage'])
    life=doc(inputs['local_debt_lifecycle']);residual=doc(inputs['residual_decisions']);handoff=doc(inputs['residual_handoff'])
    coverage=doc(D+'complete-receiver-coverage-v1.json');rows=coverage['rows'];newview=doc(D+'operative-successor-view-v1.json')
    local=doc(D+'local-binding-completion-v1.json');contract=doc(D+'publication-contract-v1.json');publication=doc('theory394-scoped-math-publication-v1.json')
    sources=doc(portfolio['source_followups']);oldsources=doc(inherited['literal_and_supplemental_sources']);growth=doc(D+'source-growth-admission-v1.json')
    sourceaddenda=doc(sources['current_source_addenda']);contexts=doc(inherited['historical_contexts'])['contexts']
    advisory=doc('campaign-code/theory394/continuity-review/validation-v1.json');sealref=pin('campaign-code/theory394/continuity-review/seal-v1.json');seal=doc(sealref)
    check('fresh continuity semantic validation and seal passed',advisory['status']=='PASS-ADVISORY' and seal['validation']==pin('campaign-code/theory394/continuity-review/validation-v1.json') and seal['root_selected']==selectedref)
    for ref in doc(seal['manifest'])['files']:need(pin(ref['path'])==ref,'Changed sealed evidence')
    need(doc('campaign-code/theory394/continuity-review/summary-v1.json')['root_selected']==selectedref,'Sealed summary differs')
    inherited_ids={m['record_id'] for m in oldportfolio['complete_consumption_mapping']}
    inherited_consumed={x for r in records[:72] for x in r['consumes_record_ids']}
    all_consumed={x for r in records for x in r['consumes_record_ids']}
    check('published73 records preserve all72 inherited clause consumers and explicitly selected cross-producers',len(records)==73 and len(oldportfolio['tests'])==72 and len(set(ids))==73 and [r['ordinal'] for r in records]==list(range(1,74)) and inherited_consumed==inherited_ids and inherited_ids<=all_consumed<=inherited_ids|set(ids))
    check('all73 records remain written/scoped rather than native or parent closures',all(r['root_adjudicated'] is True and r['adjudicated_by']=='root' and r['automatic_promotions']==0 and r['native_composable'] is False and r['native_input_inferred'] is False and r['semantic_executable'] is False and r['native_ports']==0 and r['full_parent_closed'] is False for r in records))
    for i,record in enumerate(records[:72]):
        need(record['full_inherited_test_ref']==dict(manifest=inherited['portfolio'],json_pointer='/tests/'+str(i),full_record_preserved=True),'Inherited test pin/order changed')
        need(record['consumes_record_ids']==oldportfolio['tests'][i]['consumes_record_ids'],'Inherited clause consumer changed')
    check('exact72 inherited test reference and consumer order preserved',True)
    check('publication admits zero native rules/interfaces',publication['new_native_rules']==publication['new_native_interfaces']==contract['new_native_rules']==contract['new_native_interfaces']==0 and publication['native_composition_admission'] is None)
    check('publication scoped cardinality and selected input pin agree',publication['scoped_mathematical_records']==contract['record_count']==73 and publication['root_input_versions']==rolesref)
    live,done=partition(oldlife,life,oldview,newview,rows,residual)
    check('completed94 exact evidence prefix and operative2290 partition preserved',len(done)==94 and len(live)==2290 and len({f for _,f in live})==556)
    check('root local completion proposes no whole binding or parent closures',local['completed_bindings']==local['record_ids']==[] and local['new_whole_binding_closures']==0 and local['old_completed_inputs']==local['new_completed_inputs']==94 and local['full_parent_closed'] is False and local['remaining_broader_questions_retained'] is True and local['prospective_binding_investigations']==2290 and local['independent_binding_experiments']==0 and local['root_adjudicated'] is True and local['adjudicated_by']=='root')
    check('seventy-three scoped clauses are separate from94 completed bindings',life['new_completed_scoped_clauses']==73 and [x['record_id'] for x in life['new_completed_scoped_clause_records']]==ids and all(x['whole_binding_completed'] is False for x in life['new_completed_scoped_clause_records']))
    check('root coverage pins exact selected records',coverage['current_selected']==selectedref and coverage['root_adjudicated'] is True)
    previous={pair(r):r for r in oldcoverage['rows']};active=[];comparisons=0
    core=('original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref','all_context_indices')
    for index,row in enumerate(rows):
        old=previous[pair(row)];need(row['binding_index']==index,'Coverage order differs')
        need(all(row[k]==old[k] for k in core),'Literal original question/contexts changed')
        need(row['original_literal_guard_executed'] is False and row['independent_experiment_per_binding'] is False and row['automatic_promotions']==0,'Coverage authority overstated')
        q=resolve(row['literal_question_and_guard_input']);need(pair(q)==pair(row) and q['literal_facet_question']==row['original_question'] and q['literal_completion_test']==row['original_completion_test'],'Literal pointer target differs')
        need(resolve(row['current_residual']['literal_receiver_completion_ref'])==q['literal_completion_test'],'Completion pointer differs')
        need(resolve(row['current_residual']['historical_residual_ref'])==q['incoming_current_residual'],'Historical residual pointer differs')
        need(row['current_residual']['historical_residual_is_not_reasserted_as_current'] is True,'Obsolete blocker reasserted')
        for ci in row['all_context_indices']:
            need(type(ci)is int and 0<=ci<len(contexts) and pair(contexts[ci])==pair(row),'Context misrouted');active.append(ci)
        for decision in row['changed_binding_context']:
            donor=resolve(decision['donor_boundary']);record=resolve(donor['root_qualified_record'])
            need(donor['id']==record['id']==decision['candidate_id'] and donor['ordinal']==record['ordinal']==decision['ordinal'],'Valid pin targets wrong donor')
            need(donor['actual_scoped_statement']==record['statement'] and donor['manual_receiver_boundary']==record['remaining_operand'] and donor['actual_receiver']==record['actual_receiver'],'Donor wording differs from adjudication')
            need(decision['whole_binding_closed'] is False and decision['original_receiver_execution_claimed'] is False,'Donor comparison became execution')
            comparisons+=1
    completecontexts=set(range(len(contexts)))-set(active)
    check('all5307 contexts remain exactly partitioned5213 active plus94 completed',len(contexts)==5307 and len(active)==len(set(active))==5213 and len(completecontexts)==94 and {pair(contexts[i]) for i in completecontexts}==done)
    check('all2290 literal rows and current donor pointers resolve semantically',True)
    questions={q['commitment_id']:q for q in scope['questions']}
    check('all63 original parents remain pending',len(questions)==63 and len(life['parent_lifecycle'])==63 and {r['commitment_id'] for r in life['parent_lifecycle']}==set(questions) and all(r['status']=='pending' and r['original_completion_test']==questions[r['commitment_id']]['completion_test'] for r in life['parent_lifecycle']))
    check('seventy-three current residuals retained without whole closures',set(residual['residual_targets'])==set(ids) and len(handoff['rows'])==73)
    handoffmap={x['record_id']:x for x in handoff['rows']}
    for record in records:
        target=residual['residual_targets'][record['id']]
        need(target['remaining_operand']==record['remaining_operand'],'Current residual differs')
        need({k:v for k,v in handoffmap[record['id']].items() if k!='record_id'}==target,'Residual handoff differs')
    need(len(tests)==73,'Missing successor tests')
    for i,(test,record) in enumerate(zip(tests,records)):
        need(test['ordinal']==i+1 and test['consumes_record_ids']==[record['id']],'Successor clause omitted')
        need(resolve(test['current_scoped_input_ref'])==record,'Successor uses stale/other result')
        need(test['current_exact_residuals']==[record['remaining_operand']] and test['next_exact_test']==record['next_exact_test'],'Successor residual/probe differs')
        need(test['current_qualified_guards']==record['guards'],'Successor drops current guard')
        need(test['broader_parents_remain_open'] is True and test['completed_results_are_inputs'] is True and test['replay_completed_proofs_as_new_work'] is False,'Successor authority boundary changed')
        if i<72:
            need(test['predecessor_test_ids']==[oldportfolio['tests'][i]['id']] and test['inherited_original_ordinals']==[i+1],'Inherited successor identity changed')
            need(test['full_inherited_question_and_guards_ref']==dict(manifest=inherited['portfolio'],json_pointer='/tests/'+str(i),full_record_preserved=True),'Full inherited question reference differs')
        else:need(test['predecessor_test_ids']==test['inherited_original_ordinals']==[],'New finite-transfer clause fabricates inherited test')
    check('exact73 current clauses consumed once by73 successor tests',portfolio['complete_consumption_mapping']==[dict(record_id=r['id'],successor_test_ordinals=[r['ordinal']]) for r in records])
    check('46 literal source actions and17 supplemental prefix unchanged',len(sources['source_actions'])==46 and sources['source_actions']==oldsources['source_actions'] and len(oldsources['additional_source_followups'])==17 and sources['additional_source_followups'][:17]==oldsources['additional_source_followups'])
    added=sources['additional_source_followups'][17:]
    addedids={r['id'] for r in added}
    check('One appended finite-transfer source retained with its current successor consumer',len(added)==1 and addedids=={'finite-transfer-2609.27799'})
    check('source growth has pinned root admission',growth['root_adjudicated'] is True and growth['adjudicated_by']=='root' and growth['automatic_promotions']==0 and growth['old_sources']==inherited['literal_and_supplemental_sources'] and growth['new_sources']==portfolio['source_followups'] and len(growth['accepted'])==1)
    need({g['id'] for g in growth['accepted']}==addedids,'Source admission identity differs')
    test_by_id={t['id']:t for t in tests}
    for g in growth['accepted']:
        need(g['record_id'] in ids and g['successor_test_id'] in test_by_id,'Source consumer absent')
        need(g['record_id'] in test_by_id[g['successor_test_id']]['consumes_record_ids'],'Source successor consumes another result')
        for ref in g['evidence']:need(pin(ref['path'])==ref,'Source growth evidence pin changed')
        need(bool(g['evidence']),'Source growth evidence missing')
    check('source growth evidence and all actual consumers verified',True)
    for ns,sids in [([2,62,67,71],{'chambers-2010-relative-gauge','cantor-af-2610.01460'}),([56,60,61,72,73],{'conditional-dpp-2609.20556','finite-transfer-2609.27799'}),([69],{'tate-1966-integral-hom'}),([18],{'catanese-dettweiler-2016-semipositivity'})]:
        for n in ns:
            need(sids<=set(tests[n-1]['new_source_co_consumers']),'Source co-consumer missing')
            need({i for i in ns if i!=n}<=set(tests[n-1]['cross_test_consumers']),
                 'Cross-test coverage omitted a required consumer')
    check('source addenda keep all64 actions with source13 counted once',len(sourceaddenda['rows'])==46 and len(sourceaddenda['supplemental_source_actions'])==18 and sourceaddenda['rows'][13]['primary_effort_owner']=='integral-history' and sourceaddenda['source31_cross_owner_tests']==[3,39,46])
    need(sourceaddenda['rows'][20]['exact_source_followup']==tests[3]['additional_exact_source_followup'],'Source20 cokernel obligation not conserved')
    check('Source20 corrected isomorphism and incoming-image obligation persist',
          sourceaddenda['rows'][20]['exact_source_followup']['mandatory_successor_test_ordinals']==[4]
          and sourceaddenda['rows'][20]['exact_source_followup']['current_result']==records[3]['statement']
          and 'd2' in records[3]['remaining_operand'])
    for record,test in zip(records,tests):
        need(test['actual_receiver']==record['actual_receiver'],'Successor uses old receiver')
    check('All73 actual receiver descriptions propagated into successor tests',True)
    check('New finite transfer remains coupled to metric and DPP consumers',
          {56,60,61,72}<=set(tests[72]['cross_test_consumers'])
          and tests[72]['new_discovery_test'] is True)
    for n in [14,64,72,73]:
        hand=tests[n-1]['accepted_relevance_diagnostic_handoff']
        need(hand['result']==sourceaddenda['root_source23_receipt'],'Source23 actual diagnostic handoff differs')
        need('signed-cup relevance regression' in hand['remaining'] and
             'actual exact adapters' in hand['remaining'] and
             '7 actual checker calls per policy' in hand['current_bounded_outcome'],
             'Current diagnostic outcome or precise continuation omitted')
        need(hand['feedback']==pin('campaign-code/theory394/review-runtime/question-proposal-probe-feedback-v1.json')
             and hand['source23_review']==pin('campaign-code/theory394/review-runtime/source23-independent-review-v1.json'),
             'Actual independent relevance evidence misrouted')
    check('Source23 accepted diagnostic retained for tests14,64,72,73',
          sourceaddenda['rows'][23]['accepted_search_diagnostic']['mandatory_successor_test_ordinals']==[14,64,72,73])
    check_current_qualifications(records,tests,coverage,sourceaddenda)
    correction=doc(D+'closure-pointer-correction-v1.json')
    before=(ROOT/correction['previous']['path']).read_text()
    after=(ROOT/correction['current']['path']).read_text()
    need(pin(correction['previous']['path'])==correction['previous'] and
         pin(correction['current']['path'])==correction['current'],'Closure correction pin differs')
    check('Closure v5 changes only documentary Theory394 key and preserves all gates',
          before.count('actual_Theory393_clean_closure')==1
          and before.replace('actual_Theory393_clean_closure','actual_Theory394_clean_closure')==after)
    successor=doc('planning/after-theory394/scope-v1.json')
    check('Actual complete successor exists and remains unexecuted',
          successor['campaign']=='Theory394' and successor['successor_campaign']==395
          and successor['successor_opened'] is False and successor['automatic_promotions']==0)
    # Only in-memory hostile mutations; no authority evidence is changed.
    hostiles=[]
    def reject(name,fn):
        try:fn()
        except(ValueError,KeyError,IndexError)as exc:hostiles.append(dict(name=name,result='REJECTED',reason=str(exc)));return
        raise ValueError('Hostile accepted: '+name)
    reject('drop one inherited completed binding',lambda:partition(oldlife,dict(life,completed_bindings=life['completed_bindings'][:-1]),oldview,newview,rows,residual))
    reject('drop one pending binding',lambda:partition(oldlife,life,oldview,newview,rows[:-1],residual))
    reject('scoped result falsely closes a pending facet',lambda:partition(oldlife,life,oldview,newview,[dict(rows[0],facet_closed=True)]+rows[1:],residual))
    rid=ids[0];targets=dict(residual['residual_targets']);targets[rid]=dict(targets[rid],existing_bindings=[dict(zip(('commitment_id','facet_id'),next(iter(done))))])
    reject('residual reclassifies inherited completion as pending',lambda:partition(oldlife,life,oldview,newview,rows,dict(residual,residual_targets=targets)))
    wrong=deepcopy(rows[0]['changed_binding_context'][0]);wrong['donor_boundary']['json_pointer']='/records/70'
    reject('valid file pin with wrong donor pointer',lambda:need(resolve(wrong['donor_boundary'])['id']==wrong['candidate_id'],'Wrong donor identity'))
    changed=deepcopy(sources['additional_source_followups']);changed[0],changed[1]=changed[1],changed[0]
    reject('reordered inherited supplemental prefix',lambda:need(changed[:17]==oldsources['additional_source_followups'],'Supplement prefix changed'))
    counts=dict(parents=63,facets=556,pending_bindings=2290,completed_inputs=94,historical_contexts=5307,active_contexts=5213,completed_contexts=94,literal_sources=46,inherited_supplements=17,supplemental_sources=18,scoped_clauses=73,successor_tests=73,inherited_clauses_consumed=72,guarded_donor_comparisons=comparisons,semantic_pointers_resolved=resolved)
    report=dict(schema='Theory394IndependentLocalBindingReview-v1',status='PASS',recommendation='PRESERVE-EXACT-COMPLETED-PREFIX',automatic_promotions=0,root_adjudicated=False,bindings=[],record_ids=[],new_producers=[],completed_prefix_exactly_preserved=True,new_whole_binding_closures=0,broad_parent_closures=0,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,old_completed_inputs=94,total_completed_inputs=94,pending_bindings=2290,counts=counts,selected=selectedref,root_input_versions=rolesref,local_completion=pin(D+'local-binding-completion-v1.json'),continuity_seal=sealref,continuity_semantic_validation=pin('campaign-code/theory394/continuity-review/validation-v1.json'),implementation=pin(__file__),baseline_inputs={k:inherited[k] for k in ('local_debt_lifecycle','current_coverage','operative_binding_view','historical_contexts','literal_and_supplemental_sources','portfolio')},reviewed_roles=inputs,source_growth_admission=pin(D+'source-growth-admission-v1.json'),publication=pin('theory394-scoped-math-publication-v1.json'),checks=checks,hostile_controls=hostiles,limitations=['This independently checks actual published conservation, typing and semantic current donor pointers; it does not replay receiver mathematics.','The empty new_producers list concerns whole-binding closures only; all73 scoped producers remain explicit inputs.','Historical context payloads are retained by exact inherited manifest pins and unchanged per-binding indices. The independent continuity lane separately resolved their canonical source payloads.','No native constructor, broader parent, benchmark gate or whole operative binding is promoted by this review.'])
    raw=(json.dumps(report,sort_keys=True,indent=2)+'\n').encode();path=OUT/'local-binding-review-v1.json'
    need(not path.exists() or path.read_bytes()==raw,'Immutable review differs');path.write_bytes(raw)
    print(json.dumps(dict(status='PASS',receipt=pin(path),checks=len(checks),hostile_controls=len(hostiles),counts=counts),indent=2))
if __name__=='__main__':main()
