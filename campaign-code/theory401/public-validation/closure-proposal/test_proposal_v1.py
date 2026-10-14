"""Actual-input closure adapter checks; no public API or authoritative writes."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import ast,json,gzip,runpy,copy
R=next(p for p in Path(__file__).resolve().parents if (p/'apoly').is_dir()and(p/'AGENTS.md').is_file())
D=Path(__file__).resolve().parent

def read(p):
 raw=(R/p).read_bytes();return json.loads(gzip.decompress(raw)if str(p).endswith('.gz')else raw)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def need(ok,why):
 if not ok:raise AssertionError(why)

old=R/'campaign-code/theory401/publication-engineering/finish_campaign_v7.py';new=D/'finish_campaign_v8.py'
a,b=ast.parse(old.read_text()),ast.parse(new.read_text())
def guards(tree):
 return Counter(ast.dump(n,include_attributes=False)for n in ast.walk(tree)if isinstance(n,ast.Call)and isinstance(n.func,ast.Name)and n.func.id in {'need','zero'})
oldguards,newguards=guards(a),guards(b);need(not(oldguards-newguards),'An existing v7 guard was removed or weakened')
m=runpy.run_path(str(new));records=[]
def reject(name,call):
 try:call()
 except (ValueError,AssertionError,KeyError)as e:records.append(dict(name=name,status='rejected',reason=str(e)));return
 raise AssertionError('Hostile accepted: '+name)

runtime=read('campaign-code/theory401/review-runtime/review-v1.json');native=read('campaign-code/theory401/review-runtime/native-api-review-v1.json');public=read('campaign-code/theory401/root/public-validation/review-v1.json');capture=m['load_capture']()
f=m['runtime_with_native_counts'];merged=f(runtime,native,public,capture)
keys=['new_native_rules','new_native_interfaces','inherited_Source_rules','inherited_Source_interfaces','current_entrypoint_rule_union','current_entrypoint_interface_union']
need(set(merged)-set(runtime)==set(keys),'Projection added fields other than six missing counts')
need(all(merged[k]==v for k,v in runtime.items()),'Projection changed sealed runtime fields')
need(merged is not runtime,'Projection mutated original dictionary')
for k in keys:reject('runtime-conflict-'+k,lambda k=k:f({**runtime,k:merged[k]+1},native,public,capture))
reject('runtime-boolean-zero',lambda:f({**runtime,'new_native_rules':False},native,public,capture))
reject('native-capture-mismatch',lambda:f(runtime,{**native,'inherited_Source_rules':426},public,capture))
reject('public-native-mismatch',lambda:f(runtime,native,{**public,'current_entrypoint_rule_union':429},capture))
reject('supporting-engine-mismatch',lambda:f(runtime,{**native,'local_supporting_engine_rules':26},public,capture))
reject('native-schema-mismatch',lambda:f(runtime,{**native,'schema':'Unknown'},public,capture))

contract=read('campaign-code/theory401/root/publication-contract-v1.json');pub=read('theory401-scoped-math-publication-v1.json');cfg=read('theory401-search-current-v1.json');roles=read('campaign-code/theory401/root/input-versions-v1.json')['inputs'];assembly=read(roles['record_assembly']['path']);works=[w['number']for w in assembly['work_groups']];coords=read('theory401-coordinate-delta.json');count_result=m['count_routing'](contract,pub,capture,cfg,merged,None,75,212,works,coords['new_count'])
need(count_result['scoped_records']==75 and count_result['checked_services_total']==212 and count_result['work_count']==16,'Actual direct count_routing failed')

q=read('campaign-code/theory401/root/count-semantics-qualification-v1.json');cov=read(q['coverage']['path']);v2=read(q['qualified_coverage']['path']);hist=read(q['historical_context_inventory']['path']);opening=read(q['opening_operative_view']['path']);life=read(q['local_debt_lifecycle']['path']);admission=read(q['binding_completion_admission']['path'])
for key in ['coverage','qualified_coverage','historical_context_inventory','opening_operative_view','local_debt_lifecycle','binding_completion_admission']:need(pin(q[key]['path'])==q[key],'Current qualification pin mismatch: '+key)
g=m['qualified_coverage_counts'];context_result=g(q,cov,v2,hist,opening,life,admission)
need(context_result['successor_completed_bindings']==125 and context_result['successor_completed_contexts']==176,'Binding/context distinction failed')
need(context_result['new_completed_bindings']==29 and context_result['new_completed_contexts']==80,'New binding/context distinction failed')
reject('old125-context-header-in-both-current-views',lambda:g({**q,'completed_contexts':125},cov,{**v2,'successor_completed_contexts':125},hist,opening,life,admission))
reject('qualified-view-only125-contexts',lambda:g(q,cov,{**v2,'successor_completed_contexts':125},hist,opening,life,admission))
reject('opening-successor-contexts-conflated',lambda:g({**q,'opening_investigation_contexts':5131},cov,v2,hist,opening,life,admission))
reject('adoption-still-required',lambda:g(q,cov,{**v2,'root_adoption_required':True},hist,opening,life,admission))
changed_rows=list(cov['rows']);changed_rows[0]={**changed_rows[0],'all_context_indices':[]};changed_cov={**cov,'rows':changed_rows};changed_v2={**v2,'rows':changed_rows}
reject('matching-views-but-false-context-identities',lambda:g(q,changed_cov,changed_v2,hist,opening,life,admission))
reject('changed-only-current-mathematical-row',lambda:g(q,cov,changed_v2,hist,opening,life,admission))
for ref in [native,q,public]:m['checked_pin_tree'](ref)
need(m['PLANNED']=={}and m['APPLY']is False,'Tests unexpectedly requested closure writes')
result=dict(schema='Theory401ClosureV8ProposalValidation-v1',status='PASS',implementation=pin(new),predecessor=pin(old),direct_actual_count_routing=count_result,derived_actual_context_counts=context_result,original_need_zero_guard_occurrences_preserved=sum(oldguards.values()),hostile_rejections=records,hostile_count=len(records),native_projection_fields=keys,service_runtime_unmodified=True,qualified_rows_unchanged=True,all_current_input_pins_checked=True,public_invocations=0,authoritative_writes=0,automatic_promotions=0)
(D/'validation-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps({k:result[k]for k in ['status','direct_actual_count_routing','derived_actual_context_counts','original_need_zero_guard_occurrences_preserved','hostile_count']},indent=2))
