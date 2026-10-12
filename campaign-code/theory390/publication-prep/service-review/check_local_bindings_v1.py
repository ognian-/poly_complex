"""Independent continuity partition review; writes advisory evidence only here.

This audits the frozen final v3 packet and its original question/context pins.
It does not execute receiver mathematics, adjudicate clauses, or close bindings.
The official publication and commitment closure predicates remain separate.
"""
from pathlib import Path
from hashlib import sha256
import gzip,json

ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
PREFIX='campaign-code/theory390/'

def need(ok,why):
    if not ok:raise ValueError(why)

def pin(path):
    path=Path(path);path=path if path.is_absolute() else ROOT/path
    need(path.resolve().is_relative_to(ROOT),'Outside repository')
    raw=path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())

def read(path):
    raw=(ROOT/path).read_bytes()
    return json.loads(gzip.decompress(raw) if str(path).endswith('.gz') else raw)

def pinned(ref):
    need(pin(ref['path'])==ref,'Stale evidence: '+ref['path'])
    return read(ref['path'])

def pair(row):return row['commitment_id'],row['facet_id']

def unique(rows,label):
    values=[pair(r) if isinstance(r,dict) else tuple(r) for r in rows]
    need(len(set(values))==len(values),label+' repeats a binding')
    return set(values)

def partition(old,now,view,rows,residual):
    """Small independent predicate, also tested with actual-data hostile edits."""
    need(now['completed_bindings']==old['completed_bindings'],'Completed evidence changed')
    done=unique(now['completed_bindings'],'completed')
    live=unique(view['operative_pairs'],'operative')
    historical=unique(view['all_historical_pairs'],'historical')
    need(unique(view['completed_local_pairs'],'completed view')==done,'Completed view differs')
    need(historical==live|done and not live&done,'Whole binding partition differs')
    need(unique(rows,'coverage')==live,'Pending coverage differs')
    need(now['new_exact_local_discharges']==now['current_precise_facet_discharges']==[], 'New closure proposed')
    for row in rows:
        need(row['facet_closed'] is False and row['broader_parent_closed'] is False,'False coverage closure')
    for target in residual['residual_targets'].values():
        need(target['full_parent_closed'] is False and target['new_pending_records']==[],'False residual closure')
        touched=unique(target['existing_bindings'],'residual')|unique(target['cross_line_guard_bindings'],'cross-line residual')
        need(touched<=live and not touched&done,'Residual targets completed or absent binding')
    return live,done

