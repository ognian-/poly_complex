from pathlib import Path
import json,gzip,hashlib,datetime
D=Path(__file__).parent
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(p):
 p=Path(p);return json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz'else p.read_bytes())
def save(name,z):
 p=D/name;b=(json.dumps(z,indent=2,sort_keys=True)+'\n').encode();p.write_bytes(gzip.compress(b,mtime=0)if p.suffix=='.gz'else b)
def ref(p,j):return dict(manifest=pin(p),json_pointer=j,full_record_preserved=True)
V=read('campaign-code/theory429/opening-engineering/projection-v1/analytic-view-v1.json');ords=V['ordinals']
from record_specs_v1 import F,test_families,FC
assert set(test_families)==set(ords)
records=[]
for key,(result,code,receiver,statement,residual,nexttest)in F.items():
 records.append(dict(id='t429-analytic-'+key,mathematical_family=key,actual_receiver=receiver,statement=statement,changed_receiver_local_result=statement,authority_class='advisory-written-receiver-proof-and-exact-or-certified-computation',authority=dict(root_adjudicated=False,written_derivation=True,exact_or_interval_computation=True,Lean=False,native_composable=False),evidence=[pin(D/('bits-public-original-output-v2.json'if key=='bits'else result)),pin(D/'current-donor-consumption-v1.json'),pin(D/'math-controls-output-v1.json')]+([pin(D/'euler-map-guard-output-v1.json')]if key=='period'else[])+([pin(D/'trace-power-output-v1.json')]if key=='entropy'else[]),derivation=pin(D/'derivations-v1.md'),code=pin(D/code),guard=residual,remaining_operand=residual,next_exact_test=nexttest,consumed_test_ordinals=[o for o,ks in test_families.items()if key in ks],source_execution_boundary='Separately callable checker'if key not in ['physical']else'Written proof with exact/certified executed research program',full_parent_closed=False,automatic_promotions=0,native_composable=False,root_adjudicated=False))
save('proposed-records-v1.json',dict(schema='Theory429AnalyticDistinctMathematicalRecords-v1',records=records,record_count=len(records),original_test_count=25,root_adjudication_required=True,automatic_promotions=0))
rp=D/'proposed-records-v1.json';ix={r['mathematical_family']:i for i,r in enumerate(records)}
tests=[]
for t in V['tests']:
 o=t['ordinal'];ks=test_families[o]
 tests.append(dict(ordinal=o,id=t['id'],exact_inherited_test=t['exact_current_occurrence'],original_test_source=t['exact_historical_test'],actual_receiver=t['actual_receiver'],current_analytic_receiver_qualification='Each named family retains its own exact receiver; joined donors do not claim to execute the original compound predicate.',substantive_current_pass=[ref(rp,'/records/'+str(ix[k]))for k in ks],changed_result=' '.join(F[k][3]for k in ks),remaining_operand=' '.join(F[k][4]for k in ks),next_exact_test=' '.join(F[k][5]for k in ks),full_original_test_and_completion_preserved=True,original_compound_predicate_executed=False,completion_status='partial; original compound question remains pending',full_parent_closed=False,automatic_promotions=0))
save('per-test-results-v1.json',dict(schema='Theory429AnalyticAll25TestHandoff-v1',tests=tests,automatic_promotions=0))
# Every interface family below is a new changed-donor comparison, not a claim to
# have executed all of its inherited original completion predicates.
oldfamilies=read('campaign-code/theory425/review-continuity-semantic/full-facet-interface-families-v1.json')['families'];oldf={r['id']:(i,r)for i,r in enumerate(oldfamilies)}
overlay=read('campaign-code/theory425/review-continuity-semantic/all2272-literal-applicability-overlay-v3.json')['rows'];bybinding={r['historical_binding_index']:r for r in overlay}
byidentity={(r['commitment_id'],r['facet_id']):r for r in overlay}
currentbindings=read('campaign-code/theory428/publication-engineering/assembled-v4/complete-binding-supplement.json.gz')['rows']
for r in V['literal_obligations']:
 old=byidentity[(r['commitment_id'],r['facet_id'])];r['binding_index']=old['historical_binding_index']
 current=currentbindings[r['current_array_index']];assert (current['commitment_id'],current['facet_id'])==(r['commitment_id'],r['facet_id'])
 assert current['binding_index']==r['binding_index']

frows=[]
for fam in sorted(set(bybinding[r['binding_index']]['interface_family']for r in V['literal_obligations'])):
 ks,comparison=FC[fam];i,old=oldf[fam]
 frows.append(dict(id=fam,actual_changed_producer_comparison=comparison,new_producers=[ref(rp,'/records/'+str(ix[k]))for k in ks],historical_exact_missing_source_hypothesis=old['exact_missing_source_hypothesis'],historical_next_receiver_test=old['next_receiver_test'],current_next_tests=[F[k][5]for k in ks],old_interface_preserved=ref('campaign-code/theory425/review-continuity-semantic/full-facet-interface-families-v1.json','/families/'+str(i)),current_429_donor_comparison=pin(D/'current-donor-consumption-v1.json'),completion_qualification='All428 completed operands and current qualifications plus429 changed-donor consumption and results take precedence; original question/completion is preserved. This is one substantive family comparison shared across its literal consumers, not independent execution per row.',original_completion_predicates_executed=False,full_parent_closed=False,automatic_promotions=0))
