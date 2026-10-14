"""Theory410 continuity integration of exact opening identities and current reviewed consumers.
Adapts Theory409 conservation structure to actual Theory410 schemas and later producers.
All outputs are advisory and append-only; no independent execution credit per row.
"""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
from collections import defaultdict,Counter
import argparse,gzip,json,sys,os
R=Path(__file__).resolve().parents[3]; O=Path(__file__).parent; D='campaign-code/theory410/'; PFX=str(O.relative_to(R))+'/'
cache={}; plan={}; pin_cache={}
def canon(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()
def rel(p):
 p=Path(p)
 if p.is_absolute():
  if p.is_relative_to(R):p=p.relative_to(R)
  elif p.is_relative_to(R.parent/'poly-assist'/'sources'):p=Path('../poly-assist')/p.relative_to(R.parent/'poly-assist')
  else:raise ValueError(('Outside permitted evidence roots',p))
 text=str(p);assert text==str(Path(text))
 if '..'in p.parts:assert text.startswith('../poly-assist/sources/')and '..'not in p.parts[1:]
 t=R/p;base=R.parent/'poly-assist'/'sources'if text.startswith('../poly-assist/sources/')else R;assert t.resolve()==Path(os.path.normpath(str(t)))and t.resolve().is_relative_to(base)
 return text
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
 b=canon(j);assert len(b)<512_000_000
 if gz:b=gzip.compress(b,compresslevel=9,mtime=0)
 assert len(b)<100_000_000
 prior=PFX+stem+'-v1.json'+('.gz'if gz else'')
 if (R/prior).exists()and(R/prior).read_bytes()==b:return pin(prior)
 p=PFX+stem+'-v2.json'+('.gz'if gz else'');assert p not in plan;plan[p]=b;return pin(p)

def normalize(v):
 if isinstance(v,dict):
  out={k:normalize(x)for k,x in v.items()}
  if {'path','bytes','sha256'}<=out.keys():out['path']=rel(out['path']);assert pin(out['path'])=={k:out[k]for k in ('path','bytes','sha256')}
  return out
 if isinstance(v,list):return[normalize(x)for x in v]
 return v
def pair(r):
 if 'commitment_id'in r:return r['commitment_id'],r['facet_id']
 for key in ['exact_literal_binding','exact_inherited_binding','full_inherited_binding']:
  if key in r:return pair(resolve(r[key]))
 raise ValueError(('No binding identity',list(r)))
def qtext(r):
 for k in ['persistent_next_question','remaining_exact_test','next_exact_test','next_question','remaining_operand']:
  if r.get(k):return r[k]
 raise ValueError(list(r))
def sourcekey(r):
 sid=r.get('source_id',r.get('id'));kind=r.get('source_kind',r.get('kind')) or ('literal'if type(sid)is int else'supplemental');return kind,int(sid)if kind=='literal'else sid
ap=argparse.ArgumentParser();ap.add_argument('--selected',required=True);ap.add_argument('--math',required=True);ap.add_argument('--review',action='append',required=True);ap.add_argument('--completion-admission');ap.add_argument('--apply',action='store_true');a=ap.parse_args()
assert a.selected==D+'root/selected-records-input-v1.json'
S=read(D+'root/execution-scope-v1.json');cp=pin(a.selected);C=read(cp)['records'];C=sorted(C,key=lambda r:r['ordinal']);by={r['ordinal']:r for r in C}
assert list(by)==list(range(1,90)) and all(r['root_adjudicated']and not r['full_parent_closed']for r in C)
math=pin(a.math);semproof=pin(PFX+'semantic-review-v1.md')
reviews=[pin(p)for p in a.review]
INV=read(D+'opening-continuity/inventory-v1.json'); INP=INV['complete_inputs']
def selected(n,field=None):return ptr(cp,'/records/'+str(n-1)+(('/'+field)if field else''))
view=read(S['operative_binding_view']);pendingpairs={tuple(p)for p in view['operative_pairs']};assert len(pendingpairs)==2299
assert len({p['commitment_id']for p in S['questions']})==63
life=read(S['local_debt_lifecycle']);completed=deepcopy(life['completed_bindings']);assert len(completed)==131
admission=read(a.completion_admission)if a.completion_admission else None
additions=deepcopy(admission['completed_bindings'])if admission else []
closed={(r['commitment_id'],r['facet_id'])for r in additions};assert len(closed)==len(additions)and closed<=pendingpairs
if admission:assert admission['root_adjudicated']and admission['selected_records']==cp and admission['opening_operative_view']==S['operative_binding_view']
completed+=additions;remainingpairs=pendingpairs-closed

oldcov=read(INP['complete_literal_binding_handoff']);oldport=read(S['complete_current_inputs']['portfolio']);oldsrc=read(S['complete_current_inputs']['source_followups']);port0=read(S['complete_current_inputs']['portfolio'])
oldbind={ (r['commitment_id'],r['facet_id']):(i,r)for i,r in enumerate(oldcov['rows'])}
assert len(oldbind)==2299
assert INP['complete_literal_binding_handoff']['path'].endswith('complete-binding-supplement-v2.json.gz')
role_by_ordinal={n:role for role,ns in INV['role_test_ordinals'].items()for n in ns}
assert len(role_by_ordinal)==89
route=read(INP['complete_literal_routing']);routeby={(r['commitment_id'],r['facet_id']):r for r in route['rows'] if (r['commitment_id'],r['facet_id']) in pendingpairs}
CI=read(INP['complete_context_inventory']);ctx=save('complete-context-inventory',CI);assert len(CI['contexts'])==5353
contexts=defaultdict(list)
for context_index,row in enumerate(CI['contexts']):contexts[(row['commitment_id'],row['facet_id'])].append(context_index)
assert sum(len(contexts[k])for k in pendingpairs)==5168
new_completed_contexts=sum(len(contexts[k])for k in closed);successor_active_contexts=5168-new_completed_contexts;successor_completed_contexts=185+new_completed_contexts

# Actual inherited owner packets, with original pair identities and no ordinal-proximity promotion.
primary={}
for tail,key,lane in [('analytic/literal-results-v1.json.gz','rows','analytic'),('integral-history/literal-facet-handoff-v1.json.gz','rows','integral-history'),('geometry/literal-binding-handoff-v1.json','rows','geometry'),('runtime/runtime-literal-coverage-v2.json','rows','root-runtime')]:
 for i,r in enumerate(read(D+tail)[key]):
  if lane=='integral-history' and not r['primary_owned_here']:continue
  k=tuple(r['new_discussion_binding_pair']) if 'new_discussion_binding_pair'in r else pair(r);assert k not in primary;primary[k]=(r,ptr(D+tail,'/'+key+'/'+str(i)),lane)
assert set(routeby)<=set(primary)
assert set(primary)==pendingpairs
# Root-qualified donors remain distinct from a receiver's full original predicate.
donorp=save('reviewed-donor-guard-decisions',dict(schema='Theory410ReviewedDonorBoundaries-v1',records=[dict(ordinal=c['ordinal'],record_id=c['id'],actual_receiver=c['actual_receiver'],current_statement=c['statement'],guards=c['guards'],remaining_operand=c['remaining_operand'],next_exact_test=c['next_exact_test'],current_selected_record=selected(c['ordinal']))for c in C],current_selected=cp,mathematical_adjudication=math,reviews=reviews,automatic_promotions=0))
def donor(n):return ptr(donorp,'/records/'+str(n-1))
# Integrate actual peer donors for every explicitly out-of-lane binding.
peerpath=D+'integral-history/historical-crosslane-peer-handoff-v1.json.gz'
peerrows=read(peerpath)['rows'];join_rows=[];join_by_pair={};watched=defaultdict(list)
for j,peer in enumerate(peerrows):
 k=pair(peer);r,ref,lane=primary[k]
 eligible=sorted({n for x in peer['current_peer_inputs']for n in x.get('ordinals',[x.get('ordinal')])if n is not None})
 assert lane=='integral-history' and r['primary_owned_here'] and not r['attached_owned_ordinals']
 kind='root-marking'if eligible==[83]else'analytic'
 assert all(role_by_ordinal[n]==kind for n in eligible)
 join_by_pair[k]=len(join_rows)
 join_rows.append(dict(commitment_id=k[0],facet_id=k[1],opening_array_index=r['current_array_index'],original_flag='integral-primary-out-of-lane',actual_donor_role=kind,full_primary_binding=ref,actual_current_peer_handoff=ptr(peerpath,'/rows/'+str(j)),original_question=deepcopy(oldbind[k][1]['original_question']),original_completion_test=deepcopy(oldbind[k][1]['original_completion_test']),current_donor_ordinals=eligible,current_actual_donors=[dict(ordinal=n,statement=by[n]['statement'],guards=by[n]['guards'],remaining_operand=by[n]['remaining_operand'],root_record=selected(n))for n in eligible],receiver_local_mathematical_argument='The actual donor and its receiver/guards are pinned per ordinal. Consume its completed construction only on that receiver. The preserved original completion predicate still requires the actual receiver adapter named below; neither shared ancestry nor the donor calculation supplies that adapter.',exact_missing_original_predicate=deepcopy(oldbind[k][1]['original_completion_test']),current_missing_registered_producers=[dict(registered_commitments=by[n]['parents'],precise_missing_input=by[n]['remaining_operand'],next_probe=by[n]['next_exact_test'])for n in eligible],original_literal_guard_executed=False,full_original_predicate_supplied=False,independent_execution_credit=0,whole_binding_closed=False,automatic_promotions=0))
assert len(join_rows)==35 and Counter(r['actual_donor_role']for r in join_rows)==dict(analytic=31,**{'root-marking':4})
geometry_cross=[]
for j,peer in enumerate(read(D+'geometry/literal-binding-handoff-v1.json')['rows']):
 guard=peer['crosslane_only_changed_producer_guard']
 if not guard:continue
 k=pair(peer);r,ref,lane=primary[k];assert lane=='geometry'and not r['current_receiver_passes']
 ns=guard['required_current_test_ordinals'];assert all(role_by_ordinal[n]!='geometry'for n in ns)
 join_by_pair[k]=len(join_rows);geometry_cross.append(k)
 join_rows.append(dict(commitment_id=k[0],facet_id=k[1],opening_array_index=peer['predecessor_row_index'],original_flag='geometry-primary-out-of-lane',actual_donor_role='multiple-explicit-current-owners',actual_donor_roles={str(n):role_by_ordinal[n]for n in ns},full_primary_binding=ref,actual_current_peer_handoff=ptr(D+'geometry/literal-binding-handoff-v1.json','/rows/'+str(j)),original_question=deepcopy(oldbind[k][1]['original_question']),original_completion_test=deepcopy(oldbind[k][1]['original_completion_test']),current_donor_ordinals=ns,current_actual_donors=[dict(ordinal=n,role=role_by_ordinal[n],statement=by[n]['statement'],guards=by[n]['guards'],remaining_operand=by[n]['remaining_operand'],root_record=selected(n))for n in ns],receiver_local_mathematical_argument=guard['substantive_receiver_decision'],original_owner_integration_completed=True,current_missing_registered_producers=[dict(registered_commitments=by[n]['parents'],precise_missing_input=by[n]['remaining_operand'],next_probe=by[n]['next_exact_test'])for n in ns],exact_missing_original_predicate=deepcopy(oldbind[k][1]['original_completion_test']),original_literal_guard_executed=False,full_original_predicate_supplied=False,independent_execution_credit=0,whole_binding_closed=False,automatic_promotions=0))
assert len(geometry_cross)==25 and len(join_rows)==60
joinp=save('current-crosslane-donor-joins',dict(schema='Theory410CurrentCrosslaneDonorJoins-v1',rows=join_rows,integral_owned_analytic_joins=31,integral_owned_root_marking_joins=4,geometry_owned_other_lane_joins=25,total_explicit_joins=60,role_label_is_not_receiver_ontology=True,current_selected=cp,automatic_promotions=0))
for j,r in enumerate(read(D+'integral-history/literal-facet-handoff-v1.json.gz')['rows']):
 if r['watched_here']:
  k=r['commitment_id'],r['facet_id'];assert k in pendingpairs
  watched[k].append(dict(role='integral-history',full_current_watched_pass=ptr(D+'integral-history/literal-facet-handoff-v1.json.gz','/rows/'+str(j)),independent_execution_credit=0,whole_binding_closed=False))
assert sum(w['role']=='integral-history'for ws in watched.values()for w in ws)==1783
for tail,key,lane,count in [('geometry/watched-producer-passes-v1.json','rows','geometry',1003),('root/marking/consumer-handoff-v1.json','watched_producer_passes','root-marking',13),('analytic/watched-producer-results-v1.json.gz','rows','analytic',1443),('runtime/runtime-literal-coverage-v2.json','rows','root-runtime',23)]:
 packet0=read(D+tail);assert len(packet0[key])==count
 for j,r in enumerate(packet0[key]):
  k=pair(r);assert k in pendingpairs
  watched[k].append(dict(role=lane,full_current_watched_pass=ptr(D+tail,'/'+key+'/'+str(j)),independent_execution_credit=0,whole_binding_closed=False))
elliptic=read(D+'root/marking/elliptic-bridge-supplement-v2.json');elliptic_ns=set(elliptic['affected_consumer_ordinals'])
targetguard=save('marking-target-qualification',dict(schema='Theory410MarkingReceiverTargetQualification-v1',completed_inputs=[selected(n)for n in sorted(elliptic_ns)],primitive_rank4_targets='Both distinct primitive rank4 markings and the original134 rational Hodge40 constructor remain completed inputs.',compact_integral='Actual integral unimodular22, primitiveNS18 with discriminant2304, the174 actual divisors at index1, full fixed integralHodge40 signed equations and positive Hodge-star metric remain completed inputs.',current_cycle_lattices='Both retained target classes now have actual individual prime conic ideals over the common K192 field. Fixedcatalog Chow equality is proved using K3 Picard injectivity. Neither the individual ideal existence nor fixedcatalog Chow equality is a current missing predicate.',elliptic_equations=elliptic['qualification'],current_elliptic_supplement=pin(D+'root/marking/elliptic-bridge-supplement-v2.json'),remaining='Particular original P-marked quotient; actual integral Betti/cycle/period matrices, image index and mixed polarization; full cochain/cup/residue80 and Hodge40/134 interfaces; compatible family/monodromy/field descent. Effective rational functions for all catalog relations and actual composition remain distinct from Chow equality.',independent_review=pin(D+'review-geometry/advisory-packet-v1.json'),mandatory_inherited26=INP['mandatory_current_receiver_qualifications'],mandatory_inherited_qualification_extension=INP['mandatory_current_qualification_extension'],current_root_adjudication=math,automatic_promotions=0))
peerqualification=save('peer-proof-pin-qualification',dict(schema='Theory410PeerProducerChronologyQualification-v1',inherited_qualification=INP['inherited_peer_proof_pin_qualification'],current_verified_analytic_proof=pin(D+'analytic/primary-proofs-v1.md'),current_late_elliptic_supplement=pin(D+'root/marking/elliptic-bridge-supplement-v2.json'),qualification='Older sealed primary packets retain their text and pins. Current selected statements and later elliptic equations/normalization qualify their generic missing-map wording. No packet is rewritten; particular P/Betti/polarization/cup/family questions remain. No independent credit for copied rows.',current_selected=cp,current_root_adjudication=math,automatic_promotions=0))
recorderguard=save('recorder-uniformity-qualification',dict(schema='Theory410RecorderUniformityQualification-v1',affected_ordinals=[40,44,56,63,75],current_selected=cp,completed='One request-independent finite program dispatches across the declared four partition modes, including their rank-changing finite observation map; the frozen service and exact read-set guard define its domain.',guard='The four-mode bounded dispatcher is a completed input. Arbitrary/unbounded partitions and histories, native compiler composition and changed observation laws require distinct producers; no universal finite dispatcher follows.',current_qualified_records=[selected(n)for n in [40,44,56,63,75]],full_parent_closed=False,automatic_promotions=0))
tvqualification=save('historical-TV-qualification',dict(schema='Theory410HistoricalTVContinuityQualification-v1',primary_qualification=pin(D+'analytic/historical-TV-qualification-v1.json'),fresh_review=pin(D+'review-breadth/historical-TV-current-qualification-v1.json'),completed='Theory365 proved original GEM total-variation convergence for all selected a>0/channel. This is inherited completed input with zero new Theory410 credit.',separate_residuals='Finite atomic/native TV impossibility and approximation questions for other laws/approximants retain their exact scope. New adaptive finite observer charts, effective selected density inversion, rational retained streams/native lowering and physical force clocks are separate.',no_blanket_TV_residual_deletion=True,automatic_promotions=0))
def operative_qualifications(ns):
 return dict(current_root_records=[selected(n)for n in ns],late_elliptic_producer=targetguard if elliptic_ns.intersection(ns)else None,original_GEM_TV=tvqualification if set(ns).intersection({8,11,13,14,41,49,64,65})else None,finite_dispatcher=recorderguard if set(ns).intersection({40,44,56,63,75})else None,current_residual_precedence='These current root-qualified statements and exact residuals supersede older generic missing-input summaries; preserved original predicates are never silently erased.')

rows=[];routing=[];crossonly=[];variants=[];variantidx={};variantby_pair={}
parentsby={q['commitment_id']:q for q in S['questions']}
fields=['binding_index','commitment_id','facet_id','original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref','question_display_kind','completion_display_kind','registered_required_producer','prior_scoped_inputs','query_sha256','literal_question_and_guard_input']
for i,k in enumerate(sorted(pendingpairs)):
 if k in routeby:
  oldidx,b=oldbind[k];rr={f:deepcopy(b[f])for f in fields if f in b};rout=routeby[k];ns=rout['current_changed_producer_test_ordinals'];prow,pref,lane=primary[k];ns=ns or ([87]if lane=='root-runtime'else []);oldr=b
  literalref=oldr['receiver_local_argument']['literal_variant_adjudication'];literal=resolve(literalref);remaining=deepcopy(literal['exact_remaining_literal_clauses']);priorcompleted=deepcopy(literal['inherited_completed_literal_clauses'])if'inherited_completed_literal_clauses'in literal else deepcopy(literal.get('completed_literal_clauses',[]))
  rr['inherited_complete_coverage']=ptr(INP['complete_literal_binding_handoff'],'/rows/'+str(oldidx));familyids=rout['family_ids']
  if k in join_by_pair or prow.get('historical_primary_analytic_only') or prow.get('crosslane_analytic_join_required') or prow.get('cross_lane_only') or prow.get('cross_lane_primary_producer_only') or (prow.get('actual_changed_results') and all(x.get('crosslane_analytic_join') for x in prow['actual_changed_results'])):
   crosslane_flag=True
   crossonly.append(dict(commitment_id=k[0],facet_id=k[1],primary_lane=lane,primary_advisory=pref,current_qualified_crosslane_producers=[donor(n)for n in ns],qualification='This primary row consumes opposite-lane donors. The named current donor is an input under its own receiver guards; no compound original interface or independent experiment is inferred.',full_original_predicate_executed=False,automatic_promotions=0))
 else:raise AssertionError(('Unrouted current binding',k))
 vkey=k[1],canon(rr['original_question']),canon(rr['original_completion_test']),canon(remaining)
 if vkey not in variantidx:
  variantidx[vkey]=len(variants);variants.append(dict(facet_id=k[1],literal_question=rr['original_question'],literal_completion_test=rr['original_completion_test'],inherited_literal_variant=literalref,inherited_completed_literal_clauses=priorcompleted,exact_remaining_literal_clauses=remaining,remaining_literal_field_is_historical_full_predicate=True,current_executable_missing_inputs_are_separate=True,current_completed_components_are_inputs=[selected(n,'statement')for n in ns],current_remaining_interfaces=[selected(n,'remaining_operand')for n in ns],literal_clause_precedence='Original completion predicates persist; current completed components are inputs. Donor residuals do not replace original literal clauses.',complete_literal_question_answered=k in closed,exact_literal_completion_admission=pin(a.completion_admission)if k in closed else None,completed_binding_pairs_for_this_predicate=sorted([list(pair)for pair in closed if pair[1]==k[1]]),automatic_promotions=0))
 variantby_pair[k]=variantidx[vkey]
 arg=dict(literal_question=rr['original_question'],literal_completion_test=rr['original_completion_test'],fresh_literal_receiver_probe=pref,current_changed_producers=[donor(n)for n in ns],matched_primary_producer_test_ordinals=ns,actual_applicability_families=familyids,full_original_predicate_supplied=False,independent_experiment_per_binding=False,current_qualification=math,peer_proof_pin_qualification=peerqualification,recorder_uniformity_qualification=recorderguard if any(n in [40,44,56,63,75]for n in ns)else None,semantic_review=semproof,historical_ordinal_bucket_not_used_as_proof=True)
 rr.update(current_array_index=i,all_context_indices=contexts[k],lane=lane,current_residual=dict(original_completion_test=rr['original_completion_test'],historical_full_unclosed_literal_predicate=remaining,exact_missing_original_operands=[selected(n,'remaining_operand')for n in ns],current_primary_remaining=[dict(ordinal=n,remaining_operand_ref=selected(n,'remaining_operand'),next_exact_test_ref=selected(n,'next_exact_test'),root_record=selected(n))for n in ns],historical_residual_is_not_reasserted_as_current=True,current_primary_remaining_are_separate_broader_producer_frontiers=True,lifecycle_closed=False),current_scoped_candidate_inputs=[selected(n)for n in ns],current_completed_clause_inputs=[selected(n,'statement')for n in ns],current_precise_scoped_residuals=[selected(n,'remaining_operand')for n in ns],all_parent_level_new_producers=[by[n]['id']for n in ns],receiver_local_argument=arg,receiver_local_primary_argument=arg,actual_primary_receiver_pass=pref,current_primary_qualification_refs=reviews,reopening_conditions=[dict(exact_original_required_input=rr['original_completion_test'],current_donor_next_probe_refs=[selected(n,'next_exact_test')for n in ns])],prospective_attempt_accepted=False,root_substantive_attempt_adjudication_required=True,original_literal_guard_executed=False,independent_experiment_per_binding=False,facet_closed=False,broader_parent_closed=False,automatic_promotions=0)
 if k in closed:
  rr['facet_closed']=True;rr['original_literal_guard_executed']=True;rr['current_residual'].update(lifecycle_closed=True,exact_missing_original_operands=[],completed_current_literal_input=True,broader_producer_frontiers_remain_separate=True);arg['full_original_predicate_supplied']=True;rr['exact_literal_completion']=deepcopy(next(a for a in additions if(a['commitment_id'],a['facet_id'])==k));rr['reopening_conditions']=deepcopy(rr['exact_literal_completion']['reopening_conditions']);arg['exact_literal_completion_admission']=pin(a.completion_admission);arg['completed_predicate_proof_evidence']=deepcopy(rr['exact_literal_completion']['proof_evidence'])
 rr['current_watched_producer_passes']=watched[k]
 rr['current_producer_change_reconciliation']=operative_qualifications(ns)
 rr['missing_registered_producer']=dict(original_registered_required_producer=deepcopy(rr.get('registered_required_producer')),current_exact_producers=[dict(registered_commitment_ids=by[n]['parents'],exact_missing_input=by[n]['remaining_operand'],next_exact_probe=by[n]['next_exact_test'])for n in ns])
 rr['current_crosslane_join']=ptr(joinp,'/rows/'+str(join_by_pair[k]))if k in join_by_pair else None
 rr['current_marking_receiver_target_qualification']=targetguard if elliptic_ns.intersection(ns)or any(w['role']=='root-marking'for w in watched[k])else None
 arg['current_watched_producer_passes']=watched[k]
 arg['current_crosslane_join']=rr['current_crosslane_join']
 rows.append(rr);routing.append(dict(commitment_id=k[0],facet_id=k[1],binding_index=rr['binding_index'],current_array_index=i,family_ids=familyids,current_changed_producer_test_ordinals=ns,whole_binding_closed=k in closed,actual_primary_pass=pref,execution_owner=lane,automatic_promotions=0))
assert all(r['primary_lane'] in ('analytic','integral-history','geometry','root-runtime')for r in crossonly)
crossp=save('crosslane-original-interface-qualifications',dict(schema='Theory410CrossLaneUnfinishedInterfaces-v1',rows=crossonly,independent_execution_credit=0,automatic_promotions=0))
for vi,v in enumerate(variants):
 ns=sorted({n for r in rows if variantby_pair[pair(r)]==vi for n in routing[r['current_array_index']]['current_changed_producer_test_ordinals']})
 v['current_completed_components_are_inputs']=[selected(n,'statement')for n in ns];v['current_remaining_interfaces']=[selected(n,'remaining_operand')for n in ns];v['current_operative_qualification']=operative_qualifications(ns)
vp=save('literal-variant-adjudications',dict(schema='Theory410LiteralVariantAdjudications-v1',rows=variants,original_predicates_unchanged=True,automatic_promotions=0))
for r in rows:r['receiver_local_argument']['literal_variant_adjudication']=ptr(vp,'/rows/'+str(variantby_pair[(r['commitment_id'],r['facet_id'])]));r['current_residual']['literal_variant_precedence']=r['receiver_local_argument']['literal_variant_adjudication']
rp=save('literal-routing-repair',dict(schema='Theory410LiteralRoutingRepair-v1',rows=routing,current_selected=cp,automatic_promotions=0),True)
parents=[]
for qi,q in enumerate(S['questions']):
 inds=[i for i,r in enumerate(rows)if r['commitment_id']==q['commitment_id']];ns=sorted({n for i in inds for n in routing[i]['current_changed_producer_test_ordinals']})
 parents.append(dict(commitment_id=q['commitment_id'],original_question=q['question'],completion_test=q['completion_test'],full_original_parent_ref=ptr(D+'root/execution-scope-v1.json','/questions/'+str(qi)),current_array_indices=inds,all_facet_ids=sorted({rows[i]['facet_id']for i in inds}),all_context_indices=sorted({x for i in inds for x in rows[i]['all_context_indices']}),receiver_local_argument=dict(actual_binding_passes=[rows[i]['actual_primary_receiver_pass']for i in inds],semantic_review=semproof,current_reviewed_producers=[donor(n)for n in ns],original_parent_and_every_facet_retained=True),reviewed_changed_candidate_ordinals=ns,donor_candidates=[by[n]['id']for n in ns],whole_parent_closed=False,independent_experiment_per_binding=False,automatic_promotions=0))
pp=save('parent-substantive-passes',dict(schema='Theory410FreshParentInvestigations-v1',parents=parents,current_qualified_candidates=cp,automatic_promotions=0));pi={p['commitment_id']:i for i,p in enumerate(parents)}
for r in rows:r['exact_parent_investigation']=ptr(pp,'/parents/'+str(pi[r['commitment_id']]))
bp=save('complete-binding-supplement',dict(schema='Theory410AdvisoryCompleteReceiverCoverage-v1',rows=rows,bindings=2299,parents=63,facets=562,historical_contexts=5353,active_contexts=5168,completed_inputs=131,completed_input_contexts=185,header_semantics='All opening investigations remain. Only explicitly admitted exact literal completions leave the successor pending partition; broad parents stay open.',successor_active_contexts=successor_active_contexts,successor_completed_inputs=len(completed),successor_completed_contexts=successor_completed_contexts,source_actions=46,new_whole_binding_closures=len(closed),independent_binding_experiment_claims=0,current_selected=cp,shared_current_donor_table=donorp,shared_parent_investigations=pp,literal_routing_repair=rp,current_qualification=math,context_inventory=ctx,crosslane_interfaces=crossp,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0),True)
targets={c['id']:dict(existing_bindings=[],cross_line_guard_bindings=[],parent_question_guards=[dict(commitment_id=q['commitment_id'],question=q['question'],completion_test=q['completion_test'],guard=c['remaining_operand'])for q in S['questions']if q['commitment_id']in c['parents']],completed_subtests=[c['statement']],remaining_operand=c['remaining_operand'],next_action=c['next_exact_test'],qualifications=c['guards'],new_pending_records=[],full_parent_closed=False,automatic_promotions=0)for c in C}
for r,rr in zip(rows,routing):
 if (r['commitment_id'],r['facet_id'])in closed:continue
 ns=rr['current_changed_producer_test_ordinals']or[87]
 for n in ns:targets[by[n]['id']]['cross_line_guard_bindings'].append(dict(commitment_id=r['commitment_id'],facet_id=r['facet_id'],binding_index=r['binding_index'],current_array_index=r['current_array_index'],all_historical_context_indices=r['all_context_indices'],association_only=True))
res=save('residual-decisions-advisory',dict(schema='Theory410AdvisoryResidualDecisions-v1',residual_targets=targets,selected=cp,new_pending_records=[],all_original_bindings_investigated=True,all_unclosed_bindings_retained=True,explicit_exact_completed_bindings=additions,root_adjudication_required=True,automatic_promotions=0))
# Exact inherited source consumer partition, with current source provenance qualification.
sourceold=read(INP['complete_source_consumer_probes'])['rows'];sourcecons={};sourceprimary={}
for tail,key in [('analytic/source-action-results-v1.json','consumer_pairs'),('integral-history/source-consumer-probes-v1.json.gz','rows'),('geometry/source-consumer-passes-v1.json','rows'),('runtime/source-consumer-passes-v2.json','rows'),('root/marking/source-consumer-probes-v1.json','rows')]:
 for i,r in enumerate(read(D+tail)[key]):
  kind,sid=sourcekey(r);k=kind,sid,r['consumer_test_ordinal'];assert k not in sourcecons;sourcecons[k]=ptr(D+tail,'/'+key+'/'+str(i));sourceprimary.setdefault((kind,sid),[]).append(sourcecons[k])
expected={(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in sourceold};assert set(sourcecons)==expected and len(expected)==432,(expected-set(sourcecons),set(sourcecons)-expected)
sourcequalification=save('source-authority-qualification',dict(schema='Theory410SourceAuthorityQualification-v1',historical_source_qualification=INP['scope_current_source_role_qualification'],historical_misbinding=pin('campaign-code/theory405/review-continuity/source-authority-qualification-v2.json'),misbinding_guard='The schur-2609.34751 label is Shi-Sui hyperbolic p-convex Plateau, not Schur/Porteous. Its compact codimension-seven receiver hypotheses remain unsupplied.',current_qualification=math,mandatory_current_qualifications=INP['mandatory_current_receiver_qualifications'],inherited_qualification_extension=INP['mandatory_current_qualification_extension'],new_source_receiver_guard='Current root-reviewed source mechanisms retain their exact receiver hypotheses. Actual conic ideals, fixedcatalog Chow equality and explicit normalized Eomega equations are completed inputs; particular original markings and global/family interfaces remain. Milne SVI and Huybrechts Picard injectivity are distinct mechanism obligations from earlier book uses. Source identity aliases are addenda, not extra sources.',recorder_uniformity_qualification=recorderguard,automatic_promotions=0))
newsrc=[];sourceupdates=[];oldsrcids={r['id']for r in oldsrc['additional_source_followups']}
source_aliases={'2609.12854':'conductor-extension-2609.12854-version-unresolved','2610.01829':'t408-compactified-cusp','2609.32065':'zarhin-2609.32065-Smith-difference','1712.02252v3':'floer-1712.02252v3-intersection-complex'}
assert set(source_aliases.values())<=oldsrcids
for tail,key in [('analytic/new-source-followups-v1.json','sources'),('integral-history/new-source-followups-v1.json','sources'),('root/marking/new-source-followups-v1.json','additional_source_followups'),('geometry/new-source-followups-v1.json','rows')]:
 for i,original in enumerate(read(D+tail)[key]):
  r=normalize(deepcopy(original));rawid=original.get('id',original.get('source_id'));r['id']=source_aliases.get(rawid,rawid);r['literal_source_identity']=rawid;r['identity_admission']='Existing source identity with a new mechanism/consumer addendum'if rawid in source_aliases else'Exact declared source identity';r['consumer_test_ordinals']=original.get('consumer_test_ordinals',original.get('consumer_tests'));assert r['id']and r['consumer_test_ordinals']
  r['full_literal_original_source_record']=ptr(D+tail,'/'+key+'/'+str(i));r['original_source_fields_preserved']=True;r['raw_original_record']=normalize(deepcopy(original));r['current_operative_qualification']=operative_qualifications(r['consumer_test_ordinals']);r['automatic_promotions']=0
  r['inherited_source_identity']=r['id']in oldsrcids
  sourceupdates.append(r)
  if not r['inherited_source_identity']:newsrc.append(r)
assert len(sourceupdates)==18 and len(newsrc)==6 and len({r['id']for r in newsrc})==6
updatep=save('current-source-update-universe',dict(schema='Theory410SourceUpdateUniverse-v1',rows=sourceupdates,inherited_identity_updates=12,new_source_identities=6,automatic_promotions=0))

source_rows=[]
for i,r in enumerate(sourceold):
 k=r['source_kind'],r['source_id'],r['consumer_test_ordinal'];n=k[2]
 source_rows.append(dict(source_kind=k[0],source_id=k[1],consumer_test_ordinal=n,full_inherited_source_consumer=ptr(INP['complete_source_consumer_probes'],'/rows/'+str(i)),primary_source_consumer_pass=sourcecons[k],current_root_record=selected(n),receiver_local_statement=by[n]['statement'],remaining_marked_source_receiver_input=by[n]['remaining_operand'],next_receiver_probe=by[n]['next_exact_test'],source_specific_original_question_preserved=True,original_source_predicate_closed=False,independent_execution_credit=0,source_authority_qualification=sourcequalification if k[1]=='schur-2609.34751'else None,automatic_promotions=0))
sourcekeys={(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in source_rows}
for ui,r in enumerate(sourceupdates):
 for n in r['consumer_test_ordinals']:
  k=('supplemental',r['id'],n)
  if k in sourcekeys:
   current=next(x for x in source_rows if(x['source_kind'],x['source_id'],x['consumer_test_ordinal'])==k)
   current.setdefault('current_source_mechanism_updates',[]).append(ptr(updatep,'/rows/'+str(ui)));continue
  sourcekeys.add(k);source_rows.append(dict(source_kind='supplemental',source_id=r['id'],consumer_test_ordinal=n,new_source_current_mechanism=deepcopy(r),current_root_record=selected(n),receiver_local_statement=by[n]['statement'],remaining_marked_source_receiver_input=by[n]['remaining_operand'],next_receiver_probe=by[n]['next_exact_test'],source_specific_original_question_preserved=True,original_source_predicate_closed=False,independent_execution_credit=0,automatic_promotions=0))
for r in source_rows:r['current_producer_change_reconciliation']=operative_qualifications([r['consumer_test_ordinal']])
scp=save('source-consumer-probes',dict(schema='Theory410SourceConsumerProbes-v1',rows=source_rows,inherited_consumer_pairs=432,new_consumer_pairs=len(source_rows)-432,current_consumer_pairs=len(source_rows),source_authority_qualification=sourcequalification,automatic_promotions=0))
sa=[];ss=[]
for kind,key in [('literal','source_actions'),('supplemental','additional_source_followups')]:
 for i,r in enumerate(oldsrc[key]):
  sid=i if kind=='literal'else r['id'];passes=sourceprimary.get((kind,sid),[]);assert passes,(kind,sid)
  record=dict(source_action_ordinal=sid if kind=='literal'else None,source_id=sid,original_literal_record=ptr(S['complete_current_inputs']['source_followups'],'/'+key+'/'+str(i)),current_source_mechanism_passes=passes,current_consumer_probes=[ptr(scp,'/rows/'+str(j))for j,x in enumerate(source_rows)if(x['source_kind'],x['source_id'])==(kind,sid)],all_original_consumer_questions_retained=True,source_action_closed=False,source_authority_qualification=sourcequalification if sid=='schur-2609.34751'else None,automatic_promotions=0);(sa if kind=='literal'else ss).append(record)
for r in newsrc:ss.append(dict(source_id=r['id'],new_source_obligation=r,current_consumer_probes=[ptr(scp,'/rows/'+str(j))for j,x in enumerate(source_rows)if x['source_id']==r['id']],source_action_closed=False,automatic_promotions=0))
sap=save('source-action-addenda',dict(schema='Theory410SourceActionAddenda-v1',rows=sa,supplemental_source_actions=ss,current_source_update_universe=updatep,literal_action_count=46,inherited_supplemental_count=77,supplemental_count=77+len(newsrc),new_source_append_only=True,source_consumer_probes=scp,source_authority_qualification=sourcequalification,automatic_promotions=0))
sfp=save('source-followups',dict(schema='Theory410AdvisorySourceFollowups-v1',source_actions=deepcopy(oldsrc['source_actions']),additional_source_followups=deepcopy(oldsrc['additional_source_followups'])+newsrc,count=46,inherited_additional_source_count=77,additional_source_count=77+len(newsrc),inherited_exact_source_records=S['complete_current_inputs']['source_followups'],current_source_addenda=sap,current_source_update_universe=updatep,original_literal_array_unchanged=True,original_supplemental_prefix_unchanged=True,new_sources_appended=[r['id']for r in newsrc],source_authority_qualification=sourcequalification,root_adoption_required=True,automatic_promotions=0))
# Complete inherited discovery consumers, using identities from their frozen question indices.
HD=read(INP['complete_discovery_handoff']);dc={}
for tail in ['analytic/discovery-consumer-results-v1.json.gz','integral-history/discovery-consumer-probes-v1.json.gz','geometry/discovery-consumer-passes-v1.json','runtime/discovery-consumer-passes-v2.json','root/marking/discovery-consumer-probes-v1.json']:
 for i,r in enumerate(read(D+tail)['rows']):
  qi=r.get('discovery_question_index',r.get('question_index'));did=r.get('discovery_id',r.get('question_id'))
  if qi is not None:
   actual=HD['questions'][qi]['id'];assert did is None or did==actual;did=actual
  assert did is not None
  k=did,r['consumer_test_ordinal'];assert k not in dc;dc[k]=ptr(D+tail,'/rows/'+str(i))
expected={(d['id'],n)for d in HD['questions']for n in d['tests']};assert set(dc)==expected and len(expected)==2920,(len(dc),len(expected),expected-set(dc),set(dc)-expected)
IC=[]
for qi,d in enumerate(HD['questions']):
 for n in d['tests']:
  IC.append(dict(discovery_id=d['id'],consumer_test_ordinal=n,historical_question=ptr(INP['complete_discovery_handoff'],'/questions/'+str(qi)),exact_inherited_consumer_question=ptr(INP['complete_discovery_handoff'],'/questions/'+str(qi)+'/declared_primary_next_questions_by_consumer/'+str(n)),primary_substantive_consumer_pass=dc[(d['id'],n)],current_selected_record=selected(n),actual_current_result=by[n]['statement'],receiver_specific_guards=by[n]['guards'],remaining_consumer_operand=by[n]['remaining_operand'],next_exact_test=by[n]['next_exact_test'],all_inherited_question_components_preserved=True,completed_current_inputs_are_not_missing=True,replay_completed_proofs_as_new_work=False,independent_execution_credit=0,whole_parent_closed=False,automatic_promotions=0))
for r in IC:r['current_producer_change_reconciliation']=operative_qualifications([r['consumer_test_ordinal']])
icp=save('inherited-discovery-consumer-results',dict(schema='Theory410InheritedDiscoveryConsumerResults-v1',rows=IC,discoveries=568,consumer_pairs=2920,current_selected=cp,all_inherited_consumers_preserved=True,automatic_promotions=0))
discoveries=[];newinventory=[]
for qi,d in enumerate(HD['questions']):
 ns=d['tests'];discoveries.append(dict(id=d['id'],tests=ns,origin='inherited-discovery-complete-current-consumers',historical_discovery=ptr(INP['complete_discovery_handoff'],'/questions/'+str(qi)),declared_primary_next_questions_by_consumer={str(n):dict(exact_inherited_consumer_question=ptr(INP['complete_discovery_handoff'],'/questions/'+str(qi)+'/declared_primary_next_questions_by_consumer/'+str(n)),actual_current_consumer_pass=dc[(d['id'],n)],qualified_current_donor=donor(n),next_original_receiver_probe=selected(n,'next_exact_test'),completed_current_inputs_are_not_missing=True)for n in ns},next_exact_test='Consume the exact current qualified producer on each original receiver. Both retained prime conic ideals, fixedcatalog Chow equality, four degree6 Eomega maps and their actual compiler equation-model normalization are completed inputs. Particular P-marked Betti/period matrices, image index, mixed polarization, higher cochains/cup/residue and family/monodromy remain. The bounded four-mode recorder is completed; arbitrary partitions/native composition remain. Original GEM TV convergence is inherited, while finite-atomic and other-approximant TV guards persist. Each per-consumer current residual and original literal predicate is mandatory.',current_qualified_consumer_operands=[donor(n)for n in ns],evidence=[selected(n)for n in ns]))
discovery_qualification=save('new-discovery-misbinding-qualification',dict(schema='Theory410InheritedDiscoveryMisboundSummaryQualification-v1',id='t407-integral-indexed-DPP-ring-order',inherited_qualification=pin('campaign-code/theory407/review-continuity/new-discovery-misbinding-qualification-v1.json'),correct_primary_current_producer=selected(72),correct_primary_family='integral-transfer',correct_mathematics=by[72]['statement'],correct_next_test=by[72]['next_exact_test'],correct_residual=by[72]['remaining_operand'],mandatory_consumers=[56,61,72,75],secondary_recorder_question_preserved=True,sealed_primary_packet_rewritten=False,independent_execution_credit=0,automatic_promotions=0))
for d in discoveries:
 if d['id']=='t407-integral-indexed-DPP-ring-order':d['discovery_misbinding_qualification']=discovery_qualification
 if d['id'] in ['t407-geometry-tauplus','t407-original134-integral-compact-gluing']:d.update(original_question_is_historical=True,completed_producer_qualification=targetguard)
# Preserve literal new questions, with precise post-supplement operative questions.
question_updates={
 't410-analytic-effective-mixed-curve-compiler-map':'Use the four explicit normalized degree6 Eomega maps and degree8 Eplus map to compute integral Betti/period matrices, identify the particular original P quotient, and construct full integral A and family transport. Preserve the CM versus non-CM distinction.',
 't410-integral-integral-primitive6-Hodge-quotient':'Use the completed normalized degree6 Eomega equations to compute actual integral pullbacks, identify the particular original P quotient and its component degrees, and compare its image lattice/polarization with the mixed Eplus/Eomega map. Retain the even-sector Eplus pullback.',
 't410-integral-mixed-Eplus-Eomega-target':'Lift the twenty actual cycles through the completed explicit Eomega and Eplus maps; compute integral Betti matrices, image index, mixed polarization and original compiler marking. Equation existence and equation-model normalization are completed.',
 't410-actual-mixed-compiler-H1':'Use completed normalized Eomega equations and the degree8 even-sector Eplus map to compute original20/134 integral pullbacks and compatible family transport; preserve the actual sector actions.',
}
def add(r,ref,lane,ns=None,question=None):
 ns=ns or r.get('consumer_test_ordinals',r.get('consumers',r.get('mandatory_successor_consumer_tests',r.get('consumer_tests'))));original_q=question or r.get('next_exact_test',r.get('question'));assert ns and original_q and all(n in by for n in ns)
 q=question_updates.get(r['id'],original_q)
 existing=next((d for d in discoveries if d['id']==r['id']),None)
 if existing:
  # Actual identity controls deduplication; a current addendum never overwrites the old question.
  existing.setdefault('current_question_addenda',[]).append(dict(full_record=ref,full_new_question_and_guards=normalize(deepcopy(r)),current_next_exact_test=q,consumer_test_ordinals=ns))
  for n in ns:
   if n not in existing['tests']:existing['tests'].append(n)
   existing['declared_primary_next_questions_by_consumer'].setdefault(str(n),dict(literal_new_question=original_q,current_qualified_discovery_question=q,current_qualified_next_test=selected(n,'next_exact_test')))
  return
 discoveries.append(dict(id=r['id'],tests=ns,origin='new-'+lane,full_primary_discovery_before_qualification=ref,full_new_question_and_guards=normalize(deepcopy(r)),next_exact_test=q,original_question_is_historical=original_q!=q,original_question_preserved=original_q,completed_producer_qualification=targetguard if original_q!=q else None,declared_primary_next_questions_by_consumer={str(n):dict(literal_new_question=original_q,current_qualified_discovery_question=q,current_qualified_next_test=selected(n,'next_exact_test'),current_receiver=selected(n,'actual_receiver'),changed_donor_is_not_original_receiver_map=True)for n in ns},current_qualified_consumer_operands=[donor(n)for n in ns],evidence=[ref],guards=r.get('guards',[])));newinventory.append(dict(id=r['id'],lane=lane,consumer_test_ordinals=ns,full_record=ref))
for tail in ['analytic/new-discovery-questions-v1.json','integral-history/new-discoveries-v1.json']:
 for i,r in enumerate(read(D+tail)['questions']):add(r,ptr(D+tail,'/questions/'+str(i)),tail.split('/')[0])
geometry_new=D+'geometry/new-discoveries-v1.json'
geometry_packet=read(geometry_new)
for i,r in enumerate(geometry_packet['questions']):add(r,ptr(geometry_new,'/questions/'+str(i)),'geometry')
for i,r in enumerate(read(D+'root/marking/new-discoveries-v3.json')['questions']):add(r,ptr(D+'root/marking/new-discoveries-v3.json','/questions/'+str(i)),'root-marking')
for tail in ['review-continuity/root-question-addendum-v1.json']:
 packet0=read(D+tail);key='discoveries'if'discoveries'in packet0 else'questions'
 for i,r in enumerate(packet0[key]):add(r,ptr(D+tail,'/'+key+'/'+str(i)),'root-addendum')
assert len({d['id']for d in discoveries})==len(discoveries)
# Typed outcomes are annotations only; preserve the exact inherited ten without inventing questions.
typed_rows=[]
for i,r in enumerate(read(INP['typed_result_consumer_annotations'])['rows']):
 typed_rows.append(dict(id=r['id'],full_typed_result=ptr(INP['typed_result_consumer_annotations'],'/rows/'+str(i)),full_original_record=deepcopy(r),consumer_test_ordinals=r['consumer_test_ordinals'],qualified_current_consumers=[selected(n)for n in r['consumer_test_ordinals']],current_operative_qualification=operative_qualifications(r['consumer_test_ordinals']),pending_question_created=False,independent_execution_credit=0,automatic_promotions=0))
typedp=save('typed-result-consumer-annotations',dict(schema='Theory410TypedResultConsumerAnnotations-v1',rows=typed_rows,typed_result_count=len(typed_rows),pending_questions_added=0,automatic_promotions=0))
for d in discoveries:d['current_producer_change_reconciliation']=operative_qualifications(d['tests'])

for d in discoveries:d.update(marking_receiver_target_qualification=targetguard if elliptic_ns.intersection(d['tests'])else None,parents=sorted({p for n in d['tests']for p in by[n]['parents']}),mandatory_successor_consumers=True,whole_parent_closed=False,automatic_promotions=0)
discp=save('complete-discovery-handoff',dict(schema='Theory410CompleteDiscoveryConsumerHandoff-v1',questions=discoveries,all_current_scoped_residuals_also_mandatory=True,inherited_accepted_discoveries_consumed=INP['complete_discovery_handoff'],inherited_complete_consumer_results=icp,current_selected=cp,no_discovery_discarded_for_priority=True,automatic_promotions=0))
da=save('discovery-universe-audit',dict(schema='Theory410DiscoveryUniverseConservation-v1',inherited_groups=568,inherited_consumer_pairs=2920,new_groups=len(newinventory),current_groups=len(discoveries),current_pairs=sum(len(d['tests'])for d in discoveries),new_inventory=newinventory,all_inherited_and_primary_ids_preserved=True,independent_execution_credit=0,shared_producers_are_not_independent_experiments=True,automatic_promotions=0))
tests=[]
for c,t in zip(C,port0['tests']):
 n=c['ordinal'];next_probe=c['next_exact_test'] if n!=87 else 'Consume completed Theory410 postactivation public validation as a required closure input. On changed Theory411 producers or contracts, execute fresh public/guard probes, native receiver audits and equal-checker-budget trajectory holdouts; preserve every original runtime predicate. Do not claim new credit for already required Theory410 closure tests.';tref=ptr(INP['successor_test_portfolio'],'/tests/'+str(n-1));original=t;inds=[i for i,r in enumerate(routing)if not r['whole_binding_closed']and(n in r['current_changed_producer_test_ordinals'] or(n==87 and not r['current_changed_producer_test_ordinals']))]
 tests.append(dict(ordinal=n,id='t411-'+c['id'].removeprefix('t410-'),predecessor_test_ids=[t['id']]+([t['discussion_question_id']]if'discussion_question_id'in t else[]),inherited_original_ordinals=[n],consumes_record_ids=[c['id']],current_scoped_input_ref=selected(n),current_exact_residuals=[c['remaining_operand']],next_exact_test=next_probe,current_record_next_exact_test_is_historical_after_current_closure=(n==87),preserved_current_next_exact_test=c['next_exact_test'],current_runtime_public_validation_must_precede_closure=(n==87),actual_receiver=c['actual_receiver'],full_inherited_question_and_guards_ref=tref,opening_execution_test=ptr(D+'root/execution-test-portfolio-v1.json','/tests/'+str(n-1)),inherited_hostile_controls=deepcopy(original.get('inherited_hostile_controls',original.get('hostile_controls',[]))),inherited_controls_are_historical_literal_predicates=True,current_qualified_guards=c['guards'],historical_missing_operands_are_inputs_not_reasserted=True,source_action_ordinals=c.get('source_action_ordinals',[]),missing_registered_producer=dict(registered_commitment_ids=c['parents'],exact_required_input=c['remaining_operand'],producer_status='pending-original-receiver-adapter-or-next-construction'),bounded_success='Changed exact receiver construction or prospective source/guard investigation with explicit missing original input; scheduling alone is not execution.',success_criteria=['Preserve every attached literal predicate and completion guard.','Consume actual completed producers and execute the original receiver-specific interface or guard probe.','Retain all inherited and newly accepted source/discovery consumers.'],cheapest_falsifier=deepcopy(original.get('cheapest_falsifier',original.get('hostile_controls',[]))),reopening_conditions=[c['remaining_operand']],completed_results_are_inputs=True,replay_completed_proofs_as_new_work=False,whole_binding_coverage_from_this_test_alone=False,broader_parents_remain_open=True,status='advisory-successor-frozen-unopened',root_adoption_required=True,complete_literal_binding_obligations=[ptr(rp,'/rows/'+str(i))for i in inds],historical_ordinal_mapping_is_not_ontology=True,mandatory_current_receiver_qualifications=INP['mandatory_current_receiver_qualifications'],current_historical_qualification_admission=INP['mandatory_current_qualification_extension'],additional_discovery_questions=[dict(id=d['id'],question=ptr(discp,'/questions/'+str(j)),next_exact_test=d['next_exact_test'])for j,d in enumerate(discoveries)if n in d['tests']],inherited_discovery_consumer_followups=[dict(discovery_id=r['discovery_id'],current_result=ptr(icp,'/rows/'+str(j)),exact_inherited_consumer_question=r['exact_inherited_consumer_question'])for j,r in enumerate(IC)if n==r['consumer_test_ordinal']],source_specific_consumer_followups=[dict(source_kind=r['source_kind'],source_id=r['source_id'],current_result=ptr(scp,'/rows/'+str(j)))for j,r in enumerate(source_rows)if n==r['consumer_test_ordinal']],mandatory_typed_result_consumer_annotations=[ptr(typedp,'/rows/'+str(i))for i,r in enumerate(read(typedp)['rows'])if n in r['consumer_test_ordinals']],new_source_co_consumers=[r['id']for r in sourceupdates if n in r['consumer_test_ordinals']],required_current_qualification_refs=reviews,automatic_promotions=0))
for t in tests:t['marking_receiver_target_qualification']=targetguard if t['ordinal']in elliptic_ns else None
port=save('successor-test-portfolio',dict(schema='Theory410AdvisorySuccessorPortfolio-v1',tests=tests,counts=dict(total_tests=89,parents=63,facets=len({f for c,f in remainingpairs}),bindings=len(remainingpairs),opening_facets=562,opening_bindings=2299,literal_source_actions=46,supplemental_sources=77+len(newsrc),inherited_supplemental_sources=77,historical_contexts=5353,active_contexts=successor_active_contexts,completed_contexts=successor_completed_contexts,inherited_completed_inputs=131,completed_inputs=len(completed),consumed_new_clauses=89,consumed_inherited_clauses=89),complete_consumption_mapping=[dict(record_id=c['id'],successor_test_ordinals=[c['ordinal']])for c in C],complete_inherited89_clause_consumption=ptr(S['complete_current_inputs']['portfolio'],'/complete_consumption_mapping'),complete_inherited89_test_consumption=S['complete_current_inputs']['portfolio'],source_followups=sfp,complete_binding_handoff=bp,complete_receiver_routing=rp,protected_paper_implementation_budget=S['paper_to_execution_allocation'],mandatory_recurrent_lanes=S['required_lanes'],mathematical_scope='All original receiver questions and accepted discoveries; tests sequence execution without freezing an ontology.',strongest_successor_frontier='Use actual retained conic ideals, fixedcatalog Chow equality, four normalized degree6 Eomega maps and the literal degree8 Eplus map to compute integral Betti matrices, particular P identification, image indices, mixed polarization, higher cochains and compatible family transport. Construct effective principal functions and actual correspondence composition; globalize same-W nonfree Ext1/Atiyah data and original octic resolutions. Extend the actual bounded dispatcher to new partition/history domains, pursue retained arithmetic native lowering and genuine common-force clocks, actual amplified source actions, intrinsic Witt/solid comparisons, and all original source/discovery/receiver predicates',all_original_completion_predicates_preserved=True,current_root_qualified_records=cp,new_discovery_handoff=discp,inherited_discovery_complete_consumers=icp,source_consumer_probes=scp,completed_literal_inputs=completed,recurrent_search_and_trajectory_literal_obligations=[ptr(rp,'/rows/'+str(i))for i,r in enumerate(routing)if r['execution_owner']=='root-runtime'],recurrent_runtime_successor_required=True,successor_campaign=411,successor_opened=False,root_adoption_required=True,root_adjudicated=False,automatic_promotions=0))
hand=save('residual-handoff-advisory',dict(schema='Theory410AdvisoryResidualHandoff-v1',root_residual_decision=res,rows=[dict(record_id=c['id'],**targets[c['id']])for c in C],standalone_pending=[],all_original_parents_pending=True,root_adjudication_required=True,automatic_promotions=0))
lp=save('local-debt-lifecycle-advisory',dict(schema='Theory410AdvisoryLocalDebtLifecycle-v1',previous=S['local_debt_lifecycle'],prior_current_lifecycle=S['local_debt_lifecycle'],current_campaign=410,completed_bindings=completed,new_exact_local_discharges=additions,current_precise_facet_discharges=additions,new_completed_scoped_clauses=[dict(record_id=c['id'],completed=c['statement'],remaining=c['remaining_operand'],root_qualified_record=selected(c['ordinal']),whole_binding_completed=False)for c in C],partial_completed_clauses=deepcopy(life['partial_completed_clauses']),partial_transitions=deepcopy(life['partial_transitions']),parent_lifecycle=[dict(commitment_id=q['commitment_id'],status='pending',original_completion_test=q['completion_test'],current_pass=ptr(pp,'/parents/'+str(i)))for i,q in enumerate(S['questions'])],all_broad_original_parents_pending=True,preserve_all_historical_contexts=True,operative_exclusions_are_exact_completed_bindings=True,root_adoption_required=True,new_whole_binding_closures=len(closed),automatic_promotions=0))
preserve=save('successor-preservation',dict(schema='Theory410AdvisoryCompletePreservation-v1',binding_supplement=bp,parent_passes=pp,successor_portfolio=port,precise_residual_decisions=res,source_followups=sfp,original_scope=pin(D+'root/execution-scope-v1.json'),whole_binding_partition=S['operative_binding_view'],local_debt_lifecycle=lp,completed_binding_canonical_sha256=sha256(canon(completed)).hexdigest(),inherited_completed_count=131,new_completed_bindings=additions,all_historical_contexts=ctx,all63_parents_pending=True,all562_opening_facets_preserved=True,all2299_opening_bindings_investigated=True,all89_inherited_tests_consumed=True,all_inherited_discussion_questions_preserved=True,new_current_records=89,successor_tests=89,original46_sources_and77_supplement_prefix_exact=True,new_supplemental_sources=len(newsrc),inherited_discovery_count=568,inherited_discovery_consumer_pairs=2920,current_discovery_questions=len(discoveries),current_discovery_consumer_pairs=sum(len(d['tests'])for d in discoveries),independent_binding_experiment_claims=0,successor_campaign=411,successor_opened=False,automatic_promotions=0))
covered={(r['commitment_id'],r['facet_id'])for t in targets.values()for r in t['cross_line_guard_bindings']};assert covered==remainingpairs
assert len({r['facet_id']for r in rows})==562 and len(parents)==63 and len(rows)==2299
assert len({(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in source_rows})==len(source_rows)
localreview=save('local-binding-review',dict(schema='Theory410ExplicitLocalBindingReview-v1',status='PASS-ADVISORY',current_selected=cp,rows=[dict(commitment_id=r['commitment_id'],facet_id=r['facet_id'],full_current_binding=ptr(bp,'/rows/'+str(i)),literal_variant=r['receiver_local_argument']['literal_variant_adjudication'],actual_primary_receiver_pass=r['actual_primary_receiver_pass'],current_crosslane_join=r['current_crosslane_join'],current_watched_producer_passes=r['current_watched_producer_passes'],decision='Exact literal predicate completed under explicit root admission; broad parent and other facets persist.'if r['facet_closed']else'Preserve as pending: current producer advances and exact original receiver interfaces are separate.',exact_original_completion_test=deepcopy(r['original_completion_test']),whole_binding_closed=r['facet_closed'],broader_parent_closed=False,automatic_promotions=0)for i,r in enumerate(rows)],literal_binding_count=2299,literal_variants=len(variants),inherited_exact_completed_inputs=131,new_exact_completed_bindings=additions,new_whole_binding_closures=len(closed),completed_original_anti8_is_scoped_input=True,current_crosslane_donor_joins=joinp,marking_receiver_target_qualification=targetguard,root_adoption_required=True,automatic_promotions=0))
validation=save('validation',dict(schema='Theory410ContinuityValidation-v1',status='PASS-ADVISORY',root_selected=cp,bindings=2299,facets=562,parents=63,completed_inputs=len(completed),inherited_completed_inputs=131,historical_contexts=5353,opening_active_contexts=5168,active_contexts=successor_active_contexts,completed_contexts=successor_completed_contexts,whole_binding_closures=len(closed),new_whole_binding_closures=len(closed),pending_bindings=len(remainingpairs),pending_facets=len({f for c,f in remainingpairs}),literal_variants=len(variants),new_discussion_bindings=0,new_discussion_tests=0,inherited_tests=89,successor_tests=89,source_counts=dict(literal=46,inherited_supplemental=77,new_supplemental=len(newsrc),total_supplemental=77+len(newsrc),inherited_consumer_pairs=432,new_consumer_pairs=len(source_rows)-432,current_consumer_pairs=len(source_rows)),discovery_counts=dict(inherited_groups=568,inherited_pairs=2920,current_groups=len(discoveries),current_pairs=sum(len(d['tests'])for d in discoveries)),crosslane_only_qualifications=len(crossonly),crosslane_analytic_joins=31,crosslane_marking_joins=4,geometry_other_lane_joins=25,total_crosslane_joins=60,geometry_watched_passes=1003,root_marking_watched_passes=13,integral_watched_passes=1783,analytic_watched_passes=1443,mathematical_authority='Root alone adopts receiver mathematics; this advisory preserves all original predicates and exact completed inputs without broad closure.',automatic_promotions=0))
roles=dict(validation=validation,complete_binding_supplement=bp,residual_decisions=res,residual_handoff=hand,local_debt_lifecycle=lp,successor_test_portfolio=port,current_parent_passes=pp,source_followups=sfp,source_action_addenda=sap,successor_preservation=preserve,source_consumer_probes=scp,new_discovery_handoff=discp,inherited_discovery_complete_consumers=icp,local_binding_review=localreview,current_crosslane_donor_joins=joinp,marking_receiver_target_qualification=targetguard)
packet=dict(schema='Theory410ContinuityFinalAdvisory-v2',previous_preparation=pin(PFX+'advisory-packet-v1.json'),previous_preparation_validation_failure=pin(PFX+'validation-v1.log'),revision_reason='Serialize every literal variant after collecting all its consumers and the later operative qualifications; no selection or mathematical claim changes.',status='PASS-ADVISORY',root_selected=cp,root_mathematical_adjudication=math,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,new_whole_binding_closures=len(closed),new_exact_local_discharges=len(closed),broad_parent_closures=0,native_ports=0,all_current_binding_investigations=2299,all_historical_contexts=5353,opening_active_contexts=5168,opening_completed_inputs=131,successor_pending_bindings=len(remainingpairs),successor_pending_facets=len({f for c,f in remainingpairs}),successor_completed_inputs=len(completed),successor_active_contexts=successor_active_contexts,successor_completed_contexts=successor_completed_contexts,successor_tests=89,new_discovery_questions=len(discoveries),current_discovery_questions=len(discoveries),appended_new_discovery_questions=len(newinventory),current_discovery_consumer_pairs=sum(len(d['tests'])for d in discoveries),inherited_discovery_groups=568,inherited_discovery_consumer_pairs=2920,source_counts=read(validation)['source_counts'],independent_binding_experiment_claims=0,operative_reviews=reviews,current_donor_decisions=donorp,effort_estimate=dict(unit='bounded substantive review unit',estimated=True,substantive_units=8,protected_implementation_units=0,administrative_generation_and_validation_excluded=True),discovery_universe_audit=da,literal_routing_repair=rp,literal_variant_adjudications=vp,semantic_review=semproof,binding_completion_admission=pin(a.completion_admission)if a.completion_admission else None,new_discovery_misbinding_qualification=discovery_qualification,peer_proof_pin_qualification=peerqualification,recorder_uniformity_qualification=recorderguard,current_source_updates=updatep,typed_result_consumer_annotations=typedp,historical_TV_qualification=tvqualification,current_elliptic_supplement=pin(D+'root/marking/elliptic-bridge-supplement-v2.json'),source_identity_aliases=source_aliases,geometry_other_lane_joins=25,qualification_precedence='Root-selected mathematics and fresh review qualify primary passes. Original literal clauses, source/discovery questions and completed inputs keep precedence; association rows are not independent experiments.',**roles)
save('advisory-packet',packet)
if a.apply:
 for p,b in plan.items():assert not(R/p).exists()or(R/p).read_bytes()==b,('Immutable output differs',p)
 for p,b in plan.items():(R/p).write_bytes(b)
print(json.dumps(dict(mode='APPLIED'if a.apply else'PREVIEW',outputs=len(plan),max_bytes=max(map(len,plan.values())),advisory=pin(PFX+'advisory-packet-v2.json'),validation=read(validation)),indent=2))
