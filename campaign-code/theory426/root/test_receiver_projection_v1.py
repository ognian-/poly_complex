"""Explicit receiver projection and permanent drift refusal on contained fixtures."""
from pathlib import Path
import json,hashlib,tempfile,importlib.util,copy
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('view426',ROOT/'apoly/reviewed_frontier_qualified_426.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
checks=[]
with tempfile.TemporaryDirectory(prefix='t426-view-')as td:
 R=Path(td)
 def save(name,x):
  p=R/name;p.write_text(json.dumps(x,sort_keys=True)+'\n');b=p.read_bytes();return dict(path=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
 rows=[dict(id='test-'+str(i),parents=['parent'],statement='historical statement',guards=['historical guard'],actual_receiver='historical actual',original_receiver='historical original',automatic_promotions=0,semantic_executable=False,full_parent_closed=False,native_ports=0,evidence=[])for i in range(3)]
 rp=save('records.json',dict(schema='ReviewedFrontierRecords-v1',records=rows))
 ap=save('admission.json',dict(schema='ReviewedFrontierAdmission-v1',adjudicated_by='root',automatic_promotions=0,status='ADMITTED-SCOPED-WITH-GUARDS',decisions=[dict(id=r['id'],record_sha256=hashlib.sha256(m.canonical(r)).hexdigest())for r in rows]))
 mp=save('manifest.json',dict(schema='ReviewedFrontierManifest-v1',automatic_promotions=0,libraries=[dict(admission=ap,records=rp)]))
 qs=[dict(record_id=r['id'],historical_record_sha256=hashlib.sha256(m.canonical(r)).hexdigest(),current_statement='current statement',current_guards=['current guard'],native_execution=False,automatic_promotions=0,evidence=[])for r in rows[:2]]
 qs[0]['current_actual_receiver']='actual projected P2 receiver';qs[1]['current_actual_receiver']='actual octic receiver';qs[1]['current_original_receiver']='separately admitted original octic'
 def config(qs):
  qp=save('qualifications.json',dict(schema='ReviewedRecordReceiverQualifications-v1',adjudicated_by='root',root_adjudicated=True,automatic_promotions=0,qualifications=qs))
  return dict(reviewed_frontier=dict(automatic_promotions=0,native_execution=False,entrypoint='apoly/reviewed_frontier_qualified_426.py',manifest=mp,current_receiver_qualifications=qp,required_qualification_record_ids=[q['record_id']for q in qs]))
 view=m.QualifiedReviewedFrontier(config(qs),root=R)
 a=view.query('test-0')['matches'][0]['record'];assert a['actual_receiver']==qs[0]['current_actual_receiver']and a['original_receiver']=='historical original'and a['historical_actual_receiver']=='historical actual'
 b=view.query('test-1')['matches'][0]['record'];assert b['original_receiver']==qs[1]['current_original_receiver']and b['historical_original_receiver']=='historical original'
 c=view.query('test-2')['matches'][0]['record'];assert c==rows[2]
 checks.extend(['explicit-actual','independent-original','unchanged-unqualified'])
 view.close()
 for field in ['current_actual_receiver','current_original_receiver']:
  for bad in ['',None,[],17]:
   q=copy.deepcopy(qs);q[0][field]=bad
   try:m.QualifiedReviewedFrontier(config(q),root=R)
   except ValueError:checks.append('reject-'+field+'-'+repr(bad))
   else:raise AssertionError('invalid receiver admitted')
 q=copy.deepcopy(qs);q[0].pop('current_actual_receiver');v=m.QualifiedReviewedFrontier(config(q),root=R)
 assert v.query('test-0')['matches'][0]['record']['actual_receiver']=='historical actual';checks.append('missing-field-historical-fallback')
 raw=(R/'qualifications.json').read_bytes();(R/'qualifications.json').write_bytes(raw+b' ')
 try:v.info()
 except ValueError:checks.append('changed-pin-refusal')
 else:raise AssertionError('drift admitted')
 (R/'qualifications.json').write_bytes(raw)
 try:v.info()
 except ValueError:checks.append('permanent-owner-poison')
 else:raise AssertionError('poison reset')
 v.close()
(HERE/'receiver-projection-checks-v1.json').write_text(json.dumps(dict(schema='Theory426ReceiverProjectionChecks-v1',status='PASS',checks=checks,actual_current_config_test_pending=True,automatic_promotions=0),indent=2)+'\n')
print(json.dumps(dict(status='PASS',checks=len(checks))))
