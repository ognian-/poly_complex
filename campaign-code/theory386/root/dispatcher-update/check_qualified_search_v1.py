"""Synthetic reviewed-search correction boundaries, never mathematical admission."""
from pathlib import Path
from hashlib import sha256
import copy,json,sys,tempfile
R=Path(__file__).resolve().parents[4];sys.path.insert(0,str(R/'apoly'))
import reviewed_frontier_qualified as q
import reviewed_frontier_search as old
checks=[]
with tempfile.TemporaryDirectory(prefix='t386-qualified-search-') as d:
 root=Path(d)
 def save(p,x):
  b=(json.dumps(x,sort_keys=True)+'\n').encode();(root/p).write_bytes(b)
  return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 row=dict(id='fixture-record',parents=['fixture-parent'],statement='Historical original receiver assertion',guards=['historical guard'],automatic_promotions=0,semantic_executable=False,full_parent_closed=False,native_ports=0,evidence=[])
 record=save('records.json',dict(schema='ReviewedFrontierRecords-v1',records=[row]))
 admission=save('admission.json',dict(schema='ReviewedFrontierAdmission-v1',adjudicated_by='root',automatic_promotions=0,status='ADMITTED-SCOPED-WITH-GUARDS',decisions=[dict(id=row['id'],record_sha256=sha256(q.canonical(row)).hexdigest())]))
 manifest=save('manifest.json',dict(schema='ReviewedFrontierManifest-v1',automatic_promotions=0,libraries=[dict(admission=admission,records=record)]))
 qualifier=dict(record_id=row['id'],historical_record_sha256=sha256(q.canonical(row)).hexdigest(),current_statement='Current corrected receiver scope',current_guards=['actual receiver guard'],native_execution=False,automatic_promotions=0,evidence=[])
 qdoc=dict(schema='ReviewedRecordReceiverQualifications-v1',adjudicated_by='root',root_adjudicated=True,automatic_promotions=0,qualifications=[qualifier])
 def cfg(doc=qdoc):
  return dict(reviewed_frontier=dict(automatic_promotions=0,native_execution=False,entrypoint='apoly/reviewed_frontier_qualified.py',manifest=manifest,current_receiver_qualifications=save('qualifications.json',doc),required_qualification_record_ids=[row['id']]))
 config=cfg();owner=q.QualifiedReviewedFrontier(config,root=root)
 result=owner.query(row['id']);r=result['matches'][0]['record']
 assert r['statement']==qualifier['current_statement'] and r['historical_statement']==row['statement']
 assert r['guards']==qualifier['current_guards'];checks.append('current qualified view with historical provenance')
 r['current_receiver_qualification']['current_statement']='mutated output'
 assert owner.query(row['id'])['matches'][0]['record']['statement']==qualifier['current_statement'];checks.append('returned metadata detached')
 assert owner._records==[row];checks.append('historical record bytes unchanged')
 try:old.ReviewedFrontier(config,root=root)
 except ValueError:checks.append('legacy reviewed owner rejects current entrypoint')
 else:raise AssertionError('legacy bypass')
 owner._qualifications[row['id']]['current_statement']='tamper'
 try:owner.verify()
 except ValueError:checks.append('internal qualification tamper rejected')
 else:raise AssertionError('tamper')
 owner._qualifications[row['id']]['current_statement']=qualifier['current_statement']
 try:owner.verify()
 except ValueError:checks.append('owner permanently poisoned after tamper')
 else:raise AssertionError('revived')
 def reject(name,edit):
  v=copy.deepcopy(qdoc);edit(v)
  try:q.QualifiedReviewedFrontier(cfg(v),root=root)
  except (ValueError,KeyError,TypeError):checks.append(name)
  else:raise AssertionError(name)
 reject('unadmitted correction',lambda x:x.update(root_adjudicated=False))
 reject('missing required correction',lambda x:x.update(qualifications=[]))
 reject('duplicate correction',lambda x:x['qualifications'].append(copy.deepcopy(x['qualifications'][0])))
 reject('wrong historical hash',lambda x:x['qualifications'][0].update(historical_record_sha256='0'*64))
 reject('unknown record',lambda x:x['qualifications'][0].update(record_id='unknown'))
 reject('empty current guards',lambda x:x['qualifications'][0].update(current_guards=[]))
 reject('empty current statement',lambda x:x['qualifications'][0].update(current_statement=''))
 reject('boolean promotion flag',lambda x:x['qualifications'][0].update(automatic_promotions=False))
 reject('blank guard',lambda x:x['qualifications'][0].update(current_guards=[' ']))
 reject('native execution forbidden',lambda x:x['qualifications'][0].update(native_execution=True))
 config=cfg();owner=q.QualifiedReviewedFrontier(config,root=root)
 (root/'qualifications.json').write_text('{}')
 try:owner.query('fixture')
 except ValueError:checks.append('changed qualification evidence rejected')
 else:raise AssertionError('changed evidence')
print(json.dumps(dict(status='PASS',checks=checks,count=len(checks),synthetic_fixtures_only=True,automatic_promotions=0),indent=2))
