"""Fresh complete advisory continuity. Root alone adopts; historical bytes stay fixed.

The representation preserves literal predicates and full original tests by pins,
and keeps current receiver claims in one exact root-selected donor table. Primary
passes are evidence, never an alternative authority for current residuals.
"""
from common_v1 import *
from copy import deepcopy
from collections import defaultdict
from source_boundaries_v1 import LITERAL, SUPPLEMENTAL
import argparse

D='campaign-code/theory400/'
P=argparse.ArgumentParser();P.add_argument('--selected',required=True);P.add_argument('--geometry-review',required=True);P.add_argument('--runtime',required=True);P.add_argument('--apply',action='store_true')
args=P.parse_args()
planned={}
def save(name,obj):
 p=OUT/name;assert p.resolve().is_relative_to(OUT);b=canonical(obj)
 assert len(b)<512_000_000
 if p.suffix=='.gz':b=gzip.compress(b,mtime=0)
 assert len(b)<100_000_000
 assert name not in planned or planned[name]==b
 planned[name]=b
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
cp=pin(args.selected);C=read(cp)['records'];assert len(C)==75 and [c['ordinal']for c in C]==list(range(1,76))
assert all(c['root_adjudicated'] and not c['full_parent_closed'] and c['automatic_promotions']==0 for c in C)
byord={c['ordinal']:c for c in C};byid={c['id']:c for c in C}
sp=D+'execution-scope-v1.json';S=read(sp);B=read(S['complete_inputs']['current_coverage'])['rows'];oldp=S['complete_inputs']['portfolio'];old=read(oldp);life=read(S['local_debt_lifecycle']);sources=read(S['complete_inputs']['literal_and_supplemental_sources'])
SI=read(D+'continuity-opening/source-obligations-v1.json');DI=read(D+'continuity-opening/discovery-consumers-v1.json')
reviews=[pin(D+'review-analytic-root/advisory-review-packet-v2.json'),pin(D+'review-integral-root/advisory-packet-v1.json'),pin(args.geometry_review)]
runtime=pin(args.runtime);math=pin(D+'root/mathematical-adjudication-v2.md')
for r in reviews+[runtime]:read(r)
def save_role(name,obj):return save(name+'-v1.json',obj)
def selected(n,field=None):return dict(manifest=cp,json_pointer='/records/'+str(n-1)+(('/'+field)if field else ''),full_record_preserved=True)
def pair(r):return r['commitment_id'],r['facet_id']
def point(p,key,i):return ptr(p,'/'+key+'/'+str(i))
def resolve(ref):
 d=read(ref['manifest'])
 for k in ref['json_pointer'].strip('/').split('/'):d=d[int(k)]if isinstance(d,list)else d[k.replace('~1','/').replace('~0','~')]
 return d
def texts(value):
 if isinstance(value,str):return[value]
 if isinstance(value,list):return sum([texts(x)for x in value],[])
 if isinstance(value,dict):return sum([texts(x)for x in value.values()],[])
 return[]
def ask(r):
 for k in ('next_exact_test','question','new_question','remaining_operand','next_exact_question','exact_remaining_operand','remaining_exact_consumer'):
  if r.get(k):return ' '.join(texts(r[k]))
 raise AssertionError(('Missing discovery-specific next question',r.get('id')))
def current(n):
 c=byord[n];return dict(ordinal=n,record_id=c['id'],actual_receiver=c['actual_receiver'],current_statement=c['statement'],guards=c['guards'],remaining_operand=c['remaining_operand'],next_exact_test=c['next_exact_test'],current_selected_record=selected(n))
donors=[dict(**current(n),automatic_promotions=0,whole_binding_completion_recommended=False)for n in byord]
dp=save_role('reviewed-donor-guard-decisions',dict(schema='Theory400ReviewedDonorBoundaries-v1',records=donors,current_selected=cp,mathematical_adjudication=math,review_qualifications=reviews,automatic_promotions=0))
def donor(n):return dict(manifest=dp,json_pointer='/records/'+str(n-1),full_record_preserved=True)

# Every actual owner supplies a substantive receiver comparison, including facets
# that are additional to that owner's selected test parents.
ownerrows={};profiles=read(D+'integral-history/facet-producer-guard-passes-v1.json')['profiles']
ownerfiles={'analytic':'analytic/binding-handoff-v1.json.gz','integral-history':'integral-history/complete-binding-handoff-v1.json.gz','geometry':'geometry/binding-followups-v1.json.gz'}
for lane,tail in ownerfiles.items():
 path=D+tail
 for i,r in enumerate(read(path)['rows']):
  pp=pair(r);assert pp not in ownerrows
  if lane=='analytic':ns=r['producer_guard_pass']['new_test_ordinals']
  elif lane=='geometry':ns=[x['ordinal']for x in r['changed_receiver_followups']]
  else:ns=profiles[int(r['current_changed_facet_pass']['json_pointer'].split('/')[-1])]['current_test_ordinals']
  assert ns and all(n in byord for n in ns)
  ownerrows[pp]=(lane,point(path,'rows',i),r,sorted(set(ns)))
