from pathlib import Path
import json,hashlib,sys
P=Path(__file__).parent; ROOT=Path.cwd()
sys.path.insert(0,str(P));from family_specs_v1 import FAMILIES
FAMILIES['adder']['files'].append('adder-public-cli-validation-v1.json')
def pin(p):
 p=Path(p).resolve();b=p.read_bytes();return {'path':p.relative_to(ROOT).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def save(name,z):
 p=P/name;assert not p.exists(),p;p.write_text(json.dumps(z,indent=2,ensure_ascii=False)+'\n');return pin(p)
def ref(p,j):return {'manifest':pin(p),'json_pointer':j,'full_record_preserved':True}
opening_path=Path('campaign-code/theory412/opening-continuity/integral-history-portfolio-v1.json');opening=json.loads(opening_path.read_text());ci=opening['complete_inputs'];tests=json.loads(Path(ci['successor_test_portfolio']['path']).read_text())['tests'];ordinals=opening['ordinal_list'];proof=pin(P/'derivations-v1.md');root_record_path=Path('campaign-code/theory412/root/marking/proposed-records-v1.json')
records=[];passes=[];roles=[];nexts=[]
for n in ordinals:
 t=tests[n-1];fs=[v for v in FAMILIES.values()if n in v['ordinals']];assert fs
 evidence={str((P/f).resolve()):pin(P/f)for v in fs for f in v['files']}
 peers=[]
 if any(v['id']=='quotient'for v in fs):peers=[ref(root_record_path,'/records/'+str(i))for i in [0,1,2]]
 st=' '.join(v['statement']for v in fs)
 if peers:st+=' The new root fixed-fiber dual kernel and odd 3-torsion graph, norm/branch principal catalog and original-a all-order character construction are consumed as completed peer inputs; no duplicate execution credit.'
 guards=t.get('current_qualified_guards',[])+[v['guards']for v in fs]+['All44 current receiver qualifications remain. Historical missing-input prose is superseded only by the exact completed412 producer clause; original predicates and uncompleted interfaces remain.','Written proofs and exact computational checks are advisory; native composition, automatic promotion and formal-kernel proof remain absent.']
 r={'id':f't412-integral-history-{n:02d}','ordinal':n,'test_ordinals':[n],'lane':'integral-history','record_kind':'scoped-result','title':'; '.join(v['title']for v in fs),'actual_receiver':t['actual_receiver'],'statement':st,'construction':st,'family_ids':[v['id']for v in fs],'evidence':list(evidence.values()),'proof':proof,'peer_completed_inputs':peers,'authority_class':'written-proof-and-exact-computation-advisory','authority':'written-proof-and-exact-computation-advisory','guards':guards,'remaining_operand':' '.join(v['remaining']for v in fs),'next_exact_test':' '.join(v['next_probe']for v in fs),'cheapest_falsifier':t.get('cheapest_falsifier'),'reopening_conditions':[v['next_probe']for v in fs],'parents':t.get('missing_registered_producer',{}).get('registered_commitment_ids',[]),'source_action_ordinals':t.get('source_action_ordinals',[]),'source_action':[s for v in fs for s in v['sources']],'opening_test_ref':ref(ci['successor_test_portfolio']['path'],f'/tests/{n-1}'),'current_qualifications':ci['mandatory_current_receiver_qualifications'],'full_parent_closed':False,'native_ports':0,'native_composable':False,'semantic_executable':False,'root_adjudicated':False,'root_adoption_required':True,'automatic_promotions':0,'independent_review_required':True}
 records.append(r)
 passes.append({'ordinal':n,'record_id':r['id'],'status':'SUBSTANTIVE-SCOPED-PASS','changed_attempt_families':r['family_ids'],'receiver':r['actual_receiver'],'changed_result':st,'remaining_operand':r['remaining_operand'],'next_exact_test':r['next_exact_test'],'evidence':r['evidence'],'original_test':r['opening_test_ref'],'no_whole_parent_closure':True,'independent_execution_credit':'Counted once per mathematical family, not once per attached test.'})
 roles.append({'ordinal':n,'record_id':r['id'],'json_pointer':f'/records/{len(records)-1}','publication_role':'scoped-result','root_adoption_required':True})
 nexts.append({'ordinal':n,'consumes_record_id':r['id'],'actual_receiver':r['actual_receiver'],'next_exact_test':r['next_exact_test'],'remaining_operand':r['remaining_operand'],'guards':r['guards'],'original_test':r['opening_test_ref'],'all_original_predicates_and_consumer_views_preserved':True,'automatic_promotions':0})
recordpin=save('proposed-records-v1.json',{'schema':'Theory412IntegralHistoryProposedRecords-v1','records':records,'automatic_promotions':0})
save('per-test-passes-v1.json',{'schema':'Theory412IntegralHistoryPerTestPasses-v1','rows':passes,'automatic_promotions':0})
save('record-role-map-v1.json',{'schema':'Theory412IntegralHistoryRecordRoleMap-v1','records':recordpin,'rows':roles,'one_record_per_assigned_ordinal':True,'automatic_promotions':0})
save('successor-tests-v1.json',{'schema':'Theory412IntegralHistorySuccessorTests-v1','tests':nexts,'all_33_tests_preserved':True,'automatic_promotions':0})
fams=[]
for k,v in FAMILIES.items():
 a=dict(v);a['evidence']=[pin(P/f)for f in v['files']];a.pop('files');fams.append(a)
save('mathematical-families-v1.json',{'schema':'Theory412IntegralHistoryFamilies-v1','families':fams,'provisional_grouping_not_ontology':True,'automatic_promotions':0})
units=sum(v['estimated_substantive_units']for v in FAMILIES.values());paper=sum(v['estimated_paper_implementation_units']for v in FAMILIES.values());assert paper/units>=.35
save('effort-v1.json',{'schema':'Theory412IntegralHistoryEffort-v1','estimate_not_clock_measurement':True,'unit':'relative substantive research and implementation effort','total_substantive_units':units,'paper_to_execution_units':paper,'paper_to_execution_fraction':paper/units,'families':[{'id':v['id'],'substantive_units':v['estimated_substantive_units'],'paper_to_execution_units':v['estimated_paper_implementation_units'],'source_ids':v['sources'],'evidence':[pin(P/f)for f in v['files']]}for v in FAMILIES.values()],'excluded':['Source reading and pinning','Serialization and packaging','Inherited necessary-input replay','Repeated literal/source/discovery consumer associations','Peer execution already credited in another lane'],'conservative_attribution':'Memory counts only the new block-elimination receiver implementation, not a source theorem for unbounded semigroups. Building counts the isometric-incidence adapter, not polynomial-lattice Shapiro applicability. AS3 is independent new mathematics with zero source credit.','automatic_promotions':0})
questions=[];followups=[]
for k,v in FAMILIES.items():
 questions.append({'id':'t412-integral-'+k+'-next','question':v['next_probe'],'discovery_type':'changed-receiver-successor-question','consumer_test_ordinals':v['ordinals'],'new_result':v['statement'],'remaining':v['remaining'],'guards':v['guards'],'evidence':[pin(P/f)for f in v['files']],'cheapest_falsifier':'Failure of the original typed map, integral identity, domain or literal receiver guard specified in the associated evidence.','status':'pending-exact-next-probe','automatic_promotions':0})
 for s in v['sources']:followups.append({'source_id':s,'consumer_test_ordinals':v['ordinals'],'family_id':k,'next_exact_probe':v['next_probe'],'source_hypotheses_and_receiver_guards':v['guards'],'paper_theorem_not_automatically_transferred':True,'automatic_promotions':0})
save('new-question-proposals-v1.json',{'schema':'Theory412IntegralHistoryNewQuestionProposals-v1','questions':questions,'all_persistent_if_root_accepted':True,'automatic_promotions':0})
save('new-source-followups-v1.json',{'schema':'Theory412IntegralHistoryNewSourceFollowups-v1','rows':followups,'automatic_promotions':0})
print(json.dumps({'records':recordpin,'proof':proof,'count':len(records),'effort_fraction':paper/units}))
