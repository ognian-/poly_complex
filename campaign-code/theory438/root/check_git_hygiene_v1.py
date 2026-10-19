"""Check staged task artifacts; preserve exact hostile and historical patch bytes."""
from pathlib import Path
from hashlib import sha256
import subprocess,json
R=Path(__file__).resolve().parents[3];P='campaign-code/theory438/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
r=subprocess.run(['git','diff','--cached','--check'],cwd=R,capture_output=True,text=True)
assert r.returncode in (0,2) and not r.stderr
allowed={P+'policy-migration/policy-delta-v1.patch'}|{P+'publication/services/requests/'+s+'-oversized-v1.json' for s in ['t438-k3-kummer-quotient-checked-v1','t438-octic-full36-pham-checked-v1','t438-moving-cover-descent-checked-v1','t438-moving-integral-periods-checked-v1']}
warnings=[]
for line in r.stdout.splitlines():
 if line and not line.startswith('+'):
  p,n,msg=line.split(':',2)
  assert p in allowed and msg.strip() in ['trailing whitespace.','new blank line at EOF.'],line
  if p.endswith('.json'):
   b=(R/p).read_bytes();assert len(b)>65536 and not b.strip()
  else:
   # Blank unified-diff context lines require their initial space.
   b=(R/p).read_bytes();lines=b.splitlines();raw=lines[int(n)-1] if int(n)<=len(lines) else b''
   assert not raw.strip(),(line,raw)
  warnings.append(dict(path=p,line=int(n),message=msg.strip()))
paths=[p.decode() for p in subprocess.check_output(['git','diff','--cached','--name-only','-z'],cwd=R).split(b'\0') if p]
files=[pin(p) for p in paths if (R/p).is_file()]
assert files and max(p['bytes'] for p in files)<100_000_000
v=dict(schema='Theory438StagedHygiene-v1',status='PASS',scope='Staged campaign task files at final integration; final clean HEAD/upstream/live remote verified separately.',files_checked=len(files),maximum=max(files,key=lambda p:p['bytes']),every_file_under_100MB=True,whitespace_exceptions=warnings,exact_exception_pins=[pin(p) for p in sorted(allowed)],rationale='Oversized whitespace-only requests are hostile inputs; unified-diff context whitespace preserves exact historical policy evidence. No code/prose whitespace defect accepted.',automatic_promotions=0)
f=R/P/'root/final-git-hygiene-v1.json';raw=(json.dumps(v,indent=2)+'\n').encode();assert not f.exists() or f.read_bytes()==raw;f.write_bytes(raw)
print(json.dumps({k:v[k] for k in ['status','files_checked','maximum','every_file_under_100MB']},indent=2))