expected={tuple(p)for p in read(S['operative_binding_view'])['operative_pairs']}
assert set(ownerrows)==expected=={pair(b)for b in B} and len(B)==2288
parents=[]
for i,q in enumerate(S['questions']):
 cid=q['commitment_id'];indices=[j for j,b in enumerate(B)if b['commitment_id']==cid]
 ns=sorted({n for j in indices for n in ownerrows[pair(B[j])][3]}|{c['ordinal']for c in C if cid in c['parents']})
 assert ns and indices
 parents.append(dict(commitment_id=cid,original_question=q['question'],completion_test=q['completion_test'],full_original_parent_ref=ptr(sp,'/questions/'+str(i)),receiver_local_argument=dict(registered_parent_question=q['question'],registered_completion_test=q['completion_test'],actual_current_producers=[donor(n)for n in ns],primary_receiver_passes=[ownerrows[pair(B[j])][1]for j in indices],original_parent_scope_remains='The full original receiver predicate requires its marked transport and every outstanding literal guard; completed current scoped producers are inputs to that construction.',current_producer_residuals=[dict(ordinal=n,remaining_operand=byord[n]['remaining_operand'],next_exact_test=byord[n]['next_exact_test'])for n in ns]),reviewed_changed_candidate_ordinals=ns,donor_candidates=[byord[n]['id']for n in ns],current_array_indices=indices,all_binding_indices=[B[j]['binding_index']for j in indices],all_facet_ids=sorted({B[j]['facet_id']for j in indices}),all_context_indices=sorted({k for j in indices for k in B[j]['all_context_indices']}),fresh_current_mathematical_comparison=True,independent_experiment_per_binding=False,whole_parent_closed=False,root_adoption_required=True,automatic_promotions=0))
pp=save_role('parent-substantive-passes',dict(schema='Theory400FreshParentInvestigations-v1',parents=parents,current_qualified_candidates=cp,required_review_qualifications=reviews,automatic_promotions=0));pidx={r['commitment_id']:i for i,r in enumerate(parents)}
targets={c['id']:dict(existing_bindings=[],cross_line_guard_bindings=[],parent_question_guards=[dict(commitment_id=q['commitment_id'],question=q['question'],completion_test=q['completion_test'],guard=c['remaining_operand'])for q in S['questions']if q['commitment_id']in c['parents']],completed_subtests=[c['statement']],remaining_operand=c['remaining_operand'],next_action=c['next_exact_test'],qualifications=c['guards'],new_pending_records=[],full_parent_closed=False,automatic_promotions=0,root_qualified_donor_ref=selected(c['ordinal']))for c in C}
rows=[];probes=[]
literal_keys=['binding_index','commitment_id','facet_id','all_context_indices','original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref','question_display_kind','completion_display_kind','registered_required_producer','prior_scoped_inputs','query_sha256']
for i,b in enumerate(B):
 lane,oref,primary,ns=ownerrows[pair(b)];par=parents[pidx[b['commitment_id']]]
 oldids=set(b.get('current_completed_clause_inputs',[]));direct=[c['ordinal']for c in C if oldids.intersection(c.get('consumes_record_ids',[]))]
 watch=sorted(set(par['reviewed_changed_candidate_ordinals']+ns+direct));pref=dict(manifest=pp,json_pointer='/parents/'+str(pidx[b['commitment_id']]),full_record_preserved=True)
 arg=dict(literal_question=b['original_question'],literal_completion_test=b['original_completion_test'],matched_primary_producer_test_ordinals=ns,current_changed_producers=[donor(n)for n in ns],original_primary_pass_before_review_qualification=oref,exact_parent_argument=pref,full_original_predicate_supplied=False,independent_experiment_per_binding=False,current_qualification=math)
 residual=dict(literal_receiver_completion_ref=ptr(S['complete_inputs']['current_coverage']['path'],'/rows/'+str(i)+'/original_completion_test'),historical_residual_ref=ptr(S['complete_inputs']['current_coverage']['path'],'/rows/'+str(i)+'/current_residual'),historical_residual_is_not_reasserted_as_current=True,current_receiver_argument=pref,actual_primary_receiver_pass=oref,current_primary_remaining=[dict(ordinal=n,remaining_operand_ref=selected(n,'remaining_operand'),next_exact_test_ref=selected(n,'next_exact_test'),root_record=selected(n))for n in ns],required_transport='Construct the exact original marked receiver operand with every literal guard, consuming completed current subinputs and mandatory source/discovery questions.',current_qualification_refs=reviews)
 r={k:deepcopy(b[k])for k in literal_keys if k in b}
 r.update(current_array_index=i,lane=lane,inherited_complete_coverage=ptr(S['complete_inputs']['current_coverage']['path'],'/rows/'+str(i)),literal_question_and_guard_input=b['literal_question_and_guard_input'],current_residual=residual,current_scoped_candidate_inputs=[byord[n]['id']for n in direct],current_completed_clause_inputs=[byord[n]['id']for n in direct],current_precise_scoped_residuals=[dict(record_id=byord[n]['id'],remaining_operand=byord[n]['remaining_operand'])for n in direct],all_parent_level_new_producers=[byord[n]['id']for n in watch],receiver_local_argument=arg,receiver_local_primary_argument=arg,actual_primary_receiver_pass=oref,current_primary_qualification_refs=reviews,exact_parent_investigation=pref,reopening_conditions=[dict(exact_original_required_input=b['original_completion_test'],current_donor_next_probe_refs=[selected(n,'next_exact_test')for n in watch])],prospective_attempt_accepted=False,root_substantive_attempt_adjudication_required=True,original_literal_guard_executed=False,independent_experiment_per_binding=False,facet_closed=False,broader_parent_closed=False,automatic_promotions=0)
 probes.append(dict(binding_index=b['binding_index'],current_array_index=i,commitment_id=b['commitment_id'],facet_id=b['facet_id'],literal_completion_test=b['original_completion_test'],actual_primary_receiver_pass=oref,current_changed_receiver_argument=arg,current_completed_inputs=[selected(n)for n in direct],current_remaining_operands=[selected(n,'remaining_operand')for n in ns],whole_binding_closed=False,automatic_promotions=0))
 rows.append(r)
 for n in watch:
  item=dict(commitment_id=b['commitment_id'],facet_id=b['facet_id'],binding_index=b['binding_index'],current_array_index=i,all_historical_context_indices=b['all_context_indices'])
  if n in direct:targets[byord[n]['id']]['existing_bindings'].append(item)
  else:item['association_only']=True;targets[byord[n]['id']]['cross_line_guard_bindings'].append(item)