def main():
    summary_pin=pin(PREFIX+'continuity-review/summary-v3.json')
    summary=pinned(summary_pin)
    seal_pin=pin(PREFIX+'continuity-review/seal-v3.json')
    seal=pinned(seal_pin)
    need(seal['summary']==summary_pin,'Final seal does not pin final summary')
    for ref in seal['artifacts']:need(pin(ref['path'])==ref,'Stale sealed evidence: '+ref['path'])
    docs={name:pinned(ref) for name,ref in summary['files'].items()}
    selected_pin=summary['final_selected'];selected=pinned(selected_pin)
    need(selected_pin['path']==PREFIX+'root/selected-records-input-v3.json','Final selected revision required')
    opening=read(PREFIX+'execution-scope-v1.json')
    inherited=opening['complete_inputs']
    oldlife=pinned(inherited['local_debt_lifecycle'])
    oldcoverage=pinned(inherited['current_coverage'])
    view=pinned(inherited['operative_binding_view'])
    contexts=pinned(inherited['historical_contexts'])['contexts']
    oldsources=pinned(inherited['literal_and_supplemental_sources'])
    oldportfolio=pinned(inherited['portfolio'])
    life=docs['local_debt_lifecycle'];coverage=docs['coverage'];rows=coverage['rows']
    residual=docs['residual_decisions'];portfolio=docs['successor_portfolio']
    preserved=docs['preservation'];parent_rows=docs['parent_passes']['parents']
    live,done=partition(oldlife,life,view,rows,residual)
    need(preserved['completed_bindings']==oldlife['completed_bindings'],'Preservation completed evidence differs')
    need(preserved['new_completed_bindings']==[],'Preservation proposes closure')
    need(preserved['operative_pairs_unchanged']==view['operative_pairs'],'Operative order changed')
    need(coverage['current_selected']==residual['selected']==portfolio['current_root_qualified_records']==selected_pin,'Stale selected record revision')
    records=selected['records'];ids=[r['id'] for r in records]
    need(len(set(ids))==len(ids) and set(residual['residual_targets'])==set(ids),'Selected residual scope differs')
    need(len(docs['residual_handoff']['rows'])==len(ids),'Residual handoff drops a clause')
    for target in docs['residual_handoff']['rows']:
        need({k:v for k,v in target.items() if k!='record_id'}==residual['residual_targets'][target['record_id']],'Residual handoff differs')
    need(life['all_broad_original_parents_pending'] is True and life['preserve_all_historical_contexts'] is True,'Lifecycle conservation flags')
    need(life['operative_exclusions_are_exact_completed_bindings'] is True,'Lifecycle exclusion policy')
    need([x['record_id'] for x in life['new_completed_scoped_clauses']]==ids,'Scoped clause list differs')
    need(all(x['whole_binding_completed'] is False for x in life['new_completed_scoped_clauses']),'Scoped clause became a binding closure')
    questions={x['commitment_id']:x for x in opening['questions']}
    literal=docs['questions']['rows'];oldrows={pair(r):r for r in oldcoverage['rows']}
    need(len(literal)==len(rows) and len(questions)==len(parent_rows),'Question cardinality changed')
    active=[];changed_contexts=0
    original_keys=('original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref')
    for index,(row,q) in enumerate(zip(rows,literal)):
        p=pair(row);parent=questions[p[0]];previous=oldrows[p]
        need(row['binding_index']==q['binding_index']==index and p==pair(q),'Literal query alignment differs')
        need(all(row[k]==previous[k] for k in original_keys),'Historical question or completion changed')
        need(row['original_question']==q['literal_facet_question'] and row['original_completion_test']==q['literal_completion_test'],'Literal predicate differs')
        need(row['original_parent_question']==parent['question'] and row['original_parent_completion_test']==parent['completion_test'],'Parent predicate differs')
        need(row['all_context_indices']==q['all_historical_context_indices']==previous['all_context_indices'],'Historical contexts changed')
        for ci in row['all_context_indices']:
            need(type(ci) is int and 0<=ci<len(contexts) and pair(contexts[ci])==p,'Historical context misrouted')
            active.append(ci)
        need(row['automatic_promotions']==0 and row['original_literal_guard_executed'] is False and row['independent_experiment_per_binding'] is False,'Inquiry authority overstated')
        for change in row['changed_binding_context']:
            need(change['whole_binding_closed'] is False and change['original_receiver_execution_claimed'] is False,'Producer comparison became receiver closure')
            need(change['candidate_id'] in ids,'Unknown current producer')
            changed_contexts+=1
    need(len(set(active))==len(active),'Historical context assigned twice')
    completed_contexts=set(range(len(contexts)))-set(active)
    need({pair(contexts[i]) for i in completed_contexts}==done,'Completed context partition changed')
    need({pair(contexts[i]) for i in active}==live,'Pending context partition changed')
    parents_seen=[];parent_bindings=[]
    for row in parent_rows:
        cid=row['commitment_id'];q=questions[cid];parents_seen.append(cid)
        need(row['original_parent_question']==q['question'] and row['original_completion_test']==q['completion_test'],'Parent pass rewrites question')
        need(row['broader_parent_closed'] is False,'Parent pass closes parent')
        need(all(rows[i]['commitment_id']==cid for i in row['all_binding_indices']),'Parent binding misrouted')
        parent_bindings+=row['all_binding_indices']
    need(set(parents_seen)==set(questions) and len(set(parents_seen))==len(parents_seen),'Parent omitted or repeated')
    need(sorted(parent_bindings)==list(range(len(rows))),'Parent pass coverage incomplete')
    need({x['commitment_id'] for x in life['parent_lifecycle']}==set(questions),'Lifecycle parent omitted')
    need(all(x['status']=='pending' and x['original_completion_test']==questions[x['commitment_id']]['completion_test'] for x in life['parent_lifecycle']),'Lifecycle closes parent or rewrites predicate')
    tests=portfolio['tests'];consumed=[]
    for index,(test,record) in enumerate(zip(tests,records)):
        need(test['ordinal']==record['ordinal']==index+1,'Successor order changed')
        need(test['consumes_record_ids']==[record['id']],'Successor consumer changed')
        need(test['current_scoped_input_ref']['manifest']==selected_pin and test['current_scoped_input_ref']['json_pointer']=='/records/'+str(index),'Successor uses stale clause')
        need(test['broader_parents_remain_open'] is True and test['completed_results_are_inputs'] is True and test['replay_completed_proofs_as_new_work'] is False,'Successor authority differs')
        target=residual['residual_targets'][record['id']]
        need(target['remaining_operand']==record['remaining_operand'] and test['current_exact_residuals']==[record['remaining_operand']],'Residual wording differs from final root record')
        need(target['root_qualified_donor_ref']['manifest']==selected_pin and target['root_qualified_donor_ref']['json_pointer']=='/records/'+str(index),'Residual uses stale clause')
        need(record['full_parent_closed'] is False,'Selected record closes parent')
        for guard in target['parent_question_guards']:
            q=questions[guard['commitment_id']]
            need(guard['question']==q['question'] and guard['completion_test']==q['completion_test'],'New question addendum rewrites original')
        if index<len(oldportfolio['tests']):
            oldtest=oldportfolio['tests'][index]
            need(test['predecessor_test_ids']==[oldtest['id']] and test['inherited_original_ordinals']==[oldtest['ordinal']],'Inherited test identity dropped')
            need(test['full_inherited_question_and_guards_ref']==dict(manifest=inherited['portfolio'],json_pointer='/tests/'+str(index),full_record_preserved=True),'Inherited test reference changed')
        else:
            need(test['predecessor_test_ids']==test['inherited_original_ordinals']==[],'New test fabricates inherited identity')
        consumed+=test['consumes_record_ids']
    need(len(tests)==len(records) and consumed==ids,'Successor omits scoped clause')
    need(portfolio['complete_consumption_mapping']==[dict(record_id=r['id'],successor_test_ordinals=[r['ordinal']]) for r in records],'Successor consumption map differs')
    sources=docs['source_followups']
    for key in ('source_actions','additional_source_followups'):
        need(sources[key]==oldsources[key],'Original source records changed')
    need(sources['current_source_addenda']==summary['files']['source_addenda'],'Current source additions omitted')
    need(docs['questions']['original_wording_claimed_recovered_for_fallbacks'] is False,'Fallback wording authority overstated')

    hostile=[]
    def rejected(label,run):
        try:run()
        except ValueError as e:hostile.append(dict(name=label,result='REJECTED',reason=str(e)));return
        raise ValueError('Hostile accepted: '+label)
    altered=dict(life,completed_bindings=life['completed_bindings'][:-1])
    rejected('drop one inherited completed binding',lambda:partition(oldlife,altered,view,rows,residual))
    rejected('drop one pending binding',lambda:partition(oldlife,life,view,rows[:-1],residual))
    alteredrows=[dict(rows[0],facet_closed=True)]+rows[1:]
    rejected('scoped result falsely closes a pending facet',lambda:partition(oldlife,life,view,alteredrows,residual))
    first=next(iter(residual['residual_targets']))
    alteredtargets=dict(residual['residual_targets']);alteredtargets[first]=dict(alteredtargets[first],existing_bindings=[dict(commitment_id=next(iter(done))[0],facet_id=next(iter(done))[1])])
    rejected('residual reclassifies inherited completion as pending',lambda:partition(oldlife,life,view,rows,dict(residual,residual_targets=alteredtargets)))
    counts=dict(parents=len(questions),facets=len({f for _,f in live}),pending_bindings=len(live),completed_inputs=len(done),historical_contexts=len(contexts),active_contexts=len(active),completed_contexts=len(completed_contexts),literal_sources=len(sources['source_actions']),supplemental_sources=len(sources['additional_source_followups']),scoped_clauses=len(records),successor_tests=len(tests),guarded_donor_comparisons=changed_contexts)
    report=dict(schema='Theory390IndependentLocalBindingReview-v1',status='PASS',recommendation='PRESERVE-EXACT-COMPLETED-PREFIX',automatic_promotions=0,root_adjudicated=False,bindings=[],record_ids=[],new_producers=[],completed_prefix_exactly_preserved=True,new_whole_binding_closures=0,broad_parent_closures=0,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,old_completed_inputs=len(done),total_completed_inputs=len(done),pending_bindings=len(live),counts=counts,selected=selected_pin,continuity_seal=seal_pin,continuity_summary=summary_pin,implementation=pin(Path(__file__)),baseline_inputs={k:inherited[k] for k in ('local_debt_lifecycle','current_coverage','operative_binding_view','historical_contexts','literal_and_supplemental_sources','portfolio')},reviewed_roles=summary['files'],hostile_controls=hostile,limitations=['No new mathematical execution or whole-binding closure adjudication is claimed.','The empty new_producers field concerns proposed whole-binding closures; all current scoped mathematical producers remain recorded as inputs.','Original question display fallbacks remain explicitly marked; no missing historical wording is reconstructed.','Root must separately adopt the lifecycle, residual decisions and operative view, then run the official commitment and closure predicates.'],root_serialization_requirement='Use an integer count for new_completed_scoped_clauses while retaining its complete advisory list as new_completed_scoped_clause_records; completed_bindings remains exactly the inherited list.')
    raw=(json.dumps(report,indent=2,sort_keys=True)+'\n').encode()
    path=OUT/'local-binding-review-preview-v1.json'
    need(not path.exists() or path.read_bytes()==raw,'Immutable local review differs')
    path.write_bytes(raw)
    print(json.dumps(dict(status='PASS',review=pin(path),counts=counts,hostile_controls=hostile),indent=2,sort_keys=True))

if __name__=='__main__':main()
