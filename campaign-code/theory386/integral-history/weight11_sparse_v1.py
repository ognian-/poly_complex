"""Exact integral kernel by sparse unit-pivot constraint elimination."""
from pathlib import Path
import json,gzip,heapq,time,hashlib
D=Path(__file__).resolve().parent;t0=time.monotonic()
j=json.load(gzip.open('campaign-code/theory385/integral-history/lie-weight11-full-face-matrix-v1.json.gz'))
nr,nc=j['shape'];rows=[{}for _ in range(nr)];cols=[set()for _ in range(nc)]
for i,k,v in j['entries']:rows[i][k]=v;cols[k].add(i)
heap=[(len(r),i)for i,r in enumerate(rows)if any(abs(v)==1 for v in r.values())];heapq.heapify(heap);equations=[];alive=set(range(nc));maxcoef=1
while heap:
 n,i=heapq.heappop(heap);r=rows[i]
 if not r or n!=len(r):continue
 unit=[k for k,v in r.items()if abs(v)==1]
 if not unit:continue
 k=min(unit,key=lambda k:len(cols[k]));a=r[k];rhs={c:-v*a for c,v in r.items()if c!=k};equations.append([k,sorted(rhs.items())]);alive.remove(k)
 targets=list(cols[k]);
 for c in r:cols[c].discard(i)
 rows[i]={}
 for h in targets:
  if h==i:continue
  s=rows[h];v=s.pop(k);cols[k].discard(h)
  for c,b in rhs.items():
   old=s.get(c,0);new=old+v*b
   if new:s[c]=new;cols[c].add(h)
   elif old:del s[c];cols[c].discard(h)
  if s and any(abs(v)==1 for v in s.values()):heapq.heappush(heap,(len(s),h))
 if len(equations)%200==0:print('pivots',len(equations),'alive',len(alive),'rows',sum(bool(r)for r in rows),'sec',round(time.monotonic()-t0,2),flush=True)
 if time.monotonic()-t0>900:raise TimeoutError('900seconds sparse unit-pivot bound')
res=[sorted(r.items())for r in rows if r];free=sorted(alive)
print('unit complete',len(equations),'remainingrows',len(res),'free',len(free),flush=True)
out=dict(schema='Theory386Weight11IntegralElimination-v1',shape=j['shape'],unit_pivots=equations,free_columns=free,residual_rows=res,source_sha256=hashlib.sha256(Path('campaign-code/theory385/integral-history/lie-weight11-full-face-matrix-v1.json.gz').read_bytes()).hexdigest(),elapsed=time.monotonic()-t0,automatic_promotions=0)
if not res:
 K=[{c:1}for c in free]
 for vec in K:
  for k,r in reversed(equations):
   v=sum(a*vec.get(c,0)for c,a in r)
   if v:vec[k]=v
 # Check every original face exactly, no rational or modular authority.
 for vi,vec in enumerate(K):
  z={}
  for c,v in vec.items():
   pass
  # Build once below.
 orig=[[]for _ in range(nc)]
 for i,c,v in j['entries']:orig[c].append((i,v))
 for vec in K:
  z={}
  for c,a in vec.items():
   for i,b in orig[c]:z[i]=z.get(i,0)+a*b
  assert not any(z.values())
 out.update(kernel_rank=len(K),kernel_basis=[sorted(v.items())for v in K],full_integral_kernel=True,certificate='Every eliminated variable equals an integral linear combination of later variables; residual is zero. Free coordinates give inverse projection to Z^rank. All original face equations checked.')
(D/'weight11-integral-kernel-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,sort_keys=True).encode(),mtime=0));print('saved',out.get('kernel_rank'),flush=True)