probe_pin=save('producer-probe-results-v1.json.gz',dict(schema='Theory400QualifiedProducerProbes-v1',rows=probes,current_selected=cp,whole_binding_closures=0,automatic_promotions=0))
for i,r in enumerate(rows):r['prospective_bounded_probe']=dict(manifest=probe_pin,json_pointer='/rows/'+str(i),full_record_preserved=True)
bp=save('complete-binding-supplement-v1.json.gz',dict(schema='Theory400AdvisoryCompleteReceiverCoverage-v1',rows=rows,bindings=2288,parents=63,facets=555,historical_contexts=5307,active_contexts=5211,completed_input_contexts=96,source_actions=46,new_whole_binding_closures=0,independent_binding_experiment_claims=0,current_selected=cp,shared_current_donor_table=dp,shared_parent_investigations=pp,current_qualification=math,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0))
respin=save_role('residual-decisions-advisory',dict(schema='Theory400AdvisoryResidualDecisions-v1',residual_targets=targets,selected=cp,new_pending_records=[],all_original_bindings_retained=True,root_adjudication_required=True,automatic_promotions=0))

# Source prefixes remain byte-for-byte equivalent parsed values. A separate
# current pass per exact source/consumer pair prevents a parent-level substitute.
source_primary={}
source_files=[('literal','analytic/source-actions-v1.json','literal'),('supplemental','analytic/source-actions-v1.json','supplemental'),('literal','integral-history/literal-source-coverage-v1.json','source_actions'),('supplemental','integral-history/supplemental-source-coverage-v1.json','sources'),('literal','geometry/source-actions-v1.json','source_actions'),('supplemental','geometry/source-actions-v1.json','supplemental_sources'),('supplemental','root/cantor-source-actions-v1.json','sources')]
for kind,tail,key in source_files:
 path=D+tail
 for j,r in enumerate(read(path)[key]):
  sid=r['source_action_ordinal']if kind=='literal'else r.get('source_id',r.get('id'))
  assert sid is not None and (kind,sid)not in source_primary
  source_primary[(kind,sid)]=(r,point(path,key,j))
