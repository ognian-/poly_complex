from pathlib import Path
from fractions import Fraction as F
import json,gzip,hashlib,importlib.util,time
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;H=R/'campaign-code/theory426/integral-history'
def read(p):
 b=Path(p).read_bytes();return json.loads(gzip.decompress(b)if str(p).endswith('.gz')else b)
def mv(a,x):
 y=[F(0)]*a['shape'][0]
 for i,j,v in a['entries']:y[i]+=v*x[j]
 return y
def transpose(a):return dict(shape=a['shape'][::-1],entries=[[j,i,v]for i,j,v in a['entries']])
low=read(R/'campaign-code/theory425/integral-history/signed22-lower-matrices-v1.json.gz');hi=read(R/'campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz');mats=dict(d1=low['d1'],d2=low['d2'],d3=hi['d3'],d4=hi['d4'],d3T=transpose(hi['d3']))
rows=[]
for name,a in mats.items():
 f=read(H/(name+'-unit-factors-v1.json.gz'));m=[{}for _ in range(a['shape'][0])]
 for i,j,c in a['entries']:m[i][j]=c
 for step in f['trace']:
  i,j,p=step['row'],step['column'],step['pivot'];assert p in (-1,1)
  row=dict(step['row_entries']);col=dict(step['column_entries']);assert row==m[i]
  assert col=={k:z[j]for k,z in enumerate(m)if j in z}
  for k,b in col.items():
   if k==i:continue
   for l,c in row.items():
    m[k][l]=m[k].get(l,0)-b*p*c
    if not m[k][l]:del m[k][l]
  m[i]={}
 assert not any(m)
 rows.append(dict(matrix=name,independently_replayed_unit_steps=len(f['trace']),zero_residual=True))
 print(name,len(f['trace']),flush=True)
import sys
sys.path.insert(0,str(H));import signed22_source_adapter_v1 as adapter
changed=[]
for den in (13,17):
 primitive=[F((i*7)%19-9,den)if i%11==0 else F(0)for i in range(2310)]
 boundary=mv(transpose(hi['d3']),primitive);f=[F((i%5)-2)-v for i,v in enumerate(boundary)]
 req=dict(schema='Theory426Signed22SourceRequest-v1',receiver='original-signed22-PBW-Moore-strand',mode='correct-cochain3',coefficients=[[v.numerator,v.denominator]for v in f]);z=adapter.execute(req)
 out=list(map(F,z['integral_cochain']));assert mv(transpose(hi['d4']),out)==mv(transpose(hi['d4']),f)
 assert all(v.denominator==1 for v in out);err=max(abs(a-b)for a,b in zip(out,f));assert err<=36
 changed.append(dict(denominator=den,error=str(err),bound=36,actual_coboundary_preserved=True))
density=[]
for n in (1,2,7,17):
 cells=[(F(6,7),F(1,2**n),-n)]+[(F(3,7*4**k),F(2)**(-n+3*k),-n+3*k)for k in range(1,n)]+[(F(4,7*4**n),F(4**n),2*n)]
 mass=sum(a*b for a,b,e in cells);l2=sum(a*b*b for a,b,e in cells);ent=sum(a*b*e for a,b,e in cells)
 assert mass==1 and l2==F(3*4**n,5)+F(2,5*4**n)and ent==2*n-F(18,7)*(1-F(1,2**n))
 density.append(dict(n=n,mass=str(mass),L2_squared=str(l2),entropy_log2_coefficient=str(ent)))
out=dict(status='PASS',independent_unit_trace_checks=rows,changed_primitive_free_corrections=changed,independent_projective_density_sums=density,automatic_promotions=0)
(D/'independent-integral-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
