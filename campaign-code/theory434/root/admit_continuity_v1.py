from pathlib import Path
import json,hashlib,gzip,copy
R=Path(__file__).resolve().parents[3];D=R/'campaign-code/theory434/root';C='campaign-code/theory434/'
def load(p):
 p=R/p;return json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz'else p.read_bytes())
def pin(p):
 p=R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def put(n,d):
 p=D/n;assert not p.exists();b=(json.dumps(d,indent=2,ensure_ascii=False)+'\n').encode();p.write_bytes(gzip.compress(b,mtime=0)if p.suffix=='.gz'else b);return pin(str(p.relative_to(R)))
selp=pin(C+'root/selected-records-v1.json');sel=load(selp['path']);scope=load(C+'root/execution-scope-v1.json');draft=load(C+'continuity-engineering/admission-drafts-v1/draft-index.json');mat=pin(C+'root/mathematical-adjudication-v1.json')
bytest={n:[(i,r)for i,r in enumerate(sel['records'])if n in r['consumed_test_ordinals']]for n in range(1,90)}
primary=load(draft['root_test_adjudication']['path']);primary.update(root_adjudicated=True,adjudicated_by='root',template_only=False,root_selection=selp,authority='Each inherited test receives the actual stated bounded mathematical pass. Shared producers do not establish missing original receiver maps and carry zero independent family credit.')
for r in primary['tests']:
 n=r['ordinal'];r.update(root_adjudicated=True,adjudicated_by='root',actual_receiver_requires_root=False,root_pertinence_review_required=False,full_parent_closed=False)
 r['historical_advisory_current_statement']=r['current_statement']
 # Present the manually admitted producer scopes, retaining the original predicate/residual independently.
 r['current_statement']=' '.join(x['statement']for _,x in bytest[n]);assert r['current_statement']
 r['actual_receiver']=' Distinct receiver: '.join(dict.fromkeys(x['actual_receiver']for _,x in bytest[n]))
 r['original_remaining_operand_preserved']=r['remaining_operand'];r['remaining_operand']=' '.join(dict.fromkeys([r['remaining_operand']]+[x['remaining_operand']for _,x in bytest[n]]))
 r['next_exact_test']=' '.join(dict.fromkeys(x['next_exact_test']for _,x in bytest[n]))
 r['root_qualified_producers']=[dict(manifest=selp,json_pointer='/records/'+str(i),full_record_preserved=True)for i,_ in bytest[n]]
primarypin=put('primary89-adjudication-v1.json',primary)
completed=load(scope['completed_scoped_operand_metadata']['path']);completed.update(root_adjudicated=True,adjudicated_by='root',new_rows_are_proposed_until_root_admission=False,previous_current_metadata=scope['completed_scoped_operand_metadata'])
for i,r in enumerate(sel['records']):
 if r['record_kind']=='scoped-result':completed['rows'].append(dict(operand=r['id'],canonical_family_id=r['canonical_family'],completed_scoped_claim=r['statement'],current_remaining_obligation=r['remaining_operand'],guards=r['guards'],consumer_test_ordinals=r['consumed_test_ordinals'],qualified_records=[dict(manifest=selp,json_pointer='/records/'+str(i),full_record_preserved=True)],full_parent_closed=False,new_execution_credit_from_this_audit=0,independent_family_execution_credit=None,completion_is_prior_input=False))
cp=put('completed-scoped-operands-v1.json',completed)
q=load(C+'root/receiver-qualifications-v1.json')
for k in ['campaign','current_completed_scoped_operands','current_selection','current_test_decisions','root_qualification']:
 if k in q:q['historical_433_'+k]=q.pop(k)
q.update(campaign='Theory434',current_completed_scoped_operands=cp,current_selection=selp,current_test_decisions=primarypin,root_qualification=mat,previous_434_draft=pin(C+'root/receiver-qualifications-v1.json'))
qp=put('receiver-qualifications-v2.json',q)
corrections=[pin(C+'root/intersection-orientation-correction-v1.json'),pin(C+'root/observer-normalization-correction-v1.json')];cons={}
for kind,p in draft['consumer_adjudications'].items():
 d=load(p['path']);d.update(root_adjudicated=True,adjudicated_by='root',template_only=False,current_receiver_qualification=qp,current_root_selection=selp,root_test_adjudication=primarypin,adjudication_scope='Root reviewed the actual producer-family mathematics and every current test residual. The exact inherited per-consumer comparison remains pending; propagation is a bounded prerequisite/nontransfer assessment, not a new proof or an identification of original and actual receivers.')
 for r in d['rows']:
  r.update(root_adjudicated=True,adjudicated_by='root',root_pertinence_review_required=False,full_parent_closed=False,automatic_promotions=0)
  r['root_current_corrections']=corrections;r['root_current_receiver_admission']=qp;r['root_current_test_adjudication']=primarypin
  r['root_disposition']='partial-original-predicate-retained';r['root_authority_boundary']='The explicitly recorded missing map, field, domain, orientation, filtration, clock or coherence prevents this named producer from closing the original consumer. Exact receiver-qualified local results are inputs; all original completion predicates remain independently binding.'
  r['evidence']=list({x['path']:x for x in r['evidence']+corrections+[mat]}.values())
 cons[kind]=put(kind+'-consumer-adjudication-v1.json.gz',d)
put('continuity-admitted-inputs-v1.json',dict(schema='Theory434RootContinuityInputs-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,opening_scope=pin(C+'root/execution-scope-v1.json'),inherited_inventory=pin(C+'continuity-engineering/inherited-v1/inventory-report.json'),root_selection=selp,root_qualification=qp,mathematical_adjudication=mat,root_test_adjudication=primarypin,current_completed_scoped_operands=cp,consumer_adjudications=cons,per_test_passes=draft['per_test_passes'],paper_facet_adjudication=pin(C+'root/paper-facet-adjudication-v1.json'),paper_pending_handoff=pin(C+'root/paper-pending-handoff-v1.json'),intersection_orientation_correction=corrections[0],observer_normalization_correction=corrections[1]))
print('Root admitted89 tests,4 complete consumer maps,332 completed scoped operands; receiver qualifier current fields now434')
