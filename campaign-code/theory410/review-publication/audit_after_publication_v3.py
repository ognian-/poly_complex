"""Read-only final publication audit; writes only this review directory."""
import json,gzip,hashlib,sys,importlib.util
from pathlib import Path
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'))
from reviewed_frontier_qualified import QualifiedReviewedFrontier,canonical

def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
checks=[]
def need(ok,label):
 checks.append(dict(check=label,passed=bool(ok)))
 if not ok:raise ValueError(label)
def main():
 selection=read('campaign-code/theory410/review-publication/selected-records-review-v1.json')['selection'];need(pin(selection['path'])==selection,'Frozen89 selection unchanged');rs=read(selection['path'])['records']
 pubpath='theory410-scoped-math-publication-v1.json';pub=read(pubpath);published='atlas-deltas/theory410/reviewed-records-v1.json';need(read(published)['records']==rs and pub['records']==pin(published),'All89 published rows equal reviewed selection')
 need(pub['new_native_rules']==pub['new_native_interfaces']==0 and pub['native_composition_admission']is None,'No native composition additions')
 regpath='atlas-deltas/theory410/checked-source-services-v1.json';reg=read(regpath);old=read('atlas-deltas/theory409/checked-source-services-v1.json');proposal=read('campaign-code/theory410/review-runtime/candidate-service-contract-proposals-v1.json')['services'];contract=read('campaign-code/theory410/root/publication-contract-v1.json');decisionref=contract['root_publication_decisions'];need(pin(decisionref['path'])==decisionref,'Exact root publication decision pin');decisions=read(decisionref['path']);authorities=decisions['checked_service_authorities']
 need(reg['services'][:241]==old['services']and len(old['services'])==241,'All241 prior service objects preserved without replay');need(reg['services'][241:]==[dict(s,authority=authorities[s['id']])for s in proposal]and len(reg['services'])==244,'Exactly3 reviewed services plus root authority')
 need(reg['receiver_qualifications']==old['receiver_qualifications']and reg['required_qualification_service_ids']==old['required_qualification_service_ids'],'Existing service receiver qualifications unchanged')
 need(pub['new_checked_services']==3 and pub['total_checked_services']==244,'Publication service counts244/3')
 cfgpath='theory410-search-current-v3.json';manualpath='theory410-search-manual-v3.md';cfg=read(cfgpath)
 need((R/'search-current.json').read_bytes()==(R/cfgpath).read_bytes()and(R/'search-manual.md').read_bytes()==(R/manualpath).read_bytes(),'Current aliases equal frozen410 snapshots')
 need(cfg['checked_source_services']['manifest']==pin(regpath)and cfg['checked_source_services']['services']==244 and cfg['checked_source_services']['native_ports']==0,'Current service admission pins/count')
 spec=cfg['reviewed_frontier'];qref=spec['current_receiver_qualifications'];need(pin(qref['path'])==qref,'Exact current qualification manifest');qs=read(qref['path'])['qualifications'];byq={q['record_id']:q for q in qs};priorq=read('campaign-code/theory409/root/reviewed-record-receiver-qualifications-v1.json')['qualifications'];prior={q['record_id']:q for q in priorq}
 need(len(qs)==len(byq)==38 and set(spec['required_qualification_record_ids'])==set(byq),'All38 current qualified IDs mandatory and unique')
 added=set(byq)-set(prior);changed={i for i in prior if byq[i]!=prior[i]};unchanged=set(prior)-changed
 need(len(added)==12 and len(changed)==6 and len(unchanged)==20,'12 additions6 amendments20 preserved current qualifications')
 from importlib.util import spec_from_file_location,module_from_spec
 sp=spec_from_file_location('serializer4',R/'campaign-code/theory410/publication-engineering/assemble_authorized_inputs_v4.py');serializer=module_from_spec(sp);sp.loader.exec_module(serializer)
 for i in changed:need(serializer.validate_cumulative_qualification(prior[i],byq[i]),'Exact prior object/math preservation '+i)
 for q in qs:need(q.get('root_adjudicated')is True and q.get('adjudicated_by')=='root'and q['automatic_promotions']==0 and q['native_execution']is False,'Qualification authority '+q['record_id'])
 owner=QualifiedReviewedFrontier(cfg)
 try:
  raw={r['id']:r for r in owner._records};viewrows=[]
  for ident,q in byq.items():
   original=raw[ident];view=owner.current_view(original)
   need(hashlib.sha256(canonical(original)).hexdigest()==q['historical_record_sha256'],'Qualification binds unchanged historical row '+ident)
   need(view['remaining_operand']==q.get('current_remaining_operand',q.get('retained_residual',original.get('remaining_operand'))),'Current residual precedence '+ident)
   need(view.get('next_exact_test')==q.get('current_next_exact_test',original.get('next_exact_test')),'Current next-test precedence '+ident)
   if ident in added|changed:
    need(view['historical_next_exact_test']==original.get('next_exact_test')and view['historical_remaining_operand']==original.get('remaining_operand'),'Original residual/next test preserved '+ident)
    for key in ['status','record_kind','original_completion_tests_pending','full_parent_closed','native_ports','semantic_executable','automatic_promotions']:need(view.get(key)==original.get(key),'No inferred authority/completion '+ident+' '+key)
   viewrows.append(dict(record_id=ident,current_remaining_operand=view.get('remaining_operand'),current_next_exact_test=view.get('next_exact_test'),historical_record_sha256=q['historical_record_sha256']))
  runtime=owner.query('t410-discussion-source-execution-and-retrieval',1);need(runtime['matches'][0]['id']=='t410-discussion-source-execution-and-retrieval'and runtime['native_checker_calls']==0,'Actual current exact-address retrieval');owner.verify()
 finally:owner.close()
 template=(R/'campaign-code/theory410/root/manual-input-v1.md').read_text()
 for k,v in dict(total=pub['cumulative_reviewed_records'],scoped=pub['cumulative_scoped'],pending=pub['cumulative_pending'],new_records=89,new_services=3,services=244).items():template=template.replace('{'+k+'}',str(v))
 need((R/'theory410-search-manual-v1.md').read_text()==template,'Original published manual equals root template')
 sys.path.insert(0,str(R/'campaign-code/theory410/publication-engineering'))
 from current_documentation_v1 import repaired_manual,final_manual,final_configuration,final_successor,compatible_native_admission,ORIGINAL_NATIVE,CURRENT_NATIVE
 proposal=read('campaign-code/theory410/review-publication/search-repair/snapshot-proposal-v2.json')
 for ref in proposal['current'].values():need(pin(ref['path'])==ref,'Exact adopted repair snapshot '+ref['path'])
 need((R/manualpath).read_text()==final_manual(repaired_manual(template)),'Current manual equals narrow reviewed repair')
 need(cfg==final_configuration(read('theory410-search-current-v2.json'),proposal['intermediate']['configuration'],pin(CURRENT_NATIVE)),'Only reviewed current dependency repair applied')
 need(read('planning/after-theory410/scope-v3.json')==final_successor(read('planning/after-theory410/scope-v2.json'),proposal['intermediate']['successor'],pin(cfgpath),pin(manualpath)),'Successor questions and all non-documentary fields preserved')
 need(read(CURRENT_NATIVE)==compatible_native_admission(read(ORIGINAL_NATIVE),pin(ORIGINAL_NATIVE),pin('apoly/reviewed_frontier_qualified.py')),'Only one inherited reader dependency changed')
 for ref in read(CURRENT_NATIVE)['dependencies']+read(CURRENT_NATIVE)['evidence']:need(pin(ref['path'])==ref,'Current native dependency or evidence '+ref['path'])
 result=dict(schema='Theory410IndependentAfterPublicationReview-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,checks=checks,publication=pin(pubpath),selection=selection,published_records=pin(published),configuration=pin(cfgpath),manual=pin(manualpath),qualification_manifest=qref,qualification_count=38,new_qualified_ids=sorted(added),amended_qualified_ids=sorted(changed),unchanged_qualified_ids=sorted(unchanged),qualified_projection_rows=viewrows,inherited_services=241,new_services=3,total_services=244,new_native_ports=0,whole_bindings_closed=0,whole_parents_closed=0,backend=pin('apoly/reviewed_frontier_qualified.py'),remaining='Public dispatcher service probes and complete official continuity closure remain separate receipts.')
 (D/'after-publication-review-v3.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS final publication/current qualification structure',len(checks),'checks')
if __name__=='__main__':main()
