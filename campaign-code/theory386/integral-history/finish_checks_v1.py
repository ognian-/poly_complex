from pathlib import Path
from datetime import datetime,timezone
import runpy,json,gzip,hashlib
D=Path(__file__).resolve().parent
p=D/'source-exact-reads-v1.json.gz';rows=json.load(gzip.open(p,'rt'));now=datetime.now(timezone.utc).isoformat()
for r in rows:
 for s in r['spans']:
  f=Path(s['path']);b=f.read_bytes();assert hashlib.sha256(b).hexdigest()==s['sha256'];ls=b.decode().splitlines();text='\n'.join(ls[s['start_line']-1:s['end_line']]);assert text.strip()==s['text'].strip();s['previous_read_utc']=s.pop('fresh_read_utc');s['fresh_read_utc']=now
p.write_bytes(gzip.compress(json.dumps(rows).encode(),mtime=0))
extra=[]
for path,spans in [('../poly-assist/sources/arxiv/2609.33710/source/order-three-obstruction.tex',[(205,235),(327,329)]),('../openai/math/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/build/main.tex',[(145,285),(654,760)])]:
 p=Path(path);b=p.read_bytes();ls=b.decode().splitlines();extra.append(dict(path=path,sha256=hashlib.sha256(b).hexdigest(),fresh_read_utc=now,spans=[dict(start_line=a,end_line=z,text='\n'.join(ls[a-1:z]))for a,z in spans]))
(D/'additional-source-exact-reads-v1.json').write_text(json.dumps(extra,indent=2))
# Validate changed fast recursion against the separately written older ternary operation.
S=runpy.run_path(str(D/'sevenary_sparse_v1.py'));O=S['O'];checks=[]
for m in [2,3]:
 for I in [(),(0,),(0,1),(0,1,2)]:
  c=((0,0,0,0),I);a=S['F'](3,c,m);b=O['Q'](c,m);assert a==b,(m,I,len(a),len(b));checks.append(dict(power=m,axes=I,terms=len(a),same_exact_terms=True))
(D/'sevenary-independent-low-arity-v1.json').write_text(json.dumps(dict(checks=checks,scope='Changed optimized recursion exactly agrees with independent old ternary constructor at origin; translation covariance then transports. No independent proof of all n inferred.'),indent=2))
print('Fresh exact source rereads and8 low-arity identity checks pass')
