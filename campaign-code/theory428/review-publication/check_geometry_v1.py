"""Independent changed-input adapter review; all writes stay in this review lane."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
from types import SimpleNamespace
from unittest.mock import patch
import importlib.util, json, subprocess
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
P=R/'campaign-code/theory428/root/geometry_service_v2.py'
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
spec=importlib.util.spec_from_file_location('geometry_strict_review',P);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
rows=[]
def call(name, raw, accepted):
 req=D/(name+'-request.json');req.write_text(raw)
 proc=subprocess.run(['bash','campaign-code/theory361/run-python.sh',str(P),str(req)],cwd=R,capture_output=True,text=True,timeout=45)
 out=D/(name+'-output.json');out.write_text(proc.stdout)
 body=json.loads(proc.stdout)
 assert proc.returncode==(0 if accepted else 2),(name,proc.stderr)
 assert body['status']==('PASS' if accepted else 'REJECT'),(name,body)
 if accepted: assert body['automatic_promotions']==0 and body['atlas_mutations']==0 and body['root_adjudicated'] is False and body['native_composable'] is False
 rows.append(dict(name=name,accepted=accepted,request=pin(req),output=pin(out),stderr=proc.stderr))
 return body
support=call('new-support-branch',json.dumps(dict(kind='sheetflip',catalog_id='branch-0-sheet-1',surface='V2=tz(t2-z2)(t2-4z2)-u6')),True)
cat=json.load(open(R/'campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['generators'];by={r['id']:r for r in cat}
assert list(map(Fraction,support['original_NS18']))==list(map(Fraction,by['branch-0-sheet1']['NS_coordinates']))
assert support['actual_ideal']==[s.replace('V','(-V)')for s in by['branch-0-sheet-1']['ideal_generators']]
B=json.load(open(R/'campaign-code/theory428/geometry/octic-higher-jets-output-v1.json'))['bivariate_kernel']
w=[str(Fraction(7,3)*Fraction(x)-Fraction(5,2)*Fraction(y))for x,y in zip(B[0],B[-1])]
octic=call('new-octic-constant-combination',json.dumps(dict(kind='octic-class',weights64=w,branch_k=2)),True)
assert octic['constant_all_parameter_Hodge'] is True and octic['retained_curved_branch_Hodge'] is True
for name,raw in [('duplicate-valid-kind','{"kind":"sheetflip","kind":"sheetflip","catalog_id":"branch-0-sheet-1","surface":"V2=tz(t2-z2)(t2-4z2)-u6"}'),('nonfinite-negative','{"kind":-Infinity}'),('array-root','[]'),('boolean-branch',json.dumps(dict(kind='octic-class',weights64=w,branch_k=True))),('short-weights',json.dumps(dict(kind='octic-class',weights64=w[:-1],branch_k=2))),('extra-authority',json.dumps(dict(kind='sheetflip',catalog_id='branch-0-sheet-1',surface='V2=tz(t2-z2)(t2-4z2)-u6',root_adjudicated=True))),('request-over-cap',' '*100001)]:
 call(name,raw,False)
# Artificial read-boundary corruption, without altering any dependency bytes.
original_read=Path.read_bytes;target=R/'campaign-code/theory428/geometry/octic-higher-jets-output-v1.json'
checks=[]
for phase in ['before','after']:
 state={'delegated':False}
 def reads(path):
  raw=original_read(path)
  return raw+b' ' if path==target and (phase=='before' or state['delegated']) else raw
 def delegate(req):state['delegated']=True;return {'status':'PASS'}
 fake=SimpleNamespace(run=delegate);fake_spec=SimpleNamespace(loader=SimpleNamespace(exec_module=lambda module:None))
 with patch.object(Path,'read_bytes',reads),patch.object(m.importlib.util,'spec_from_file_location',return_value=fake_spec),patch.object(m.importlib.util,'module_from_spec',return_value=fake):
  try:m.run({'kind':'not-relevant-to-isolated-boundary-test'})
  except ValueError as e:assert 'dependency digest mismatch' in str(e)
  else:raise AssertionError('mutation accepted '+phase)
 assert state['delegated']==(phase=='after')
 checks.append(dict(phase=phase,rejected=True,delegate_ran=state['delegated'],method='mocked Path.read_bytes boundary only; repository evidence unchanged'))
result=dict(schema='Theory428IndependentGeometryPublicationReview-v1',status='PASS-BOUNDED-ADVISORY',implementation=pin(P),dependency_manifest=pin(P.with_name('geometry-service-dependencies-v2.json')),changed_actual_calls=2,hostile_raw_calls=7,rows=rows,dependency_mutations=checks,mathematical_derivation_replay=False,automatic_promotions=0,root_adjudicated=False,protected_paper_execution_minutes=0,limitations=['Dependency pre/post reads are not an atomic filesystem snapshot; transient A-B-A mutation is not covered.','Direct Python run(req) receives parsed objects; raw duplicate-key/nonfinite/byte guards belong to the CLI.','Germwise written algebraicity and root registry admission remain separate from membership output.'])
(D/'geometry-review-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(dict(status='PASS',changed=2,hostile=7,mutation_boundaries=2)))