save('interface-family-probes-v1.json',dict(schema='Theory429AnalyticSpecificInterfaceInvestigations-v1',families=frows,independent_mathematical_families=8,automatic_promotions=0));fi={r['id']:i for i,r in enumerate(frows)}
lrows=[]
for row in V['literal_obligations']:
 old=bybinding[row['binding_index']];fam=old['interface_family']
 lrows.append(dict(commitment_id=row['commitment_id'],facet_id=row['facet_id'],binding_index=row['binding_index'],execution_owner=row['execution_owner'],exact_original_question=old['exact_original_question'],exact_original_completion_test=old['exact_original_completion_test'],exact_original_question_reference=row['exact_original_question'],exact_original_completion_reference=row['exact_original_completion'],current_binding=row['current_binding'],current_routing=row['current_routing'],changed_producer_applicability=ref(D/'interface-family-probes-v1.json','/families/'+str(fi[fam])),registered_missing_producer_obligation=row['facet_id'],all_variants_and_completed_operands_preserved=V['completed_scoped_operands'],classification='specific-changed-donor-hypothesis-investigation',original_full_predicate_executed=False,original_full_predicate_closed=False,full_parent_closed=False,independent_execution_credit=0,source_execution_credit=0,automatic_promotions=0))
save('literal-results-v1.json.gz',dict(schema='Theory429AnalyticLiteralApplicability-v1',rows=lrows,owned_bindings=sum(r['execution_owner']=='analytic'for r in lrows),shared_peer_bindings=sum(r['execution_owner']!='analytic'for r in lrows),original_question_completion_preserved=True,all_original_predicates_executed=False,automatic_promotions=0))
save('coverage-v1.json',dict(schema='Theory429AnalyticCoverage-v1',ordinals=ords,test_count=25,literal_bindings=len(lrows),owned_bindings=sum(r['execution_owner']=='analytic'for r in lrows),interface_families=len(frows),distinct_math_families=8,complete_inputs=V['current_complete_inputs'],original_predicate_execution_count=0,completed_scoped_operands=V['completed_scoped_operands'],automatic_promotions=0))
# Preserve every original discovery/source consumer by exact previous occurrence;
# each is joined to the new tested donor at the same consumer ordinal.
drows=[]
for row in V['current_discovery_consumers']:
 o=row['consumer_test_ordinal'];drows.append(dict(question_id=row['discovery_id'],consumer_test_ordinal=o,exact_inherited_question=row['exact_question'],exact_previous_consumer=row['current'],actual_current_consumer_pass=ref(D/'per-test-results-v1.json','/tests/'+str(ords.index(o))),original_interface_or_predicate_completed=False,independent_execution_credit=0,question_closed=False,automatic_promotions=0))
save('discovery-consumer-results-v1.json.gz',dict(schema='Theory429AnalyticDiscoveryConsumers-v1',rows=drows,all_inherited_questions_preserved=True,automatic_promotions=0))
srows=[]
for row in V['current_source_consumers']:
 o=row['consumer_test_ordinal'];srows.append(dict(source_id=row['source_id'],source_kind=row['source_kind'],consumer_test_ordinal=o,exact_source_consumer=row['current'],exact_source=row['exact_source'],actual_current_consumer_pass=ref(D/'per-test-results-v1.json','/tests/'+str(ords.index(o))),source_hypotheses_must_be_checked=True,original_source_action_executed=False,independent_execution_credit=0,source_execution_credit=0,full_parent_closed=False,automatic_promotions=0))
save('source-consumer-results-v1.json.gz',dict(schema='Theory429AnalyticSourceConsumers-v1',rows=srows,original_source_claims_preserved=True,automatic_promotions=0))
dr=[]
for r in V['current_discussion_consumers']:
 o=r['consumer_test_ordinal'];dr.append(dict(**r,actual_current_consumer_pass=ref(D/'per-test-results-v1.json','/tests/'+str(ords.index(o))),comparison='The current geometric lane supplies explicit512 degree-one moving planes and six old primitive classes with mandatory -8h^2 correction, plus a joint closure36 whose old-span intersection6 gives66 and germwise constants40/curved42. The analytic lane improves actual beta-period derivative error to16^-n and excludes only the genus6-to5 direct morphism direction, leaving correspondences/common covers. Root supplies rank24 actual C49 envelope and the chosen original Q8-compatible carrier CM/non-CM H1 obstruction with its mandatory Riemann-sign convention. Original24/Pham/full98 marking, CM-i equations and actual Euler-geometric comparison remain. Completed422rank2 effectivity is preserved.',question_closed=False,automatic_promotions=0))
save('discussion-consumer-results-v1.json',dict(schema='Theory429AnalyticDiscussionConsumers-v1',rows=dr,automatic_promotions=0))
new=[]
for k in F:new.append(dict(id='t429-analytic-'+k+'-remaining-interface',question=F[k][5],tests=[o for o,ks in test_families.items()if k in ks],producer=ref(rp,'/records/'+str(ix[k])),original_parent_retained=True,question_closed=False,automatic_promotions=0))
save('new-discovery-questions-v1.json',dict(schema='Theory429AnalyticNewQuestions-v1',questions=new,automatic_promotions=0))
print('PASS records',len(records),'tests',len(tests),'literals',len(lrows),'families',len(frows),'discovery consumers',len(drows),'source consumers',len(srows))
