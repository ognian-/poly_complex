"""Theory404 receiver continuity advisory. No atlas, ledger, or root mutations."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
from collections import defaultdict,Counter
import argparse,gzip,json,sys
R=Path(__file__).resolve().parents[3]; O=Path(__file__).parent; D='campaign-code/theory404/'; PFX=str(O.relative_to(R))+'/'
sys.path.insert(0,str(R/D/'publication-prep'))
from compact_questions_v1 import context_inventory
cache={}; plan={}; pin_cache={}
def canon(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()
def rel(p):
 p=Path(p);return str(p.relative_to(R))if p.is_absolute()else str(p)
def raw(p):
 p=rel(p);return plan[p]if p in plan else(R/p).read_bytes()
def pin(p):
 p=rel(p)
 if p not in pin_cache:
  b=raw(p);pin_cache[p]=dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 return pin_cache[p]
def read(p):
 if isinstance(p,dict):assert pin(p['path'])==dict(path=rel(p['path']),bytes=p['bytes'],sha256=p['sha256']);p=p['path']
 p=rel(p)
 if p not in cache:
  b=raw(p);cache[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return cache[p]
def ptr(p,q=''):return dict(manifest=pin(p)if isinstance(p,str)else p,json_pointer=q,full_record_preserved=True)
def resolve(r):
 j=read(r['manifest'])
 for k in r['json_pointer'].strip('/').split('/')if r['json_pointer']else[]:j=j[int(k)]if isinstance(j,list)else j[k.replace('~1','/').replace('~0','~')]
 return j
def save(stem,j,gz=False):
 p=PFX+stem+'-v1.json'+('.gz'if gz else'');b=canon(j);assert len(b)<512_000_000
 if gz:b=gzip.compress(b,compresslevel=9,mtime=0)
 assert len(b)<100_000_000;assert p not in plan;plan[p]=b;return pin(p)
def qtext(r):
 for k in ['persistent_next_question','remaining_exact_test','next_exact_test','next_question','remaining_operand']:
  if r.get(k):return r[k]
 raise ValueError(list(r))
def sourcekey(r):
 sid=r.get('source_id',r.get('id'));kind=r.get('source_kind',r.get('kind')) or ('literal'if type(sid)is int else'supplemental');return kind,int(sid)if kind=='literal'else sid
ap=argparse.ArgumentParser();ap.add_argument('--selected',default=D+'root/selected-records-input-v2.json');ap.add_argument('--apply',action='store_true');a=ap.parse_args()
S=read(D+'root/execution-scope-v1.json');cp=pin(a.selected);C=read(cp)['records'];C=sorted(C,key=lambda r:r['ordinal']);by={r['ordinal']:r for r in C}
assert list(by)==list(range(1,90)) and all(r['root_adjudicated']and not r['full_parent_closed']for r in C)
math=pin(D+'root/mathematical-adjudication-v1.md');semproof=pin(PFX+'semantic-review-v1.md')
reviewpaths=['review-integral/advisory-packet-v1.json','review-geometry/advisory-packet-v1.json','review-analytic/advisory-packet-v1.json','review-runtime/review-v1.json']
reviews=[pin(D+p)for p in reviewpaths]
def selected(n,field=None):return ptr(cp,'/records/'+str(n-1)+(('/'+field)if field else''))
view=read(S['operative_binding_view']);pendingpairs={tuple(p)for p in view['operative_pairs']};assert len(pendingpairs)==2302
assert len({p['commitment_id']for p in S['questions']})==63
life=read(S['local_debt_lifecycle']);completed=deepcopy(life['completed_bindings']);assert len(completed)==128
oldcov=read(S['complete_current_inputs']['current_coverage']);oldport=read(S['complete_current_inputs']['portfolio']);oldsrc=read(S['complete_current_inputs']['source_followups']);port0=read(S['current_execution_test_portfolio'])
oldbind={ (r['commitment_id'],r['facet_id']):(i,r)for i,r in enumerate(oldcov['rows'])}
route=read(D+'opening-continuity/exact-binding-routing-v1.json.gz');routeby={(r['commitment_id'],r['facet_id']):r for r in route['rows']}
CI=read(D+'root/complete-opening-context-inventory-v1.json');ctx=save('complete-context-inventory',CI);assert len(CI['contexts'])==5353
contexts=defaultdict(list)
for context_index,row in enumerate(CI['contexts']):contexts[(row['commitment_id'],row['facet_id'])].append(context_index)
assert sum(len(contexts[k])for k in pendingpairs)==5171
# Actual inherited owner packets, with original pair identities and no ordinal-proximity promotion.
primary={}
for tail,key,lane in [('analytic/literal-results-v1.json.gz','rows','analytic'),('integral-history/literal-facet-handoff-v1.json.gz','rows','integral-history'),('geometry/binding-applicability-v1.json','records','geometry'),('review-runtime/runtime-literal-coverage-v1.json','rows','root-runtime')]:
 for i,r in enumerate(read(D+tail)[key]):
  k=tuple(r['new_discussion_binding_pair']) if 'new_discussion_binding_pair'in r else(r['commitment_id'],r['facet_id']);assert k not in primary;primary[k]=(r,ptr(D+tail,'/'+key+'/'+str(i)),lane)
assert set(routeby)<=set(primary)
newtests=[t for t in port0['tests'] if t['ordinal']>=88];newby={tuple(k):t for t in newtests for k in t['proposed_new_binding_pairs']};assert len(newby)==9
assert set(primary)|set(newby)==pendingpairs
# Root-qualified donors remain distinct from a receiver's full original predicate.
donorp=save('reviewed-donor-guard-decisions',dict(schema='Theory404ReviewedDonorBoundaries-v1',records=[dict(ordinal=c['ordinal'],record_id=c['id'],actual_receiver=c['actual_receiver'],current_statement=c['statement'],guards=c['guards'],remaining_operand=c['remaining_operand'],next_exact_test=c['next_exact_test'],current_selected_record=selected(c['ordinal']))for c in C],current_selected=cp,mathematical_adjudication=math,reviews=reviews,automatic_promotions=0))
def donor(n):return ptr(donorp,'/records/'+str(n-1))
rows=[];routing=[];crossonly=[];variants=[];variantidx={};variantby_pair={}
parentsby={q['commitment_id']:q for q in S['questions']}
fields=['binding_index','commitment_id','facet_id','original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref','question_display_kind','completion_display_kind','registered_required_producer','prior_scoped_inputs','query_sha256','literal_question_and_guard_input']
for i,k in enumerate(sorted(pendingpairs)):
 if k in routeby:
  oldidx,b=oldbind[k];rr={f:deepcopy(b[f])for f in fields if f in b};rout=routeby[k];ns=rout['current_changed_producer_test_ordinals'];prow,pref,lane=primary[k];oldr=b
  literalref=oldr['receiver_local_argument']['literal_variant_adjudication'];literal=resolve(literalref);remaining=deepcopy(literal['exact_remaining_literal_clauses']);priorcompleted=deepcopy(literal['inherited_completed_literal_clauses'])if'inherited_completed_literal_clauses'in literal else deepcopy(literal.get('completed_literal_clauses',[]))
  rr['inherited_complete_coverage']=ptr(S['complete_current_inputs']['current_coverage'],'/rows/'+str(oldidx));familyids=resolve(rout['exact_semantic_route'])['family_ids']
  if prow.get('cross_lane_only') or (prow.get('actual_changed_results') and all(x.get('crosslane_analytic_join') for x in prow['actual_changed_results'])):
   crosslane_flag=True
   crossonly.append(dict(commitment_id=k[0],facet_id=k[1],primary_lane=lane,primary_advisory=pref,current_qualified_crosslane_producers=[donor(n)for n in ns],qualification='This primary row consumes opposite-lane donors. The named current donor is an input under its own receiver guards; no compound original interface or independent experiment is inferred.',full_original_predicate_executed=False,automatic_promotions=0))
 else:
  t=newby[k];n=t['ordinal'];ns=[n];lane=t['owner'];pref=primary[k][1];literalref=t['source_question'];literal=resolve(literalref);remaining=deepcopy(t['next_exact_test']);priorcompleted=[];familyids=['discussion-'+t['id']]
  rr=dict(binding_index=2421+list(newby).index(k),commitment_id=k[0],facet_id=k[1],original_question=t['question'],original_completion_test=t['bounded_completion_predicate'],original_parent_question=parentsby[k[0]]['question'],original_parent_completion_test=parentsby[k[0]]['completion_test'],original_question_ref=literalref,registered_required_producer=t['missing_registered_producer'],literal_question_and_guard_input=literalref)
  rr['discussion_question_id']=t['discussion_question_id'];rr['original_discussion_all_clauses']=deepcopy(t['next_exact_test']);rr['original_discussion_hostile_controls']=deepcopy(t['hostile_controls'])
 vkey=k[1],canon(rr['original_question']),canon(rr['original_completion_test']),canon(remaining)
 if vkey not in variantidx:
  variantidx[vkey]=len(variants);variants.append(dict(facet_id=k[1],literal_question=rr['original_question'],literal_completion_test=rr['original_completion_test'],inherited_literal_variant=literalref,inherited_completed_literal_clauses=priorcompleted,exact_remaining_literal_clauses=remaining,remaining_literal_field_is_historical_full_predicate=True,current_executable_missing_inputs_are_separate=True,current_completed_components_are_inputs=[selected(n,'statement')for n in ns],current_remaining_interfaces=[selected(n,'remaining_operand')for n in ns],literal_clause_precedence='Original completion predicates persist; current completed components are inputs. Donor residuals do not replace original literal clauses.',complete_literal_question_answered=False,automatic_promotions=0))
 variantby_pair[k]=variantidx[vkey]
 arg=dict(literal_question=rr['original_question'],literal_completion_test=rr['original_completion_test'],fresh_literal_receiver_probe=pref,current_changed_producers=[donor(n)for n in ns],matched_primary_producer_test_ordinals=ns,actual_applicability_families=familyids,full_original_predicate_supplied=False,independent_experiment_per_binding=False,current_qualification=math,semantic_review=semproof,historical_ordinal_bucket_not_used_as_proof=True)
 rr.update(current_array_index=i,all_context_indices=contexts[k],lane=lane,current_residual=dict(original_completion_test=rr['original_completion_test'],historical_full_unclosed_literal_predicate=remaining,exact_missing_original_operands=[selected(n,'remaining_operand')for n in ns],current_primary_remaining=[dict(ordinal=n,remaining_operand_ref=selected(n,'remaining_operand'),next_exact_test_ref=selected(n,'next_exact_test'),root_record=selected(n))for n in ns],historical_residual_is_not_reasserted_as_current=True,current_primary_remaining_are_separate_broader_producer_frontiers=True,lifecycle_closed=False),current_scoped_candidate_inputs=[selected(n)for n in ns],current_completed_clause_inputs=[selected(n,'statement')for n in ns],current_precise_scoped_residuals=[selected(n,'remaining_operand')for n in ns],all_parent_level_new_producers=[by[n]['id']for n in ns],receiver_local_argument=arg,receiver_local_primary_argument=arg,actual_primary_receiver_pass=pref,current_primary_qualification_refs=reviews,reopening_conditions=[dict(exact_original_required_input=rr['original_completion_test'],current_donor_next_probe_refs=[selected(n,'next_exact_test')for n in ns])],prospective_attempt_accepted=False,root_substantive_attempt_adjudication_required=True,original_literal_guard_executed=False,independent_experiment_per_binding=False,facet_closed=False,broader_parent_closed=False,automatic_promotions=0)
 rows.append(rr);routing.append(dict(commitment_id=k[0],facet_id=k[1],binding_index=rr['binding_index'],current_array_index=i,family_ids=familyids,current_changed_producer_test_ordinals=ns,whole_binding_closed=False,actual_primary_pass=pref,execution_owner=lane,automatic_promotions=0))
assert len(crossonly)==62, len(crossonly)
crossp=save('crosslane-original-interface-qualifications',dict(schema='Theory404CrossLaneUnfinishedInterfaces-v1',rows=crossonly,independent_execution_credit=0,automatic_promotions=0))
vp=save('literal-variant-adjudications',dict(schema='Theory404LiteralVariantAdjudications-v1',rows=variants,original_predicates_unchanged=True,automatic_promotions=0))
for r in rows:r['receiver_local_argument']['literal_variant_adjudication']=ptr(vp,'/rows/'+str(variantby_pair[(r['commitment_id'],r['facet_id'])]));r['current_residual']['literal_variant_precedence']=r['receiver_local_argument']['literal_variant_adjudication']
rp=save('literal-routing-repair',dict(schema='Theory404LiteralRoutingRepair-v1',rows=routing,current_selected=cp,automatic_promotions=0),True)
parents=[]
for qi,q in enumerate(S['questions']):
 inds=[i for i,r in enumerate(rows)if r['commitment_id']==q['commitment_id']];ns=sorted({n for i in inds for n in routing[i]['current_changed_producer_test_ordinals']})
 parents.append(dict(commitment_id=q['commitment_id'],original_question=q['question'],completion_test=q['completion_test'],full_original_parent_ref=ptr(D+'root/execution-scope-v1.json','/questions/'+str(qi)),current_array_indices=inds,all_facet_ids=sorted({rows[i]['facet_id']for i in inds}),all_context_indices=sorted({x for i in inds for x in rows[i]['all_context_indices']}),receiver_local_argument=dict(actual_binding_passes=[rows[i]['actual_primary_receiver_pass']for i in inds],semantic_review=semproof,current_reviewed_producers=[donor(n)for n in ns],original_parent_and_every_facet_retained=True),reviewed_changed_candidate_ordinals=ns,donor_candidates=[by[n]['id']for n in ns],whole_parent_closed=False,independent_experiment_per_binding=False,automatic_promotions=0))
pp=save('parent-substantive-passes',dict(schema='Theory404FreshParentInvestigations-v1',parents=parents,current_qualified_candidates=cp,automatic_promotions=0));pi={p['commitment_id']:i for i,p in enumerate(parents)}
for r in rows:r['exact_parent_investigation']=ptr(pp,'/parents/'+str(pi[r['commitment_id']]))
bp=save('complete-binding-supplement',dict(schema='Theory404AdvisoryCompleteReceiverCoverage-v1',rows=rows,bindings=2302,parents=63,facets=563,historical_contexts=5353,active_contexts=5171,completed_inputs=128,completed_input_contexts=182,header_semantics='Exact current opening and unchanged pending partition; no whole binding closures.',successor_active_contexts=5171,successor_completed_inputs=128,successor_completed_contexts=182,source_actions=46,new_whole_binding_closures=0,independent_binding_experiment_claims=0,current_selected=cp,shared_current_donor_table=donorp,shared_parent_investigations=pp,literal_routing_repair=rp,current_qualification=math,context_inventory=ctx,crosslane_interfaces=crossp,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0),True)
targets={c['id']:dict(existing_bindings=[],cross_line_guard_bindings=[],parent_question_guards=[dict(commitment_id=q['commitment_id'],question=q['question'],completion_test=q['completion_test'],guard=c['remaining_operand'])for q in S['questions']if q['commitment_id']in c['parents']],completed_subtests=[c['statement']],remaining_operand=c['remaining_operand'],next_action=c['next_exact_test'],qualifications=c['guards'],new_pending_records=[],full_parent_closed=False,automatic_promotions=0)for c in C}
for r,rr in zip(rows,routing):
 ns=rr['current_changed_producer_test_ordinals']or[87]
 for n in ns:targets[by[n]['id']]['cross_line_guard_bindings'].append(dict(commitment_id=r['commitment_id'],facet_id=r['facet_id'],binding_index=r['binding_index'],current_array_index=r['current_array_index'],all_historical_context_indices=r['all_context_indices'],association_only=True))
res=save('residual-decisions-advisory',dict(schema='Theory404AdvisoryResidualDecisions-v1',residual_targets=targets,selected=cp,new_pending_records=[],all_original_bindings_investigated=True,all_unclosed_bindings_retained=True,explicit_exact_completed_bindings=[],root_adjudication_required=True,automatic_promotions=0))
# Source conservation: exact290 inherited tuples, explicit added consumers, and pinned new mechanisms.
SI=read(D+'opening-continuity/source-obligations-v1.json');sourceold=read(SI['inherited_source_consumer_mapping'])['rows'];sourcecons={};sourceprimary={}
for tail,key in [('analytic/source-action-results-v1.json','consumer_pairs'),('integral-history/source-consumer-probes-v1.json.gz','rows'),('geometry/source-consumer-passes-v1.json','records'),('review-runtime/source-consumer-passes-v1.json','rows')]:
 for i,r in enumerate(read(D+tail)[key]):
  kind,sid=sourcekey(r);k=kind,sid,r['consumer_test_ordinal'];assert k not in sourcecons;sourcecons[k]=ptr(D+tail,'/'+key+'/'+str(i));sourceprimary.setdefault((kind,sid),[]).append(sourcecons[k])
expected={(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in sourceold};assert expected<=set(sourcecons) and len(expected)==290,(expected-set(sourcecons))
assert set(sourcecons)-expected=={('literal',19,54),('supplemental','pham-explicit-cycles-2609.27301',83)}
# Actual new discussion co-consumption, distinct from reading or independent source execution.
late=[]
for obligation in SI['proposed_new_existing_source_consumers']:
 sid=obligation['source_id']
 for n in obligation['consumer_test_ordinals']:
  if sid=='pham-explicit-cycles-2609.27301':
   application='The exact Pham simplex and deck factors are executed on the original rank4 moving-root subsystem; certified period transport evaluates original integral complement cycles. The full rational4x16 correspondence and old productcycle coordinates remain missing.'
   ev=[pin(D+'root/marking/derivations-v1.md'),pin(D+'root/marking/source-search-pin-v1.json'),pin(D+'root/marking/actual-original-pham-period-comparison-v1.json')]
  elif sid=='MS1908.03221v2':
   application='The current full40 equation service starts with an explicitly supplied geometric marking. Comparing that contract with the source inverse period problem rejects silent period-kernel-to-ideal inference; original marked class recognition, degree/separation bounds and multiplicity/class checks remain required.'
   ev=[pin(D+'geometry/source-actions-v1.json'),pin(D+'root/mathematical-adjudication-v1.md'),pin(D+'review-runtime/source-consumer-passes-v1.json')]
  else:
   application='The root-section conics supply saturated equations and the integral positive-Poincare class using the reviewed height/anti-lattice inputs. The primitive degree4 genus-one pencil now exists. An explicit pencil function, section or compared Jacobian and original Pham adapter are still required; the rational isotrivial quotient is ineligible.'
   ev=[pin(D+'geometry/geometry-derivations-v1.md'),pin(D+'geometry/source-actions-v1.json'),pin(D+'root/marking/derivations-v1.md')]
  late.append(dict(source_kind='supplemental',source_id=sid,consumer_test_ordinal=n,opening_proposed_consumer=obligation,current_receiver_comparison=application,current_selected_record=selected(n),evidence=ev,independent_source_execution_credit=0,root_adoption_required=True,source_predicate_closed=False,automatic_promotions=0))
latep=save('discussion-source-co-consumption',dict(schema='Theory404DiscussionSourceCoConsumption-v1',rows=late,actual_mathematical_authority='Independent continuity review of primary source applications and contract guards; root still adjudicates.',automatic_promotions=0))
for i,r in enumerate(late):
 key=sourcekey(r)+(r['consumer_test_ordinal'],);sourcecons[key]=ptr(latep,'/rows/'+str(i));sourceprimary.setdefault(sourcekey(r),[]).append(sourcecons[key])
newsrc=[]
def source_add(sid,ns,ref,mechanism,pins=None,guard=None):
 assert sid not in {r['id']for r in oldsrc['additional_source_followups']}
 newsrc.append(dict(id=sid,source_pins=pins or [],source_read_scope='Exact pinned source windows and current receiver application only; no full-source or native admission.',primary_source_action=ref,mechanism=mechanism,candidate_successor_test_ordinals=ns,consumer_test_ordinals=ns,next_source_application={str(n):by[n]['next_exact_test']for n in ns},cheapest_falsifier=guard or 'Reject absent original receiver maps, normalization, coefficient or domain hypotheses.',source_action_closed=False,native_ports=0,automatic_promotions=0))
GF=read(D+'geometry/mathematical-families-v1.json')['families']; gf={r['id']:r for r in GF}
for i,r in enumerate(read(D+'geometry/source-actions-v1.json')['records']):
 if r['kind']not in ['discussion','new']:continue
 ns=sorted({n for fid in r['mathematical_families']for n in gf[fid]['consumer_test_ordinals']})
 if 'source_obligation'in r:ns=sorted(set(ns+r['source_obligation']['consumer_test_ordinals']))
 pins=r.get('source_pin_manifests',[])
 if r['id']=='pichon-pharabod-2401.05131v2':pins=[pin(D+'root/marking/pichon-pharabod-2401.05131v2.html')]
 source_add(r['id'],ns,ptr(D+'geometry/source-actions-v1.json','/records/'+str(i)),r['receiver_local_application'],pins,r['literal_exceptions'])
source_add('huybrechts-k3-nef-pencil-proposition3.10',[23,76,78,88,89],ptr(D+'root/marking/k3-pencil-source-receipt-v1.json'),'Apply the primitive nef isotropic K3 divisor criterion to F=R0+R4. The source PDF is not redistributed; exact provenance is retained.',[pin(D+'root/marking/k3-pencil-source-receipt-v1.json')],'No explicit rational pencil function, section, cubic or original marking is supplied.')
for i,r in enumerate(read(D+'geometry/corpus-followup-feedback-v1.json')['source_reads']):
 ns=[17,18,19,82]if i==0 else[23,76,78,88,89]
 sid='conductor-extension-2609.12854-version-unresolved'if i==0 else'vertical-line-bundle-sign-2609.38442v1'
 source_add(sid,ns,ptr(D+'geometry/corpus-followup-feedback-v1.json','/source_reads/'+str(i)),r['finding']+' '+r['actual_receiver_application'],[r['pin']],r['next_test'])
assert len(newsrc)==7
source_rows=[]
for i,r in enumerate(sourceold):
 k=r['source_kind'],r['source_id'],r['consumer_test_ordinal'];n=k[2]
 source_rows.append(dict(source_kind=k[0],source_id=k[1],consumer_test_ordinal=n,full_inherited_source_consumer=ptr(SI['inherited_source_consumer_mapping'],'/rows/'+str(i)),primary_source_consumer_pass=sourcecons[k],current_root_record=selected(n),receiver_local_statement=by[n]['statement'],remaining_marked_source_receiver_input=by[n]['remaining_operand'],next_receiver_probe=by[n]['next_exact_test'],source_specific_original_question_preserved=True,original_source_predicate_closed=False,independent_execution_credit=0,automatic_promotions=0))
for k in sorted(set(sourcecons)-expected,key=str):
 n=k[2];source_rows.append(dict(source_kind=k[0],source_id=k[1],consumer_test_ordinal=n,primary_source_consumer_pass=sourcecons[k],new_consumer_for_existing_source=True,current_root_record=selected(n),receiver_local_statement=by[n]['statement'],remaining_marked_source_receiver_input=by[n]['remaining_operand'],next_receiver_probe=by[n]['next_exact_test'],source_specific_original_question_preserved=True,original_source_predicate_closed=False,independent_execution_credit=0,automatic_promotions=0))
for r in newsrc:
 for n in r['consumer_test_ordinals']:source_rows.append(dict(source_kind='supplemental',source_id=r['id'],consumer_test_ordinal=n,new_source_current_mechanism=r['primary_source_action'],current_root_record=selected(n),receiver_local_statement=by[n]['statement'],remaining_marked_source_receiver_input=by[n]['remaining_operand'],next_receiver_probe=by[n]['next_exact_test'],source_specific_original_question_preserved=True,original_source_predicate_closed=False,independent_execution_credit=0,automatic_promotions=0))
scp=save('source-consumer-probes',dict(schema='Theory404SourceConsumerProbes-v1',rows=source_rows,inherited_consumer_pairs=290,new_consumer_pairs=len(source_rows)-290,current_consumer_pairs=len(source_rows),automatic_promotions=0))
sa=[];ss=[]
for kind,key in [('literal','source_actions'),('supplemental','additional_source_followups')]:
 for i,r in enumerate(oldsrc[key]):
  sid=i if kind=='literal'else r['id'];passes=sourceprimary.get((kind,sid),[]);assert passes,(kind,sid)
  record=dict(source_action_ordinal=sid if kind=='literal'else None,source_id=sid,original_literal_record=ptr(S['complete_current_inputs']['source_followups'],'/'+key+'/'+str(i)),current_source_mechanism_passes=passes,current_consumer_probes=[ptr(scp,'/rows/'+str(j))for j,x in enumerate(source_rows)if(x['source_kind'],x['source_id'])==(kind,sid)],all_original_consumer_questions_retained=True,source_action_closed=False,automatic_promotions=0);(sa if kind=='literal'else ss).append(record)
for r in newsrc:ss.append(dict(source_id=r['id'],new_source_obligation=r,current_consumer_probes=[ptr(scp,'/rows/'+str(j))for j,x in enumerate(source_rows)if x['source_id']==r['id']],source_action_closed=False,automatic_promotions=0))
sap=save('source-action-addenda',dict(schema='Theory404SourceActionAddenda-v1',rows=sa,supplemental_source_actions=ss,literal_action_count=46,inherited_supplemental_count=50,supplemental_count=57,new_source_append_only=True,source_consumer_probes=scp,automatic_promotions=0))
sfp=save('source-followups',dict(schema='Theory404AdvisorySourceFollowups-v1',source_actions=deepcopy(oldsrc['source_actions']),additional_source_followups=deepcopy(oldsrc['additional_source_followups'])+newsrc,count=46,inherited_additional_source_count=50,additional_source_count=57,inherited_exact_source_records=S['complete_current_inputs']['source_followups'],current_source_addenda=sap,original_literal_array_unchanged=True,original_supplemental_prefix_unchanged=True,new_sources_appended=[r['id']for r in newsrc],root_adoption_required=True,automatic_promotions=0))
# Discovery consumers preserve346 inherited groups and1911 exact pairs.
DI=read(D+'opening-continuity/discovery-consumer-routing-v1.json.gz');HD=read(DI['complete_questions']);dc={}
for tail,key in [('analytic/discovery-consumer-results-v1.json.gz','rows'),('integral-history/discovery-consumer-probes-v1.json.gz','rows'),('geometry/discovery-consumer-passes-v1.json','records')]:
 for i,r in enumerate(read(D+tail)[key]):
  k=r.get('discovery_id',r.get('id')),r['consumer_test_ordinal'];assert k not in dc;dc[k]=ptr(D+tail,'/'+key+'/'+str(i))
expected={(r['discovery_id'],r['consumer_test_ordinal'])for r in DI['rows']};assert set(dc)==expected and len(expected)==1911,(len(dc),len(expected),expected-set(dc))
IC=[]
for route0 in DI['rows']:
 qi,did,n=route0['question_index'],route0['discovery_id'],route0['consumer_test_ordinal']
 IC.append(dict(discovery_id=did,consumer_test_ordinal=n,historical_question=ptr(DI['complete_questions'],'/questions/'+str(qi)),exact_inherited_consumer_question=route0['exact_question'],primary_substantive_consumer_pass=dc[(did,n)],current_selected_record=selected(n),actual_current_result=by[n]['statement'],receiver_specific_guards=by[n]['guards'],remaining_consumer_operand=by[n]['remaining_operand'],next_exact_test=by[n]['next_exact_test'],all_inherited_question_components_preserved=True,completed_current_inputs_are_not_missing=True,replay_completed_proofs_as_new_work=False,independent_execution_credit=0,whole_parent_closed=False,automatic_promotions=0))
icp=save('inherited-discovery-consumer-results',dict(schema='Theory404InheritedDiscoveryConsumerResults-v1',rows=IC,discoveries=346,consumer_pairs=1911,current_selected=cp,all_inherited_consumers_preserved=True,automatic_promotions=0))
discoveries=[];newinventory=[]
for qi,d in enumerate(HD['questions']):
 ns=d['tests'];discoveries.append(dict(id=d['id'],tests=ns,origin='inherited-discovery-complete-current-consumers',historical_discovery=ptr(DI['complete_questions'],'/questions/'+str(qi)),declared_primary_next_questions_by_consumer={str(n):dict(exact_inherited_consumer_question=ptr(DI['complete_questions'],'/questions/'+str(qi)+'/declared_primary_next_questions_by_consumer/'+str(n)),actual_current_consumer_pass=dc[(d['id'],n)],qualified_current_donor=donor(n),next_original_receiver_probe=selected(n,'next_exact_test'),completed_current_inputs_are_not_missing=True)for n in ns},next_exact_test='Use current completed components as inputs to every unfinished inherited consumer question. Preserve its exact original receiver and completion predicate; historical missing components now supplied are inputs.',current_qualified_consumer_operands=[donor(n)for n in ns],evidence=[selected(n)for n in ns]))
def add(r,ref,lane,ns=None,question=None):
 ns=ns or r.get('consumer_test_ordinals',r.get('consumers'));q=question or r.get('next_exact_test',r.get('question'));assert ns and q and all(n in by for n in ns)
 discoveries.append(dict(id=r['id'],tests=ns,origin='new-'+lane,full_primary_discovery_before_qualification=ref,next_exact_test=q,declared_primary_next_questions_by_consumer={str(n):dict(literal_new_question=q,current_qualified_next_test=selected(n,'next_exact_test'),current_receiver=selected(n,'actual_receiver'),changed_donor_is_not_original_receiver_map=True)for n in ns},current_qualified_consumer_operands=[donor(n)for n in ns],evidence=[ref],guards=r.get('guards',[])));newinventory.append(dict(id=r['id'],lane=lane,consumer_test_ordinals=ns,full_record=ref))
for tail in ['analytic/new-discovery-questions-v1.json','integral-history/new-discoveries-v1.json','root/marking/discovery-feedback-v1.json']:
 for i,r in enumerate(read(D+tail)['questions']):add(r,ptr(D+tail,'/questions/'+str(i)),tail.split('/')[0])
for i,r in enumerate(GF):
 add(dict(id='t404-geometry-'+r['id'],consumer_test_ordinals=r['consumer_test_ordinals'],guards=[r['guards']]),ptr(D+'geometry/mathematical-families-v1.json','/families/'+str(i)),'geometry',question={str(n):by[n]['next_exact_test']for n in r['consumer_test_ordinals']})
for i,r in enumerate(read(D+'geometry/corpus-followup-feedback-v1.json')['source_reads']):
 add(dict(id='t404-source-conductor-extension'if i==0 else't404-source-vertical-line-bundle-sign',consumer_test_ordinals=[17,18,19,82]if i==0 else[23,76,78,88,89],question=r['next_test'],guards=[r['authority'],r['actual_receiver_application']]),ptr(D+'geometry/corpus-followup-feedback-v1.json','/source_reads/'+str(i)),'corpus-surprise')
r=read(D+'review-integral/advisory-packet-v1.json')['new_watched_producer'];add(dict(id='t404-source-finite-map-cycle-multiplicities',consumer_test_ordinals=[24,29,77,79,83],question=r['question'],guards=[r['falsifier'],'Current degree-one automorphism remains completed.']),ptr(D+'review-integral/advisory-packet-v1.json','/new_watched_producer'),'fresh-source-review')
for tail in ['review-runtime/discovery-feedback-v1.json']:
 if (R/D/tail).exists():
  packet0=read(D+tail);key='discoveries'if'discoveries'in packet0 else'questions'
  for i,r in enumerate(packet0[key]):add(r,ptr(D+tail,'/'+key+'/'+str(i)),'runtime',ns=[87])
assert len({d['id']for d in discoveries})==len(discoveries)
for d in discoveries:d.update(parents=sorted({p for n in d['tests']for p in by[n]['parents']}),mandatory_successor_consumers=True,whole_parent_closed=False,automatic_promotions=0)
discp=save('complete-discovery-handoff',dict(schema='Theory404CompleteDiscoveryConsumerHandoff-v1',questions=discoveries,all_current_scoped_residuals_also_mandatory=True,inherited_accepted_discoveries_consumed=DI['complete_questions'],inherited_complete_consumer_results=icp,current_selected=cp,no_discovery_discarded_for_priority=True,automatic_promotions=0))
da=save('discovery-universe-audit',dict(schema='Theory404DiscoveryUniverseConservation-v1',inherited_groups=346,inherited_consumer_pairs=1911,new_groups=len(newinventory),current_groups=len(discoveries),current_pairs=sum(len(d['tests'])for d in discoveries),new_inventory=newinventory,all_inherited_and_primary_ids_preserved=True,automatic_promotions=0))
tests=[]
for c,t in zip(C,port0['tests']):
 n=c['ordinal'];next_probe=c['next_exact_test'] if n!=87 else 'Use the completed Theory404 published-backend and service checks as inputs. Develop guarded residual-to-contract matching for the literal inverse and deformation receivers; specify byte-equivalent restoration versus mutation-history rejection and test a reviewed immutable-snapshot or trusted-observation implementation. Keep whole-lineage holdouts, equal primitive-cost comparisons and generic typed composition pending.';tref=t.get('source',t.get('source_question'));original=resolve(tref);inds=[i for i,r in enumerate(routing)if n in r['current_changed_producer_test_ordinals'] or(n==87 and not r['current_changed_producer_test_ordinals'])]
 tests.append(dict(ordinal=n,id='t405-'+c['id'].removeprefix('t404-'),predecessor_test_ids=[t['id']]+([t['discussion_question_id']]if'discussion_question_id'in t else[]),inherited_original_ordinals=[n],consumes_record_ids=[c['id']],current_scoped_input_ref=selected(n),current_exact_residuals=[c['remaining_operand']]if n!=87 else [next_probe],next_exact_test=next_probe,actual_receiver=c['actual_receiver'],full_inherited_question_and_guards_ref=tref,opening_execution_test=ptr(S['current_execution_test_portfolio'],'/tests/'+str(n-1)),inherited_hostile_controls=deepcopy(original.get('inherited_hostile_controls',original.get('hostile_controls',[]))),inherited_controls_are_historical_literal_predicates=True,current_qualified_guards=c['guards'],historical_missing_operands_are_inputs_not_reasserted=True,source_action_ordinals=c.get('source_action_ordinals',[]),missing_registered_producer=dict(registered_commitment_ids=c['parents'],exact_required_input=c['remaining_operand'],producer_status='pending-original-receiver-adapter-or-next-construction'),bounded_success='Changed exact receiver construction or prospective source/guard investigation with explicit missing original input; scheduling alone is not execution.',success_criteria=['Preserve every attached literal predicate and completion guard.','Consume actual completed producers and execute the original receiver-specific interface or guard probe.','Retain all inherited and newly accepted source/discovery consumers.'],cheapest_falsifier=deepcopy(original.get('cheapest_falsifier',original.get('hostile_controls',[]))),reopening_conditions=[c['remaining_operand']],completed_results_are_inputs=True,replay_completed_proofs_as_new_work=False,whole_binding_coverage_from_this_test_alone=False,broader_parents_remain_open=True,status='advisory-successor-frozen-unopened',root_adoption_required=True,complete_literal_binding_obligations=[ptr(rp,'/rows/'+str(i))for i in inds],historical_ordinal_mapping_is_not_ontology=True,additional_discovery_questions=[dict(id=d['id'],question=ptr(discp,'/questions/'+str(j)),next_exact_test=d['next_exact_test'])for j,d in enumerate(discoveries)if n in d['tests']],inherited_discovery_consumer_followups=[dict(discovery_id=r['discovery_id'],current_result=ptr(icp,'/rows/'+str(j)),exact_inherited_consumer_question=r['exact_inherited_consumer_question'])for j,r in enumerate(IC)if n==r['consumer_test_ordinal']],source_specific_consumer_followups=[dict(source_kind=r['source_kind'],source_id=r['source_id'],current_result=ptr(scp,'/rows/'+str(j)))for j,r in enumerate(source_rows)if n==r['consumer_test_ordinal']],new_source_co_consumers=[r['id']for r in newsrc if n in r['consumer_test_ordinals']],required_current_qualification_refs=reviews,automatic_promotions=0))
port=save('successor-test-portfolio',dict(schema='Theory404AdvisorySuccessorPortfolio-v1',tests=tests,counts=dict(total_tests=89,parents=63,facets=563,bindings=2302,literal_source_actions=46,supplemental_sources=57,inherited_supplemental_sources=50,historical_contexts=5353,active_contexts=5171,completed_contexts=182,inherited_completed_inputs=128,completed_inputs=128,consumed_new_clauses=89,consumed_inherited_clauses=87),complete_consumption_mapping=[dict(record_id=c['id'],successor_test_ordinals=[c['ordinal']])for c in C],complete_inherited87_clause_consumption=ptr(S['complete_current_inputs']['portfolio'],'/complete_consumption_mapping'),complete_inherited89_test_consumption=S['current_execution_test_portfolio'],source_followups=sfp,complete_binding_handoff=bp,complete_receiver_routing=rp,protected_paper_implementation_budget=S['paper_to_execution_allocation'],mandatory_recurrent_lanes=S['required_lanes'],mathematical_scope='All original receiver questions and accepted discoveries; tests sequence execution without freezing an ontology.',strongest_successor_frontier='Use the completed40 equation constructor, conic genus-one pencil, original rank4 period operator and explicit octic resolution to construct the original marked4x16 comparison and effective geometric adapters. Compute restricted obstruction maps for the same nonzero kernel and the special-fibre84 constructor. Join actual graded Work2 cups, GKSL and AF dynamics, shared source machine and filtered transition producers only by verified original-receiver maps.',all_original_completion_predicates_preserved=True,current_root_qualified_records=cp,new_discovery_handoff=discp,inherited_discovery_complete_consumers=icp,source_consumer_probes=scp,completed_literal_inputs=completed,recurrent_search_and_trajectory_literal_obligations=[ptr(rp,'/rows/'+str(i))for i,r in enumerate(routing)if r['execution_owner']=='root-runtime'],recurrent_runtime_successor_required=True,successor_campaign=405,successor_opened=False,root_adoption_required=True,root_adjudicated=False,automatic_promotions=0))
hand=save('residual-handoff-advisory',dict(schema='Theory404AdvisoryResidualHandoff-v1',root_residual_decision=res,rows=[dict(record_id=c['id'],**targets[c['id']])for c in C],standalone_pending=[],all_original_parents_pending=True,root_adjudication_required=True,automatic_promotions=0))
lp=save('local-debt-lifecycle-advisory',dict(schema='Theory404AdvisoryLocalDebtLifecycle-v1',previous=S['local_debt_lifecycle'],prior_current_lifecycle=S['local_debt_lifecycle'],current_campaign=404,completed_bindings=completed,new_exact_local_discharges=[],current_precise_facet_discharges=[],new_completed_scoped_clauses=[dict(record_id=c['id'],completed=c['statement'],remaining=c['remaining_operand'],root_qualified_record=selected(c['ordinal']),whole_binding_completed=False)for c in C],partial_completed_clauses=deepcopy(life['partial_completed_clauses']),partial_transitions=deepcopy(life['partial_transitions']),parent_lifecycle=[dict(commitment_id=q['commitment_id'],status='pending',original_completion_test=q['completion_test'],current_pass=ptr(pp,'/parents/'+str(i)))for i,q in enumerate(S['questions'])],all_broad_original_parents_pending=True,preserve_all_historical_contexts=True,operative_exclusions_are_exact_completed_bindings=True,root_adoption_required=True,new_whole_binding_closures=0,automatic_promotions=0))
preserve=save('successor-preservation',dict(schema='Theory404AdvisoryCompletePreservation-v1',binding_supplement=bp,parent_passes=pp,successor_portfolio=port,precise_residual_decisions=res,source_followups=sfp,original_scope=pin(D+'root/execution-scope-v1.json'),whole_binding_partition=S['operative_binding_view'],local_debt_lifecycle=lp,completed_binding_canonical_sha256=sha256(canon(completed)).hexdigest(),inherited_completed_count=128,new_completed_bindings=[],all_historical_contexts=ctx,all63_parents_pending=True,all563_opening_facets_preserved=True,all2302_opening_bindings_investigated=True,all87_inherited_tests_consumed=True,all2_discussion_question_ids_preserved=True,new_current_records=89,successor_tests=89,original46_sources_and50_supplement_prefix_exact=True,new_supplemental_sources=7,inherited_discovery_count=346,inherited_discovery_consumer_pairs=1911,current_discovery_questions=len(discoveries),current_discovery_consumer_pairs=sum(len(d['tests'])for d in discoveries),independent_binding_experiment_claims=0,successor_campaign=405,successor_opened=False,automatic_promotions=0))
covered={(r['commitment_id'],r['facet_id'])for t in targets.values()for r in t['cross_line_guard_bindings']};assert covered==pendingpairs
assert len({r['facet_id']for r in rows})==563 and len(parents)==63 and len(rows)==2302
assert len({(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in source_rows})==len(source_rows)
validation=save('validation',dict(schema='Theory404ContinuityValidation-v1',status='PASS-ADVISORY',root_selected=cp,bindings=2302,facets=563,parents=63,completed_inputs=128,historical_contexts=5353,opening_active_contexts=5171,active_contexts=5171,completed_contexts=182,whole_binding_closures=0,new_whole_binding_closures=0,pending_bindings=2302,pending_facets=563,literal_variants=len(variants),discussion_bindings=9,discussion_tests=2,inherited_tests=87,successor_tests=89,source_counts=dict(literal=46,inherited_supplemental=50,new_supplemental=7,total_supplemental=57,inherited_consumer_pairs=290,new_consumer_pairs=len(source_rows)-290,current_consumer_pairs=len(source_rows)),discovery_counts=dict(inherited_groups=346,inherited_pairs=1911,current_groups=len(discoveries),current_pairs=sum(len(d['tests'])for d in discoveries)),crosslane_only_qualifications=62,mathematical_authority='Root alone adopts receiver mathematics; this advisory preserves all original predicates and exact completed inputs without broad closure.',automatic_promotions=0))
roles=dict(validation=validation,complete_binding_supplement=bp,residual_decisions=res,residual_handoff=hand,local_debt_lifecycle=lp,successor_test_portfolio=port,current_parent_passes=pp,source_followups=sfp,source_action_addenda=sap,successor_preservation=preserve,source_consumer_probes=scp,new_discovery_handoff=discp,inherited_discovery_complete_consumers=icp)
packet=dict(schema='Theory404ContinuityFinalAdvisory-v1',status='PASS-ADVISORY',root_selected=cp,root_mathematical_adjudication=math,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,new_whole_binding_closures=0,new_exact_local_discharges=0,broad_parent_closures=0,native_ports=0,all_current_binding_investigations=2302,all_historical_contexts=5353,opening_active_contexts=5171,opening_completed_inputs=128,successor_pending_bindings=2302,successor_pending_facets=563,successor_completed_inputs=128,successor_active_contexts=5171,successor_completed_contexts=182,successor_tests=89,new_discovery_questions=len(discoveries),current_discovery_consumer_pairs=sum(len(d['tests'])for d in discoveries),inherited_discovery_groups=346,inherited_discovery_consumer_pairs=1911,source_counts=read(validation)['source_counts'],independent_binding_experiment_claims=0,operative_reviews=reviews,current_donor_decisions=donorp,effort_estimate=dict(unit='bounded substantive review unit',estimated=True,substantive_units=6,protected_implementation_units=0,administrative_generation_and_validation_excluded=True),discovery_universe_audit=da,literal_routing_repair=rp,literal_variant_adjudications=vp,semantic_review=semproof,qualification_precedence='Root-selected mathematics and fresh review qualify primary passes. Original literal clauses, source/discovery questions and completed inputs keep precedence; association rows are not independent experiments.',**roles)
save('advisory-packet',packet)
if a.apply:
 for p,b in plan.items():assert not(R/p).exists()or(R/p).read_bytes()==b,('Immutable output differs',p)
 for p,b in plan.items():(R/p).write_bytes(b)
print(json.dumps(dict(mode='APPLIED'if a.apply else'PREVIEW',outputs=len(plan),max_bytes=max(map(len,plan.values())),advisory=pin(PFX+'advisory-packet-v1.json'),validation=read(validation)),indent=2))
