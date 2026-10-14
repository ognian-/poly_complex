from pathlib import Path
from hashlib import sha256
from unittest.mock import patch
import json,io,types
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def load(path):
 m=types.ModuleType('review_subject');m.__file__=str(path);exec(compile(path.read_bytes(),str(path),'exec'),m.__dict__);return m
port=ROOT/'campaign-code/theory403/geometry/equation-portfolio-v1.json';original=port.read_bytes();evil=json.loads(original);evil['ambient_ideal'].append('RUNTIME_REVIEW_FAKE_EQUATION=0');replacement=json.dumps(evil).encode();data=json.loads((ROOT/'campaign-code/theory409/root/marking/integral40-coordinate-output-v1.json').read_bytes());request={'schema':'Theory409IntegralHodge40Request-v1','source_marking':'Theory408-actual-integral-Kunneth134-v1','integral134_coordinates':list(map(int,data['Hodge40_basis_integral134'][0]))}
old_open=Path.open;rows=[]
for version,path in [('sealed-v1',ROOT/'campaign-code/theory409/root/marking/integral_hodge40_service_v1.py'),('proposed-v2',D/'integral_hodge40_service_v2.py')]:
 m=load(path);reads=[]
 def controlled_open(p,mode='r',*args,**kwargs):
  if p.resolve()==port and 'r'in mode:
   reads.append(str(p));content=original if len(reads)==1 else replacement
   return io.BytesIO(content)if'b'in mode else io.StringIO(content.decode())
  return old_open(p,mode,*args,**kwargs)
 with patch.object(Path,'open',controlled_open):out=m.run(request)
 leaked=any('RUNTIME_REVIEW_FAKE_EQUATION=0'in c['ideal_generators']for c in out['signed_ideal_cycles'])
 rows.append({'version':version,'implementation':str(path.relative_to(ROOT)),'portfolio_opens':len(reads),'status':out['status'],'injected_unverified_equation_returned':leaked})
assert rows[0]['injected_unverified_equation_returned'] and not rows[1]['injected_unverified_equation_returned'] and rows[1]['portfolio_opens']==1
out={'schema':'Theory409ControlledReadConsistencyReview-v1','status':'PASS','automatic_promotions':0,'method':'Deterministic in-memory Path.open fault injection returns the genuine pinned portfolio at hash verification and an altered polynomial portfolio on a second read. No repository file was altered.','rows':rows,'bounded_conclusion':'Sealed v1 can use unverified second-read polynomial bytes. Proposed v2 computes from exactly the bytes it verifies, so this concrete second-read hole is removed.','not_claimed':['Atomic live multi-file filesystem snapshot','Generic manifest/cache correctness','Complete filesystem mutation history','Native construction','New geometric theorem'],'remaining_guard':'All current immutable evidence pins, actual field/marking/domain and independent mathematical review remain required.'}
(D/'read-consistency-review-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
