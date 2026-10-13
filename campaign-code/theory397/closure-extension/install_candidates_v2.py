"""Root-only immutable engineering installation; default is a read-only plan."""
from pathlib import Path
from hashlib import sha256
import argparse,json,os,tempfile
R=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent

def pin(path):
 raw=path.read_bytes();return dict(path=str(path.relative_to(R)),bytes=len(raw),sha256=sha256(raw).hexdigest())

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--apply',action='store_true');ap.add_argument('--root-authorized',action='store_true');a=ap.parse_args()
 if a.apply and not a.root_authorized:raise ValueError('Only root may explicitly install reviewed candidate code')
 plan=json.loads((HERE/'candidate-plan-v2.json').read_bytes())
 assert plan['authoritative_writes_performed'] is False and plan['automatic_promotions']==0
 assert json.loads((HERE/'controls-v1.json').read_bytes())['status']=='PASS'
 assert json.loads((HERE/'blind-routing-controls-v2.json').read_bytes())['status']=='PASS'
 for row in plan['outputs']:
  for key in ('source','candidate'):assert pin(R/row[key]['path'])==row[key]
  path=R/row['destination'];assert path.resolve()==path and not path.is_symlink()
  assert not path.exists() or path.read_bytes()==(R/row['candidate']['path']).read_bytes(),'Existing immutable code differs'
 assert pin(R/plan['helper']['path'])==plan['helper']
 if a.apply:
  for row in plan['outputs']:
   target=R/row['destination'];data=(R/row['candidate']['path']).read_bytes()
   if target.exists():continue
   target.parent.mkdir(parents=True,exist_ok=True)
   fd,temp=tempfile.mkstemp(prefix='.'+target.name+'.',dir=target.parent)
   try:
    with os.fdopen(fd,'wb')as out:out.write(data);out.flush();os.fsync(out.fileno())
    os.link(temp,target)
   finally:os.unlink(temp)
 print(json.dumps(dict(status='INSTALLED-CODE-ONLY'if a.apply else'READ-ONLY-PLAN',files=len(plan['outputs']),mathematical_admission_performed=False,automatic_promotions=0)))
if __name__=='__main__':main()
