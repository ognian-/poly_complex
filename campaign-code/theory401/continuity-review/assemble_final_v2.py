"""Fresh receiver-sensitive continuity; root alone adopts the advisory outputs."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
from collections import defaultdict
import json,gzip,argparse
from literal_clause_overrides_v2 import OVERRIDES
from manual_receiver_families_v3 import FAMILIES,TESTS
from receiver_guard_arguments_v3 import ARGUMENTS
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;D='campaign-code/theory401/'
def canon(x):return(json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False)+'\n').encode()
cache={}
def pin(p):
 p=str(Path(p).relative_to(R))if Path(p).is_absolute()else str(p)
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 if isinstance(p,dict):
  assert pin(p['path'])=={k:p[k]for k in('path','bytes','sha256')},p['path'];p=p['path']
 p=str(p)
 if p not in cache:
  b=(R/p).read_bytes();cache[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return deepcopy(cache[p])
def ptr(p,path):return dict(manifest=pin(p),json_pointer=path,full_record_preserved=True)
def resolve(r):
 d=read(r['manifest'])
 for k in r['json_pointer'].strip('/').split('/'):d=d[int(k)]if isinstance(d,list)else d[k.replace('~1','/').replace('~0','~')]
 return d
def flat(x):
 if isinstance(x,str):return x
 if isinstance(x,list):return' '.join(map(flat,x))
 if isinstance(x,dict):return' '.join(map(flat,x.values()))
 return str(x)
def ask(x):
 for k in ('next_exact_test','next_exact_tests','question','new_question','remaining_operand','exact_remaining_operand','remaining_exact_consumer'):
  if x.get(k):return flat(x[k])
 raise ValueError(('No exact question',x.get('id')))
P=argparse.ArgumentParser();P.add_argument('--selected',default=D+'root/selected-records-input-v4.json');P.add_argument('--math',default=D+'root/mathematical-adjudication-v3.md');P.add_argument('--runtime',default=D+'review-runtime/review-v1.json');P.add_argument('--admission');P.add_argument('--apply',action='store_true');a=P.parse_args()
plan={}
def save(stem,x,gz=False):
 name=stem+'-v1.json'+('.gz'if gz else'');b=canon(x);assert len(b)<512000000
 if gz:b=gzip.compress(b,mtime=0)
 assert len(b)<100000000;plan[name]=b
 return dict(path=str((O/name).relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def vptr(ref,path):return dict(manifest=ref,json_pointer=path,full_record_preserved=True)
cp=pin(a.selected);C=read(cp)['records'];assert len(C)==75 and[c['ordinal']for c in C]==list(range(1,76));byord={c['ordinal']:c for c in C}
assert all(c['root_adjudicated']and not c['full_parent_closed']and c['automatic_promotions']==0 for c in C)
math=pin(a.math);runtime=pin(a.runtime)
reviews=[pin(D+d+'/advisory-packet-v1.json')for d in('review-analytic-root','review-geometry','review-integral-root')]
S=read(D+'execution-scope-v1.json');B=read(S['complete_inputs']['current_coverage'])['rows'];old=read(S['complete_inputs']['portfolio']);life=read(S['local_debt_lifecycle']);sources=read(S['complete_inputs']['literal_and_supplemental_sources']);SI=read(D+'continuity-opening/source-obligations-v1.json');DI=read(D+'continuity-opening/discovery-consumers-v1.json')
F=read(D+'continuity-review/literal-facet-inventory-v1.json');byfacet={f['facet']:f for f in F};routes=defaultdict(list)
admission=read(a.admission)if a.admission else None
newclosed=[]if admission is None else admission['completed_bindings']
closed={(r['commitment_id'],r['facet_id'])for r in newclosed}
assert len(closed)==len(newclosed)
if admission:assert admission['selected_records']==cp and admission['root_adjudicated'] and admission['automatic_promotions']==0
completed=deepcopy(life['completed_bindings'])+deepcopy(newclosed)
pending=[b for b in B if(b['commitment_id'],b['facet_id'])not in closed]
pending_bindings=len(pending);pending_facets=len({b['facet_id']for b in pending});active_contexts=sum(len(b['all_context_indices'])for b in pending)
assert set(FAMILIES)==set(TESTS)==set(ARGUMENTS)
for name,indices in FAMILIES.items():
 for i in indices:routes[F[i]['facet']].append(name)
assert set(routes)==set(byfacet)and len(routes)==555

def selected(n,field=None):return vptr(cp,'/records/'+str(n-1)+(('/'+field)if field else''))
def current(n):
 c=byord[n];return dict(ordinal=n,record_id=c['id'],actual_receiver=c['actual_receiver'],current_statement=c['statement'],guards=c['guards'],remaining_operand=c['remaining_operand'],next_exact_test=c['next_exact_test'],current_selected_record=selected(n))
donorp=save('reviewed-donor-guard-decisions',dict(schema='Theory401ReviewedDonorBoundaries-v1',records=[current(n)for n in byord],current_selected=cp,mathematical_adjudication=math,review_qualifications=reviews,automatic_promotions=0))
def donor(n):return vptr(donorp,'/records/'+str(n-1))
# Fresh applicability profiles replace historical ordinal-based buckets.
familyrows=[]
for name in FAMILIES:
 family_completed,argument,missing=ARGUMENTS[name]
 familyrows.append(dict(id=name,literal_facet_ids=[F[i]['facet']for i in FAMILIES[name]],current_producer_test_ordinals=TESTS[name],completed_scoped_input=family_completed,actual_receiver_applicability_test=argument,exact_missing_original_operand=missing,qualified_producer_records=[selected(n)for n in TESTS[name]],frozen_question_probes=[pin(D+'continuity-review/applicability_question_freeze_v1.json'),pin(D+'continuity-review/applicability-probes-output-v2.json'),pin(D+'continuity-review/applicability-proofs-v1.md')]if name in('normal-CP-state-and-core','full-jet-density-connection-and-object','fermat-integral-SNC-target','prescribed-force-and-whole-box','EML-Fold-operation-and-raw-branch')else[],current_scope_guards=reviews,search_probe=runtime if name=='search-and-trajectory-verification'else None,full_original_predicate_supplied=False,independent_experiment_per_binding=False,automatic_promotions=0))
fp=save('literal-family-applicability',dict(schema='Theory401LiteralReceiverFamilyApplicability-v1',families=familyrows,manual_routes=pin(D+'continuity-review/manual_receiver_families_v3.py'),arguments=pin(D+'continuity-review/receiver_guard_arguments_v3.py'),historical_bucket_adjudication_superseded=True,automatic_promotions=0));fi={r['id']:i for i,r in enumerate(familyrows)}
def fref(name):return vptr(fp,'/families/'+str(fi[name]))
# All593 literal variants retain their own exact question, clause shrink and proof.
variants=[];variant_idx={}
for facet in F:
 names=routes[facet['facet']]
 for vi,q in enumerate(facet['questions']):
  key=(facet['n'],vi);override=deepcopy(OVERRIDES.get(key))
  v=dict(facet_id=facet['facet'],facet_inventory_ordinal=facet['n'],literal_variant_index=vi,literal_question=q,shared_applicability_arguments=[fref(name)for name in names],current_producer_test_ordinals=sorted({n for name in names for n in TESTS[name]}),full_parent_closed=False,automatic_promotions=0)
  if override:
   v.update(override);v['evidence']=[pin(path)for path in v.pop('evidence_paths')];v['literal_clause_precedence']='Explicit literal completed-clause and remaining-clause decision supersedes every shared family summary.'
  else:
   v.update(completed_literal_clauses=[],qualified_completed_donor_inputs=[ARGUMENTS[name][0]for name in names],current_literal_attempt=[dict(actual_receiver_guard=ARGUMENTS[name][1],conditional_missing_operand=ARGUMENTS[name][2],family=fref(name))for name in names],exact_remaining_literal_clauses=deepcopy(q)if isinstance(q,list)else[q],complete_literal_question_answered=False,literal_clause_precedence='Original literal clauses remain, with only explicitly qualified current producer inputs. Family missing operands apply conditionally and cannot replace or add to this exact original question.')
  v['root_lifecycle_admission_required_even_if_answered']=True
  variant_idx[(facet['facet'],canon(q))]=len(variants);variants.append(v)
assert len(variants)==593 and len(variant_idx)==593
vp=save('literal-variant-adjudications',dict(schema='Theory401LiteralVariantAdjudications-v1',rows=variants,variants=593,facets=555,explicit_override_count=len(OVERRIDES),authored_overrides=pin(D+'continuity-review/literal_clause_overrides_v2.py'),independent_semantic_review=pin(D+'review-final/literal-semantic-qualifications-v1.json'),historical_questions_and_evidence_unchanged=True,shared_family_arguments_never_override_literal_clauses=True,automatic_promotions=0))
def variant(b):return variants[variant_idx[(b['facet_id'],canon(b['original_question']))]]
def variantref(b):return vptr(vp,'/rows/'+str(variant_idx[(b['facet_id'],canon(b['original_question']))]))
repaired=[]
for i,b in enumerate(B):
 names=routes[b['facet_id']];ns=sorted({n for name in names for n in TESTS[name]})
 oldns=b.get('receiver_local_argument',{}).get('matched_primary_producer_test_ordinals',[])
 repaired.append(dict(binding_index=b['binding_index'],current_array_index=i,commitment_id=b['commitment_id'],facet_id=b['facet_id'],literal_question=b['original_question'],literal_completion_test=b['original_completion_test'],registered_parent_question=b['original_parent_question'],family_ids=names,family_arguments=[fref(n)for n in names],current_changed_producer_test_ordinals=ns,exact_original_receiver_operands=deepcopy(variant(b)['exact_remaining_literal_clauses']),literal_variant_adjudication=variantref(b),completed_literal_clauses=variant(b)['completed_literal_clauses'],whole_binding_closed=(b['commitment_id'],b['facet_id'])in closed,prior_ordinal_bucket=oldns,prior_bucket_is_not_substantive_evidence=True,rejected_specific_adjacencies=[dict(ordinal=42,reason='A characteristic3 AS H1 quotient supplies no map into this literal receiver; the actual type/degree/state/metric probe is in the replacement family argument.')]if oldns==[42]and'AS-Witt-and-prismatic-coefficients'not in names else[],literal_predicate_fully_executed=variant(b)['complete_literal_question_answered'],substantive_scope='Receiver-local changed producer and applicability/guard investigation; exact missing original input registered; full literal closure not asserted.',independent_experiment_credit=0,full_parent_closed=False,automatic_promotions=0))
rp=save('literal-routing-repair',dict(schema='Theory401LiteralRoutingRepair-v1',rows=repaired,all_bindings=2288,all_facets=555,historical_qualification='Earlier ordinal assignment remains evidence of historical scheduling only. Its automatic applicability interpretation is superseded by this literal-family audit and actual guard investigations; original mathematics and question bytes remain immutable.',current_selected=cp,root_adoption_required=True,automatic_promotions=0),True)
parents=[]
for qi,q in enumerate(S['questions']):
 indices=[i for i,b in enumerate(B)if b['commitment_id']==q['commitment_id']];names=sorted({name for i in indices for name in repaired[i]['family_ids']});ns=sorted({n for name in names for n in TESTS[name]})
 parents.append(dict(commitment_id=q['commitment_id'],original_question=q['question'],completion_test=q['completion_test'],full_original_parent_ref=ptr(D+'execution-scope-v1.json','/questions/'+str(qi)),current_array_indices=indices,all_facet_ids=sorted({B[i]['facet_id']for i in indices}),all_context_indices=sorted({k for i in indices for k in B[i]['all_context_indices']}),receiver_local_argument=dict(actual_changed_family_investigations=[fref(name)for name in names],binding_local_arguments=[vptr(rp,'/rows/'+str(i))for i in indices],original_parent_and_every_facet_retained=True),reviewed_changed_candidate_ordinals=ns,donor_candidates=[byord[n]['id']for n in ns],whole_parent_closed=False,independent_experiment_per_binding=False,automatic_promotions=0))
pp=save('parent-substantive-passes',dict(schema='Theory401FreshParentInvestigations-v1',parents=parents,current_qualified_candidates=cp,automatic_promotions=0));pidx={p['commitment_id']:i for i,p in enumerate(parents)}
# Literal rows retain every original predicate and context; current residuals are rebuilt.
litkeys=['binding_index','commitment_id','facet_id','all_context_indices','original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref','question_display_kind','completion_display_kind','registered_required_producer','prior_scoped_inputs','query_sha256','literal_question_and_guard_input']
targets={c['id']:dict(existing_bindings=[],cross_line_guard_bindings=[],parent_question_guards=[dict(commitment_id=q['commitment_id'],question=q['question'],completion_test=q['completion_test'],guard=c['remaining_operand'])for q in S['questions']if q['commitment_id']in c['parents']],completed_subtests=[c['statement']],remaining_operand=c['remaining_operand'],next_action=c['next_exact_test'],qualifications=c['guards'],new_pending_records=[],full_parent_closed=False,automatic_promotions=0)for c in C}
rows=[];probes=[]
for i,b in enumerate(B):
 rr=repaired[i];ns=rr['current_changed_producer_test_ordinals'];names=rr['family_ids'];pr=vptr(rp,'/rows/'+str(i));par=vptr(pp,'/parents/'+str(pidx[b['commitment_id']]))
 oldids=set(b.get('current_completed_clause_inputs',[]));direct=[n for n in ns if oldids.intersection(byord[n].get('consumes_record_ids',[]))]
 arg=dict(literal_question=b['original_question'],literal_completion_test=b['original_completion_test'],fresh_literal_receiver_probe=pr,actual_applicability_families=[fref(name)for name in names],matched_primary_producer_test_ordinals=ns,current_changed_producers=[donor(n)for n in ns],exact_parent_argument=par,full_original_predicate_supplied=variant(b)['complete_literal_question_answered'],literal_variant_adjudication=variantref(b),independent_experiment_per_binding=False,current_qualification=math,historical_ordinal_bucket_not_used_as_proof=True)
 row={k:deepcopy(b[k])for k in litkeys if k in b};row.update(current_array_index=i,lane='receiver-sensitive-continuity',inherited_complete_coverage=ptr(S['complete_inputs']['current_coverage']['path'],'/rows/'+str(i)),current_residual=dict(original_completion_test=b['original_completion_test'],actual_receiver_family_arguments=[fref(name)for name in names],exact_missing_original_operands=rr['exact_original_receiver_operands'],current_primary_remaining=[dict(ordinal=n,remaining_operand_ref=selected(n,'remaining_operand'),next_exact_test_ref=selected(n,'next_exact_test'),root_record=selected(n))for n in ns],historical_residual_is_not_reasserted_as_current=True,current_primary_remaining_are_separate_broader_producer_frontiers=True,literal_variant_precedence=variantref(b),lifecycle_closed=(b['commitment_id'],b['facet_id'])in closed),current_scoped_candidate_inputs=[byord[n]['id']for n in direct],current_completed_clause_inputs=[byord[n]['id']for n in direct],current_precise_scoped_residuals=[dict(record_id=byord[n]['id'],remaining_operand=byord[n]['remaining_operand'])for n in direct],all_parent_level_new_producers=[byord[n]['id']for n in ns],receiver_local_argument=arg,receiver_local_primary_argument=arg,actual_primary_receiver_pass=pr,current_primary_qualification_refs=reviews,exact_parent_investigation=par,reopening_conditions=[dict(exact_original_required_input=b['original_completion_test'],family_missing_inputs=rr['exact_original_receiver_operands'],current_donor_next_probe_refs=[selected(n,'next_exact_test')for n in ns])],prospective_attempt_accepted=False,root_substantive_attempt_adjudication_required=True,original_literal_guard_executed=variant(b)['complete_literal_question_answered'],independent_experiment_per_binding=False,facet_closed=(b['commitment_id'],b['facet_id'])in closed,broader_parent_closed=False,automatic_promotions=0)
 probes.append(dict(binding_index=b['binding_index'],commitment_id=b['commitment_id'],facet_id=b['facet_id'],literal_completion_test=b['original_completion_test'],fresh_literal_receiver_probe=pr,current_changed_receiver_argument=arg,whole_binding_closed=(b['commitment_id'],b['facet_id'])in closed,automatic_promotions=0));rows.append(row)
 for n in ns:
  if(b['commitment_id'],b['facet_id'])in closed:continue
  item=dict(commitment_id=b['commitment_id'],facet_id=b['facet_id'],binding_index=b['binding_index'],current_array_index=i,all_historical_context_indices=b['all_context_indices'])
  if n in direct:targets[byord[n]['id']]['existing_bindings'].append(item)
  else:item['association_only']=True;targets[byord[n]['id']]['cross_line_guard_bindings'].append(item)
probe=save('producer-probe-results',dict(schema='Theory401QualifiedProducerProbes-v1',rows=probes,current_selected=cp,whole_binding_closures=len(closed),automatic_promotions=0),True)
for i,r in enumerate(rows):r['prospective_bounded_probe']=vptr(probe,'/rows/'+str(i))
bp=save('complete-binding-supplement',dict(schema='Theory401AdvisoryCompleteReceiverCoverage-v1',rows=rows,bindings=2288,parents=63,facets=555,historical_contexts=5307,active_contexts=active_contexts,completed_input_contexts=len(completed),source_actions=46,new_whole_binding_closures=len(closed),independent_binding_experiment_claims=0,current_selected=cp,shared_current_donor_table=donorp,shared_parent_investigations=pp,literal_routing_repair=rp,current_qualification=math,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0),True)
res=save('residual-decisions-advisory',dict(schema='Theory401AdvisoryResidualDecisions-v1',residual_targets=targets,selected=cp,new_pending_records=[],all_original_bindings_investigated=True,all_unclosed_bindings_retained=True,explicit_exact_completed_bindings=newclosed,root_adjudication_required=True,automatic_promotions=0))
# Exact source prefixes; source-specific current arguments are preserved separately.
source_primary={}
for kind,tail,key in [('literal','analytic/source-actions-v1.json','literal'),('supplemental','analytic/source-actions-v1.json','supplemental'),('literal','integral-history/literal-source-coverage-v1.json','source_actions'),('supplemental','integral-history/supplemental-source-coverage-v1.json','sources'),('literal','geometry/source-actions-v1.json','source_actions'),('supplemental','geometry/source-actions-v1.json','supplemental_sources'),('supplemental','root/cantor-source-actions-v1.json','sources')]:
 path=D+tail
 for j,r in enumerate(read(path)[key]):
  sid=r['source_action_ordinal']if kind=='literal'else r.get('source_id',r.get('id'));assert(kind,sid)not in source_primary;source_primary[(kind,sid)]=(r,ptr(path,'/'+key+'/'+str(j)))
inv={('literal',r['id']):r for r in SI['literal_source_actions']}|{('supplemental',r['id']):r for r in SI['additional_sources']};assert set(inv)==set(source_primary)and len(inv)==75
source_rows=[]
for x in SI['consumer_pairs']:
 kind,sid,n=x['kind'],x['source_id'],x['consumer_test_ordinal'];iv=inv[(kind,sid)];raw=resolve(iv['full_source_obligation_ref']);r,ref=source_primary[(kind,sid)]
 source_rows.append(dict(source_kind=kind,source_id=sid,consumer_test_ordinal=n,original_source_next_application=raw.get('next_source_application',raw.get('next_exact_source_test',raw.get('original_literal_next_action'))),original_source_falsifier=raw.get('cheapest_falsifiers',raw.get('cheapest_falsifier',raw.get('original_literal_falsifier'))),full_original_source=iv['full_source_obligation_ref'],explicit_primary_source_consumer_passes=[ref],source_specific_current_mechanism={k:v for k,v in r.items()if k in('receiver_local_source_investigation','changed_source_result','actual_changed_application','changed_application','changed_result','source_guard','source_role','guard','next_exact_test')},current_root_record=selected(n),fresh_gap_source_receiver_comparison=dict(actual_receiver=byord[n]['actual_receiver'],current_completed_producer=byord[n]['statement'],remaining_marked_source_receiver_input=byord[n]['remaining_operand'],current_receiver_guard=byord[n]['guards'],next_receiver_probe=byord[n]['next_exact_test'],actual_literal_family_tests=[fref(name)for name in FAMILIES if n in TESTS[name]],missing_source_receiver_map_not_inferred=True),source23_heldout_equal_budget_action_preserved=kind=='literal'and sid==23,current_runtime_watch=runtime if kind=='literal'and sid==23 else None,new_implementation_claim_from_association=False,full_original_source_predicate_closed=False,independent_implementation_credit=0,automatic_promotions=0))
assert len(source_rows)==211
newsrc=[]
new_specs=[(D+'analytic/source-actions-v1.json','new_primary_sources'),(D+'geometry/source-actions-v1.json','new_source_supplements')]
new_raw=[]
for path,key in new_specs:
 for i,r in enumerate(read(path)[key]):new_raw.append((r,ptr(path,'/'+key+'/'+str(i))))
path=D+'integral-history/new-source-receipt-v1.json';new_raw.append((read(path),ptr(path,'')))
path=D+'review-integral-root/exact-source-review-v1.json';mr=read(path)['sources'][1];mr.update(consumer_test_ordinals=[42],next_exact_test='Determine the actual connected degree27 AS isogeny kernel as a finite group scheme, including its polarization and inseparable/infinitesimal structure; preserve characteristic3 and coefficient guards.');new_raw.append((mr,ptr(path,'/sources/1')))
path=D+'continuity-review/additional-discoveries-v1.json'
for i,r in enumerate(read(path)['new_source_obligations']):new_raw.append((r,ptr(path,'/new_source_obligations/'+str(i))))
path=D+'review-final/new-discovery-handoff-v1.json';r=read(path)['new_source_action_proposal'];r['next_exact_test']='Consume finite SU3 opposite-root generation with the actual good-prime compact lattice; refine local Weil phases/conductors where requested and construct same-surface rational H1/period maps without inferring them from the level.';new_raw.append((r,ptr(path,'/new_source_action_proposal')))
extra_questions={
'schuett-shioda-2010-elliptic-surfaces':'Choose an ordered eight-section basis among the240 maps, compute exact integral fields and pairings, and test primitive2/3 gluing on the original K3 receiver.',
'kedlaya-2001-monsky-washnitzer':'Consume the actual Cech Frobenius and certified recurrence, then construct the requested filtered/derived or physical comparison without identifying complex and3-adic completions.',
'fu-herbaut-2007-hyperelliptic-chow':'Consume the proved specific rational CM11 norm equality; determine its actual integral torsion difference and original coefficient/marking comparison.',
'beauville-1986-chow-fourier':'Use the rational Fourier/Pontryagin formulas with codimension and sign retained; seek a nonproduct exceptional producer outside the now excluded product-dominated surface class.',
'hesselholt-big-de-rham-witt-notes':'Consume the explicit singular W2 one-form Frobenius lifts and coefficient kernel tape, and compute higher/derived Nygaard and transition data without assuming smooth Cartier.'}
for r,ref in new_raw:
 sid=r['id'];ns=r['consumer_test_ordinals'];q=r.get('next_exact_test',extra_questions.get(sid));assert q
 newsrc.append(dict(id=sid,candidate_successor_test_ordinals=ns,source=ref,source_primary_evidence=ref,actual_receiver_refs=[dict(test_ordinal=n,field='actual_receiver')for n in ns],next_source_application=q,next_exact_source_test=q,original_literal_next_action=q,cheapest_falsifier='Reject a missing actual receiver map or loss of the source coefficient, degree, domain, variance and completion hypotheses; source proximity earns no execution credit.',original_literal_falsifier='The proposed source application violates an explicit current receiver guard or replaces an unconstructed original operand by a changed carrier.',missing_producer_refs=[dict(test_ordinal=n,field='missing_registered_producer')for n in ns],source_actions_closed=False,bounded_success='Changed exact source implementation or source-specific original-receiver guard investigation with the missing producer retained.',root_adoption_required=True,automatic_promotions=0,supplements_do_not_replace_46_literal_actions=True,reading_only_implementation_credit=0))
assert len(newsrc)==9
new_source_rows=[dict(source_id=r['id'],consumer_test_ordinal=n,full_source_question=r['next_source_application'],source_falsifier=r['cheapest_falsifier'],current_root_record=selected(n),actual_receiver=byord[n]['actual_receiver'],remaining_operand=byord[n]['remaining_operand'],next_exact_test=byord[n]['next_exact_test'],new_implementation_claim_from_association=False,automatic_promotions=0)for r in newsrc for n in r['candidate_successor_test_ordinals']]
scp=save('source-consumer-probes',dict(schema='Theory401SourceSpecificConsumerPasses-v1',rows=source_rows,new_appended_source_consumer_probes=new_source_rows,current_selected=cp,source_inventory=pin(D+'continuity-opening/source-obligations-v1.json'),source_execution_credit=0,automatic_promotions=0))
sa=[];ss=[]
for kind,items in [('literal',SI['literal_source_actions']),('supplemental',SI['additional_sources'])]:
 for iv in items:
  sid=iv['id'];ns=iv['current_test_ordinals'];r=dict(id=sid,primary_application_before_qualification=source_primary[(kind,sid)][1],source_specific_original_predicate=iv['full_source_obligation_ref'],current_application=[donor(n)for n in ns],test_ordinals=ns,source_specific_consumer_passes=[vptr(scp,'/rows/'+str(i))for i,x in enumerate(source_rows)if(x['source_kind'],x['source_id'])==(kind,sid)],source_closed=False,automatic_promotions=0)
  if kind=='literal':r['source_action_ordinal']=sid;sa.append(r)
  else:ss.append(r)
for r in newsrc:ss.append(dict(id=r['id'],new_source_proposal=r,current_application=[donor(n)for n in r['candidate_successor_test_ordinals']],test_ordinals=r['candidate_successor_test_ordinals'],next_exact_tests=[r['next_source_application']],source_closed=False,automatic_promotions=0))
sap=save('source-action-addenda',dict(schema='Theory401SourceWatchAddenda-v1',rows=sa,supplemental_source_actions=ss,literal_action_count=46,inherited_supplemental_count=29,supplemental_count=29+len(newsrc),new_source_append_only=True,source23_runtime=runtime,review_corrections=reviews,source_consumer_probes=scp,automatic_promotions=0))
sfp=save('source-followups',dict(schema='Theory401AdvisorySourceFollowups-v1',source_actions=deepcopy(sources['source_actions']),additional_source_followups=deepcopy(sources['additional_source_followups'])+newsrc,count=46,inherited_additional_source_count=29,additional_source_count=29+len(newsrc),inherited_exact_source_records=S['complete_inputs']['literal_and_supplemental_sources'],current_source_addenda=sap,original_literal_array_unchanged=True,original_supplemental_prefix_unchanged=True,new_sources_appended=[r['id']for r in newsrc],root_adoption_required=True,automatic_promotions=0))
# Every inherited discovery/consumer survives; qualifications do not discard questions.
prim={}
for tail,key in [('analytic/discovery-consumer-results-v1.json','rows'),('geometry/discovery-consumer-passes-v1.json','records'),('integral-history/discovery-consumer-results-v1.json','rows'),('root/cantor-discovery-consumer-passes-v1.json','records')]:
 path=D+tail
 for i,r in enumerate(read(path)[key]):
  k=(r['discovery_id'],r['consumer_test_ordinal']);assert k not in prim;prim[k]=(r,ptr(path,'/'+key+'/'+str(i)))
assert set(prim)=={(r['discovery_id'],r['consumer_test_ordinal'])for r in DI['consumer_pairs']}and len(prim)==968
IC=[];discoveries=[]
for d in DI['discoveries']:
 ns=d['consumer_test_ordinals'];qs={}
 for n in ns:
  r,ref=prim[(d['id'],n)];q=ask(r);qs[str(n)]=dict(specific_primary_question_before_qualification=q,full_literal_discovery=d['full_current_question_ref'],current_qualified_producer=donor(n),operative_remaining_operand=byord[n]['remaining_operand'],operative_next_exact_test=byord[n]['next_exact_test'],completed_current_inputs_are_not_missing=True)
  IC.append(dict(discovery_id=d['id'],consumer_test_ordinal=n,historical_question=d['full_current_question_ref'],primary_substantive_consumer_pass=ref,current_selected_record=selected(n),actual_current_result=byord[n]['statement'],receiver_specific_guards=byord[n]['guards'],remaining_consumer_operand=byord[n]['remaining_operand'],next_exact_test=byord[n]['next_exact_test'],discovery_specific_next_question=q,literal_family_applicability=[fref(name)for name in FAMILIES if n in TESTS[name]],new_source_receiver_map_not_inferred=True,independent_execution_credit=0,whole_parent_closed=False,automatic_promotions=0))
 discoveries.append(dict(id=d['id'],tests=ns,origin='inherited-discovery-complete-current-consumers',historical_discovery=d['full_current_question_ref'],historical_current_qualification_refs=d['full_current_qualification_refs'],declared_primary_next_questions_by_consumer=qs,next_exact_test='Consume current completed inputs while executing every preserved discovery-specific question through its qualified receiver residual; no source or original operand is deleted.',current_qualified_consumer_operands=[donor(n)for n in ns],evidence=[selected(n)for n in ns]))
icp=save('inherited-discovery-consumer-results',dict(schema='Theory401InheritedDiscoveryConsumerResults-v1',rows=IC,discoveries=200,consumer_pairs=968,current_selected=cp,all_inherited_consumers_preserved=True,automatic_promotions=0))
new_inventory=[]
def add_discovery(r,ref,lane):
 ns=r.get('consumer_test_ordinals',r.get('consumer_ordinals',r.get('consumers')));assert ns
 q=ask(r);rr=dict(id=r['id'],tests=ns,origin='new-'+lane,full_primary_discovery_before_qualification=ref,next_exact_test=q,declared_primary_next_questions_by_consumer={str(n):[q,byord[n]['next_exact_test']]for n in ns},current_qualified_consumer_operands=[donor(n)for n in ns],evidence=[ref],guards=r.get('guards',[]));discoveries.append(rr);new_inventory.append(dict(id=r['id'],lane=lane,consumer_test_ordinals=ns,full_record=ref))
for lane,tail,key in [('analytic','analytic/discovery-handoff-v1.json','discoveries'),('integral-history','integral-history/new-discoveries-and-consumers-v1.json','groups'),('geometry','geometry/discovery-feedback-v1.json','rows'),('root','root/cantor-new-discoveries-v1.json','discoveries'),('root-prism','root/additional-new-discoveries-v1.json','discoveries'),('continuity-repair','continuity-review/new-discovery-handoff-v1.json','discoveries'),('search','search-relevance/new-discoveries-v1.json','discoveries'),('literal-reopening','continuity-review/additional-discoveries-v1.json','discoveries'),('final-semantic-review','review-final/new-discovery-handoff-v1.json','discoveries')]:
 path=D+tail
 for i,r in enumerate(read(path)[key]):add_discovery(r,ptr(path,'/'+key+'/'+str(i)),lane)
for lane,tail in [('analytic-review','review-analytic-root/orthogonal-surprise-v1.json'),('geometry-review','review-geometry/cross-line-discovery-v1.json')]:
 path=D+tail;add_discovery(read(path),ptr(path,''),lane)
for ident,ns,q in [('t401-AS-degree27-connected-kernel-polarization',[26,27,31,42,47,48,67,69],'Determine the actual connected length27 AS isogeny kernel as a finite group scheme and its polarization; consume Phi*lambda=3lambda_product, degree27, norm cotangent rank1 and Lie-kernel dimension2, without importing a characteristic-zero or primitive3-primary lattice.'),('t401-arithmetic-unaugmented-homotopy-uniqueness',[2,16,38,43,58,67,73],'Use injectivity of original unaugmented d2 to compare equally semilinear based generator homotopy chains. Before claiming triple coherence, supply actual path/semilinear transport, whiskers and a compatible geometric cup; do not transfer arithmetic asphericity to the completed receiver.')]:
 add_discovery(dict(id=ident,consumer_test_ordinals=ns,next_exact_test=q,guards=['Actual original arithmetic or characteristic3 receiver only; independent map and coefficient obligations retained.']),ptr(D+'review-integral-root/advisory-packet-v1.json','/new_discoveries'),'integral-review')
path=D+'continuity-review/root-and-orientation-discoveries-v1.json'
for i,r in enumerate(read(path)['discoveries']):add_discovery(r,ptr(path,'/discoveries/'+str(i)),'literal-root-and-orientation')
assert len({d['id']for d in discoveries})==len(discoveries)
for d in discoveries:d.update(parents=sorted({p for n in d['tests']for p in byord[n]['parents']}),mandatory_successor_consumers=True,whole_parent_closed=False,automatic_promotions=0)
discp=save('complete-discovery-handoff',dict(schema='Theory401CompleteDiscoveryConsumerHandoff-v1',questions=discoveries,all_current_scoped_residuals_also_mandatory=True,inherited_accepted_discoveries_consumed=pin(D+'continuity-opening/discovery-consumers-v1.json'),inherited_complete_consumer_results=icp,current_selected=cp,no_discovery_discarded_for_priority=True,automatic_promotions=0))
da=save('discovery-universe-audit',dict(schema='Theory401DiscoveryUniverseConservation-v1',inherited_groups=200,inherited_consumer_pairs=968,new_groups=len(new_inventory),current_groups=len(discoveries),current_pairs=sum(len(d['tests'])for d in discoveries),new_inventory=new_inventory,all_inherited_and_primary_ids_preserved=True,automatic_promotions=0))
# Successor scheduling uses repaired literal receivers, not a permanent ordinal taxonomy.
tests=[]
for c,t in zip(C,old['tests']):
 n=c['ordinal'];names=[name for name in FAMILIES if n in TESTS[name]];binds=[i for i,rr in enumerate(repaired)if n in rr['current_changed_producer_test_ordinals']and not rr['whole_binding_closed']]
 tests.append(dict(ordinal=n,id='t402-'+c['id'].removeprefix('t401-'),predecessor_test_ids=[t['id']],inherited_original_ordinals=[n],consumes_record_ids=[c['id']],current_scoped_input_ref=selected(n),current_exact_residuals=[c['remaining_operand']],next_exact_test=c['next_exact_test'],actual_receiver=c['actual_receiver'],full_inherited_question_and_guards_ref=vptr(S['complete_inputs']['portfolio'],'/tests/'+str(n-1)),inherited_hostile_controls=deepcopy(t['inherited_hostile_controls']),inherited_controls_are_historical_literal_predicates=True,current_qualified_guards=c['guards'],historical_missing_operands_are_inputs_not_reasserted=True,source_action_ordinals=c.get('source_action_ordinals',[]),missing_registered_producer=dict(registered_commitment_ids=c['parents'],exact_required_input=c['remaining_operand'],producer_status='pending-original-receiver-adapter-or-next-construction'),bounded_success='Changed exact original-receiver construction or prospective source/guard investigation with explicit missing input; scheduling and rejected adjacency alone are not execution.',success_criteria=['Preserve every attached literal original predicate and completion guard.','Execute receiver-specific construction or guard probe using changed producers.','Retain all source/discovery consumer questions and authority boundaries.'],cheapest_falsifier=deepcopy(t['cheapest_falsifier']),reopening_conditions=[c['remaining_operand']],completed_results_are_inputs=True,replay_completed_proofs_as_new_work=False,whole_binding_coverage_from_this_test_alone=False,broader_parents_remain_open=True,status='advisory-successor-frozen-unopened',root_adoption_required=True,receiver_sensitive_family_assignments=[fref(name)for name in names],complete_literal_binding_obligations=[vptr(rp,'/rows/'+str(i))for i in binds],historical_ordinal_mapping_is_not_ontology=True,additional_discovery_questions=[dict(id=d['id'],question=vptr(discp,'/questions/'+str(j)),next_exact_test=d['next_exact_test'])for j,d in enumerate(discoveries)if n in d['tests']],inherited_discovery_consumer_followups=[dict(discovery_id=r['discovery_id'],current_result=vptr(icp,'/rows/'+str(j)),next_exact_test=r['discovery_specific_next_question'])for j,r in enumerate(IC)if n==r['consumer_test_ordinal']],source_specific_consumer_followups=[dict(source_kind=r['source_kind'],source_id=r['source_id'],current_result=vptr(scp,'/rows/'+str(j)))for j,r in enumerate(source_rows)if n==r['consumer_test_ordinal']],new_source_co_consumers=[r['id']for r in newsrc if n in r['candidate_successor_test_ordinals']],required_current_qualification_refs=reviews,automatic_promotions=0))
port=save('successor-test-portfolio',dict(schema='Theory401AdvisorySuccessorPortfolio-v1',tests=tests,counts=dict(total_tests=75,parents=63,facets=pending_facets,bindings=pending_bindings,literal_source_actions=46,supplemental_sources=29+len(newsrc),inherited_supplemental_sources=29,historical_contexts=5307,active_contexts=active_contexts,inherited_completed_inputs=96,completed_inputs=len(completed),consumed_new_clauses=75,consumed_inherited_clauses=75),complete_consumption_mapping=[dict(record_id=c['id'],successor_test_ordinals=[c['ordinal']])for c in C],complete_inherited75_clause_consumption=vptr(S['complete_inputs']['portfolio'],'/complete_consumption_mapping'),source_followups=sfp,complete_binding_handoff=bp,complete_receiver_routing=rp,protected_paper_implementation_budget=S['paper_to_execution_allocation'],mandatory_recurrent_lanes=S['required_lanes'],mathematical_scope='Complete original receiver questions with fresh literal-family routing, explicit changed-producer applicability and all source/discovery consumers; the75 tests are execution batches, not a fixed mathematical taxonomy.',strongest_successor_frontier='Construct actual original marked state/core/clock and singular/cup maps from the new full jet/connection, integral memory, arithmetic homotopies, exact law, geometric cycles and finite derived producers; pursue integral saturation and changed-carrier escapes from exact obstructions.',all_original_completion_predicates_preserved=True,current_root_qualified_records=cp,new_discovery_handoff=discp,inherited_discovery_complete_consumers=icp,source_consumer_probes=scp,completed_literal_inputs=deepcopy(completed),recurrent_search_and_trajectory_literal_obligations=[vptr(rp,'/rows/'+str(i))for i,rr in enumerate(repaired)if not rr['current_changed_producer_test_ordinals']and not rr['whole_binding_closed']],recurrent_runtime_successor_required=True,successor_campaign=402,successor_opened=False,root_adoption_required=True,root_adjudicated=False,automatic_promotions=0))
hand=save('residual-handoff-advisory',dict(schema='Theory401AdvisoryResidualHandoff-v1',root_residual_decision=res,rows=[dict(record_id=c['id'],**targets[c['id']])for c in C],standalone_pending=[],all_original_parents_pending=True,root_adjudication_required=True,automatic_promotions=0))
lp=save('local-debt-lifecycle-advisory',dict(schema='Theory401AdvisoryLocalDebtLifecycle-v1',previous=S['local_debt_lifecycle'],prior_current_lifecycle=S['local_debt_lifecycle'],current_campaign=401,completed_bindings=deepcopy(completed),new_exact_local_discharges=deepcopy(newclosed),current_precise_facet_discharges=deepcopy(newclosed),new_completed_scoped_clauses=[dict(record_id=c['id'],completed=c['statement'],remaining=c['remaining_operand'],root_qualified_record=selected(c['ordinal']),whole_binding_completed=False)for c in C],partial_completed_clauses=deepcopy(life['partial_completed_clauses']),partial_transitions=deepcopy(life['partial_transitions']),parent_lifecycle=[dict(commitment_id=q['commitment_id'],status='pending',original_completion_test=q['completion_test'],current_pass=vptr(pp,'/parents/'+str(i)))for i,q in enumerate(S['questions'])],all_broad_original_parents_pending=True,preserve_all_historical_contexts=True,operative_exclusions_are_exact_completed_bindings=True,root_adoption_required=True,new_whole_binding_closures=len(closed),automatic_promotions=0))
preserve=save('successor-preservation',dict(schema='Theory401AdvisoryCompletePreservation-v1',binding_supplement=bp,parent_passes=pp,successor_portfolio=port,precise_residual_decisions=res,source_followups=sfp,original_scope=pin(D+'execution-scope-v1.json'),whole_binding_partition=S['operative_binding_view'],local_debt_lifecycle=lp,completed_binding_canonical_sha256=sha256(canon(completed)).hexdigest(),inherited_completed_count=96,new_completed_bindings=deepcopy(newclosed),all_historical_contexts=S['complete_inputs']['historical_contexts'],all63_parents_pending=True,all555_facets_preserved=True,all2288_bindings_probed=True,all75_inherited_records_consumed=True,new_current_records=75,successor_tests=75,original46_sources_and29_supplement_prefix_exact=True,new_supplemental_sources=len(newsrc),inherited_discovery_count=200,inherited_discovery_consumer_pairs=968,current_discovery_questions=len(discoveries),current_discovery_consumer_pairs=sum(len(d['tests'])for d in discoveries),independent_binding_experiment_claims=0,successor_campaign=402,successor_opened=False,automatic_promotions=0))
roles=dict(complete_binding_supplement=bp,residual_decisions=res,residual_handoff=hand,local_debt_lifecycle=lp,successor_test_portfolio=port,current_parent_passes=pp,source_followups=sfp,source_action_addenda=sap,successor_preservation=preserve,source_consumer_probes=scp,current_binding_probes=probe,new_discovery_handoff=discp,inherited_discovery_complete_consumers=icp)
role=save('current-role-map',dict(schema='Theory401ContinuityCurrentRoleMap-v1',root_selected=cp,current_roles=roles,mathematical_adjudication=math,operative_reviews=reviews,runtime=runtime,discovery_universe_audit=da,literal_routing=rp,automatic_promotions=0))
# Exact conservation checks prior to serialization; mathematical authority is root's.
assert{(r['commitment_id'],r['facet_id'])for r in rows}=={tuple(p)for p in read(S['operative_binding_view'])['operative_pairs']}
assert len(rows)==2288 and len(parents)==63 and len({r['facet_id']for r in rows})==555
assert len(life['completed_bindings'])==96 and completed[:96]==life['completed_bindings']
assert len(completed)==96+len(closed) and pending_bindings==2288-len(closed)
assert {(b['commitment_id'],b['facet_id'])for b in pending}=={(b['commitment_id'],b['facet_id'])for b in B}-closed
assert sum(len(r['all_context_indices'])for r in rows)==5211
assert len(sources['source_actions'])==46 and len(sources['additional_source_followups'])==29
assert set(FAMILIES)==set(ARGUMENTS)and all(routes[f]for f in byfacet)
assert all(r['original_question']==b['original_question']and r['original_completion_test']==b['original_completion_test']and r['all_context_indices']==b['all_context_indices']for r,b in zip(rows,B))
# Search-only literal facets are serviced by the runtime lane rather than an unrelated mathematical ordinal.
search_ids={F[i]['facet']for i in FAMILIES['search-and-trajectory-verification']}
assert all(rr['current_changed_producer_test_ordinals']or rr['facet_id']in search_ids for rr in repaired)
validation=save('validation',dict(schema='Theory401ContinuityValidation-v1',status='PASS-ADVISORY',root_selected=cp,bindings=2288,facets=555,parents=63,completed_inputs=len(completed),historical_contexts=5307,active_contexts=active_contexts,whole_binding_closures=len(closed),pending_bindings=pending_bindings,pending_facets=pending_facets,literal_variants=593,source_counts=dict(literal=46,inherited_supplemental=29,new_supplemental=len(newsrc),total_supplemental=29+len(newsrc),inherited_consumer_pairs=211,new_consumer_pairs=len(new_source_rows)),discovery_counts=dict(inherited_groups=200,inherited_pairs=968,current_groups=len(discoveries),current_pairs=sum(len(d['tests'])for d in discoveries)),literal_receiver_families=len(FAMILIES),historical_ordinal_applicability_not_assumed=True,new_whole_binding_closures=len(closed),mathematical_authority='Root alone adjudicates; structural checks do not prove receiver mathematics.',automatic_promotions=0))
packet=dict(schema='Theory401ContinuityFinalAdvisory-v3',status='PASS-ADVISORY',root_selected=cp,root_mathematical_adjudication=math,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,new_whole_binding_closures=len(closed),new_exact_local_discharges=len(closed),broad_parent_closures=0,native_ports=0,all_current_binding_investigations=2288,all_historical_contexts=5307,opening_active_contexts=5211,opening_completed_inputs=96,successor_pending_bindings=pending_bindings,successor_pending_facets=pending_facets,successor_completed_inputs=len(completed),successor_active_contexts=active_contexts,successor_tests=75,new_discovery_questions=len(discoveries),current_discovery_consumer_pairs=sum(len(d['tests'])for d in discoveries),inherited_discovery_groups=200,inherited_discovery_consumer_pairs=968,source_counts=dict(literal=46,inherited_supplemental=29,new_supplemental=len(newsrc),total_supplemental=29+len(newsrc),inherited_consumer_pairs=211,new_consumer_pairs=len(new_source_rows)),independent_binding_experiment_claims=0,operative_reviews=reviews,current_role_map=role,current_donor_decisions=donorp,discovery_universe_audit=da,validation=validation,source23_runtime=runtime,literal_routing_repair=rp,literal_variant_adjudications=vp,binding_completion_admission=pin(a.admission)if a.admission else None,applicability_proofs=pin(D+'continuity-review/applicability-proofs-v1.md'),qualification_precedence='Current root-selected receiver, statement, guards, residual and next test are authoritative inputs. All593 literal variants use explicit clause precedence; every literal facet is manually rerouted by its actual receiver and new guard investigation, not by historical ordinal. All old predicates and source/discovery obligations survive. The four new applicability families and original proof families are shared investigations, never2288 independent experiments.',**roles)
save('advisory-packet',packet)
if a.apply:
 assert admission is not None,'Final application requires root exact admission'
 for name,b in plan.items():assert not(O/name).exists()or(O/name).read_bytes()==b,('Append-only mismatch',name)
 for name,b in plan.items():(O/name).write_bytes(b)
print(json.dumps(dict(mode='APPLIED'if a.apply else'PREVIEW',outputs=len(plan),sources=29+len(newsrc),discovery_groups=len(discoveries),discovery_pairs=sum(len(d['tests'])for d in discoveries),max_bytes=max(map(len,plan.values()))),indent=2))