assert len(source_primary)==73
source_inventory={('literal',r['id']):r for r in SI['literal_source_actions']}|{('supplemental',r['id']):r for r in SI['additional_sources']}
assert set(source_primary)==set(source_inventory)
source_rows=[]
for x in SI['consumer_pairs']:
 kind=x['kind'];sid=x['source_id'];n=x['consumer_test_ordinal'];inv=source_inventory[(kind,sid)];raw=resolve(inv['full_source_obligation_ref']);primary,ref=source_primary[(kind,sid)]
 original_action=raw.get('next_source_application',raw.get('next_exact_source_test',raw.get('original_literal_next_action')))
 original_falsifier=raw.get('cheapest_falsifiers',raw.get('cheapest_falsifier',raw.get('original_literal_falsifier')))
 assert original_action and original_falsifier
 mechanism={k:v for k,v in primary.items()if k in ('receiver_local_source_investigation','changed_source_result','actual_changed_application','changed_application','changed_result','source_guard','source_receiver_guards','native_source_composition','source_role')}
 boundary=(LITERAL if kind=='literal'else SUPPLEMENTAL)[sid]
 assert mechanism,(kind,sid)
 # This is a review of a source-specific changed producer against the actual
 # consumer, not a new implementation or an independent experiment per pair.
 source_rows.append(dict(source_kind=kind,source_id=sid,consumer_test_ordinal=n,source_completion_predicate_preserved=True,original_source_next_application=original_action,original_source_falsifier=original_falsifier,full_original_source=inv['full_source_obligation_ref'],explicit_primary_source_consumer_passes=[ref],primary_source_mechanism_before_current_qualification=mechanism,current_root_record=selected(n),fresh_gap_source_receiver_comparison=dict(actual_receiver=byord[n]['actual_receiver'],current_completed_producer=byord[n]['statement'],remaining_marked_source_receiver_input=byord[n]['remaining_operand'],current_receiver_guard=byord[n]['guards'],next_receiver_probe=byord[n]['next_exact_test'],source_requirement_preserved=inv['full_source_obligation_ref'],source_guard_decision=boundary,source_specific_primary_comparison=ref),current_qualified_next_action=dict(source_requirement=inv['full_source_obligation_ref'],consume=selected(n,'statement'),required_receiver_construction=selected(n,'next_exact_test'),remaining=selected(n,'remaining_operand')),source23_heldout_equal_budget_action_preserved=kind=='literal'and sid==23,current_runtime_watch=runtime if kind=='literal'and sid==23 else None,new_implementation_claim_from_association=False,full_original_source_predicate_closed=False,independent_implementation_credit=0,automatic_promotions=0))
newsrc=[]
for sid,ns,path,key,index,question,falsifier in [
 ('puchta-2002-fabry-gap',[64,71,74],D+'root/cantor-new-discoveries-v1.json','new_source_obligations',0,'On a declared changed spectrum prove the exact sparse support, coefficient-radius and holomorphic-remainder hypotheses before invoking Fabry; on the fixed irregular primeblock AF spectrum consume the proved natural boundary. For the connected star compute the new radial/harmonic trace separately.','Reject continuation across the fixed AF natural boundary, or transfer of that boundary to a changed star/tensor/cable spectrum without its own support and remainder proof.'),
 ('lipman-1969-rational-singularities',[23,24,32,33],D+'geometry/source-actions-v1.json','new_source_supplements',0,'Use the actual normalization graph, finite map to A and its birational map to the rational A1 quotient; retain Proposition1.2(1) while constructing a changed actual integral kernel, primitive Chow marking or deformation, and test the full simple-kernel Ext obstruction.','Reject use of arbitrary blowup invariance or rational cohomology as a substitute for the actual normal graph rational-singularity and derived direct-image hypotheses.')]:
 raw=read(path)[key][index];assert raw['id']==sid
 newsrc.append(dict(id=sid,candidate_successor_test_ordinals=ns,source=point(path,key,index),source_primary_evidence=point(path,key,index),actual_receiver_refs=[dict(test_ordinal=n,field='actual_receiver')for n in ns],next_source_application=question,next_exact_source_test=question,original_literal_next_action=question,cheapest_falsifier=falsifier,original_literal_falsifier=falsifier,missing_producer_refs=[dict(test_ordinal=n,field='missing_registered_producer')for n in ns],source_actions_closed=False,bounded_success='A changed actual typed source application or exact receiver-local hypothesis obstruction with explicit original-receiver guards.',root_adoption_required=True,automatic_promotions=0,supplements_do_not_replace_46_literal_actions=True))
