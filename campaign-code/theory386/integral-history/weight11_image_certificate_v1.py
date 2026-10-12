from pathlib import Path
import json,gzip,heapq,time
D=Path(__file__).resolve().parent;j=json.load(gzip.open(D/'weight11-all-boundaries-v1.json.gz'));nr=j['nonzero_boundary_columns'];nc=j['full_kernel_rank'];rows=[dict(x)for x in j['boundary_kernel_coordinates']];cols=[set()for _ in range(nc)];comb=[{i:1}for i in range(nr)]
for i,r in enumerate(rows):
 for c in r:cols[c].add(i)
heap=[(len(r),i)for i,r in enumerate(rows)if any(abs(v)==1 for v in r.values())];heapq.heapify(heap);basis=[]
def add(r,s,a):
 for c,v in s.items():
  w=r.get(c,0)+a*v
  if w:r[c]=w
  elif c in r:del r[c]
while heap:
 n,i=heapq.heappop(heap);r=rows[i]
 if not r or len(r)!=n:continue
 unit=[c for c,v in r.items()if abs(v)==1]
 if not unit:continue
 k=min(unit,key=lambda c:len(cols[c]));a=r[k];r={c:a*v for c,v in r.items()};cr={c:a*v for c,v in comb[i].items()};basis.append((k,r,cr));targets=list(cols[k]);
 for c in r:cols[c].discard(i)
 rows[i]={};comb[i]={}
 for h in targets:
  if h==i:continue
  s=rows[h];v=s.get(k,0);old=set(s);add(s,r,-v);add(comb[h],cr,-v)
  for c in old-set(s):cols[c].discard(h)
  for c in set(s)-old:cols[c].add(h)
  if s and any(abs(v)==1 for v in s.values()):heapq.heappush(heap,(len(s),h))
print('unit basis',len(basis),'remaining rows',sum(bool(r)for r in rows),flush=True)
out=dict(schema='Theory386Weight11ImageCertificate-v1',unit_pivots=len(basis),full_kernel_rank=nc,residual_rows=[sorted(r.items())for r in rows if r],automatic_promotions=0)
if len(basis)==nc:
 R={}
 for k,r,cr in reversed(basis):
  v=cr.copy()
  for c,a in r.items():
   if c!=k:add(v,R[c],-a)
  R[k]=v
 # Each sparse columnR[k] is a combinationofactualnormalizedboundarieswithcoordinatee_k.
 for k,v in R.items():
  check={}
  for h,a in v.items():add(check,dict(j['boundary_kernel_coordinates'][h]),a)
  assert check=={k:1}
 out.update(full_image_equals_integral_kernel=True,rank=nc,Smith=[1]*nc,integer_right_inverse=[sorted(R[k].items())for k in range(nc)],identity='X R=I942 overZ; X columns are allnonzeronormalizeddegree3boundaries',remaining_torsion=[],free_quotient_rank=0)
(D/'weight11-image-certificate-v1.json.gz').write_bytes(gzip.compress(json.dumps(out).encode(),mtime=0));print('saved',out.get('full_image_equals_integral_kernel'),flush=True)
