from pathlib import Path
from fractions import Fraction as Q
import runpy,json,gzip
D=Path(__file__).resolve().parent;s=(D/'work2_offdiagonal_v1.py').read_text();ns={'__file__':str(D/'work2_offdiagonal_v1.py')};exec(s[:s.index('rows=[]')],ns);M,C,cycles,cochain,zero=[ns[k]for k in('M','C','cycles','cochain','zero')];weights=[Q(1)+Q(i%3,4)for i in range(324)];rows=[]
for t in [Q(41,90),Q(1,2)]:
 for neg,pos in [(1,40),(1,41),(0,40)]:
  n=[0]*85;n[neg]=-1;n[pos]=1;n[81:]=[-1]*4;f=cochain(t,t);pp=[Q(C.evaluate(f,z))-v for z,v in zip(cycles,n)];r=M['exact_sector'](pp,weights,True);rows.append(dict(t=str(t),negative=neg,positive=pos,integer_periods=n,radius=str(r['radius']),residual=M['enc'](r['primal']),dual=[str(x)for x in r['dual']]));print(t,neg,pos,r['radius'],flush=True)
(D/'work2-weighted-newsector-v1.json.gz').write_bytes(gzip.compress(json.dumps(rows).encode(),mtime=0))
