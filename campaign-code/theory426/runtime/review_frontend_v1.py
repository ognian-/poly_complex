"""Independent original-only projection, isolation, lifecycle and type controls."""
from pathlib import Path
import json,hashlib,tempfile,importlib.util,copy
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
p=R/'apoly/reviewed_frontier_qualified_426.py';s=importlib.util.spec_from_file_location('reviewed426',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
checks=[]
with tempfile.TemporaryDirectory(prefix='t426-independent-view-')as td:
 root=Path(td)
 def save(name,v):
  b=json.dumps(v,sort_keys=True).encode();(root/name).write_bytes(b);return dict(path=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
 row=dict(id='literal',parents=['parent'],statement='old statement',guards=['old guard'],actual_receiver='old actual',original_receiver='old original',automatic_promotions=0,semantic_executable=False,full_parent_closed=False,native_ports=0,evidence=[])
 digest=hashlib.sha256(m.canonical(row)).hexdigest();rp=save('records.json',dict(schema='ReviewedFrontierRecords-v1',records=[row]));ap=save('admission.json',dict(schema='ReviewedFrontierAdmission-v1',adjudicated_by='root',automatic_promotions=0,status='ADMITTED-SCOPED-WITH-GUARDS',decisions=[dict(id='literal',record_sha256=digest)]));mp=save('manifest.json',dict(schema='ReviewedFrontierManifest-v1',automatic_promotions=0,libraries=[dict(admission=ap,records=rp)]))
 base=dict(record_id='literal',historical_record_sha256=digest,current_statement='current statement',current_guards=['current guard'],native_execution=False,automatic_promotions=0,evidence=[])
 def owner(q):
  qp=save('qualification.json',dict(schema='ReviewedRecordReceiverQualifications-v1',adjudicated_by='root',root_adjudicated=True,automatic_promotions=0,qualifications=[q]));conf=dict(reviewed_frontier=dict(automatic_promotions=0,native_execution=False,entrypoint='apoly/reviewed_frontier_qualified_426.py',manifest=mp,current_receiver_qualifications=qp,required_qualification_record_ids=['literal']));return m.QualifiedReviewedFrontier(conf,root=root)
 o=owner(dict(base,current_original_receiver='separate original'))
 got=o.query('literal')['matches'][0]['record'];assert got['actual_receiver']=='old actual' and got['original_receiver']=='separate original' and got['historical_original_receiver']=='old original' and 'historical_actual_receiver'not in got;checks.append('original-only-does-not-infer-actual')
 got['guards'].append('caller mutation');got['current_receiver_qualification']['current_statement']='caller changed';assert o.query('literal')['matches'][0]['record']['guards']==['current guard'];checks.append('returned-data-isolated')
 assert o._records[0]==row;checks.append('historical-row-byte-equivalence')
 for value in ['   ',True,{},['receiver']]:
  o.close()
  try:owner(dict(base,current_actual_receiver=value))
  except ValueError:checks.append('strict-actual-type-'+repr(value))
  else:raise AssertionError('invalid receiver')
 o=owner(dict(base,current_actual_receiver='new actual'))
 for operation in [lambda:o.query('literal',True),lambda:o.query('',1)]:
  try:operation()
  except ValueError:checks.append('invalid-query-guard')
  else:raise AssertionError('bad query admitted')
 o._qualifications['literal']['current_actual_receiver']='in-memory drift'
 try:o.query('literal')
 except ValueError:checks.append('in-memory-policy-drift-rejected')
 else:raise AssertionError('drift')
 o._qualifications['literal']['current_actual_receiver']='new actual'
 try:o.info()
 except ValueError:checks.append('policy-drift-poisons-owner')
 else:raise AssertionError('revived poisoned owner')
 o=owner(base);o.close()
 try:o.query('literal')
 except ValueError:checks.append('closed-owner-refuses')
 else:raise AssertionError('closed owner')
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
out=dict(schema='Theory426IndependentFrontendReview-v1',status='PASS',implementation=pin(p),checks=checks,root_controls=[pin(R/'campaign-code/theory426/root/receiver-projection-checks-v1.json'),pin(R/'campaign-code/theory426/root/actual-receiver-projection-checks-v1.json')],authority='Scoped code and runtime review; query/info enforce lifecycle and exact pins. current_view is an internal projection helper and not standalone admission.',finding='Explicit actual/original fields are validated independently. Missing fields preserve history. Projection adds no executable or mathematical authority.',automatic_promotions=0)
(D/'frontend-review-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status='PASS',checks=len(checks))))
