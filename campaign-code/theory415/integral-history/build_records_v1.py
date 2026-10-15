from pathlib import Path
import json,hashlib,os,sys
D=Path(__file__).parent;sys.path.insert(0,str(D));from family_specs_v1 import FAMILIES
ROOT=Path.cwd()
def pin(p):
 p=Path(p).resolve();b=p.read_bytes();return {'path':os.path.relpath(p,ROOT),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def ref(p,j):return {'manifest':pin(p),'json_pointer':j,'full_record_preserved':True}
def save(name,x):
 p=D/name;p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
opening=Path('campaign-code/theory415/root/opening/integral-history-portfolio-v1.json');op=json.loads(opening.read_text());testpath=Path('campaign-code/theory414/root/successor-test-portfolio-v1.json');tests=json.loads(testpath.read_text())['tests'];rows=[]
for n in op['ordinal_list']:
 fs=[f for f in FAMILIES.values()if n in f['ordinals']];assert fs
 t=tests[n-1];ev=[]
 for f in fs:
  for name in f['files']:
   p=pin(D/name)
   if p not in ev:ev.append(p)
 rows.append({'id':'t415-integral-history-%02d'%n,'ordinal':n,'lane':'integral-history','record_kind':'scoped-result','actual_receiver':t['actual_receiver'],'statement':' '.join(f['statement']for f in fs),'construction':' '.join(f['statement']for f in fs),'family_ids':[f['id']for f in fs],'guards':[f['guards']for f in fs],'remaining_operand':' '.join(f['remaining']for f in fs),'next_exact_test':' '.join(f['next_probe']for f in fs),'evidence':ev,'proof':pin(D/'derivations-v1.md'),'authority_class':'written-receiver-local-proof-and-exact-computation','authority':['written-receiver-local-proof','exact-computation']+(['separately-callable-bounded-checker']if any(f['id']in['multiply','gem']for f in fs)else[]),'source_ids':sorted({s for f in fs for s in f['sources']}),'parent_commitment_ids':t['missing_registered_producer']['registered_commitment_ids'],'full_current_test':ref(testpath,f'/tests/{n-1}'),'completed_inputs':op['complete_inputs']['current_root_qualified_records'],'current_qualifications':op['complete_inputs']['mandatory_current_receiver_qualifications'],'predecessor_producer_precedence':op['complete_inputs']['predecessor_extra_current_producer_precedence'],'full_parent_closed':False,'full_original_predicate_closed':False,'native_ports':0,'native_composable':False,'semantic_executable':False,'root_adjudicated':False,'automatic_promotions':0,'root_adoption_required':True})
save('proposed-records-v1.json',{'schema':'Theory415IntegralHistoryProposedRecords-v1','records':rows,'automatic_promotions':0})
save('mathematical-families-v1.json',{'families':list(FAMILIES.values()),'automatic_promotions':0})
save('effort-v1.json',{'schema':'Theory415IntegralHistoryEffort-v1','units':'Estimated substantive agent-work units, reconciled after execution; not wallclock measurement.','planned_substantive_units':120,'planned_protected_source_implementation_units':55,'actual_estimated_substantive_units':sum(f['estimated_substantive_units']for f in FAMILIES.values()),'actual_estimated_paper_implementation_units':sum(f['estimated_paper_implementation_units']for f in FAMILIES.values()),'source_implementation_fraction':sum(f['estimated_paper_implementation_units']for f in FAMILIES.values())/sum(f['estimated_substantive_units']for f in FAMILIES.values()),'families':{k:{'substantive':f['estimated_substantive_units'],'implementation':f['estimated_paper_implementation_units']}for k,f in FAMILIES.items()},'excluded':['administration','reading-only','unchanged replay','repeatedconsumer propagation','peerexecution','sourcecard retrieval'],'allocation_explanation':'Planned120 substantive units with55 protected implementation; reconciled totals are computed from actual family estimates below. Pending signed execution is implementation work with zero theorem/completion credit. All counts are estimates of actual construction/verification, exclude reading, peer execution and repeated propagation. Inherited mechanisms on changed actual receivers receive implementation credit but no new-source-discovery credit.','automatic_promotions':0})
save('successor-tests-v1.json',{'schema':'Theory415IntegralHistorySuccessorTests-v1','tests':[{'ordinal':r['ordinal'],'actual_receiver':r['actual_receiver'],'completed_new_input':r['statement'],'remaining_operand':r['remaining_operand'],'next_exact_test':r['next_exact_test'],'full_original_predicate_closed':False,'automatic_promotions':0}for r in rows]})
print('PASS33records',len(rows))