new_source_probes=[dict(source_id=r['id'],consumer_test_ordinal=n,full_source_question=r['next_source_application'],source_falsifier=r['cheapest_falsifier'],actual_receiver=byord[n]['actual_receiver'],current_root_record=selected(n),remaining_operand=byord[n]['remaining_operand'],next_exact_test=byord[n]['next_exact_test'],source_boundary='Natural boundary is fixed-spectrum only; the star is a distinct spectrum.'if r['id'].startswith('puchta')and n==64 else'Use the source only after its declared receiver hypotheses.',new_implementation_claim_from_association=False,automatic_promotions=0)for r in newsrc for n in r['candidate_successor_test_ordinals']]
scp=save_role('source-consumer-probes',dict(schema='Theory400SourceSpecificConsumerPasses-v1',rows=source_rows,new_appended_source_consumer_probes=new_source_probes,current_selected=cp,source_inventory=pin(D+'continuity-opening/source-obligations-v1.json'),required_review_qualifications=reviews,source_execution_credit=0,automatic_promotions=0))
srows=[];supprows=[]
for kind,inventory in [('literal',SI['literal_source_actions']),('supplemental',SI['additional_sources'])]:
 for inv in inventory:
  sid=inv['id'];ns=inv['current_test_ordinals'];r=dict(id=sid,primary_application_before_qualification=source_primary[(kind,sid)][1],source_specific_original_predicate=inv['full_source_obligation_ref'],current_application=[donor(n)for n in ns],test_ordinals=ns,missing_producer=[byord[n]['remaining_operand']for n in ns],next_exact_tests=[byord[n]['next_exact_test']for n in ns],source_specific_consumer_passes=[dict(manifest=scp,json_pointer='/rows/'+str(i),full_record_preserved=True)for i,x in enumerate(source_rows)if(x['source_kind'],x['source_id'])==(kind,sid)],operative_qualification_refs=reviews,source_closed=False,automatic_promotions=0)
  if kind=='literal':r['source_action_ordinal']=sid;srows.append(r)
  else:supprows.append(r)
for r in newsrc:supprows.append(dict(id=r['id'],new_source_proposal=r,current_application=[donor(n)for n in r['candidate_successor_test_ordinals']],test_ordinals=r['candidate_successor_test_ordinals'],next_exact_tests=[r['next_source_application']],source_closed=False,automatic_promotions=0))
sap=save_role('source-action-addenda',dict(schema='Theory400SourceWatchAddenda-v1',rows=srows,supplemental_source_actions=supprows,literal_action_count=46,inherited_supplemental_count=27,supplemental_count=29,new_source_append_only=True,source23_runtime=runtime,review_corrections=reviews,source_consumer_probes=scp,automatic_promotions=0))
sfp=save_role('source-followups',dict(schema='Theory400AdvisorySourceFollowups-v1',source_actions=deepcopy(sources['source_actions']),additional_source_followups=deepcopy(sources['additional_source_followups'])+newsrc,count=46,inherited_additional_source_count=27,additional_source_count=29,inherited_exact_source_records=S['complete_inputs']['literal_and_supplemental_sources'],current_source_addenda=sap,original_literal_array_unchanged=True,original_supplemental_prefix_unchanged=True,new_sources_appended=[r['id']for r in newsrc],root_adoption_required=True,automatic_promotions=0))

# Every inherited exact discovery consumer is supplied by its current owner.
primary_discovery={}
for tail,key in [('analytic/discovery-consumer-results-v1.json','rows'),('geometry/discovery-consumer-passes-v1.json','records'),('integral-history/discovery-consumer-results-v1.json','rows'),('root/cantor-discovery-consumer-passes-v1.json','records')]:
 path=D+tail
 for i,r in enumerate(read(path)[key]):
  keypair=(r['discovery_id'],r['consumer_test_ordinal']);assert keypair not in primary_discovery
  primary_discovery[keypair]=(r,point(path,key,i))
assert set(primary_discovery)=={(r['discovery_id'],r['consumer_test_ordinal'])for r in DI['consumer_pairs']} and len(primary_discovery)==755
IC=[];discoveries=[]
for d in DI['discoveries']:
 ns=d['consumer_test_ordinals'];current_questions={}
 for n in ns:
  pr,ref=primary_discovery[(d['id'],n)];nextq=ask(pr)
  current_questions[str(n)]=dict(specific_primary_question_before_qualification=nextq,full_literal_discovery=d['full_current_question_ref'],current_qualified_producer=donor(n),operative_remaining_operand=byord[n]['remaining_operand'],operative_next_exact_test=byord[n]['next_exact_test'],completed_current_inputs_are_not_missing=True)
  comparison={k:v for k,v in pr.items()if k in ('receiver_local_argument','actual_changed_consumer_result','mathematical_pass','changed_consumer_pass','remaining_operand','exact_remaining_operand','receiver_guards')}
  assert comparison,(d['id'],n)
  IC.append(dict(discovery_id=d['id'],consumer_test_ordinal=n,actual_current_result=byord[n]['statement'],receiver_specific_guards=byord[n]['guards'],remaining_consumer_operand=byord[n]['remaining_operand'],next_exact_test=byord[n]['next_exact_test'],current_selected_record=selected(n),historical_question=d['full_current_question_ref'],primary_substantive_consumer_pass=ref,explicit_receiver_probe=dict(discovery_id=d['id'],consumer_test_ordinal=n,literal_discovery_requirement=d['full_current_question_ref'],explicit_changed_producer_comparison=ref,primary_argument_before_current_qualification=comparison,current_operands=donor(n),falsifier='Reject deletion of a literal source/discovery operand, or transport outside the current exact receiver guards.',later_receiver_local_probe=current_questions[str(n)],current_map_constructed_by_this_comparison=False,independent_experiment_credit=0),independent_execution_credit=0,whole_parent_closed=False,automatic_promotions=0))
 discoveries.append(dict(id=d['id'],tests=ns,origin='inherited-discovery-complete-current-consumers',historical_discovery=d['full_current_question_ref'],historical_current_qualification_refs=d['full_current_qualification_refs'],declared_primary_next_questions_by_consumer=current_questions,next_exact_test='Consume the completed current producers and pursue every exact original discovery-specific requirement through its qualified per-consumer residual and next probe.',current_qualified_consumer_operands=[donor(n)for n in ns],evidence=[selected(n)for n in ns]))
