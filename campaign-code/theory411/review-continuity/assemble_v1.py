"""Theory411 continuity integration of exact opening identities and current reviewed consumers.
Adapts Theory409 conservation structure to actual Theory411 schemas and later producers.
All outputs are advisory and append-only; no independent execution credit per row.
"""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
from collections import defaultdict,Counter
import argparse,gzip,json,sys,os
R=Path(__file__).resolve().parents[3]; O=Path(__file__).parent; D='campaign-code/theory411/'; PFX=str(O.relative_to(R))+'/'
cache={}; plan={}; pin_cache={}
def canon(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()
def rel(p):
 p=Path(p); allowed=[R,R.parent/'poly-assist'/'sources',R.parent/'openai'/'math']
 if p.is_absolute():
  if p.is_relative_to(R):p=p.relative_to(R)
  elif p.is_relative_to(allowed[1]):p=Path('../poly-assist')/p.relative_to(R.parent/'poly-assist')
  elif p.is_relative_to(allowed[2]):p=Path('../openai/math')/p.relative_to(allowed[2])
  else:raise ValueError(('Outside permitted evidence roots',p))
 text=str(p);assert text==str(Path(text))
 if '..'in p.parts:assert text.startswith(('../poly-assist/sources/','../openai/math/'))and '..'not in p.parts[1:]
 t=R/p;normalized=Path(os.path.normpath(str(t)));assert t.resolve()==normalized and any(t.resolve().is_relative_to(base)for base in allowed)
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
 p=PFX+stem+'-v1.json'+('.gz'if gz else'');assert p not in plan;plan[p]=b;return pin(p)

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
INV=read(D+'opening-continuity/inventory-v1.json'); INP=deepcopy(INV['complete_inputs'])
PREV=read('campaign-code/theory410/review-continuity/advisory-packet-v2.json')
INP.update(complete_literal_binding_handoff=INP['complete_binding_handoff'],complete_literal_routing=INP['complete_receiver_routing'],complete_source_consumer_probes=INP['source_consumer_probes'],complete_discovery_handoff=INP['new_discovery_handoff'],typed_result_consumer_annotations=PREV['typed_result_consumer_annotations'],scope_current_source_role_qualification=S['complete_current_inputs']['source_role_qualification'],mandatory_current_qualification_extension=pin(D+'root/historical-qualification-admission-v1.json'),inherited_peer_proof_pin_qualification=PREV['peer_proof_pin_qualification'])
opening_context_pin=deepcopy(INP['complete_context_inventory']);INP['complete_context_inventory']=read(PREV['successor_preservation'])['all_historical_contexts'];contextqualification=pin(PFX+'context-reconstruction-v1.json');assert read(contextqualification)['scope_reconstruction_exact']
COUNTS=INV['counts'];assert COUNTS['discovery_groups']==607 and COUNTS['discovery_consumer_pairs']==3164 and COUNTS['source_consumer_pairs']==489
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
CI=read(INP['complete_context_inventory']);ctx=INP['complete_context_inventory'];assert len(CI['contexts'])==5353
contexts=defaultdict(list)
for context_index,row in enumerate(CI['contexts']):contexts[(row['commitment_id'],row['facet_id'])].append(context_index)
assert sum(len(contexts[k])for k in pendingpairs)==5168
new_completed_contexts=sum(len(contexts[k])for k in closed);successor_active_contexts=5168-new_completed_contexts;successor_completed_contexts=185+new_completed_contexts

# Actual inherited owner packets, with original pair identities and no ordinal-proximity promotion.
primary={}
for tail,key,lane in [('analytic/literal-results-v1.json.gz','rows','analytic'),('integral-history/literal-facet-handoff-v1.json.gz','rows','integral-history'),('geometry/literal-binding-handoff-v1.json','rows','geometry'),('runtime/runtime-literal-coverage-v1.json','rows','root-runtime')]:
 for i,r in enumerate(read(D+tail)[key]):
  if lane=='integral-history' and not r['primary_owned_here']:continue
  k=tuple(r['new_discussion_binding_pair']) if 'new_discussion_binding_pair'in r else pair(r);assert k not in primary;primary[k]=(r,ptr(D+tail,'/'+key+'/'+str(i)),lane)
# The analytic packet contains actual analytic producers only. Thirty-one
# historical analytic-owned rows now consume only integral/geometry donors.
# Their actual current watched passes exist and are joined explicitly here.
missing_primary=set(routeby)-set(primary);assert len(missing_primary)==31
peer_inputs=defaultdict(list)
for tail,lane in [('integral-history/literal-facet-handoff-v1.json.gz','integral-history'),('geometry/watched-producer-passes-v1.json','geometry')]:
 for i,r in enumerate(read(D+tail)['rows']):
  k=pair(r)
  if k not in missing_primary:continue
  if lane=='integral-history':ns=[x['ordinal']for x in r['actual_local_changed_producers']]
  else:ns=[resolve(x)['ordinal']for x in r['current_receiver_passes']]
  if ns:peer_inputs[k].append(dict(role=lane,ordinals=ns,actual_watched_pass=ptr(D+tail,'/rows/'+str(i))))
analytic_peer_rows=[]
for k in sorted(missing_primary):
 route0=routeby[k];ns=route0['current_changed_producer_test_ordinals'];assert route0['execution_owner']=='analytic'and all(role_by_ordinal[n]!='analytic'for n in ns)
 assert set(ns)=={n for row in peer_inputs[k]for n in row['ordinals']},(k,ns,peer_inputs[k])
 oldidx,oldr=oldbind[k]
 analytic_peer_rows.append(dict(commitment_id=k[0],facet_id=k[1],current_array_index=oldr['current_array_index'],original_owner='analytic',historical_ownership_retained=True,current_donor_ordinals=ns,actual_peer_inputs=peer_inputs[k],original_question=deepcopy(oldr['original_question']),original_completion_test=deepcopy(oldr['original_completion_test']),full_original_binding=ptr(INP['complete_literal_binding_handoff'],'/rows/'+str(oldidx)),current_root_donors=[selected(n)for n in ns],current_missing_original_interface=deepcopy(oldr['original_completion_test']),exact_current_producer_residuals=[selected(n,'remaining_operand')for n in ns],receiver_local_argument='Actual fresh watched passes provide the routed current producers, under their own receiver guards. The original literal interface remains unconstructed wherever its preserved completion predicate exceeds those producer results. Historical ownership does not supply an analytic adapter or consumer theorem.',historical_primary_analytic_only=True,full_original_predicate_supplied=False,original_literal_guard_executed=False,independent_execution_credit=0,whole_binding_closed=False,automatic_promotions=0))
analytic_peer_pin=save('historical-analytic-current-peer-handoff',dict(schema='Theory411HistoricalAnalyticCurrentPeerReconciliation-v1',rows=analytic_peer_rows,omitted_primary_rows_reconciled=31,actual_current_watched_evidence_used=True,independent_execution_credit=0,root_adoption_required=True,automatic_promotions=0))
for i,r in enumerate(analytic_peer_rows):primary[pair(r)]=(r,ptr(analytic_peer_pin,'/rows/'+str(i)),'analytic')
assert set(primary)==pendingpairs
# Root-qualified donors remain distinct from a receiver's full original predicate.
donorp=save('reviewed-donor-guard-decisions',dict(schema='Theory411ReviewedDonorBoundaries-v1',records=[dict(ordinal=c['ordinal'],record_id=c['id'],actual_receiver=c['actual_receiver'],current_statement=c['statement'],guards=c['guards'],remaining_operand=c['remaining_operand'],next_exact_test=c['next_exact_test'],current_selected_record=selected(c['ordinal']))for c in C],current_selected=cp,mathematical_adjudication=math,reviews=reviews,automatic_promotions=0))
def donor(n):return ptr(donorp,'/records/'+str(n-1))
# Join the actual Theory411 producer schema by exact pair, not old ordinal buckets.
peerpath=D+'integral-history/historical-crosslane-peer-handoff-v1.json.gz'
peerrows=read(peerpath)['rows'];join_rows=[];join_by_pair={};watched=defaultdict(list)
for j,peer in enumerate(peerrows):
 k=pair(peer);r,ref,lane=primary[k]
 eligible=sorted({x['ordinal'] for x in peer['actual_peer_joins']})
 assert lane=='integral-history' and r['primary_owned_here'] and not r['actual_local_changed_producers']
 kind='root-marking' if eligible==[83] else 'analytic'
 assert all(role_by_ordinal[n]==kind for n in eligible)
 join_by_pair[k]=len(join_rows)
 join_rows.append(dict(commitment_id=k[0],facet_id=k[1],opening_array_index=r['current_array_index'],original_flag='integral-primary-out-of-lane',actual_donor_role=kind,full_primary_binding=ref,actual_current_peer_handoff=ptr(peerpath,'/rows/'+str(j)),original_question=deepcopy(oldbind[k][1]['original_question']),original_completion_test=deepcopy(oldbind[k][1]['original_completion_test']),current_donor_ordinals=eligible,current_actual_donors=[dict(ordinal=n,statement=by[n]['statement'],guards=by[n]['guards'],remaining_operand=by[n]['remaining_operand'],root_record=selected(n))for n in eligible],receiver_local_mathematical_argument='The actual peer record and reviewed receiver guards supply a current producer pass. They do not construct the preserved original consumer interface or answer its full predicate.',exact_missing_original_predicate=deepcopy(oldbind[k][1]['original_completion_test']),current_missing_registered_producers=[dict(registered_commitments=by[n]['parents'],precise_missing_input=by[n]['remaining_operand'],next_probe=by[n]['next_exact_test'])for n in eligible],original_literal_guard_executed=False,full_original_predicate_supplied=False,independent_execution_credit=0,whole_binding_closed=False,automatic_promotions=0))
assert len(join_rows)==35 and Counter(r['actual_donor_role']for r in join_rows)==dict(analytic=31,**{'root-marking':4})
geometry_cross=[]
for j,peer in enumerate(read(D+'geometry/literal-binding-handoff-v1.json')['rows']):
 if peer['current_receiver_passes']:continue
 k=pair(peer);r,ref,lane=primary[k];assert lane=='geometry'
 ns=routeby[k]['current_changed_producer_test_ordinals'];assert all(role_by_ordinal[n]!='geometry' for n in ns)
 assert set(ns)==set(peer['other_lane_tests_retained'])
 join_by_pair[k]=len(join_rows);geometry_cross.append(k)
 join_rows.append(dict(commitment_id=k[0],facet_id=k[1],opening_array_index=peer['predecessor_row_index'],original_flag='geometry-primary-out-of-lane',actual_donor_role='multiple-explicit-current-owners',actual_donor_roles={str(n):role_by_ordinal[n]for n in ns},full_primary_binding=ref,actual_current_peer_handoff=ptr(D+'geometry/literal-binding-handoff-v1.json','/rows/'+str(j)),original_question=deepcopy(oldbind[k][1]['original_question']),original_completion_test=deepcopy(oldbind[k][1]['original_completion_test']),current_donor_ordinals=ns,current_actual_donors=[dict(ordinal=n,role=role_by_ordinal[n],statement=by[n]['statement'],guards=by[n]['guards'],remaining_operand=by[n]['remaining_operand'],root_record=selected(n))for n in ns],receiver_local_mathematical_argument=peer['receiver_decision'],original_owner_integration_completed=True,current_missing_registered_producers=[dict(registered_commitments=by[n]['parents'],precise_missing_input=by[n]['remaining_operand'],next_probe=by[n]['next_exact_test'])for n in ns],exact_missing_original_predicate=deepcopy(oldbind[k][1]['original_completion_test']),original_literal_guard_executed=False,full_original_predicate_supplied=False,independent_execution_credit=0,whole_binding_closed=False,automatic_promotions=0))
assert len(geometry_cross)==25 and len(join_rows)==60
for i,r in enumerate(analytic_peer_rows):
 k=pair(r);ns=r['current_donor_ordinals'];join_by_pair[k]=len(join_rows)
 join_rows.append(dict(commitment_id=k[0],facet_id=k[1],opening_array_index=r['current_array_index'],original_flag='analytic-historical-owner-current-crosslane',actual_donor_role='multiple-explicit-current-owners',actual_donor_roles={str(n):role_by_ordinal[n]for n in ns},full_primary_binding=ptr(analytic_peer_pin,'/rows/'+str(i)),actual_current_peer_handoff=ptr(analytic_peer_pin,'/rows/'+str(i)),original_question=r['original_question'],original_completion_test=r['original_completion_test'],current_donor_ordinals=ns,current_actual_donors=[dict(ordinal=n,root_record=selected(n),statement=by[n]['statement'],guards=by[n]['guards'],remaining_operand=by[n]['remaining_operand'])for n in ns],receiver_local_mathematical_argument=r['receiver_local_argument'],original_owner_integration_completed=True,current_missing_registered_producers=[dict(registered_commitments=by[n]['parents'],precise_missing_input=by[n]['remaining_operand'],next_probe=by[n]['next_exact_test'])for n in ns],exact_missing_original_predicate=r['original_completion_test'],original_literal_guard_executed=False,full_original_predicate_supplied=False,independent_execution_credit=0,whole_binding_closed=False,automatic_promotions=0))
assert len(join_rows)==91
joinp=save('current-crosslane-donor-joins',dict(schema='Theory411CurrentCrosslaneDonorJoins-v1',rows=join_rows,integral_owned_analytic_joins=31,integral_owned_root_marking_joins=4,geometry_owned_other_lane_joins=25,analytic_historical_crosslane_joins=31,total_explicit_joins=91,role_label_is_not_receiver_ontology=True,current_selected=cp,automatic_promotions=0))
for j,r in enumerate(read(D+'integral-history/literal-facet-handoff-v1.json.gz')['rows']):
 if r['watched_here']:
  k=pair(r);assert k in pendingpairs
  watched[k].append(dict(role='integral-history',full_current_watched_pass=ptr(D+'integral-history/literal-facet-handoff-v1.json.gz','/rows/'+str(j)),independent_execution_credit=0,whole_binding_closed=False))
assert sum(w['role']=='integral-history'for ws in watched.values()for w in ws)==1783
for tail,key,lane,count in [('geometry/watched-producer-passes-v1.json','rows','geometry',1028),('root/marking/consumer-handoff-v1.json','watched_producer_passes','root-marking',13),('analytic/watched-producer-results-v1.json.gz','rows','analytic',534),('runtime/runtime-literal-coverage-v1.json','rows','root-runtime',23)]:
 packet0=read(D+tail);assert len(packet0[key])==count
 for j,r in enumerate(packet0[key]):
  k=pair(r);assert k in pendingpairs
  watched[k].append(dict(role=lane,full_current_watched_pass=ptr(D+tail,'/'+key+'/'+str(j)),independent_execution_credit=0,whole_binding_closed=False))
precedence=pin(D+'root/current-producer-precedence-v1.json');qualrows=read(precedence)['qualifications']
elliptic_ns=set(qualrows[0]['consumer_test_ordinals'])
targetguard=save('marking-target-qualification',dict(schema='Theory411MarkingReceiverTargetQualification-v1',current_producer_precedence=precedence,root_selected=cp,completed_inputs=[selected(n)for n in sorted(elliptic_ns)],completed_marked_finite_isomorphism=True,odd_index81_and_elliptic_index9_are_distinct=True,joint_declared_etale_family_completed=True,original_a_family_beyond_two_jets_open=True,principal_function_domain='Actual24-conic15-relation lattice only',remaining='Actual geometric norm/Prym/dual-kernel realization, mixed Eplus markings, original geometric higher comparisons and global family transport remain. Full catalog functions, composition and inverse reconstruction are separate.',mandatory_inherited38=INP['mandatory_current_receiver_qualifications'],current_historical_qualification_extension=INP['mandatory_current_qualification_extension'],independent_review=pin(D+'review-math-geometry/advisory-review-v1.json'),current_root_adjudication=math,automatic_promotions=0))
peerqualification=save('peer-proof-pin-qualification',dict(schema='Theory411PeerProducerChronologyQualification-v1',inherited_qualification=INP['inherited_peer_proof_pin_qualification'],current_verified_analytic_proof=pin(D+'analytic/primary-proofs-v1.md'),current_producer_precedence=precedence,qualification='Sealed primary packets preserve their exact old wording and pins. The current root-selected statements and precedence packet make completed local inputs operative; no generic missing-map or missing-function phrase may undo them. Geometric canonicity, larger original predicates and native interfaces stay pending.',current_selected=cp,current_root_adjudication=math,automatic_promotions=0))
recorderguard=save('recorder-uniformity-qualification',dict(schema='Theory411RecorderUniformityQualification-v1',affected_ordinals=[40,44,56,63,72,75],current_selected=cp,completed='One fixed finite program accepts every canonical partition of81 on the declared bounded history/count domain. Actual retained-pair differential and cup are separately callable guarded operations.',guard='Unbounded arithmetic/history, analytic EML, native grammar composition, original fine-history source law and physical generator/state/domain/clock remain distinct.',current_qualified_records=[selected(n)for n in [40,44,56,63,72,75]],full_parent_closed=False,automatic_promotions=0))
tvqualification=save('historical-TV-qualification',dict(schema='Theory411HistoricalTVContinuityQualification-v1',inherited_exact_qualification=PREV['historical_TV_qualification'],completed='Theory365 original GEM total-variation convergence for all a>0/channel remains a completed historical input with zero new credit.',current_root_records=[selected(n)for n in [8,11,13,14,41,49,64,65]],normalizer_domain='All-positive-u,a written contour theorem and bounded rational CLI are distinct.',separate_residuals='Other approximants, finite atomic/native TV impossibility, analytic native lowering and original geometric state/physical clocks preserve their receiver guards.',automatic_promotions=0))
consumerqual=pin(D+'review-math-geometry/consumer-qualifications-v1.json')
def operative_qualifications(ns):
 return dict(current_root_records=[selected(n)for n in ns],current_root_producer_precedence=[ptr(precedence,'/qualifications/'+str(i))for i,q in enumerate(qualrows)if set(ns).intersection(q['consumer_test_ordinals'])],current_historical_qualification_extension=INP['mandatory_current_qualification_extension'],late_elliptic_producer=targetguard if elliptic_ns.intersection(ns)else None,original_GEM_TV=tvqualification if set(ns).intersection({8,11,13,14,41,49,64,65})else None,finite_dispatcher=recorderguard if set(ns).intersection({40,44,56,63,72,75})else None,current_residual_precedence='Current root-qualified completed statements and exact residuals supersede older generic missing-input summaries. Original predicates remain and donor completion alone never discharges them.')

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
crossp=save('crosslane-original-interface-qualifications',dict(schema='Theory411CrossLaneUnfinishedInterfaces-v1',rows=crossonly,independent_execution_credit=0,automatic_promotions=0))
for vi,v in enumerate(variants):
 ns=sorted({n for r in rows if variantby_pair[pair(r)]==vi for n in routing[r['current_array_index']]['current_changed_producer_test_ordinals']})
 v['current_completed_components_are_inputs']=[selected(n,'statement')for n in ns];v['current_remaining_interfaces']=[selected(n,'remaining_operand')for n in ns];v['current_operative_qualification']=operative_qualifications(ns)
vp=save('literal-variant-adjudications',dict(schema='Theory411LiteralVariantAdjudications-v1',rows=variants,original_predicates_unchanged=True,automatic_promotions=0))
for r in rows:r['receiver_local_argument']['literal_variant_adjudication']=ptr(vp,'/rows/'+str(variantby_pair[(r['commitment_id'],r['facet_id'])]));r['current_residual']['literal_variant_precedence']=r['receiver_local_argument']['literal_variant_adjudication']
rp=save('literal-routing-repair',dict(schema='Theory411LiteralRoutingRepair-v1',rows=routing,current_selected=cp,automatic_promotions=0),True)
parents=[]
for qi,q in enumerate(S['questions']):
 inds=[i for i,r in enumerate(rows)if r['commitment_id']==q['commitment_id']];ns=sorted({n for i in inds for n in routing[i]['current_changed_producer_test_ordinals']})
 parents.append(dict(commitment_id=q['commitment_id'],original_question=q['question'],completion_test=q['completion_test'],full_original_parent_ref=ptr(D+'root/execution-scope-v1.json','/questions/'+str(qi)),current_array_indices=inds,all_facet_ids=sorted({rows[i]['facet_id']for i in inds}),all_context_indices=sorted({x for i in inds for x in rows[i]['all_context_indices']}),receiver_local_argument=dict(actual_binding_passes=[rows[i]['actual_primary_receiver_pass']for i in inds],semantic_review=semproof,current_reviewed_producers=[donor(n)for n in ns],original_parent_and_every_facet_retained=True),reviewed_changed_candidate_ordinals=ns,donor_candidates=[by[n]['id']for n in ns],whole_parent_closed=False,independent_experiment_per_binding=False,automatic_promotions=0))
pp=save('parent-substantive-passes',dict(schema='Theory411FreshParentInvestigations-v1',parents=parents,current_qualified_candidates=cp,automatic_promotions=0));pi={p['commitment_id']:i for i,p in enumerate(parents)}
for r in rows:r['exact_parent_investigation']=ptr(pp,'/parents/'+str(pi[r['commitment_id']]))
bp=save('complete-binding-supplement',dict(schema='Theory411AdvisoryCompleteReceiverCoverage-v1',rows=rows,bindings=2299,parents=63,facets=562,historical_contexts=5353,active_contexts=5168,completed_inputs=131,completed_input_contexts=185,header_semantics='All opening investigations remain. Only explicitly admitted exact literal completions leave the successor pending partition; broad parents stay open.',successor_active_contexts=successor_active_contexts,successor_completed_inputs=len(completed),successor_completed_contexts=successor_completed_contexts,source_actions=46,new_whole_binding_closures=len(closed),independent_binding_experiment_claims=0,current_selected=cp,shared_current_donor_table=donorp,shared_parent_investigations=pp,literal_routing_repair=rp,current_qualification=math,context_inventory=ctx,crosslane_interfaces=crossp,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0),True)
targets={c['id']:dict(existing_bindings=[],cross_line_guard_bindings=[],parent_question_guards=[dict(commitment_id=q['commitment_id'],question=q['question'],completion_test=q['completion_test'],guard=c['remaining_operand'])for q in S['questions']if q['commitment_id']in c['parents']],completed_subtests=[c['statement']],remaining_operand=c['remaining_operand'],next_action=c['next_exact_test'],qualifications=c['guards'],new_pending_records=[],full_parent_closed=False,automatic_promotions=0)for c in C}
for r,rr in zip(rows,routing):
 if (r['commitment_id'],r['facet_id'])in closed:continue
 ns=rr['current_changed_producer_test_ordinals']or[87]
 for n in ns:targets[by[n]['id']]['cross_line_guard_bindings'].append(dict(commitment_id=r['commitment_id'],facet_id=r['facet_id'],binding_index=r['binding_index'],current_array_index=r['current_array_index'],all_historical_context_indices=r['all_context_indices'],association_only=True))
res=save('residual-decisions-advisory',dict(schema='Theory411AdvisoryResidualDecisions-v1',residual_targets=targets,selected=cp,new_pending_records=[],all_original_bindings_investigated=True,all_unclosed_bindings_retained=True,explicit_exact_completed_bindings=additions,root_adjudication_required=True,automatic_promotions=0))
# Exact inherited source consumers are a partition by frozen identity and test.
sourceold=read(INP['complete_source_consumer_probes'])['rows'];sourcecons={};sourceprimary={}
for tail,key in [('analytic/source-action-results-v1.json','consumer_pairs'),('integral-history/source-consumer-probes-v1.json.gz','rows'),('geometry/source-consumer-passes-v1.json','rows'),('runtime/source-consumer-passes-v1.json','rows'),('root/marking/source-consumer-probes-v1.json','rows')]:
 for i,r in enumerate(read(D+tail)[key]):
  kind,sid=sourcekey(r);k=kind,sid,r['consumer_test_ordinal'];assert k not in sourcecons,k
  sourcecons[k]=ptr(D+tail,'/'+key+'/'+str(i));sourceprimary.setdefault((kind,sid),[]).append(sourcecons[k])
expected={(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in sourceold}
assert set(sourcecons)==expected and len(expected)==489,(expected-set(sourcecons),set(sourcecons)-expected)
sourcequalification=save('source-authority-qualification',dict(schema='Theory411SourceAuthorityQualification-v1',historical_source_qualification=INP['scope_current_source_role_qualification'],historical_misbinding=pin('campaign-code/theory405/review-continuity/source-authority-qualification-v2.json'),misbinding_guard='The schur-2609.34751 label is Shi-Sui hyperbolic p-convex Plateau, not Schur/Porteous; its exact receiver hypotheses remain.',current_qualification=math,mandatory_current_qualifications=INP['mandatory_current_receiver_qualifications'],inherited_qualification_extension=INP['mandatory_current_qualification_extension'],new_source_receiver_guard='A paper identity is distinct from a research-family label. Existing source IDs receive mechanism addenda. Four integral family records have no source window and receive zero new-source or fresh-reading credit; their research obligations survive via exact discovery and selected-record references.',recorder_uniformity_qualification=recorderguard,current_producer_precedence=precedence,automatic_promotions=0))
newsrc=[];sourceupdates=[];mechanismonly=[];oldsrcids={r['id']for r in oldsrc['additional_source_followups']}
source_aliases={'math-9912245v1':'BFmath9912245v1','1712.02252v3':'floer-1712.02252v3-intersection-complex','2610.01829':'t408-compactified-cusp','ozeki-2209.01811v2.tex':'ozeki-2209.01811v2','2609.32065':'zarhin-2609.32065-Smith-difference','01-introduction.tex':'oai-split-abelian-eightfolds-2026-09-18'}
newids=set()
def sourceupdate(original,ref,kind,sid,identity_note,window=None):
 r=normalize(deepcopy(original));ns=original.get('consumer_test_ordinals',original.get('consumer_tests'));assert ns and all(n in by for n in ns)
 r.update(id=sid,source_id=sid,source_kind=kind,literal_source_identity=original.get('id',original.get('source_id')),identity_admission=identity_note,consumer_test_ordinals=ns,full_literal_original_source_record=ref,original_source_fields_preserved=True,raw_original_record=normalize(deepcopy(original)),current_operative_qualification=operative_qualifications(ns),automatic_promotions=0)
 if window:r['exact_current_source_window']=window
 inherited=kind=='literal'or sid in oldsrcids;r['inherited_source_identity']=inherited;sourceupdates.append(r)
 if not inherited and sid not in newids:newsrc.append(r);newids.add(sid)
for tail,key in [('analytic/new-source-followups-v1.json','sources'),('root/marking/new-source-followups-v1.json','additional_source_followups'),('geometry/new-source-followups-v1.json','rows')]:
 for i,r in enumerate(read(D+tail)[key]):
  rawid=r.get('id',r.get('source_id'));sid=source_aliases.get(rawid,rawid)
  sourceupdate(r,ptr(D+tail,'/'+key+'/'+str(i)),'supplemental',sid,'Existing exact source with a mechanism/consumer addendum'if sid in oldsrcids else'Newly registered source-followup identity; this does not imply a newly downloaded paper')
# Integral t411-source-* strings denote mathematical families, not paper identities.
winpath=D+'integral-history/source-read-windows-v1.json.gz';wins=read(winpath)['windows']
for i,r in enumerate(read(D+'integral-history/new-source-followups-v1.json')['sources']):
 ref=ptr(D+'integral-history/new-source-followups-v1.json','/sources/'+str(i))
 if not r['source_windows']:
  mechanismonly.append(dict(id=r['id'],full_mechanism_record=ref,consumer_test_ordinals=r['consumer_test_ordinals'],actual_receiver_producers=[selected(n)for n in r['consumer_test_ordinals']],source_identity_admitted=False,fresh_source_reading_credit=0,new_source_identity_credit=0,question_preserved=True,automatic_promotions=0));continue
 for wi in r['source_windows']:
  w=wins[wi];sid=w['source_id'];kind='literal'if sid.isdecimal()else'supplemental';sid=int(sid)if kind=='literal'else sid
  assert (kind=='literal'and sid in (8,19))or sid in oldsrcids
  # Existing literal identities are verified against the original source anchor.
  if kind=='literal':
   original=read('campaign-code/theory386/continuity-prep/generated/all-literal-source-actions-v1.json')['source_actions'][sid]
   anchors=original['literal_action']['full_root_retained_source_action']['action']['source_anchors']
   assert any(x['path']==w['source']['path']and x['sha256']==w['source']['sha256']for x in anchors)
  sourceupdate(r,ref,kind,sid,'Current family mechanism under the actual already-registered source window; the family label is not another paper',ptr(winpath,'/windows/'+str(wi)))
assert len(newsrc)==3 and len(newids)==3 and len(mechanismonly)==4
updatep=save('current-source-update-universe',dict(schema='Theory411SourceUpdateUniverse-v1',rows=sourceupdates,mechanism_only_followups=mechanismonly,inherited_identity_updates=sum(r['inherited_source_identity']for r in sourceupdates),new_source_identities=len(newsrc),all_primary_family_and_source_rows_preserved=True,source_identity_aliases=source_aliases,automatic_promotions=0))
source_rows=[]
for i,r in enumerate(sourceold):
 k=r['source_kind'],r['source_id'],r['consumer_test_ordinal'];n=k[2]
 source_rows.append(dict(source_kind=k[0],source_id=k[1],consumer_test_ordinal=n,full_inherited_source_consumer=ptr(INP['complete_source_consumer_probes'],'/rows/'+str(i)),primary_source_consumer_pass=sourcecons[k],current_root_record=selected(n),receiver_local_statement=by[n]['statement'],remaining_marked_source_receiver_input=by[n]['remaining_operand'],next_receiver_probe=by[n]['next_exact_test'],source_specific_original_question_preserved=True,original_source_predicate_closed=False,independent_execution_credit=0,source_authority_qualification=sourcequalification,automatic_promotions=0))
sourcekeys={(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in source_rows}
for ui,r in enumerate(sourceupdates):
 for n in r['consumer_test_ordinals']:
  k=(r['source_kind'],r['id'],n)
  if k in sourcekeys:
   current=next(x for x in source_rows if(x['source_kind'],x['source_id'],x['consumer_test_ordinal'])==k)
   current.setdefault('current_source_mechanism_updates',[]).append(ptr(updatep,'/rows/'+str(ui)));continue
  sourcekeys.add(k);source_rows.append(dict(source_kind=k[0],source_id=k[1],consumer_test_ordinal=n,new_source_current_mechanism=ptr(updatep,'/rows/'+str(ui)),current_root_record=selected(n),receiver_local_statement=by[n]['statement'],remaining_marked_source_receiver_input=by[n]['remaining_operand'],next_receiver_probe=by[n]['next_exact_test'],source_specific_original_question_preserved=True,original_source_predicate_closed=False,independent_execution_credit=0,source_authority_qualification=sourcequalification,automatic_promotions=0))
for r in source_rows:r['current_producer_change_reconciliation']=operative_qualifications([r['consumer_test_ordinal']])
scp=save('source-consumer-probes',dict(schema='Theory411SourceConsumerProbes-v1',rows=source_rows,inherited_consumer_pairs=489,new_consumer_pairs=len(source_rows)-489,current_consumer_pairs=len(source_rows),source_authority_qualification=sourcequalification,automatic_promotions=0))
sa=[];ss=[]
for kind,key in [('literal','source_actions'),('supplemental','additional_source_followups')]:
 for i,r in enumerate(oldsrc[key]):
  sid=i if kind=='literal'else r['id'];passes=sourceprimary.get((kind,sid),[]);assert passes,(kind,sid)
  record=dict(source_action_ordinal=sid if kind=='literal'else None,source_id=sid,original_literal_record=ptr(S['complete_current_inputs']['source_followups'],'/'+key+'/'+str(i)),current_source_mechanism_passes=passes,current_consumer_probes=[ptr(scp,'/rows/'+str(j))for j,x in enumerate(source_rows)if(x['source_kind'],x['source_id'])==(kind,sid)],all_original_consumer_questions_retained=True,source_action_closed=False,source_authority_qualification=sourcequalification,automatic_promotions=0);(sa if kind=='literal'else ss).append(record)
for r in newsrc:ss.append(dict(source_id=r['id'],new_source_obligation=r,current_consumer_probes=[ptr(scp,'/rows/'+str(j))for j,x in enumerate(source_rows)if x['source_id']==r['id']],source_action_closed=False,automatic_promotions=0))
sap=save('source-action-addenda',dict(schema='Theory411SourceActionAddenda-v1',rows=sa,supplemental_source_actions=ss,current_source_update_universe=updatep,literal_action_count=46,inherited_supplemental_count=83,supplemental_count=83+len(newsrc),new_source_append_only=True,source_consumer_probes=scp,source_authority_qualification=sourcequalification,automatic_promotions=0))
sfp=save('source-followups',dict(schema='Theory411AdvisorySourceFollowups-v1',source_actions=deepcopy(oldsrc['source_actions']),additional_source_followups=deepcopy(oldsrc['additional_source_followups'])+newsrc,count=46,inherited_additional_source_count=83,additional_source_count=83+len(newsrc),inherited_exact_source_records=S['complete_current_inputs']['source_followups'],current_source_addenda=sap,current_source_update_universe=updatep,mechanism_only_followups_preserved_at=updatep,original_literal_array_unchanged=True,original_supplemental_prefix_unchanged=True,new_sources_appended=[r['id']for r in newsrc],source_authority_qualification=sourcequalification,root_adoption_required=True,automatic_promotions=0))
# Complete inherited discovery consumers, identified by frozen question and ordinal.
HD=read(INP['complete_discovery_handoff']);dc={};dc_views=defaultdict(list)
for tail in ['analytic/discovery-consumer-results-v1.json.gz','integral-history/discovery-consumer-probes-v1.json.gz','geometry/discovery-consumer-passes-v1.json','runtime/discovery-consumer-passes-v1.json','root/marking/discovery-consumer-probes-v1.json']:
 for i,r in enumerate(read(D+tail)['rows']):
  qi=r.get('discovery_question_index',r.get('question_index'));did=r.get('discovery_id',r.get('question_id'))
  if qi is not None:
   actual=HD['questions'][qi]['id'];assert did is None or did==actual;did=actual
  assert did is not None
  k=did,r['consumer_test_ordinal'];current_ref=ptr(D+tail,'/rows/'+str(i));dc_views[k].append(current_ref)
  if k not in dc or r.get('new_current_view_retained'):dc[k]=current_ref
expected={(d['id'],n)for d in HD['questions']for n in d['tests']}
assert not(set(dc)-expected)and len(expected)==3164
missing_discovery=expected-set(dc);assert len(missing_discovery)==61
lateargpin=pin(PFX+'late-discovery-arguments-v1.json');lateargs=read(lateargpin)['questions'];assert set(lateargs)=={did for did,n in missing_discovery}and len(lateargs)==17
late_rows=[];late_index={}
for did,n in sorted(missing_discovery):
 assert role_by_ordinal[n]=='integral-history'
 qi=next(i for i,q in enumerate(HD['questions'])if q['id']==did);arg=lateargs[did];ns=arg['producer_ordinals'];assert ns and all(x in by for x in ns)
 late_index[(did,n)]=len(late_rows)
 late_rows.append(dict(discovery_id=did,consumer_test_ordinal=n,exact_original_question=ptr(INP['complete_discovery_handoff'],'/questions/'+str(qi)+'/declared_primary_next_questions_by_consumer/'+str(n)),complete_original_discovery=ptr(INP['complete_discovery_handoff'],'/questions/'+str(qi)),current_receiver_argument=arg['argument'],current_actual_producers=[selected(x)for x in ns],producer_ordinals=ns,actual_reviewed_evidence=list({x['path']:x for ordinal in ns for x in by[ordinal]['evidence']}.values()),current_exact_missing_original_interface=arg['remaining'],reopening_probe=arg['next_probe'],argument_source=ptr(lateargpin,'/questions/'+did),historical_consumer_selected_record=selected(n),consumer_ordinal_is_not_producer_equivalence=True,full_original_question_closed=False,independent_execution_credit=0,new_experiment_claimed=False,root_adoption_required=True,automatic_promotions=0))
latepin=save('late-inherited-discovery-reconciliation',dict(schema='Theory411LateInheritedDiscoveryReconciliation-v1',rows=late_rows,question_count=17,consumer_pairs=61,all_exact_opening_questions_preserved=True,actual_reviewed_producer_arguments=lateargpin,independent_execution_credit=0,root_adoption_required=True,automatic_promotions=0))
for i,row in enumerate(late_rows):
 k=row['discovery_id'],row['consumer_test_ordinal'];dc[k]=ptr(latepin,'/rows/'+str(i));dc_views[k].append(dc[k])
assert set(dc)==expected
viewmerges=[dict(discovery_id=k[0],consumer_test_ordinal=k[1],all_exact_primary_views=refs,operative_current_view=dc[k],views_are_same_identity=True,extra_execution_credit=0)for k,refs in dc_views.items()if len(refs)>1]
assert len(viewmerges)==802 and sum(len(r['all_exact_primary_views'])-1 for r in viewmerges)==802
viewmergepin=save('discovery-view-identity-merges',dict(schema='Theory411DiscoveryViewIdentityMerges-v1',rows=viewmerges,merged_duplicate_rows=802,complete_unique_pairs=3164,late_reconciled_pairs=61,independent_execution_credit=0,automatic_promotions=0))
correction0=read(consumerqual)['corrections'][0]
producer_only={(x['discovery_id'],x['ordinal']) for x in correction0['affected_rows']}
assert len(producer_only)==5 and producer_only<=expected
IC=[]
for qi,d in enumerate(HD['questions']):
 for n in d['tests']:
  row=dict(discovery_id=d['id'],consumer_test_ordinal=n,historical_question=ptr(INP['complete_discovery_handoff'],'/questions/'+str(qi)),exact_inherited_consumer_question=ptr(INP['complete_discovery_handoff'],'/questions/'+str(qi)+'/declared_primary_next_questions_by_consumer/'+str(n)),primary_substantive_consumer_pass=dc[(d['id'],n)],all_primary_consumer_views=dc_views[(d['id'],n)],current_selected_record=selected(n),actual_current_result=by[n]['statement'],receiver_specific_guards=by[n]['guards'],remaining_consumer_operand=by[n]['remaining_operand'],next_exact_test=by[n]['next_exact_test'],all_inherited_question_components_preserved=True,completed_current_inputs_are_not_missing=True,replay_completed_proofs_as_new_work=False,independent_execution_credit=0,whole_parent_closed=False,automatic_promotions=0)
  if(d['id'],n)in late_index:
   lr=late_rows[late_index[(d['id'],n)]];row.update(actual_current_result=lr['current_receiver_argument'],actual_current_producers=lr['current_actual_producers'],late_consumer_reconciliation=ptr(latepin,'/rows/'+str(late_index[(d['id'],n)])),remaining_consumer_operand=lr['current_exact_missing_original_interface'],next_exact_test=lr['reopening_probe'],original_consumer_interface_supplied=False)
  if(d['id'],n)in producer_only:
   row.update(actual_current_result=by[88]['statement'],actual_producer_record=selected(88),consumer_pass_qualification=ptr(consumerqual,'/corrections/0'),producer_pass_only=True,original_consumer_interface_supplied=False,original_consumer_remaining=ptr(INP['complete_discovery_handoff'],'/questions/'+str(qi)+'/declared_primary_next_questions_by_consumer/'+str(n)),scope='The principal-function producer is consumed on its fixed24-conic domain. The original integral/cup/Fold or composition predicate remains unfinished.')
  row['current_producer_change_reconciliation']=operative_qualifications([n,88]if(d['id'],n)in producer_only else[n]);IC.append(row)
icp=save('inherited-discovery-consumer-results',dict(schema='Theory411InheritedDiscoveryConsumerResults-v1',rows=IC,discoveries=607,consumer_pairs=3164,current_selected=cp,all_inherited_consumers_preserved=True,consumer_qualifications=consumerqual,producer_only_qualified_rows=len(producer_only),late_inherited_discovery_reconciliation=latepin,discovery_view_identity_merges=viewmergepin,automatic_promotions=0))
discoveries=[];newinventory=[];identityaudit=[]
for qi,d in enumerate(HD['questions']):
 ns=deepcopy(d['tests']);discoveries.append(dict(id=d['id'],tests=ns,origin='inherited-discovery-complete-current-consumers',historical_discovery=ptr(INP['complete_discovery_handoff'],'/questions/'+str(qi)),declared_primary_next_questions_by_consumer={str(n):dict(exact_inherited_consumer_question=ptr(INP['complete_discovery_handoff'],'/questions/'+str(qi)+'/declared_primary_next_questions_by_consumer/'+str(n)),actual_current_consumer_pass=dc[(d['id'],n)],all_current_consumer_views=dc_views[(d['id'],n)],late_consumer_reconciliation=ptr(latepin,'/rows/'+str(late_index[(d['id'],n)]))if(d['id'],n)in late_index else None,qualified_current_donor=donor(n),next_original_receiver_probe=ptr(latepin,'/rows/'+str(late_index[(d['id'],n)])+'/reopening_probe')if(d['id'],n)in late_index else selected(n,'next_exact_test'),current_missing_original_interface=ptr(latepin,'/rows/'+str(late_index[(d['id'],n)])+'/current_exact_missing_original_interface')if(d['id'],n)in late_index else selected(n,'remaining_operand'),completed_current_inputs_are_not_missing=True,consumer_scope_qualification=ptr(consumerqual,'/corrections/0')if(d['id'],n)in producer_only else None,actual_consumed_principal_function_producer=selected(88)if(d['id'],n)in producer_only else None)for n in ns},next_exact_test='Consume completed Theory411 producers under their exact receiver guards, preserving the original consumer question. Current root selection and producer-precedence qualifications define operative missing inputs. The finite marked torsion isomorphism, bounded arbitrary-partition dispatcher,24-conic function lattice and declared joint etale conic family are completed local inputs. Canonical geometry, larger catalog/native domains, original higher comparisons and family/global transport remain separate. Execute the exact original interface or identify its missing registered producer.',current_qualified_consumer_operands=[donor(n)for n in ns],evidence=[selected(n)for n in ns]))
 identityaudit.append(dict(id=d['id'],origin='opening-inherited',disposition='preserved-exact-identity',prior=ptr(INP['complete_discovery_handoff'],'/questions/'+str(qi)),consumer_test_ordinals=ns,new_discovery_credit=0))
discovery_qualification=save('new-discovery-misbinding-qualification',dict(schema='Theory411InheritedDiscoveryMisboundSummaryQualification-v1',id='t407-integral-indexed-DPP-ring-order',inherited_qualification=PREV['new_discovery_misbinding_qualification'],correct_primary_current_producer=selected(72),correct_primary_family='integral-transfer',correct_mathematics=by[72]['statement'],correct_next_test=by[72]['next_exact_test'],correct_residual=by[72]['remaining_operand'],mandatory_consumers=[56,61,72,75],secondary_recorder_question_preserved=True,sealed_primary_packet_rewritten=False,independent_execution_credit=0,automatic_promotions=0))
for d in discoveries:
 if d['id']=='t407-integral-indexed-DPP-ring-order':d['discovery_misbinding_qualification']=discovery_qualification
# New/current records are preserved literally, with explicit restored-commitment provenance.
restored_ids={'t410-catalog-Chow-equality-witness-output','t410-uniform-recorder-cost-and-native-lowering'}
oldruntime=read('campaign-code/theory410/runtime/new-discoveries-v1.json')
oldruntimekey='questions'if'questions'in oldruntime else'discoveries'
oldruntimeby={r['id']:(i,r)for i,r in enumerate(oldruntime[oldruntimekey])}
assert restored_ids<=oldruntimeby.keys()and not restored_ids.intersection(d['id']for d in HD['questions'])
def add(r,ref,lane):
 ns=r.get('consumer_test_ordinals',r.get('consumers',r.get('mandatory_successor_consumer_tests',r.get('consumer_tests',r.get('candidate_successor_test_ordinals')))))
 original_q=r.get('next_exact_test',r.get('cheapest_test',r.get('question')));assert ns and original_q and all(n in by for n in ns),(r.get('id'),ns)
 did=r['id'];restored=did in restored_ids
 existing=next((d for d in discoveries if d['id']==did),None)
 if existing:
  existing.setdefault('current_question_addenda',[]).append(dict(full_record=ref,full_new_question_and_guards=normalize(deepcopy(r)),current_next_exact_test=original_q,consumer_test_ordinals=ns))
  for n in ns:
   if n not in existing['tests']:existing['tests'].append(n)
   existing['declared_primary_next_questions_by_consumer'].setdefault(str(n),dict(literal_new_question=original_q,current_qualified_next_test=selected(n,'next_exact_test')))
  identityaudit.append(dict(id=did,origin=lane,disposition='same-identity-current-addendum',primary=ref,consumer_test_ordinals=ns,new_discovery_credit=0));return
 d=dict(id=did,tests=deepcopy(ns),origin='restored-omitted-Theory410'if restored else'new-'+lane,full_primary_discovery_before_qualification=ref,full_new_question_and_guards=normalize(deepcopy(r)),next_exact_test=original_q,original_question_preserved=original_q,declared_primary_next_questions_by_consumer={str(n):dict(literal_new_question=original_q,current_qualified_discovery_question=original_q,current_qualified_next_test=selected(n,'next_exact_test'),current_receiver=selected(n,'actual_receiver'),changed_donor_is_not_original_receiver_map=True)for n in ns},current_qualified_consumer_operands=[donor(n)for n in ns],evidence=[ref],guards=r.get('guards',[]),new_discovery_credit=0 if restored else 1)
 if restored:
  oi,oldr=oldruntimeby[did];d.update(restored_original_provenance=ptr('campaign-code/theory410/runtime/new-discoveries-v1.json','/'+oldruntimekey+'/'+str(oi)),original_omitted_question=deepcopy(oldr),restoration_not_new_discovery=True,omission_acknowledged=True)
 discoveries.append(d);newinventory.append(dict(id=did,lane=lane,consumer_test_ordinals=ns,full_record=ref,restoration_not_new_discovery=restored,new_discovery_credit=0 if restored else 1));identityaudit.append(dict(id=did,origin=lane,disposition='restored-omitted-commitment'if restored else'new-accepted-question',primary=ref,consumer_test_ordinals=ns,new_discovery_credit=0 if restored else 1))
for tail,key in [('analytic/new-discovery-questions-v1.json','questions'),('integral-history/new-discoveries-v1.json','questions'),('geometry/new-discoveries-v1.json','questions'),('root/marking/new-discoveries-v2.json','questions'),('runtime/new-discoveries-v1.json','questions')]:
 packet0=read(D+tail);key=key if key in packet0 else'discoveries'
 for i,r in enumerate(packet0[key]):add(r,ptr(D+tail,'/'+key+'/'+str(i)),tail.split('/')[0])
assert len({d['id']for d in discoveries})==len(discoveries)
assert all(any(d['id']==x and d.get('restoration_not_new_discovery')for d in discoveries)for x in restored_ids)
idp=save('discovery-identity-audit',dict(schema='Theory411DiscoveryIdentityAudit-v1',rows=identityaudit,opening_groups=607,restored_omitted_ids=sorted(restored_ids),restored_question_credit=0,current_groups=len(discoveries),all_original_and_primary_ids_accounted_for=True,explicit_same_identity_addenda_only=True,automatic_promotions=0))
# Typed outcomes are annotations only; preserve the exact inherited ten without inventing questions.
typed_rows=[]
for i,r in enumerate(read(INP['typed_result_consumer_annotations'])['rows']):
 typed_rows.append(dict(id=r['id'],full_typed_result=ptr(INP['typed_result_consumer_annotations'],'/rows/'+str(i)),full_original_record=deepcopy(r),consumer_test_ordinals=r['consumer_test_ordinals'],qualified_current_consumers=[selected(n)for n in r['consumer_test_ordinals']],current_operative_qualification=operative_qualifications(r['consumer_test_ordinals']),pending_question_created=False,independent_execution_credit=0,automatic_promotions=0))
typedp=save('typed-result-consumer-annotations',dict(schema='Theory411TypedResultConsumerAnnotations-v1',rows=typed_rows,typed_result_count=len(typed_rows),pending_questions_added=0,automatic_promotions=0))
for d in discoveries:d['current_producer_change_reconciliation']=operative_qualifications(d['tests'])

for d in discoveries:d.update(marking_receiver_target_qualification=targetguard if elliptic_ns.intersection(d['tests'])else None,parents=sorted({p for n in d['tests']for p in by[n]['parents']}),mandatory_successor_consumers=True,whole_parent_closed=False,automatic_promotions=0)
discp=save('complete-discovery-handoff',dict(schema='Theory411CompleteDiscoveryConsumerHandoff-v1',questions=discoveries,all_current_scoped_residuals_also_mandatory=True,inherited_accepted_discoveries_consumed=INP['complete_discovery_handoff'],inherited_complete_consumer_results=icp,current_selected=cp,no_discovery_discarded_for_priority=True,automatic_promotions=0))
da=save('discovery-universe-audit',dict(schema='Theory411DiscoveryUniverseConservation-v1',inherited_groups=607,inherited_consumer_pairs=3164,new_groups=sum(not r['restoration_not_new_discovery']for r in newinventory),restored_groups=sum(r['restoration_not_new_discovery']for r in newinventory),discovery_identity_audit=idp,current_groups=len(discoveries),current_pairs=sum(len(d['tests'])for d in discoveries),new_inventory=newinventory,all_inherited_and_primary_ids_preserved=True,independent_execution_credit=0,shared_producers_are_not_independent_experiments=True,automatic_promotions=0))
tests=[]
for c,t in zip(C,port0['tests']):
 n=c['ordinal'];next_probe=c['next_exact_test'] if n!=87 else 'Consume completed Theory411 postactivation public validation as a required closure input. On changed Theory412 producers or contracts, execute fresh public/guard probes, native receiver audits and equal-checker-budget trajectory holdouts; preserve every original runtime predicate. Do not claim new credit for already required Theory411 closure tests.';tref=ptr(INP['successor_test_portfolio'],'/tests/'+str(n-1));original=t;inds=[i for i,r in enumerate(routing)if not r['whole_binding_closed']and(n in r['current_changed_producer_test_ordinals'] or(n==87 and not r['current_changed_producer_test_ordinals']))]
 tests.append(dict(ordinal=n,id='t412-'+c['id'].removeprefix('t411-'),predecessor_test_ids=[t['id']]+([t['discussion_question_id']]if'discussion_question_id'in t else[]),inherited_original_ordinals=[n],consumes_record_ids=[c['id']],current_scoped_input_ref=selected(n),current_exact_residuals=[c['remaining_operand']],next_exact_test=next_probe,current_record_next_exact_test_is_historical_after_current_closure=(n==87),preserved_current_next_exact_test=c['next_exact_test'],current_runtime_public_validation_must_precede_closure=(n==87),actual_receiver=c['actual_receiver'],full_inherited_question_and_guards_ref=tref,opening_execution_test=ptr(D+'root/execution-test-portfolio-v1.json','/tests/'+str(n-1)),inherited_hostile_controls=deepcopy(original.get('inherited_hostile_controls',original.get('hostile_controls',[]))),inherited_controls_are_historical_literal_predicates=True,current_qualified_guards=c['guards'],historical_missing_operands_are_inputs_not_reasserted=True,source_action_ordinals=c.get('source_action_ordinals',[]),missing_registered_producer=dict(registered_commitment_ids=c['parents'],exact_required_input=c['remaining_operand'],producer_status='pending-original-receiver-adapter-or-next-construction'),bounded_success='Changed exact receiver construction or prospective source/guard investigation with explicit missing original input; scheduling alone is not execution.',success_criteria=['Preserve every attached literal predicate and completion guard.','Consume actual completed producers and execute the original receiver-specific interface or guard probe.','Retain all inherited and newly accepted source/discovery consumers.'],cheapest_falsifier=deepcopy(original.get('cheapest_falsifier',original.get('hostile_controls',[]))),reopening_conditions=[c['remaining_operand']],completed_results_are_inputs=True,replay_completed_proofs_as_new_work=False,whole_binding_coverage_from_this_test_alone=False,broader_parents_remain_open=True,status='advisory-successor-frozen-unopened',root_adoption_required=True,complete_literal_binding_obligations=[ptr(rp,'/rows/'+str(i))for i in inds],historical_ordinal_mapping_is_not_ontology=True,mandatory_current_receiver_qualifications=INP['mandatory_current_receiver_qualifications'],current_historical_qualification_admission=INP['mandatory_current_qualification_extension'],additional_discovery_questions=[dict(id=d['id'],question=ptr(discp,'/questions/'+str(j)),next_exact_test=d['next_exact_test'])for j,d in enumerate(discoveries)if n in d['tests']],inherited_discovery_consumer_followups=[dict(discovery_id=r['discovery_id'],current_result=ptr(icp,'/rows/'+str(j)),exact_inherited_consumer_question=r['exact_inherited_consumer_question'])for j,r in enumerate(IC)if n==r['consumer_test_ordinal']],source_specific_consumer_followups=[dict(source_kind=r['source_kind'],source_id=r['source_id'],current_result=ptr(scp,'/rows/'+str(j)))for j,r in enumerate(source_rows)if n==r['consumer_test_ordinal']],mandatory_typed_result_consumer_annotations=[ptr(typedp,'/rows/'+str(i))for i,r in enumerate(read(typedp)['rows'])if n in r['consumer_test_ordinals']],new_source_co_consumers=list(dict.fromkeys(r['id']for r in sourceupdates if n in r['consumer_test_ordinals'])),mechanism_only_followups=[ptr(updatep,'/mechanism_only_followups/'+str(i))for i,r in enumerate(mechanismonly)if n in r['consumer_test_ordinals']],required_current_qualification_refs=reviews,automatic_promotions=0))
for t in tests:t['marking_receiver_target_qualification']=targetguard if t['ordinal']in elliptic_ns else None
port=save('successor-test-portfolio',dict(schema='Theory411AdvisorySuccessorPortfolio-v1',tests=tests,counts=dict(total_tests=89,parents=63,facets=len({f for c,f in remainingpairs}),bindings=len(remainingpairs),opening_facets=562,opening_bindings=2299,literal_source_actions=46,supplemental_sources=83+len(newsrc),inherited_supplemental_sources=83,historical_contexts=5353,active_contexts=successor_active_contexts,completed_contexts=successor_completed_contexts,inherited_completed_inputs=131,completed_inputs=len(completed),consumed_new_clauses=89,consumed_inherited_clauses=89),complete_consumption_mapping=[dict(record_id=c['id'],successor_test_ordinals=[c['ordinal']])for c in C],complete_inherited89_clause_consumption=ptr(S['complete_current_inputs']['portfolio'],'/complete_consumption_mapping'),complete_inherited89_test_consumption=S['complete_current_inputs']['portfolio'],source_followups=sfp,complete_binding_handoff=bp,complete_receiver_routing=rp,protected_paper_implementation_budget=S['paper_to_execution_allocation'],mandatory_recurrent_lanes=S['required_lanes'],mathematical_scope='All original receiver questions and accepted discoveries; tests sequence execution without freezing an ontology.',strongest_successor_frontier='Realize the marked finite torsion/elliptic gluing by actual geometric norm/Prym or dual-isogeny data; distinguish the odd index81 lattice and degree9 connected image cover, and compute the mixed Eplus integral marking. Lift the original a-family beyond two jets in the actual joint conic equations and extend principal functions beyond their24-conic domain with original class/multiplicity checks. Globalize same-W Ext/Atiyah and octic schemes, compare original geometric cochains/cups and all175 addressed spheres to a global inverse, extend Q8 periodic/kernel comparisons and signed syzygies, retain new Work2 phase and hidden cable detail, advance bounded recorder and retained-cup native interfaces, all-u,a certified continuation and actual state/modular/AF/Witt guards. Every inherited and new exact source/discovery/receiver predicate remains mandatory.',all_original_completion_predicates_preserved=True,current_root_qualified_records=cp,new_discovery_handoff=discp,inherited_discovery_complete_consumers=icp,source_consumer_probes=scp,completed_literal_inputs=completed,recurrent_search_and_trajectory_literal_obligations=[ptr(rp,'/rows/'+str(i))for i,r in enumerate(routing)if r['execution_owner']=='root-runtime'],recurrent_runtime_successor_required=True,successor_campaign=412,successor_opened=False,root_adoption_required=True,root_adjudicated=False,automatic_promotions=0))
hand=save('residual-handoff-advisory',dict(schema='Theory411AdvisoryResidualHandoff-v1',root_residual_decision=res,rows=[dict(record_id=c['id'],**targets[c['id']])for c in C],standalone_pending=[],all_original_parents_pending=True,root_adjudication_required=True,automatic_promotions=0))
lp=save('local-debt-lifecycle-advisory',dict(schema='Theory411AdvisoryLocalDebtLifecycle-v1',previous=S['local_debt_lifecycle'],prior_current_lifecycle=S['local_debt_lifecycle'],current_campaign=411,completed_bindings=completed,new_exact_local_discharges=additions,current_precise_facet_discharges=additions,new_completed_scoped_clauses=[dict(record_id=c['id'],completed=c['statement'],remaining=c['remaining_operand'],root_qualified_record=selected(c['ordinal']),whole_binding_completed=False)for c in C],partial_completed_clauses=deepcopy(life['partial_completed_clauses']),partial_transitions=deepcopy(life['partial_transitions']),parent_lifecycle=[dict(commitment_id=q['commitment_id'],status='pending',original_completion_test=q['completion_test'],current_pass=ptr(pp,'/parents/'+str(i)))for i,q in enumerate(S['questions'])],all_broad_original_parents_pending=True,preserve_all_historical_contexts=True,operative_exclusions_are_exact_completed_bindings=True,root_adoption_required=True,new_whole_binding_closures=len(closed),automatic_promotions=0))
preserve=save('successor-preservation',dict(schema='Theory411AdvisoryCompletePreservation-v1',binding_supplement=bp,parent_passes=pp,successor_portfolio=port,precise_residual_decisions=res,source_followups=sfp,original_scope=pin(D+'root/execution-scope-v1.json'),whole_binding_partition=S['operative_binding_view'],local_debt_lifecycle=lp,completed_binding_canonical_sha256=sha256(canon(completed)).hexdigest(),inherited_completed_count=131,new_completed_bindings=additions,all_historical_contexts=ctx,all63_parents_pending=True,all562_opening_facets_preserved=True,all2299_opening_bindings_investigated=True,all89_inherited_tests_consumed=True,all_inherited_discussion_questions_preserved=True,new_current_records=89,successor_tests=89,original46_sources_and83_supplement_prefix_exact=True,new_supplemental_sources=len(newsrc),inherited_discovery_count=607,inherited_discovery_consumer_pairs=3164,current_discovery_questions=len(discoveries),current_discovery_consumer_pairs=sum(len(d['tests'])for d in discoveries),independent_binding_experiment_claims=0,successor_campaign=412,successor_opened=False,automatic_promotions=0))
covered={(r['commitment_id'],r['facet_id'])for t in targets.values()for r in t['cross_line_guard_bindings']};assert covered==remainingpairs
assert len(variants)==601
assert len({r['facet_id']for r in rows})==562 and len(parents)==63 and len(rows)==2299
assert len({(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in source_rows})==len(source_rows)
localreview=save('local-binding-review',dict(schema='Theory411ExplicitLocalBindingReview-v1',status='PASS-ADVISORY',current_selected=cp,rows=[dict(commitment_id=r['commitment_id'],facet_id=r['facet_id'],full_current_binding=ptr(bp,'/rows/'+str(i)),literal_variant=r['receiver_local_argument']['literal_variant_adjudication'],actual_primary_receiver_pass=r['actual_primary_receiver_pass'],current_crosslane_join=r['current_crosslane_join'],current_watched_producer_passes=r['current_watched_producer_passes'],decision='Exact literal predicate completed under explicit root admission; broad parent and other facets persist.'if r['facet_closed']else'Preserve as pending: current producer advances and exact original receiver interfaces are separate.',exact_original_completion_test=deepcopy(r['original_completion_test']),whole_binding_closed=r['facet_closed'],broader_parent_closed=False,automatic_promotions=0)for i,r in enumerate(rows)],literal_binding_count=2299,literal_variants=len(variants),inherited_exact_completed_inputs=131,new_exact_completed_bindings=additions,new_whole_binding_closures=len(closed),completed_original_anti8_is_scoped_input=True,current_crosslane_donor_joins=joinp,marking_receiver_target_qualification=targetguard,root_adoption_required=True,automatic_promotions=0))
validation=save('validation',dict(schema='Theory411ContinuityValidation-v1',status='PASS-ADVISORY',root_selected=cp,bindings=2299,facets=562,parents=63,completed_inputs=len(completed),inherited_completed_inputs=131,historical_contexts=5353,opening_active_contexts=5168,active_contexts=successor_active_contexts,completed_contexts=successor_completed_contexts,whole_binding_closures=len(closed),new_whole_binding_closures=len(closed),pending_bindings=len(remainingpairs),pending_facets=len({f for c,f in remainingpairs}),literal_variants=len(variants),new_discussion_bindings=0,new_discussion_tests=0,inherited_tests=89,successor_tests=89,source_counts=dict(literal=46,inherited_supplemental=83,new_supplemental=len(newsrc),total_supplemental=83+len(newsrc),inherited_consumer_pairs=489,new_consumer_pairs=len(source_rows)-489,current_consumer_pairs=len(source_rows)),discovery_counts=dict(inherited_groups=607,inherited_pairs=3164,current_groups=len(discoveries),current_pairs=sum(len(d['tests'])for d in discoveries)),crosslane_only_qualifications=len(crossonly),crosslane_analytic_joins=31,crosslane_marking_joins=4,geometry_other_lane_joins=25,analytic_historical_crosslane_joins=31,total_crosslane_joins=91,geometry_watched_passes=1028,root_marking_watched_passes=13,integral_watched_passes=1783,analytic_watched_passes=534,analytic_owned_and_watched_passes=1443,opening_context_pointer_qualification=contextqualification,historical_analytic_owner_reconciliation=analytic_peer_pin,late_inherited_discovery_reconciliation=latepin,discovery_view_identity_merges=viewmergepin,mathematical_authority='Root alone adopts receiver mathematics; this advisory preserves all original predicates and exact completed inputs without broad closure.',automatic_promotions=0))
roles=dict(validation=validation,complete_binding_supplement=bp,residual_decisions=res,residual_handoff=hand,local_debt_lifecycle=lp,successor_test_portfolio=port,current_parent_passes=pp,source_followups=sfp,source_action_addenda=sap,successor_preservation=preserve,source_consumer_probes=scp,new_discovery_handoff=discp,inherited_discovery_complete_consumers=icp,local_binding_review=localreview,current_crosslane_donor_joins=joinp,marking_receiver_target_qualification=targetguard)
packet=dict(schema='Theory411ContinuityFinalAdvisory-v1',status='PASS-ADVISORY',root_selected=cp,root_mathematical_adjudication=math,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,new_whole_binding_closures=len(closed),new_exact_local_discharges=len(closed),broad_parent_closures=0,native_ports=0,all_current_binding_investigations=2299,all_historical_contexts=5353,opening_active_contexts=5168,opening_completed_inputs=131,successor_pending_bindings=len(remainingpairs),successor_pending_facets=len({f for c,f in remainingpairs}),successor_completed_inputs=len(completed),successor_active_contexts=successor_active_contexts,successor_completed_contexts=successor_completed_contexts,successor_tests=89,new_discovery_questions=len(discoveries),current_discovery_questions=len(discoveries),appended_new_discovery_questions=sum(not r['restoration_not_new_discovery']for r in newinventory),restored_discovery_questions=sum(r['restoration_not_new_discovery']for r in newinventory),current_discovery_consumer_pairs=sum(len(d['tests'])for d in discoveries),inherited_discovery_groups=607,inherited_discovery_consumer_pairs=3164,source_counts=read(validation)['source_counts'],independent_binding_experiment_claims=0,operative_reviews=reviews,current_donor_decisions=donorp,effort_estimate=dict(unit='bounded substantive review unit',estimated=True,substantive_units=8,protected_implementation_units=0,administrative_generation_and_validation_excluded=True),discovery_universe_audit=da,discovery_identity_audit=idp,literal_routing_repair=rp,literal_variant_adjudications=vp,semantic_review=semproof,opening_context_pointer_qualification=contextqualification,historical_analytic_owner_reconciliation=analytic_peer_pin,late_inherited_discovery_reconciliation=latepin,discovery_view_identity_merges=viewmergepin,successor_opening_engineering_note=pin(PFX+'successor-opening-note-v1.md'),binding_completion_admission=pin(a.completion_admission)if a.completion_admission else None,new_discovery_misbinding_qualification=discovery_qualification,peer_proof_pin_qualification=peerqualification,recorder_uniformity_qualification=recorderguard,current_source_updates=updatep,typed_result_consumer_annotations=typedp,historical_TV_qualification=tvqualification,current_producer_precedence=precedence,current_historical_qualifications=INP['mandatory_current_qualification_extension'],consumer_scope_qualifications=consumerqual,source_identity_aliases=source_aliases,geometry_other_lane_joins=25,qualification_precedence='Root-selected mathematics and fresh review qualify primary passes. Original literal clauses, source/discovery questions and completed inputs retain authority; association rows are not independent experiments.',**roles)
save('advisory-packet',packet)
if a.apply:
 for p,b in plan.items():assert not(R/p).exists()or(R/p).read_bytes()==b,('Immutable output differs',p)
 for p,b in plan.items():(R/p).write_bytes(b)
print(json.dumps(dict(mode='APPLIED'if a.apply else'PREVIEW',outputs=len(plan),max_bytes=max(map(len,plan.values())),advisory=pin(PFX+'advisory-packet-v1.json'),validation=read(validation)),indent=2))
