"""Theory415 complete, advisory continuity assembly. No authoritative writes.
The exact primary predicates/probes remain referenced; consumer association
never supplies independent execution credit or a completed original adapter.
"""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
from collections import defaultdict,Counter
import argparse,gzip,json,re
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;D='campaign-code/theory415/';P=str(O.relative_to(R))+'/'
cache={};pins={};plan={};serializations={}
def canon(j):return (json.dumps(j,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()
def raw(p):return plan[p]if p in plan else(R/p).read_bytes()
def pin(p):
 if isinstance(p,dict):
  assert pin(p['path'])=={k:p[k]for k in ('path','bytes','sha256')};return {k:p[k]for k in ('path','bytes','sha256')}
 if p not in pins:
  b=raw(p);pins[p]=dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 return pins[p]
def read(p):
 if isinstance(p,dict):p=pin(p)['path']
 if p not in cache:
  b=raw(p);cache[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return cache[p]
def ref(p,q=''):return dict(manifest=pin(p),json_pointer=q,full_record_preserved=True)
def normalize_refs(x):
 if isinstance(x,list):return[normalize_refs(v)for v in x]
 if not isinstance(x,dict):return x
 r={k:normalize_refs(v)for k,v in x.items()}
 if {'path','bytes','sha256'}<=r.keys() and Path(r['path']).is_absolute():
  original=Path(r['path']);b=original.read_bytes();assert len(b)==r['bytes']and sha256(b).hexdigest()==r['sha256']
  if original.is_relative_to(R):r['path']=str(original.relative_to(R))
  elif original.is_relative_to(R.parent/'openai'/'math'):r['path']='../openai/math/'+str(original.relative_to(R.parent/'openai'/'math'))
  elif original.is_relative_to(R.parent/'poly-assist'/'sources'):r['path']='../poly-assist/sources/'+str(original.relative_to(R.parent/'poly-assist'/'sources'))
  else:raise ValueError(('Unrecognized absolute evidence root',str(original)))
 return r
def resolve(r):
 j=read(r['manifest'])
 for k in r['json_pointer'].split('/')[1:]:j=j[int(k)]if isinstance(j,list)else j[k.replace('~1','/').replace('~0','~')]
 return j
def save(stem,j,gz=False):
 decoded=canon(j);b=gzip.compress(decoded,compresslevel=9,mtime=0)if gz else decoded
 assert len(b)<100_000_000 and (gzip.decompress(b)if gz else b)==decoded and json.loads(decoded)==j
 p=P+stem+'-v1.json'+('.gz'if gz else'');plan[p]=b;serializations[p]=dict(codec='gzip-canonical-json'if gz else'canonical-json',stored_bytes=len(b),decoded_bytes=len(decoded),decoded_sha256=sha256(decoded).hexdigest(),exact_decoded_bytes_preserved=True,parsed_value_equality=True,decimal_byte_cap=100_000_000);return pin(p)
def pair(r):return r['commitment_id'],r['facet_id']
def skey(r):
 sid=r.get('source_id',r.get('id'));kind=r.get('source_kind')or('literal'if type(sid)is int or str(sid).isdecimal()else'supplemental')
 return kind,int(sid)if kind=='literal'else sid
def rows(p,key='rows'):
 j=read(p);return [(r,ref(p,'/'+key+'/'+str(i)))for i,r in enumerate(j[key])]
def pick(r,*ks):
 for k in ks:
  if r.get(k) is not None:return r[k]
 raise KeyError((ks,list(r)))
def fieldref(rr,k):return dict(manifest=rr['manifest'],json_pointer=rr['json_pointer']+'/'+k,full_record_preserved=True)
def consumer_argument(rr):
 r=resolve(rr)
 statement=[k for k in ('receiver_comparison','receiver_local_probe','source_specific_receiver_comparison','source_hypothesis_probe','receiver_local_comparison','new_receiver_local_probe','receiver_local_statement','changed_receiver_attempt','new_receiver_local_result','new_consumer_result','new_changed_receiver_statement','changed_receiver_result','new_receiver_local_result','current_receiver_comparison','current_receiver_result')if k in r]
 remaining=[k for k in ('remaining_original_interface','remaining_original_receiver_input','remaining_marked_source_receiver_input','exact_new_remaining_operand','current_remaining_operand','remaining_operand','remaining_exact_consumer_question','receiver_comparison','new_question_specific_mechanism_passes','remaining_original_interface','remaining_original_receiver_input','remaining')if k in r]
 assert statement and remaining,(rr,list(r))
 return dict(actual_primary_argument=rr,receiver_local_statement_refs=[fieldref(rr,k)for k in statement],exact_original_interface_residual_refs=[fieldref(rr,k)for k in remaining],consumer_ordinal_is_not_producer_equivalence=True,root_current_producer_precedence=precedence,independent_reviews=reviews,full_original_predicate_supplied=False,independent_execution_credit=0)
ap=argparse.ArgumentParser();ap.add_argument('--selected',required=True);ap.add_argument('--math',required=True);ap.add_argument('--review',action='append',required=True);ap.add_argument('--runtime-packet',required=True);ap.add_argument('--precedence',required=True);ap.add_argument('--historical',required=True);ap.add_argument('--notes',required=True);ap.add_argument('--context-roles',required=True);ap.add_argument('--closure-review',required=True);ap.add_argument('--binding-admission');ap.add_argument('--extra-questions',action='append',default=[]);ap.add_argument('--extra-sources',action='append',default=[]);ap.add_argument('--blind-handoff',required=True);ap.add_argument('--blind-qualification',required=True);ap.add_argument('--geometry-supplement');ap.add_argument('--apply',action='store_true');a=ap.parse_args()
I=read(D+'root/opening/inventory-v1.json');IN=I['complete_inputs'];S=read(D+'root/execution-scope-v1.json');C=read(a.selected)['records'];assert [c['ordinal']for c in C]==list(range(1,90)), 'Selected JSON pointer positions must equal declared ordinals';cp=pin(a.selected);by={c['ordinal']:c for c in C}
assert list(by)==list(range(1,90))and all(c['root_adjudicated']and not c['full_parent_closed']for c in C)
math=pin(a.math);reviews=[pin(x)for x in a.review];sem=pin(P+'semantic-review-v1.md');precedence=pin(a.precedence);historical=pin(a.historical);notes=pin(a.notes);contextroles=pin(a.context_roles);closure_review=pin(a.closure_review);blindaliases=read(a.blind_qualification).get('aliases',{})
assert read(a.context_roles)['root_adjudicated'] is True
closure_data=read(closure_review)
closure_count=closure_data.get('new_whole_binding_closures',closure_data.get('whole_binding_closures'))
assert type(closure_count)is int and closure_count>=0
admission_ref=pin(a.binding_admission)if a.binding_admission else None
admission=read(admission_ref)if admission_ref else None
assert (admission is not None)==(closure_count>0)
additions=[]if admission is None else deepcopy(admission['completed_bindings'])
assert len(additions)==closure_count
if admission is not None:
 assert admission['root_adjudicated']is True and admission['automatic_promotions']==0 and admission['selected_records']==cp and admission['independent_review']==closure_review
 assert closure_data['accepted_bindings']==additions and closure_data['recommendation']=='ACCEPT-EXACT-LITERAL-BINDINGS'
closed_by={pair(r):r for r in additions};assert len(closed_by)==len(additions)
closed=set(closed_by);closed_index={pair(r):i for i,r in enumerate(additions)}
ord_by_id={r['id']:r['ordinal']for r in C}
def closure_ref(k):return ref(admission_ref,'/completed_bindings/'+str(closed_index[k]))
def current_ns(b,t):return [ord_by_id[rid]for rid in closed_by[pair(b)]['record_ids']]if pair(b)in closed else t['current_changed_producer_test_ordinals']
primary_qualification_refs=[pin(P+'selected-record-qualification-review-v2.json'),pin(P+'runtime-current-admission-qualification-v2.json')]+[pin(D+x)for x in ['integral-history/precedence-and-current-qualifications-v1.json','analytic/current-qualification-review-v1.json','geometry/advisory-packet-v1.json','root/marking/current-producer-precedence-v1.json','root/current-producer-precedence-v1.json']]+[pin(a.blind_qualification)]+([pin(a.geometry_supplement)]if a.geometry_supplement else[])
RP=read(a.runtime_packet)
for r in [RP.get('metadata_qualification'),RP.get('roles',{}).get('qualification'),RP.get('roles',{}).get('scope')]:
 if r is not None:primary_qualification_refs.append(pin(r))
operative_runtime_roles=read(contextroles)['roles'].get('runtime_roles')or pin(D+'runtime/publication-role-map-v1.json')
if operative_runtime_roles:
 pin(operative_runtime_roles);ort=read(operative_runtime_roles)
 for r in [ort.get('qualification'),ort.get('roles',{}).get('qualification'),ort.get('roles',{}).get('scope')]:
  if r is not None:primary_qualification_refs.append(pin(r))
role_by_n={n:r for r,ns in I['role_test_ordinals'].items()for n in ns}
oldbind=read(IN['complete_binding_handoff'])['rows'];oldroute=read(IN['complete_receiver_routing'])['rows'];oldvariants=read(IN['complete_literal_variants'])['rows'];ctx=IN['complete_context_inventory'];contexts=read(ctx)['contexts'];oldport=read(IN['successor_test_portfolio']);oldsrc=read(IN['source_followups']);HD=read(IN['new_discovery_handoff']);oldsource=read(IN['source_consumer_probes'])['rows'];life=read(S['local_debt_lifecycle']);completed=deepcopy(life['completed_bindings'])
assert(len(oldbind),len(oldvariants),len(contexts),len(completed),len(HD['questions']),len(oldsource))==(2299,601,5353,155,767,761)
assert len(oldsrc['source_actions'])==46 and len(oldsrc['additional_source_followups'])==98
pairs={pair(r)for r in oldbind};priorclosed={pair(r)for r in oldbind if r['facet_closed']};assert len(priorclosed)==24;operative=pairs-priorclosed;assert closed<=operative;completed+=additions;assert operative=={tuple(x)for x in read(S['operative_binding_view'])['operative_pairs']};allclosed=closed|priorclosed
ctxby=defaultdict(list)
for i,r in enumerate(contexts):ctxby[pair(r)].append(i)
assert sum(len(ctxby[k])for k in operative)==5070
pending_pairs=operative-closed;pending_count=len(pending_pairs);pending_facets=len({f for c,f in pending_pairs});active_contexts=sum(len(ctxby[k])for k in pending_pairs);completed_contexts=len(contexts)-active_contexts;total_completed=len(completed)
oldidx={pair(r):i for i,r in enumerate(oldbind)}
def selected(n,field=None):return ref(cp,'/records/'+str(n-1)+('/'+field if field else''))
BIDOMAIN_TESTS={1,3,28,35,37,54,55,56,58,60,61,65,66,67,70,72,75}
bidomain_review=pin(P+'bidomain-delay-review-packet-v1.json')
bidomain_consumers=read(P+'bidomain-delay-consumer-addenda-v1.json')['rows'];bidomain_by={r['consumer_test_ordinal']:i for i,r in enumerate(bidomain_consumers)}
def delay_addenda(ns):return [dict(root_admission=pin(D+'root/bidomain-delay-admission-v1.json'),independent_review=bidomain_review,actual_receiver_comparisons=[ref(P+'bidomain-delay-consumer-addenda-v1.json','/rows/'+str(bidomain_by[n]))for n in sorted(set(ns)&BIDOMAIN_TESTS)],matched_consumer_test_ordinals=sorted(set(ns)&BIDOMAIN_TESTS),completed_input='Actual same B has delayed positive doubly stochastic kernels and sampled entropy contraction for t>=3; explicit negative heat entry exists at t=b/144.',remaining_original_interface='The existing original receiver predicate and state/clock/geometry comparison remain pending. No all-time Markov or instantaneous entropy claim.',independent_execution_credit=0,root_admitted_theorem=True,continuity_adoption_required=True)]if set(ns)&BIDOMAIN_TESTS else[]
METRIC_TESTS=BIDOMAIN_TESTS|{38,39,53,83}
metric_consumers=read(P+'bidomain-metric-consumer-addenda-v1.json')['rows'];metric_by={r['consumer_test_ordinal']:i for i,r in enumerate(metric_consumers)}
def late_addenda(ns):
 result=delay_addenda(ns)
 if set(ns)&METRIC_TESTS:result.append(dict(independent_review=pin(P+'bidomain-metric-review-packet-v1.json'),actual_receiver_comparisons=[ref(P+'bidomain-metric-consumer-addenda-v1.json','/rows/'+str(metric_by[n]))for n in sorted(set(ns)&METRIC_TESTS)],matched_consumer_test_ordinals=sorted(set(ns)&METRIC_TESTS),completed_changed_receiver='Axis-constant graph ratio criterion, specified Hermitian intersection, and named y3 delayed control.',original_noncommuting_matrix_replaced=False,original_full_predicate_closed=False,current_root_admission=pin(D+'root/bidomain-metric-admission-v1.json'),independent_execution_credit=0))
 return result
def qualifiers(ns):return dict(late_current_producer_addenda=late_addenda(ns),root_producer_precedence=precedence,current_historical_qualification_admission=historical,current_context_role_map=contextroles,current_primary_qualifications=primary_qualification_refs,completed_historical_literal_admission=admission_ref,completed_historical_literal_inputs_require_no_reproof=True,current_root_records=[selected(n)for n in ns],independent_reviews=reviews,current_completed_operands_are_inputs=True,older_residual_text_is_historical_not_reasserted=True)
qshared=save('reviewed-donor-guard-decisions',dict(schema='Theory415ReviewedDonorBoundaries-v1',records=[dict(ordinal=c['ordinal'],record_id=c['id'],actual_receiver=c['actual_receiver'],current_statement=c['statement'],guards=c['guards'],remaining_operand=c['remaining_operand'],next_exact_test=c['next_exact_test'],current_selected_record=selected(c['ordinal']))for c in C],current_selected=cp,mathematical_adjudication=math,reviews=reviews,automatic_promotions=0))
# Read the actual, heterogeneous current primary pass schemas.
primaries={};watched=defaultdict(list);allviews={};rolecounts={}
role_files={
 'analytic':[(D+'analytic/literal-results-v1.json.gz','rows'),(D+'analytic/watched-producer-results-v1.json.gz','rows')],
 'integral-history':[(D+'integral-history/literal-facet-handoff-v1.json.gz','rows')],
 'geometry':[(D+'geometry/complete-literal-passes-v1.json','rows')]+([(a.geometry_supplement,'rows')]if a.geometry_supplement else[]),
 'root-marking':[(D+'root/marking/consumer-handoff-v1.json','watched_producer_passes')],
 'root-runtime':[(D+'runtime/runtime-literal-coverage-v1.json','rows')]}
for role,files in role_files.items():
 v=read(I['roles'][role])['literal_binding_obligations'];owned=set(v['owned_literal_binding_indices']);must=set(v['mandatory_literal_binding_indices']);seen=set()
 for p,key in files:
  for r,rr in rows(p,key):
   k=pair(r);idx=oldidx[k];assert idx in must and idx not in seen,(role,idx);seen.add(idx)
   assert r.get('all_context_indices',ctxby[k])==ctxby[k],(role,k)
   allviews[role,k]=rr
   if idx in owned:
    assert k not in primaries;primaries[k]=(role,r,rr)
   else:watched[k].append(dict(role=role,actual_pass=rr))
 assert seen==must,(role,len(seen),len(must),must-seen)
 rolecounts[role]=dict(mandatory=len(must),owned=len(owned),watched=len(must-owned),peer_only=len(v.get('peer_only_owned_bindings',[])))
assert set(primaries)==pairs
# Explicit owner-to-peer joins: preserve the historical owner, with actual peer evidence.
joins=[];joinmap={}
for i,(b,t)in enumerate(zip(oldbind,oldroute)):
 ns=t['current_changed_producer_test_ordinals'];role=primaries[pair(b)][0]
 if not any(role_by_n[n]==role for n in ns):
  donors=sorted({role_by_n[n]for n in ns});refs=[allviews[(r,pair(b))]for r in donors];joinmap[pair(b)]=len(joins)
  joins.append(dict(commitment_id=b['commitment_id'],facet_id=b['facet_id'],current_array_index=i,historical_owner=role,inherited_completed_input=pair(b)in priorclosed,historical_completion=deepcopy(b.get('current_literal_completion'))if pair(b)in priorclosed else None,new_proof_or_completion_credit=0,current_donor_ordinals=ns,actual_current_peer_passes=refs,historical_owner_pass=primaries[pair(b)][2],original_completion_test=b['original_completion_test'],current_reviewed_producers=[selected(n)for n in ns],original_receiver_interface_supplied=False,independent_execution_credit=0,automatic_promotions=0))
joinp=save('current-crosslane-donor-joins',dict(schema='Theory415CurrentCrosslaneDonorJoins-v1',rows=joins,all_peer_only_owners_conserved=True,automatic_promotions=0))
histp=save('historical-analytic-current-peer-handoff',dict(schema='Theory415HistoricalOwnerCurrentPeerHandoff-v1',rows=[r for r in joins if r['historical_owner']=='analytic'],all_owner_roles_in_complete_join=joinp,root_adoption_required=True,independent_execution_credit=0,automatic_promotions=0))
# Literal variants retain the original query and completion text, not previous donor snapshots.
variants=[];vmap={}
for i,v in enumerate(oldvariants):
 rr={k:deepcopy(v[k])for k in ('facet_id','literal_question','literal_completion_test','inherited_completed_literal_clauses','exact_remaining_literal_clauses')if k in v};rr.update(inherited_literal_variant=ref(IN['complete_literal_variants'],'/rows/'+str(i)),complete_literal_question_answered=False,completed_binding_pairs_for_this_predicate=[],current_executable_missing_inputs_are_separate=True,remaining_literal_field_is_historical_full_predicate=True,current_operative_qualification=qualifiers([]),automatic_promotions=0)
 variants.append(rr);vmap[(v['facet_id'],canon(v['literal_question']),canon(v['literal_completion_test']))]=i
assert len(vmap)==601
variant_ns=defaultdict(set)
for b,t in zip(oldbind,oldroute):
 vi=vmap[(b['facet_id'],canon(b['original_question']),canon(b['original_completion_test']))];variant_ns[vi].update(current_ns(b,t))
for i,v in enumerate(variants):
 ns=sorted(variant_ns[i]);v.update(late_current_producer_addenda=late_addenda(ns),current_completed_components_are_inputs=[selected(n,'statement')for n in ns],current_remaining_interfaces=[selected(n,'remaining_operand')for n in ns],operative_current_remaining_literal_clauses=[dict(ordinal=n,actual_receiver_ref=selected(n,'actual_receiver'),remaining_operand_ref=selected(n,'remaining_operand'),guard_refs=selected(n,'guards'))for n in ns],exact_original_predicate_remains_the_completion_test=True,independent_whole_binding_review=closure_review)
for i,v in enumerate(variants):
 if oldvariants[i].get('complete_literal_question_answered'):
  variants[i]=deepcopy(oldvariants[i]);continue
 occurrences=[(j,b)for j,b in enumerate(oldbind)if vmap[(b['facet_id'],canon(b['original_question']),canon(b['original_completion_test']))]==i]
 v['completed_binding_pairs_for_this_predicate']=[dict(commitment_id=b['commitment_id'],facet_id=b['facet_id'],exact_completion=closure_ref(pair(b)))for j,b in occurrences if pair(b)in closed]
 v['complete_literal_question_answered']=bool(occurrences)and all(pair(b)in closed for j,b in occurrences)
 if v['complete_literal_question_answered']:
  v['current_remaining_interfaces']=[];v['operative_current_remaining_literal_clauses']=[];v['current_completed_literal_proofs']=[closure_ref(pair(b))for j,b in occurrences]
 v['all_current_binding_occurrences']=[dict(current_array_index=j,commitment_id=b['commitment_id'],facet_id=b['facet_id'],all_context_indices=ctxby[pair(b)],actual_primary_receiver_pass=primaries[pair(b)][2],all_watched_passes=watched[pair(b)])for j,b in occurrences]
 v['current_semantic_coverage_rule']='Read the exact original predicate and all current primary/watched receiver arguments under operative root precedence; completed local clauses are inputs, historical residual prose is not reasserted.'
vp=save('literal-variant-adjudications',dict(schema='Theory415LiteralVariantAdjudications-v1',rows=variants,original_predicates_unchanged=True,automatic_promotions=0))
bindings=[];routing=[]
keep=['binding_index','commitment_id','facet_id','original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref','literal_question_and_guard_input','registered_required_producer','question_display_kind','completion_display_kind','query_sha256']
for i,(b,t)in enumerate(zip(oldbind,oldroute)):
 k=pair(b)
 if k in priorclosed:
  prior=deepcopy(b);prior.update(current_crosslane_join=ref(joinp,'/rows/'+str(joinmap[k]))if k in joinmap else None,current_completed_input_consumption_pass=primaries[k][2],current_completed_input_watched_passes=watched[k],inherited_completed_binding=ref(IN['complete_binding_handoff'],'/rows/'+str(i)),completed_input_reproof_credit=0);bindings.append(prior);routing.append(deepcopy(t));continue
 role,primary,pr=primaries[k];ns=current_ns(b,t);vi=vmap[(b['facet_id'],canon(b['original_question']),canon(b['original_completion_test']))]
 r={f:deepcopy(b[f])for f in keep if f in b};arg=dict(actual_primary_receiver_pass=pr,actual_watched_receiver_passes=watched[k],qualified_current_producers=[selected(n)for n in ns],late_current_producer_addenda=late_addenda(ns),literal_variant_adjudication=ref(vp,'/rows/'+str(vi)),semantic_review=sem,full_original_predicate_supplied=False,changed_producer_is_not_original_receiver_map=True,independent_execution_credit=0,independent_whole_binding_review=closure_review)
 r.update(current_array_index=i,all_context_indices=ctxby[k],inherited_complete_coverage=ref(IN['complete_binding_handoff'],'/rows/'+str(i)),lane=role,actual_primary_receiver_pass=pr,current_watched_producer_passes=watched[k],current_crosslane_join=ref(joinp,'/rows/'+str(joinmap[k]))if k in joinmap else None,current_scoped_candidate_inputs=[selected(n)for n in ns],current_completed_clause_inputs=[selected(n,'statement')for n in ns],current_precise_scoped_residuals=[selected(n,'remaining_operand')for n in ns],current_producer_change_reconciliation=qualifiers(ns),current_primary_qualification_refs=reviews+primary_qualification_refs,receiver_local_argument=arg,receiver_local_primary_argument=arg,current_residual=dict(original_completion_test=b['original_completion_test'],historical_full_unclosed_literal_predicate=True,current_primary_remaining=[dict(ordinal=n,remaining_operand_ref=selected(n,'remaining_operand'),next_exact_test_ref=selected(n,'next_exact_test'))for n in ns],literal_variant_precedence=ref(vp,'/rows/'+str(vi)),historical_residual_is_not_reasserted_as_current=True,lifecycle_closed=False),missing_registered_producer=dict(original_registered_required_producer=b.get('registered_required_producer'),current_exact_producers=[dict(registered_commitment_ids=by[n]['parents'],exact_missing_input=by[n]['remaining_operand'],next_exact_probe=by[n]['next_exact_test'])for n in ns]),reopening_conditions=[dict(exact_original_required_input=b['original_completion_test'],current_donor_next_probe_refs=[selected(n,'next_exact_test')for n in ns])],all_parent_level_new_producers=[by[n]['id']for n in ns],prospective_attempt_accepted=False,root_substantive_attempt_adjudication_required=True,original_literal_guard_executed=False,independent_experiment_per_binding=False,facet_closed=False,broader_parent_closed=False,automatic_promotions=0)
 if k in closed:
  r.update(facet_closed=True,full_original_predicate_supplied=True,current_literal_completion=closure_ref(k),exact_completed_literal_predicate=closed_by[k]['literal_completion_test'],historical_primary_pass_does_not_supply_completion=True)
  r['receiver_local_argument'].update(full_original_predicate_supplied=True,exact_completion=closure_ref(k),historical_primary_pass_is_not_closure_proof=True)
  r['current_residual'].update(historical_full_unclosed_literal_predicate=False,current_primary_remaining=[],lifecycle_closed=True,completed_literal_proof_ref=closure_ref(k),current_scoped_donor_residual_is_a_distinct_question=True)
  r['missing_registered_producer']=dict(original_registered_required_producer=b.get('registered_required_producer'),status='completed-exact-literal-input',completed_by=closure_ref(k),current_exact_producers=[])
  r['current_precise_scoped_residuals']=[];r['reopening_conditions']=deepcopy(closed_by[k]['reopening_conditions'])
 bindings.append(r);rt=deepcopy(t);rt.update(current_array_index=i,actual_primary_pass=pr,current_changed_producer_test_ordinals=ns,whole_binding_closed=k in closed,automatic_promotions=0);
 if k in closed:rt.update(inherited_current_changed_producer_test_ordinals=t['current_changed_producer_test_ordinals'],current_literal_completion=closure_ref(k),historical_primary_pass_is_not_closure_proof=True)
 routing.append(rt)
rp=save('literal-routing-repair',dict(schema='Theory415LiteralRoutingRepair-v1',rows=routing,current_selected=cp,automatic_promotions=0),True)
parents=[]
for qi,q in enumerate(S['questions']):
 inds=[i for i,r in enumerate(bindings)if r['commitment_id']==q['commitment_id']];ns=sorted({n for i in inds for n in routing[i]['current_changed_producer_test_ordinals']})
 parents.append(dict(commitment_id=q['commitment_id'],original_question=q['question'],completion_test=q['completion_test'],full_original_parent_ref=ref(D+'root/execution-scope-v1.json','/questions/'+str(qi)),current_array_indices=inds,current_pending_array_indices=[i for i in inds if pair(bindings[i])not in allclosed],completed_literal_inputs=[closure_ref(pair(bindings[i]))for i in inds if pair(bindings[i])in closed],inherited_completed_literal_inputs=[deepcopy(oldbind[i]['current_literal_completion'])for i in inds if pair(bindings[i])in priorclosed],all_facet_ids=sorted({bindings[i]['facet_id']for i in inds}),all_context_indices=sorted({x for i in inds for x in bindings[i]['all_context_indices']}),receiver_local_argument=dict(actual_binding_passes=[bindings[i]['actual_primary_receiver_pass']for i in inds],semantic_review=sem,current_reviewed_producers=[selected(n)for n in ns],original_parent_and_every_facet_retained=True),reviewed_changed_candidate_ordinals=ns,donor_candidates=[by[n]['id']for n in ns],whole_parent_closed=False,independent_experiment_per_binding=False,automatic_promotions=0))
pp=save('parent-substantive-passes',dict(schema='Theory415FreshParentInvestigations-v1',parents=parents,current_qualified_candidates=cp,automatic_promotions=0));parentidx={r['commitment_id']:i for i,r in enumerate(parents)}
for r in bindings:
 if pair(r)not in priorclosed:r['exact_parent_investigation']=ref(pp,'/parents/'+str(parentidx[r['commitment_id']]))
bp=save('complete-binding-supplement',dict(schema='Theory415AdvisoryCompleteReceiverCoverage-v1',rows=bindings,bindings=2299,parents=63,facets=562,historical_contexts=5353,opening_active_contexts=5070,active_contexts=active_contexts,opening_completed_inputs=155,completed_inputs=total_completed,completed_input_contexts=completed_contexts,source_actions=46,current_selected=cp,shared_current_donor_table=qshared,shared_parent_investigations=pp,literal_routing_repair=rp,current_qualification=math,context_inventory=ctx,new_whole_binding_closures=closure_count,binding_completion_admission=admission_ref,independent_binding_experiment_claims=0,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0),True)
completion_rows=[]
prior_completion=read('campaign-code/theory414/review-continuity/binding-completion-audit-v1.json.gz')['rows']
for bi,(b,t)in enumerate(zip(bindings,routing)):
 if pair(b)in priorclosed:
  prior=deepcopy(prior_completion[bi]);prior.update(current_completed_input_consumption_pass=primaries[pair(b)][2],current_completed_input_watched_passes=watched[pair(b)],new_proof_credit=0);completion_rows.append(prior);continue
 role,primary,pr=primaries[pair(b)];ns=t['current_changed_producer_test_ordinals']
 localkeys=[k for k in ('exact_remaining_literal_clauses','receiver_local_argument','receiver_local_comparisons','receiver_local_predicate_comparison','remaining_clause_refs','remaining_original_receiver_input','remaining_operand','current_receiver_comparisons')if k in primary]
 assert localkeys, (role,list(primary))
 completion_rows.append(dict(commitment_id=b['commitment_id'],facet_id=b['facet_id'],current_array_index=b['current_array_index'],binding_index=b['binding_index'],exact_operative_original_question=b['original_question'],exact_operative_original_completion_test=b['original_completion_test'],all_context_indices=b['all_context_indices'],current_completed_producer_clauses=[selected(n,'statement')for n in ns],actual_primary_clause_comparison=pr,exact_current_primary_clause_fields=[fieldref(pr,k)for k in localkeys],watched_current_producer_passes=b['current_watched_producer_passes'],current_scoped_missing_inputs=[]if pair(b)in closed else[selected(n,'remaining_operand')for n in ns],registered_required_producer=b.get('registered_required_producer'),literal_variant=b['receiver_local_argument']['literal_variant_adjudication'],independent_whole_binding_review=closure_review,root_mathematical_adjudication=math,current_context_role_map=contextroles,current_qualification=qualifiers(ns),full_predicate_proof_required=True,closure_inferred_from_counts_or_proposal_absence=False,whole_literal_predicate_closed=pair(b)in closed,exact_literal_completion=closure_ref(pair(b))if pair(b)in closed else None,broader_parent_closed=False,automatic_promotions=0))
completionaudit=save('binding-completion-audit',dict(schema='Theory415ExactOperativeBindingCompletionAudit-v1',rows=completion_rows,selected_records=cp,opening_operative_view=S['operative_binding_view'],independent_whole_binding_review=closure_review,current_primary_qualifications=primary_qualification_refs,automatic_promotions=0),True)
targets={c['id']:dict(existing_bindings=[],cross_line_guard_bindings=[],parent_question_guards=[dict(commitment_id=q['commitment_id'],question=q['question'],completion_test=q['completion_test'],guard=c['remaining_operand'])for q in S['questions']if q['commitment_id']in c['parents']],completed_subtests=[c['statement']],remaining_operand=c['remaining_operand'],next_action=c['next_exact_test'],qualifications=c['guards'],new_pending_records=[],full_parent_closed=False,automatic_promotions=0)for c in C}
for r,t in zip(bindings,routing):
 if pair(r)in allclosed:continue
 for n in t['current_changed_producer_test_ordinals']:targets[by[n]['id']]['cross_line_guard_bindings'].append(dict(commitment_id=r['commitment_id'],facet_id=r['facet_id'],binding_index=r['binding_index'],current_array_index=r['current_array_index'],all_historical_context_indices=r['all_context_indices'],association_only=True))
res=save('residual-decisions-advisory',dict(schema='Theory415AdvisoryResidualDecisions-v1',residual_targets=targets,selected=cp,new_pending_records=[],all_original_bindings_investigated=True,all_unclosed_bindings_retained=True,explicit_exact_completed_bindings=deepcopy(additions),binding_completion_admission=admission_ref,root_adjudication_required=True,automatic_promotions=0))
# Source identity/consumer joins: do not turn family names into papers.
source_files=[('analytic/source-action-results-v1.json','rows'),('integral-history/source-consumer-passes-v1.json','rows'),('geometry/source-consumer-passes-v1.json','rows'),('root/marking/source-consumer-probes-v1.json','rows'),('runtime/source-consumer-passes-v1.json','rows')]
scviews=defaultdict(list)
for tail,key in source_files:
 for r,rr in rows(D+tail,key):scviews[(*skey(r),r['consumer_test_ordinal'])].append(rr)
expected_source={(*skey(r),r['consumer_test_ordinal'])for r in oldsource};assert set(scviews)==expected_source,(expected_source-set(scviews),set(scviews)-expected_source)
assert len(expected_source)==761
aliases=read(P+'source-alias-identity-evidence-v1.json')['aliases']
oldids={r['id']for r in oldsrc['additional_source_followups']};updates=[];newids=[];newsrc=[]
sourcequal=save('source-authority-qualification',dict(schema='Theory415SourceAuthorityQualification-v1',historical_source_followups=IN['source_followups'],content_identity_audit=pin(P+'source-alias-identity-evidence-v1.json'),current_qualification=math,current_primary_qualifications=primary_qualification_refs,source_identity_aliases=aliases,integral_attribution=pin(D+'integral-history/source-execution-attribution-v1.json'),dedup_rule='Exact same source content/URL or pinned paper identity receives a mechanism/consumer addendum. Family labels do not multiply papers. DLMF gamma/beta chapters are distinct from prior elliptic/hypergeometric chapter receipts.',guards='Every literal proposal and application survives through an explicit identity map. The separate root-Cech followup uses a historically read source body and has zero new-paper discovery credit. Literal source actions13/36 remain canonical for their existing declared mechanisms; root guards distinguish corrected naive Cartier from derived PD, exact cone positivity from Hilbert energy, and stated CM source hypotheses from effective constructions.',automatic_promotions=0))
windows=read(D+'integral-history/exact-source-reads-v1.json')['rows']
def addsource(r,rr,explicit_ns=None):
 rawid=r.get('id',r.get('source_id',r.get('source_action_ordinal')));sid=aliases.get(str(rawid),rawid);kind='literal'if str(sid).isdecimal()else'supplemental';sid=int(sid)if kind=='literal'else sid
 ns=explicit_ns or r.get('consumer_test_ordinals',r.get('candidate_successor_test_ordinals'));assert ns and all(n in by for n in ns),(rawid,ns)
 row=dict(id=sid,source_id=sid,source_kind=kind,literal_source_identity=rawid,consumer_test_ordinals=ns,full_literal_original_source_record=rr,original_source_fields_preserved=True,raw_original_record=deepcopy(r),inherited_source_identity=kind=='literal'or sid in oldids,current_operative_qualification=qualifiers(ns),automatic_promotions=0)
 if 'integral-history' in rr['manifest']['path']:row['exact_current_source_windows']=[ref(D+'integral-history/exact-source-reads-v1.json','/rows/'+str(i))for i,w in enumerate(windows)if str(aliases.get(str(w['source_id']),w['source_id']))==str(sid)]
 updates.append(row)
 if kind=='supplemental'and sid not in oldids and sid not in newids:
  newids.append(sid);newsrc.append(deepcopy(row))
for tail,key in [('analytic/new-source-followups-v1.json','sources'),('integral-history/new-source-followups-v1.json','rows'),('integral-history/additional-source-proposal-v1.json','rows'),('geometry/new-source-followups-v1.json','followups'),('root/marking/new-source-followups-v1.json','additional_source_followups')]:
 for r,rr in rows(D+tail,key):addsource(r,rr)
for r,rr in rows(D+'analytic/new-source-followups-v1.json','source_action_addenda'):addsource(r,rr)
for r,rr in rows(D+'analytic/new-source-followups-v1.json','web_sources'):addsource(r,rr,[8,13,14,41,49,64,87])
for qp in a.extra_sources:
 for r,rr in rows(qp,'rows'):addsource(r,rr)
# Explicit body/version reconciliation preserves original literal source identities.
assert not (set(aliases) & set(newids))
for r in newsrc:
 applications=[u for u in updates if u['source_kind']=='supplemental'and u['id']==r['id']]
 r['consumer_test_ordinals']=sorted({n for u in applications for n in u['consumer_test_ordinals']})
 r['all_current_source_application_refs']=[u['full_literal_original_source_record']for u in applications]
 r['newly_registered_followup_is_not_new_paper_discovery']=True
 r['historical_source_body_first_use']=r['id']=='t415-root-Cech-Cartier-2609.34819'
assert len(newsrc)==7
# Source updates may introduce a new consumer for an old paper; every edge survives.
# Identity audit compares registered identities and explicit version/body provenance.
# A repeated application is retained even when its paper is already registered.
identity_rows=[]
for sid in sorted({(r['source_kind'],str(r['id']))for r in updates}):
 applications=[(i,r)for i,r in enumerate(updates)if(r['source_kind'],str(r['id']))==sid]
 fingerprints=[];web_fingerprints=[]
 for i,r in applications:
  original=resolve(r['full_literal_original_source_record'])
  def source_fingerprints(x):
   if isinstance(x,dict):
    if {'path','bytes','sha256'}<=x.keys()and str(x['path']).startswith('../poly-assist/sources/'):
     pin(x);fingerprints.append({k:x[k]for k in ('path','bytes','sha256')})
    for v in x.values():source_fingerprints(v)
   elif isinstance(x,list):
    for v in x:source_fingerprints(v)
  source_fingerprints(original)
  for wr in r.get('exact_current_source_windows',[]):
   w=resolve(wr); sp=dict(path=w['source_path'],bytes=w['bytes'],sha256=w['sha256']);pin(sp);fingerprints.append(sp)
  if 'root/marking/' in r['full_literal_original_source_record']['manifest']['path']:
   exact=read(D+'root/marking/exact-source-reads-v1.json')
   for sr in exact.get('fresh_reads',exact.get('reads',[])):
    if str(sr.get('source_id',sr.get('id','fonollosa-2609.33491-Kummer-valuation-marking')))!=sid[1]:continue
    source_fingerprints(sr)
    if 'content_bytes' in sr and 'sha256' in sr:web_fingerprints.append(dict(primary_url=sr['primary_url'],bytes=sr['content_bytes'],sha256=sr['sha256'],authority='Pinned primary web content identity; ephemeral local cache is not a durable source path.',exact_read_manifest=pin(D+'root/marking/exact-source-reads-v1.json')))
 unique={p['path']:p for p in fingerprints}
 identity_rows.append(dict(source_kind=sid[0],canonical_source_id=applications[0][1]['id'],application_indices=[i for i,r in applications],exact_primary_application_refs=[r['full_literal_original_source_record']for i,r in applications],source_body_pins=list(unique.values()),web_content_identities=web_fingerprints,inherited_identity=applications[0][1]['inherited_source_identity'],one_identity_multiple_applications=len(applications)>1,version_and_alias_qualification=sourcequal,new_followup_identity_credit=0 if applications[0][1]['inherited_source_identity']else 1,new_paper_discovery_claimed_by_identity_merge=False,historical_body_followup=sid[1]=='t415-root-Cech-Cartier-2609.34819',automatic_promotions=0))
identityaudit=save('source-identity-merge-audit',dict(schema='Theory415SourceIdentityMergeAudit-v1',rows=identity_rows,original_source_followups=IN['source_followups'],inherited_literal_records_exact=True,inherited_supplemental_prefix_exact=True,explicit_aliases=aliases,new_source_ids=newids,source_application_rows=len(updates),new_source_identities=len(newids),catalog_search_alone_is_not_intake=True,automatic_promotions=0))
up=save('current-source-update-universe',dict(schema='Theory415SourceUpdateUniverse-v1',rows=updates,source_identity_aliases=aliases,new_source_identities=len(newids),new_source_ids=newids,all_primary_rows_preserved=True,automatic_promotions=0))
source_rows=[];sourcekeys={}
for i,r in enumerate(oldsource):
 k=(*skey(r),r['consumer_test_ordinal']);n=k[2];sourcekeys[k]=len(source_rows)
 source_rows.append(dict(source_kind=k[0],source_id=k[1],consumer_test_ordinal=n,full_inherited_source_consumer=ref(IN['source_consumer_probes'],'/rows/'+str(i)),primary_source_consumer_pass=next((z for z in scviews[k]if not resolve(z).get('historical_peer_only_owner_consumer',False)),scviews[k][0]),all_primary_source_consumer_views=scviews[k],current_root_record=selected(n),receiver_local_statement=consumer_argument(next((z for z in scviews[k]if not resolve(z).get('historical_peer_only_owner_consumer',False)),scviews[k][0])),remaining_marked_source_receiver_input=dict(original_source_pass=next((z for z in scviews[k]if not resolve(z).get('historical_peer_only_owner_consumer',False)),scviews[k][0]),qualified_donor_residual=selected(n,'remaining_operand'),original_source_question_retained=True),next_receiver_probe=by[n]['next_exact_test'],source_specific_original_question_preserved=True,original_source_predicate_closed=False,independent_execution_credit=0,source_authority_qualification=sourcequal,current_producer_change_reconciliation=qualifiers([n]),automatic_promotions=0))
for i,r in enumerate(updates):
 for n in r['consumer_test_ordinals']:
  k=r['source_kind'],r['id'],n
  if k in sourcekeys:source_rows[sourcekeys[k]].setdefault('current_source_mechanism_updates',[]).append(ref(up,'/rows/'+str(i)))
  else:
   sourcekeys[k]=len(source_rows);source_rows.append(dict(source_kind=k[0],source_id=k[1],consumer_test_ordinal=n,new_source_current_mechanism=ref(up,'/rows/'+str(i)),current_root_record=selected(n),receiver_local_statement=by[n]['statement'],remaining_marked_source_receiver_input=by[n]['remaining_operand'],next_receiver_probe=by[n]['next_exact_test'],source_specific_original_question_preserved=True,original_source_predicate_closed=False,independent_execution_credit=0,source_authority_qualification=sourcequal,current_producer_change_reconciliation=qualifiers([n]),automatic_promotions=0))
scp=save('source-consumer-probes',dict(schema='Theory415SourceConsumerProbes-v1',rows=source_rows,inherited_consumer_pairs=761,new_consumer_pairs=len(source_rows)-761,current_consumer_pairs=len(source_rows),source_authority_qualification=sourcequal,automatic_promotions=0))
sa=[];ss=[]
for kind,key in [('literal','source_actions'),('supplemental','additional_source_followups')]:
 for i,r in enumerate(oldsrc[key]):
  sid=i if kind=='literal'else r['id'];indices=[j for j,x in enumerate(source_rows)if(x['source_kind'],x['source_id'])==(kind,sid)];assert indices
  row=dict(source_action_ordinal=sid if kind=='literal'else None,source_id=sid,original_literal_record=ref(IN['source_followups'],'/'+key+'/'+str(i)),current_consumer_probes=[ref(scp,'/rows/'+str(j))for j in indices],all_original_consumer_questions_retained=True,source_action_closed=False,source_authority_qualification=sourcequal,automatic_promotions=0);(sa if kind=='literal'else ss).append(row)
for r in newsrc:ss.append(dict(source_id=r['id'],new_source_obligation=r,current_consumer_probes=[ref(scp,'/rows/'+str(j))for j,x in enumerate(source_rows)if x['source_id']==r['id']],source_action_closed=False,automatic_promotions=0))
sap=save('source-action-addenda',dict(schema='Theory415SourceActionAddenda-v1',rows=sa,supplemental_source_actions=ss,current_source_update_universe=up,literal_action_count=46,inherited_supplemental_count=98,supplemental_count=98+len(newsrc),new_source_append_only=True,source_consumer_probes=scp,source_authority_qualification=sourcequal,automatic_promotions=0))
sfp=save('source-followups',dict(schema='Theory415AdvisorySourceFollowups-v1',source_actions=deepcopy(oldsrc['source_actions']),additional_source_followups=deepcopy(oldsrc['additional_source_followups'])+newsrc,count=46,inherited_additional_source_count=98,additional_source_count=98+len(newsrc),inherited_exact_source_records=IN['source_followups'],current_source_addenda=sap,current_source_update_universe=up,original_literal_array_unchanged=True,original_supplemental_prefix_unchanged=True,new_sources_appended=newids,source_authority_qualification=sourcequal,root_adoption_required=True,automatic_promotions=0))
# All current discovery edges, including historical-peer duplicates and restored410 IDs.
dviews=defaultdict(list);dbest={};drows={}
for tail in ['analytic/discovery-consumer-results-v1.json.gz','integral-history/discovery-consumer-probes-v1.json.gz','geometry/discovery-consumer-passes-v1.json','root/marking/discovery-consumer-probes-v1.json','runtime/discovery-consumer-passes-v1.json']:
 for r,rr in rows(D+tail):
  did=pick(r,'discovery_id','question_id');n=r['consumer_test_ordinal'];k=did,n;dviews[k].append(rr)
  own=not r.get('historical_peer_only_owner_consumer',False)
  if k not in dbest or own:dbest[k]=rr;drows[k]=r
expected_discovery={(q['id'],n)for q in HD['questions']for n in q['tests']};assert len(expected_discovery)==4022 and set(dviews)==expected_discovery,(expected_discovery-set(dviews),set(dviews)-expected_discovery)
mergep=save('discovery-view-identity-merges',dict(schema='Theory415DiscoveryViewIdentityMerges-v1',rows=[dict(discovery_id=k[0],consumer_test_ordinal=k[1],all_exact_primary_views=v,operative_current_view=dbest[k],views_are_same_identity=True,extra_execution_credit=0)for k,v in sorted(dviews.items())if len(v)>1],complete_unique_pairs=4022,duplicate_rows=sum(len(v)-1 for v in dviews.values()),automatic_promotions=0))
latep=save('late-inherited-discovery-reconciliation',dict(schema='Theory415LateInheritedDiscoveryConservation-v1',rows=[],complete_current_view_used=IN['new_discovery_handoff'],predecessor_reconciliation=IN['predecessor_late_discovery_reconciliation'],all767_groups_and4022_consumers_have_current_primary_passes=True,late_missing_current_consumers=0,recovered410_ids_retained=['t410-catalog-Chow-equality-witness-output','t410-uniform-recorder-cost-and-native-lowering'],automatic_promotions=0))
IC=[];discoveries=[];audit=[]
for qi,d in enumerate(HD['questions']):
 ns=d['tests'];consumer={}
 for n in ns:
  k=d['id'],n;er=ref(IN['new_discovery_handoff'],'/questions/'+str(qi)+'/declared_primary_next_questions_by_consumer/'+str(n));cr=ref(IN['new_discovery_handoff'],'/questions/'+str(qi));ix=len(IC)
  IC.append(dict(discovery_id=d['id'],consumer_test_ordinal=n,historical_question=cr,exact_inherited_consumer_question=er,primary_substantive_consumer_pass=dbest[k],all_primary_consumer_views=dviews[k],current_selected_record=selected(n),actual_current_result=consumer_argument(dbest[k]),receiver_specific_guards=by[n]['guards'],remaining_consumer_operand=dict(primary_scoped_residual=consumer_argument(dbest[k])['exact_original_interface_residual_refs'],qualified_donor_residual=selected(n,'remaining_operand'),exact_original_consumer_question=er),next_exact_test=by[n]['next_exact_test'],all_inherited_question_components_preserved=True,completed_current_inputs_are_not_missing=True,original_consumer_interface_supplied=False,replay_completed_proofs_as_new_work=False,independent_execution_credit=0,whole_parent_closed=False,current_producer_change_reconciliation=qualifiers([n]),automatic_promotions=0))
  consumer[str(n)]=dict(exact_inherited_consumer_question=er,actual_current_consumer_pass=dbest[k],all_current_consumer_views=dviews[k],qualified_current_donor=selected(n),next_original_receiver_probe=selected(n,'next_exact_test'),current_missing_original_interface=dict(primary_scoped_residual=consumer_argument(dbest[k])['exact_original_interface_residual_refs'],qualified_donor_residual=selected(n,'remaining_operand'),exact_original_consumer_question=er),completed_current_inputs_are_not_missing=True,consumer_scoped_argument_must_be_read=dbest[k],consumer_ordinal_is_not_producer_equivalence=True)
 discoveries.append(dict(id=d['id'],tests=deepcopy(ns),origin='inherited-complete-current-consumers',historical_discovery=ref(IN['new_discovery_handoff'],'/questions/'+str(qi)),declared_primary_next_questions_by_consumer=consumer,next_exact_test='Consume the completed Theory415 operands under the root-qualified receiver guards and the exact source/discovery consumer argument. Execute the original interface or its specified missing-producer probe; retain all original broader predicates.',current_qualified_consumer_operands=[selected(n)for n in ns],evidence=[dbest[(d['id'],n)]for n in ns],current_producer_change_reconciliation=qualifiers(ns)))
 audit.append(dict(id=d['id'],origin='opening-inherited',disposition='preserved-exact-identity',consumer_test_ordinals=ns,new_discovery_credit=0))
icp=save('inherited-discovery-consumer-results',dict(schema='Theory415InheritedDiscoveryConsumerResults-v1',rows=IC,discoveries=767,consumer_pairs=4022,current_selected=cp,all_inherited_consumers_preserved=True,discovery_view_identity_merges=mergep,automatic_promotions=0))
newinventory=[]
def adddiscovery(r,rr,lane):
 ns=pick(r,'consumer_test_ordinals','consumers','mandatory_successor_consumer_tests','consumer_tests','candidate_successor_test_ordinals');question=pick(r,'next_exact_test','cheapest_test','question','next_question');assert ns and all(n in by for n in ns)
 literal_did=r['id'];did=blindaliases.get(literal_did,literal_did);found=next((d for d in discoveries if d['id']==did),None)
 if found:
  found.setdefault('current_question_addenda',[]).append(dict(full_record=rr,full_new_question_and_guards=normalize_refs(deepcopy(r)),literal_primary_id=literal_did,current_next_exact_test=question,consumer_test_ordinals=ns))
  for n in ns:
   if n not in found['tests']:found['tests'].append(n)
   found['declared_primary_next_questions_by_consumer'].setdefault(str(n),dict(literal_new_question=question,current_qualified_next_test=selected(n,'next_exact_test')))
  if lane=='current-review-or-root':
   found['operative_current_question_ref']=rr;found['next_exact_test']=question
   for n in ns:found['declared_primary_next_questions_by_consumer'][str(n)]['current_qualified_discovery_question']=question
  audit.append(dict(id=did,origin=lane,disposition='same-identity-current-addendum',primary=rr,consumer_test_ordinals=ns,new_discovery_credit=0));return
 discoveries.append(dict(id=did,tests=deepcopy(ns),origin='new-'+lane,full_primary_discovery_before_qualification=rr,full_new_question_and_guards=normalize_refs(deepcopy(r)),next_exact_test=question,original_question_preserved=question,declared_primary_next_questions_by_consumer={str(n):dict(literal_new_question=question,current_qualified_discovery_question=question,current_qualified_next_test=selected(n,'next_exact_test'),current_receiver=selected(n,'actual_receiver'),changed_donor_is_not_original_receiver_map=True)for n in ns},current_qualified_consumer_operands=[selected(n)for n in ns],evidence=[rr],guards=r.get('guards',r.get('guard',[])),new_discovery_credit=1,current_producer_change_reconciliation=qualifiers(ns)))
 newinventory.append(dict(id=did,lane=lane,consumer_test_ordinals=ns,full_record=rr,new_discovery_credit=1));audit.append(dict(id=did,origin=lane,disposition='new-accepted-question',primary=rr,consumer_test_ordinals=ns,new_discovery_credit=1))
for r,rr in rows(a.blind_handoff,'questions'):adddiscovery(r,rr,'root-blind')
for tail,key in [('analytic/new-discovery-questions-v1.json','questions'),('integral-history/new-question-proposals-v1.json','questions'),('geometry/new-discoveries-v1.json','discoveries'),('root/marking/new-discoveries-v1.json','questions'),('runtime/new-discoveries-v1.json','questions')]:
 for r,rr in rows(D+tail,key):adddiscovery(r,rr,tail.split('/')[0])
# Root questions remain independently addressable; no blind question identities are invented.
for qp in a.extra_questions:
 for r,rr in rows(qp,'questions'):adddiscovery(r,rr,'current-review-or-root')
assert {'t410-catalog-Chow-equality-witness-output','t410-uniform-recorder-cost-and-native-lowering'}<={d['id']for d in discoveries}
# Explicit current qualification retains the raw cable question while consuming proved changed-metric existence.
for d in discoveries:
 if d['id']=='t415-analytic-cable-domain-star-compatible-action':
  d['completed_subclause_qualification']=dict(evidence=pin(D+'root/cable-graph-metric-adjudication-v1.md'),completed='Equivalent graph-metric whole-domain star representation exists and is a current input.',remaining='Compare the retained graph metric and its original L2/PF state, energy and generator with the original receiver; original-domain adjoint defect remains.',raw_question_retained=True,new_whole_closure=False)
  d['next_exact_test']='Consume the explicit equivalent graph-metric star representation; compute the original L2/PF state and generator in the retained matrix-unit decomposition and solve or obstruct simultaneous state, domain and adjoint comparison.'
  for z in d['declared_primary_next_questions_by_consumer'].values():z['current_qualified_discovery_question']=d['next_exact_test']
# Root notes elaborate current frontier constructions and exact residuals.
for d in discoveries:
 d.update(parents=sorted({p for n in d['tests']for p in by[n]['parents']}),mandatory_successor_consumers=True,whole_parent_closed=False,automatic_promotions=0)
 if any(n in d['tests']for n in (83,88,89)):d['concrete_root_successor_probe_notes']=notes
assert len({d['id']for d in discoveries})==len(discoveries)
idp=save('discovery-identity-audit',dict(schema='Theory415DiscoveryIdentityAudit-v1',rows=audit,opening_groups=767,current_groups=len(discoveries),all_original_and_primary_ids_accounted_for=True,explicit_same_identity_addenda_only=True,automatic_promotions=0))
discp=save('complete-discovery-handoff',dict(schema='Theory415CompleteDiscoveryConsumerHandoff-v1',questions=discoveries,all_current_scoped_residuals_also_mandatory=True,inherited_accepted_discoveries_consumed=IN['new_discovery_handoff'],inherited_complete_consumer_results=icp,current_selected=cp,concrete_root_successor_probe_notes=notes,no_discovery_discarded_for_priority=True,automatic_promotions=0))
da=save('discovery-universe-audit',dict(schema='Theory415DiscoveryUniverseConservation-v1',inherited_groups=767,inherited_consumer_pairs=4022,new_groups=len(newinventory),restored_groups=0,discovery_identity_audit=idp,current_groups=len(discoveries),current_pairs=sum(len(d['tests'])for d in discoveries),new_inventory=newinventory,all_inherited_and_primary_ids_preserved=True,independent_execution_credit=0,shared_producers_are_not_independent_experiments=True,automatic_promotions=0))
# Preserve typed-result annotations without inventing additional accepted questions.
prev=read('campaign-code/theory414/review-continuity/advisory-packet-v1.json');typedold=prev['typed_result_consumer_annotations'];typed=[]
for i,r in enumerate(read(typedold)['rows']):typed.append(dict(id=r['id'],full_typed_result=ref(typedold,'/rows/'+str(i)),consumer_test_ordinals=r['consumer_test_ordinals'],qualified_current_consumers=[selected(n)for n in r['consumer_test_ordinals']],pending_question_created=False,independent_execution_credit=0,automatic_promotions=0))
typedp=save('typed-result-consumer-annotations',dict(schema='Theory415TypedResultConsumerAnnotations-v1',rows=typed,typed_result_count=len(typed),pending_questions_added=0,automatic_promotions=0))
tests=[]
for c,t in zip(C,oldport['tests']):
 n=c['ordinal'];inds=[i for i,r in enumerate(routing)if n in r['current_changed_producer_test_ordinals']and pair(r)not in allclosed];nexttest=c['next_exact_test']
 tests.append(dict(ordinal=n,id='t416-'+c['id'].removeprefix('t415-'),predecessor_test_ids=[t['id']],inherited_original_ordinals=[n],consumes_record_ids=[c['id']],current_scoped_input_ref=selected(n),late_current_producer_addenda=late_addenda([n]),current_exact_residuals=[c['remaining_operand']],next_exact_test=nexttest,current_record_next_exact_test_is_historical_after_current_closure=False,preserved_current_next_exact_test=c['next_exact_test'],current_runtime_public_validation_must_precede_closure=n==87,actual_receiver=c['actual_receiver'],full_inherited_question_and_guards_ref=ref(IN['successor_test_portfolio'],'/tests/'+str(n-1)),opening_execution_test=ref(D+'root/execution-test-portfolio-v1.json','/tests/'+str(n-1)),inherited_hostile_controls=deepcopy(t.get('inherited_hostile_controls',t.get('hostile_controls',[]))),inherited_controls_are_historical_literal_predicates=True,current_qualified_guards=c['guards'],historical_missing_operands_are_inputs_not_reasserted=True,source_action_ordinals=c.get('source_action_ordinals',[]),missing_registered_producer=dict(registered_commitment_ids=c['parents'],exact_required_input=c['remaining_operand'],producer_status='pending-original-receiver-adapter-or-next-construction'),bounded_success='A changed exact receiver construction or prospective source/guard investigation with its exact missing original input; scheduling alone is not execution.',success_criteria=['Preserve every original literal completion predicate.','Consume completed producers under their exact guards and attempt the actual missing interface.','Retain every inherited and newly accepted source/discovery consumer.'],cheapest_falsifier=deepcopy(t.get('cheapest_falsifier',t.get('hostile_controls',[]))),reopening_conditions=[c['remaining_operand']],completed_results_are_inputs=True,replay_completed_proofs_as_new_work=False,whole_binding_coverage_from_this_test_alone=False,broader_parents_remain_open=True,status='advisory-successor-frozen-unopened',root_adoption_required=True,complete_literal_binding_obligations=[ref(rp,'/rows/'+str(i))for i in inds],completed_literal_binding_inputs=[closure_ref(pair(r))for r in routing if pair(r)in closed and n in r['current_changed_producer_test_ordinals']],inherited_completed_literal_binding_inputs=[deepcopy(oldbind[i]['current_literal_completion'])for i,r in enumerate(routing)if pair(r)in priorclosed and n in r['current_changed_producer_test_ordinals']],historical_ordinal_mapping_is_not_ontology=True,mandatory_current_receiver_qualifications=IN['mandatory_current_receiver_qualifications'],current_historical_qualification_admission=historical,additional_discovery_questions=[dict(id=d['id'],question=ref(discp,'/questions/'+str(j)),next_exact_test=d['next_exact_test'])for j,d in enumerate(discoveries)if n in d['tests']],inherited_discovery_consumer_followups=[dict(discovery_id=r['discovery_id'],current_result=ref(icp,'/rows/'+str(j)),exact_inherited_consumer_question=r['exact_inherited_consumer_question'])for j,r in enumerate(IC)if n==r['consumer_test_ordinal']],source_specific_consumer_followups=[dict(source_kind=r['source_kind'],source_id=r['source_id'],current_result=ref(scp,'/rows/'+str(j)))for j,r in enumerate(source_rows)if n==r['consumer_test_ordinal']],mandatory_typed_result_consumer_annotations=[ref(typedp,'/rows/'+str(i))for i,r in enumerate(typed)if n in r['consumer_test_ordinals']],new_source_co_consumers=list(dict.fromkeys(r['id']for r in updates if n in r['consumer_test_ordinals'])),required_current_qualification_refs=reviews,concrete_root_successor_probe_notes=notes if n in(83,88,89)else None,automatic_promotions=0))
frontier=(R/a.notes).read_text().strip()
port=save('successor-test-portfolio',dict(schema='Theory415AdvisorySuccessorPortfolio-v1',tests=tests,counts=dict(total_tests=89,parents=63,facets=pending_facets,bindings=pending_count,opening_facets=558,opening_bindings=2275,literal_source_actions=46,supplemental_sources=98+len(newsrc),inherited_supplemental_sources=98,historical_contexts=5353,active_contexts=active_contexts,completed_contexts=completed_contexts,inherited_completed_inputs=155,completed_inputs=total_completed,consumed_new_clauses=89,consumed_inherited_clauses=89),complete_consumption_mapping=[dict(record_id=c['id'],successor_test_ordinals=[c['ordinal']])for c in C],complete_inherited89_clause_consumption=ref(IN['successor_test_portfolio'],'/complete_consumption_mapping'),complete_inherited89_test_consumption=IN['successor_test_portfolio'],source_followups=sfp,complete_binding_handoff=bp,complete_receiver_routing=rp,protected_paper_implementation_budget=S['paper_to_execution_allocation'],mandatory_recurrent_lanes=S['required_lanes'],mathematical_scope='All original receiver questions and accepted discoveries; tests sequence execution without freezing an ontology.',strongest_successor_frontier=frontier,all_original_completion_predicates_preserved=True,current_root_qualified_records=cp,current_context_role_map=contextroles,new_discovery_handoff=discp,inherited_discovery_complete_consumers=icp,source_consumer_probes=scp,completed_literal_inputs=completed,recurrent_search_and_trajectory_literal_obligations=[ref(rp,'/rows/'+str(i))for i,r in enumerate(routing)if r['execution_owner']=='root-runtime'and pair(r)not in allclosed],recurrent_runtime_successor_required=True,successor_campaign=416,successor_opened=False,root_adoption_required=True,root_adjudicated=False,automatic_promotions=0))
hand=save('residual-handoff-advisory',dict(schema='Theory415AdvisoryResidualHandoff-v1',root_residual_decision=res,rows=[dict(record_id=c['id'],**targets[c['id']])for c in C],standalone_pending=[],all_original_parents_pending=True,root_adjudication_required=True,automatic_promotions=0))
lp=save('local-debt-lifecycle-advisory',dict(schema='Theory415AdvisoryLocalDebtLifecycle-v1',previous=S['local_debt_lifecycle'],prior_current_lifecycle=S['local_debt_lifecycle'],current_campaign=415,completed_bindings=completed,new_exact_local_discharges=deepcopy(additions),current_precise_facet_discharges=deepcopy(additions),new_completed_scoped_clauses=[dict(record_id=c['id'],completed=c['statement'],remaining=c['remaining_operand'],root_qualified_record=selected(c['ordinal']),whole_binding_completed=any(c['id']in x['record_ids']for x in additions),exact_literal_completions=[closure_ref(pair(x))for x in additions if c['id']in x['record_ids']])for c in C],partial_completed_clauses=deepcopy(life['partial_completed_clauses']),partial_transitions=deepcopy(life['partial_transitions']),parent_lifecycle=[dict(commitment_id=q['commitment_id'],status='pending',original_completion_test=q['completion_test'],current_pass=ref(pp,'/parents/'+str(i)))for i,q in enumerate(S['questions'])],all_broad_original_parents_pending=True,preserve_all_historical_contexts=True,operative_exclusions_are_exact_completed_bindings=True,root_adoption_required=True,new_whole_binding_closures=closure_count,binding_completion_admission=admission_ref,automatic_promotions=0))
preserve=save('successor-preservation',dict(schema='Theory415AdvisoryCompletePreservation-v1',binding_supplement=bp,parent_passes=pp,successor_portfolio=port,precise_residual_decisions=res,source_followups=sfp,original_scope=pin(D+'root/execution-scope-v1.json'),whole_binding_partition=S['operative_binding_view'],local_debt_lifecycle=lp,completed_binding_canonical_sha256=sha256(canon(completed)).hexdigest(),inherited_completed_count=155,new_completed_bindings=deepcopy(additions),binding_completion_admission=admission_ref,all_historical_contexts=ctx,all63_parents_pending=True,all558_opening_facets_preserved=True,all2275_opening_bindings_investigated=True,all89_inherited_tests_consumed=True,all_inherited_discussion_questions_preserved=True,new_current_records=89,successor_tests=89,original46_sources_and98_supplement_prefix_exact=True,new_supplemental_sources=len(newsrc),inherited_discovery_count=767,inherited_discovery_consumer_pairs=4022,current_discovery_questions=len(discoveries),current_discovery_consumer_pairs=sum(len(d['tests'])for d in discoveries),independent_binding_experiment_claims=0,successor_campaign=416,successor_opened=False,automatic_promotions=0))
covered={pair(r)for t in targets.values()for r in t['cross_line_guard_bindings']};assert covered==pending_pairs and len(parents)==63 and len({b['facet_id']for b in bindings})==562
sourcecounts=dict(literal=46,inherited_supplemental=98,new_supplemental=len(newsrc),total_supplemental=98+len(newsrc),inherited_consumer_pairs=761,new_consumer_pairs=len(source_rows)-761,current_consumer_pairs=len(source_rows))
validation=save('validation',dict(schema='Theory415ContinuityValidation-v1',status='PASS-ADVISORY',root_selected=cp,bindings=2299,facets=562,parents=63,completed_inputs=total_completed,inherited_completed_inputs=155,historical_contexts=5353,opening_active_contexts=5070,active_contexts=active_contexts,completed_contexts=completed_contexts,whole_binding_closures=closure_count,new_whole_binding_closures=closure_count,pending_bindings=pending_count,pending_facets=pending_facets,literal_variants=601,inherited_tests=89,successor_tests=89,source_counts=sourcecounts,discovery_counts=dict(inherited_groups=767,inherited_pairs=4022,current_groups=len(discoveries),current_pairs=sum(len(d['tests'])for d in discoveries)),role_literal_coverage=rolecounts,total_peer_only_joins=len(joins),mathematical_authority='Root alone adopts receiver-local mathematics; original predicates are conserved; only the explicit exact root-admitted literal subset moves to completed inputs and every broad parent remains pending.',automatic_promotions=0))
localreview=save('local-binding-review',dict(schema='Theory415IndependentExactBindingReview-v1',status='PASS-ADVISORY',opening_operative_view=S['operative_binding_view'],selected_records=cp,literal_questions=None if admission is None else admission['literal_questions'],recommendation=closure_data['recommendation'],independent_of_primary=True,new_whole_binding_closures=closure_count,accepted_bindings=deepcopy(additions),bindings=deepcopy(additions),record_ids=sorted({rid for x in additions for rid in x['record_ids']}),new_producers=[],broad_parent_closures=0,pending_bindings=pending_count,old_completed_inputs=155,total_completed_inputs=total_completed,completed_prefix_exactly_preserved=True,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,complete_binding_review=bp,literal_variants=vp,semantic_review=sem,mathematical_reviews=reviews,independent_whole_binding_review=closure_review,current_completed_subclauses=len(C),no_independent_experiment_per_binding=True,automatic_promotions=0))
roles=dict(validation=validation,complete_binding_supplement=bp,residual_decisions=res,residual_handoff=hand,local_debt_lifecycle=lp,successor_test_portfolio=port,current_parent_passes=pp,source_followups=sfp,source_action_addenda=sap,successor_preservation=preserve,source_consumer_probes=scp,new_discovery_handoff=discp,inherited_discovery_complete_consumers=icp,current_crosslane_donor_joins=joinp,local_binding_review=localreview,historical_analytic_owner_reconciliation=histp,late_inherited_discovery_reconciliation=latep,discovery_view_identity_merges=mergep)
serializationaudit=save('serialization-audit',dict(schema='Theory415ContinuitySerializationAudit-v1',outputs=deepcopy(serializations),excludes=['serialization-audit-v1.json','advisory-packet-v1.json'],automatic_promotions=0))
packet=dict(schema='Theory415ContinuityFinalAdvisory-v1',status='PASS-ADVISORY',inherited_closed_rows=24,opening_pending_bindings=2275,geometry_missing_literal_supplement=pin(a.geometry_supplement)if a.geometry_supplement else None,blind_question_handoff=pin(a.blind_handoff),root_selected=cp,root_mathematical_adjudication=math,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,new_whole_binding_closures=closure_count,new_exact_local_discharges=closure_count,new_mathematical_proof_credit_for_literal_recoveries=sum(x.get('new_mathematical_proof_credit',0)for x in additions),new_execution_credit_for_literal_recoveries=sum(x.get('new_execution_credit',0)for x in additions),binding_completion_admission=admission_ref,broad_parent_closures=0,native_ports=0,native_port_count_scope='This advisory admits no ports; the separately reviewed root/runtime declaration determines campaign native2/1 status.',all_current_binding_investigations=2275,all_historical_contexts=5353,opening_active_contexts=5070,opening_completed_inputs=155,successor_pending_bindings=pending_count,successor_pending_facets=pending_facets,successor_completed_inputs=total_completed,successor_active_contexts=active_contexts,successor_completed_contexts=completed_contexts,successor_tests=89,new_discovery_questions=len(discoveries),current_discovery_questions=len(discoveries),appended_new_discovery_questions=len(newinventory),restored_discovery_questions=0,current_discovery_consumer_pairs=sum(len(d['tests'])for d in discoveries),inherited_discovery_groups=767,inherited_discovery_consumer_pairs=4022,source_counts=sourcecounts,independent_binding_experiment_claims=0,operative_reviews=reviews,current_donor_decisions=qshared,per_binding_completion_audit=completionaudit,per_variant_completion_audit=vp,serialization_audit=serializationaudit,effort_estimate=dict(unit='bounded substantive review unit',estimated=True,substantive_units=16,protected_implementation_units=0,retrospective_estimate=True,allocation=dict(literal_changed_receiver_comparisons=5,current_positive_operands_historical_closure_guards=3,source_identity_version_application_review=2,cross_line_successor_question_conservation=2,independent_actual_bidomain_theorem_and_changed_controls=2,independent_product_ratio_theorem_and_Hermitian_controls=2),administrative_generation_and_validation_excluded=True,serialization_pinning_scripting_and_count_only_checks_excluded=True),discovery_universe_audit=da,discovery_identity_audit=idp,literal_routing_repair=rp,literal_variant_adjudications=vp,semantic_review=sem,current_source_updates=up,source_identity_merge_audit=identityaudit,typed_result_consumer_annotations=typedp,current_producer_precedence=precedence,current_historical_qualifications=historical,current_context_role_map=contextroles,independent_whole_binding_review=closure_review,selected_record_qualification_review=pin(P+'selected-record-qualification-review-v2.json'),current_primary_qualifications=primary_qualification_refs,blind_question_identity_qualification=pin(a.blind_qualification),source_identity_aliases=aliases,concrete_root_successor_probe_notes=notes,root_runtime_packet=pin(a.runtime_packet),extra_source_application_inputs=[pin(x)for x in a.extra_sources],extra_discovery_question_inputs=[pin(x)for x in a.extra_questions],operative_runtime_role_map=operative_runtime_roles,qualification_precedence='Root-qualified selection, fresh reviews and operative producer/peer-pin/source qualifications supersede immutable raw wording. Exact primary consumer arguments remain mandatory; donor results never automatically complete the original receiver.',**roles)
save('advisory-packet',packet)
if a.apply:
 for p,b in plan.items():assert not(R/p).exists()or(R/p).read_bytes()==b,('Immutable output differs',p)
 for p,b in plan.items():(R/p).write_bytes(b)
print(json.dumps(dict(mode='APPLIED'if a.apply else'PREVIEW',outputs=len(plan),max_bytes=max(map(len,plan.values())),advisory=pin(P+'advisory-packet-v1.json'),validation=read(validation)),indent=2))