icp=save_role('inherited-discovery-consumer-results',dict(schema='Theory400InheritedDiscoveryConsumerResults-v1',rows=IC,discoveries=158,consumer_pairs=755,current_selected=cp,all_inherited_consumers_preserved=True,automatic_promotions=0))
new_inventory=[]
for lane,tail,key in [('analytic','analytic/discovery-handoff-v1.json','discoveries'),('integral-history','integral-history/new-discoveries-and-consumers-v1.json','groups'),('geometry','geometry/discovery-feedback-v1.json','rows'),('root','root/cantor-new-discoveries-v1.json','discoveries'),('analytic-review','review-analytic-root/new-discovery-handoff-v1.json','discoveries')]:
 path=D+tail
 for i,r in enumerate(read(path)[key]):
  ns=r.get('consumer_test_ordinals',r.get('consumer_ordinals'));assert ns
  rr=dict(id=r['id'],tests=ns,origin='new-'+lane,full_primary_discovery_before_qualification=point(path,key,i),declared_primary_next_questions_by_consumer={str(n):[ask(r)]for n in ns},next_exact_test=ask(r),current_consumer_probes={str(n):dict(actual_receiver=byord[n]['actual_receiver'],current_result=byord[n]['statement'],remaining_operand=byord[n]['remaining_operand'],root_current_next_exact_test=byord[n]['next_exact_test'],guards=byord[n]['guards'],qualified_producer=donor(n),completed_scoped_inputs_are_not_missing=True,automatic_promotions=0)for n in ns},current_qualified_consumer_operands=[donor(n)for n in ns],qualification_precedence='Current root-selected receiver, completed producer, guards and residual control this question. Full original/source/discovery predicates survive; completed inputs are consumed rather than requested again.',evidence=[selected(n)for n in ns])
  discoveries.append(rr);new_inventory.append(dict(id=r['id'],lane=lane,consumer_test_ordinals=ns,full_record=point(path,key,i)))
dpptest=[1,46,53,56,61,72,75]
dppquestion='For the four fixed original Work2 DPP joins, consume the proved least positive orthogonal metric-commuting refinement identity81 and rank costs2,1,3,2. Construct a signed/nonorthogonal lift, changed metric or retained-memory realization and test the actual original marked chain/cup/state/clock square. For native46 preserve integral choices; for recorder53 retain selected history. Other partitions require their own proof.'
dppref=pin(D+'review-integral-root/equitable-surprise-results-v1.json')
discoveries.append(dict(id='t400-positive-DPP-metric-identity81-refinement',tests=dpptest,origin='fresh-integral-review-surprise',next_exact_test=dppquestion,declared_primary_next_questions_by_consumer={str(n):[dppquestion,byord[n]['next_exact_test']]for n in dpptest},current_qualified_consumer_operands=[donor(n)for n in dpptest],evidence=[dppref,math],guards=['Four fixed original joins, unchanged original Work2 metric, positive unital Euclidean orthogonal refinements.','Signed or nonorthogonal maps, changed metrics and retained memory remain eligible.','The four fixed-case obstruction does not close general native or historical recorder questions.']))
assert len(discoveries)==200 and len({d['id']for d in discoveries})==200
for d in discoveries:d.update(parents=sorted({p for n in d['tests']for p in byord[n]['parents']}),mandatory_successor_consumers=True,whole_parent_closed=False,automatic_promotions=0)
discp=save_role('new-discovery-handoff',dict(schema='Theory400CompleteDiscoveryConsumerHandoff-v1',questions=discoveries,all_current_scoped_residuals_also_mandatory=True,inherited_accepted_discoveries_consumed=pin(D+'continuity-opening/discovery-consumers-v1.json'),inherited_complete_consumer_results=icp,current_selected=cp,no_discovery_discarded_for_priority=True,automatic_promotions=0))
save_role('primary-discovery-inventory',dict(schema='Theory400CurrentDiscoveryInventory-v1',new_primary_discoveries=new_inventory,additional_review_discovery='t400-positive-DPP-metric-identity81-refinement',automatic_promotions=0))
da=save_role('discovery-universe-audit',dict(schema='Theory400DiscoveryUniverseConservation-v1',inherited_groups=158,inherited_consumer_pairs=755,new_primary_groups=40,new_review_groups=2,current_groups=len(discoveries),current_pairs=sum(len(d['tests'])for d in discoveries),all_inherited_and_primary_ids_preserved=True,automatic_promotions=0))
tests=[]
for c,t in zip(C,old['tests']):
 n=c['ordinal'];tests.append(dict(ordinal=n,id='t401-'+c['id'].removeprefix('t400-'),predecessor_test_ids=[t['id']],inherited_original_ordinals=[n],consumes_record_ids=[c['id']],current_scoped_input_ref=selected(n),current_exact_residuals=[c['remaining_operand']],next_exact_test=c['next_exact_test'],actual_receiver=c['actual_receiver'],full_inherited_question_and_guards_ref=dict(manifest=oldp,json_pointer='/tests/'+str(n-1),full_record_preserved=True),inherited_hostile_controls=deepcopy(t['inherited_hostile_controls']),inherited_controls_are_historical_literal_predicates=True,current_qualified_guards=c['guards'],historical_missing_operands_are_inputs_not_reasserted=True,source_action_ordinals=c.get('source_action_ordinals',[]),missing_registered_producer=dict(registered_commitment_ids=c['parents'],exact_required_input=c['remaining_operand'],producer_status='pending-original-receiver-adapter-or-next-construction'),bounded_success='Changed exact receiver construction, source implementation or bounded obstruction satisfying its full named probe and guards.',success_criteria=['Execute the next exact receiver construction with all coefficient/domain/source guards.','Preserve written, computational, checked-service and native authority distinctions.','Consume every mandatory discovery and source-specific question, including all cross-line consumers.'],cheapest_falsifier=deepcopy(t['cheapest_falsifier']),reopening_conditions=[c['remaining_operand']],completed_results_are_inputs=True,replay_completed_proofs_as_new_work=False,whole_binding_coverage_from_this_test_alone=False,broader_parents_remain_open=True,status='advisory-successor-frozen-unopened',root_adoption_required=True,additional_discovery_questions=[dict(id=d['id'],question=dict(manifest=discp,json_pointer='/questions/'+str(j),full_record_preserved=True),next_exact_test=d['next_exact_test'])for j,d in enumerate(discoveries)if n in d['tests']],inherited_discovery_consumer_followups=[dict(discovery_id=r['discovery_id'],current_result=dict(manifest=icp,json_pointer='/rows/'+str(j),full_record_preserved=True),next_exact_test=r['next_exact_test'])for j,r in enumerate(IC)if n==r['consumer_test_ordinal']],source_specific_consumer_followups=[dict(source_kind=r['source_kind'],source_id=r['source_id'],current_result=dict(manifest=scp,json_pointer='/rows/'+str(j),full_record_preserved=True))for j,r in enumerate(source_rows)if n==r['consumer_test_ordinal']],new_source_co_consumers=[r['id']for r in newsrc if n in r['candidate_successor_test_ordinals']],required_current_qualification_refs=reviews,automatic_promotions=0))
portp=save_role('successor-test-portfolio',dict(schema='Theory400AdvisorySuccessorPortfolio-v1',tests=tests,counts=dict(total_tests=75,parents=63,facets=555,bindings=2288,literal_source_actions=46,supplemental_sources=29,inherited_supplemental_sources=27,historical_contexts=5307,active_contexts=5211,inherited_completed_inputs=96,completed_inputs=96,consumed_new_clauses=75,consumed_inherited_clauses=75),complete_consumption_mapping=[dict(record_id=c['id'],successor_test_ordinals=[c['ordinal']])for c in C],complete_inherited75_clause_consumption=dict(manifest=oldp,json_pointer='/complete_consumption_mapping',full_record_preserved=True),source_followups=sfp,complete_binding_handoff=bp,protected_paper_implementation_budget=S['paper_to_execution_allocation'],mandatory_recurrent_lanes=S['required_lanes'],mathematical_scope='Complete original receiver transport and producer growth, retaining every original predicate and all current source/discovery guards.',strongest_successor_frontier='Construct original marked chain/state/core/clock transports from the delivered cellular words, initialized memory, actual algebraic cycles and certified analytic laws; pursue integral geometric normalization and admissible changed-receiver escapes from exact new obstructions.',all_original_completion_predicates_preserved=True,current_root_qualified_records=cp,new_discovery_handoff=discp,inherited_discovery_complete_consumers=icp,source_consumer_probes=scp,completed_literal_inputs=deepcopy(life['completed_bindings']),successor_campaign=401,successor_opened=False,root_adoption_required=True,root_adjudicated=False,automatic_promotions=0))
hand=save_role('residual-handoff-advisory',dict(schema='Theory400AdvisoryResidualHandoff-v1',root_residual_decision=respin,rows=[dict(record_id=c['id'],**targets[c['id']])for c in C],standalone_pending=[],all_original_parents_pending=True,literal_residual_reuse_not_question_omission=True,root_adjudication_required=True,automatic_promotions=0))
lp=save_role('local-debt-lifecycle-advisory',dict(schema='Theory400AdvisoryLocalDebtLifecycle-v1',previous=S['local_debt_lifecycle'],prior_current_lifecycle=S['local_debt_lifecycle'],current_campaign=400,completed_bindings=deepcopy(life['completed_bindings']),new_exact_local_discharges=[],current_precise_facet_discharges=[],new_completed_scoped_clauses=[dict(record_id=c['id'],completed=c['statement'],remaining=c['remaining_operand'],root_qualified_record=selected(c['ordinal']),whole_binding_completed=False)for c in C],inherited_partial_completed_clauses=ptr(S['local_debt_lifecycle']['path'],'/partial_completed_clauses'),inherited_partial_transitions=ptr(S['local_debt_lifecycle']['path'],'/partial_transitions'),partial_completed_clauses=deepcopy(life['partial_completed_clauses']),partial_transitions=deepcopy(life['partial_transitions']),parent_lifecycle=[dict(commitment_id=q['commitment_id'],status='pending',original_completion_test=q['completion_test'],current_pass=dict(manifest=pp,json_pointer='/parents/'+str(i),full_record_preserved=True))for i,q in enumerate(S['questions'])],all_broad_original_parents_pending=True,preserve_all_historical_contexts=True,operative_exclusions_are_exact_completed_bindings=True,root_adoption_required=True,new_whole_binding_closures=0,automatic_promotions=0))
preserve=save_role('successor-preservation',dict(schema='Theory400AdvisoryCompletePreservation-v1',binding_supplement=bp,parent_passes=pp,successor_portfolio=portp,precise_residual_decisions=respin,source_followups=sfp,original_scope=pin(sp),whole_binding_partition=S['operative_binding_view'],local_debt_lifecycle=lp,completed_binding_canonical_sha256=digest(life['completed_bindings']),inherited_completed_count=96,new_completed_bindings=[],all_historical_contexts=S['complete_inputs']['historical_contexts'],all63_parents_pending=True,all555_facets_preserved=True,all2288_bindings_probed=True,all75_inherited_records_consumed=True,new_current_records=75,successor_tests=75,original46_sources_and27_supplement_prefix_exact=True,new_supplemental_sources=2,inherited_discovery_count=158,inherited_discovery_consumer_pairs=755,current_discovery_questions=len(discoveries),current_discovery_consumer_pairs=sum(len(d['tests'])for d in discoveries),independent_binding_experiment_claims=0,successor_campaign=401,successor_opened=False,automatic_promotions=0))
roles=dict(complete_binding_supplement=bp,residual_decisions=respin,residual_handoff=hand,local_debt_lifecycle=lp,successor_test_portfolio=portp,current_parent_passes=pp,source_followups=sfp,source_action_addenda=sap,successor_preservation=preserve,source_consumer_probes=scp,current_binding_probes=probe_pin,new_discovery_handoff=discp,inherited_discovery_complete_consumers=icp)
save_role('current-role-map',dict(schema='Theory400ContinuityCurrentRoleMap-v1',root_selected=cp,current_roles=roles,mathematical_adjudication=math,primary_mathematical_adjudication=pin(D+'root/mathematical-adjudication-v1.md'),operative_reviews=reviews,runtime=runtime,discovery_universe_audit=da,source_boundary_review=pin(OUT/'source_boundaries_v1.py'),automatic_promotions=0))
if args.apply:
 for name,b in planned.items():assert not(OUT/name).exists()or(OUT/name).read_bytes()==b,('Append-only output differs',name)
 for name,b in planned.items():
  if not(OUT/name).exists():(OUT/name).write_bytes(b)
print(('APPLIED'if args.apply else'PREVIEW'),len(planned),'artifacts;',len(discoveries),'discovery groups;',sum(len(d['tests'])for d in discoveries),'pairs; independent structural validation and seal remain.')
