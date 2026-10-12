"""Sequential Moore projector independently checks full sealed image data."""
from pathlib import Path
from functools import lru_cache
import json,gzip,time
from sage.all import ZZ,lcm
D=Path(__file__).resolve().parent;P=D.parent/'integral-history';start=time.monotonic()
s=Path('campaign-code/theory382/integral-history/heisenberg_weight9_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('ws=[w for w in words(9)')],ns)
basis,words,sub,faces,add,var,dec=[ns[k]for k in ['basis','words','sub','faces','add','var','dec']];old=ns['old'];G=list(old['degree3_generators']);f=[{g:dec(p)for g,p in a.items()}for a in old['degree3_faces']];deg=[{g:dec(p)for g,p in a.items()}for a in old['degree2_degeneracies_unchanged']];wt={g:1 if g in ['x','y']else 3 if g[0]in ['R','S']else 4 if g[0]=='T'else 7 for g in G}
for file,prefix,weight in [('theory381/integral-history/heisenberg-weight8-v1.json','V',8),('theory382/integral-history/heisenberg-weight9-v1.json','W',9),('theory383/integral-history/lie-weight10-after-gate-v1.json','Z',10)]:
 for i,z in enumerate(json.load(open('campaign-code/'+file))['new_filler_cycles']):
  g=prefix+str(i);G.append(g);wt[g]=weight;p=dec(z);den=lcm([q.denominator()for q in p.values()]);p={w:ZZ(a*den)for w,a in p.items()}
  for k in range(4):f[k][g]=p if k==0 else{}
def lyndon(w):return all(w<w[i:] for i in range(1,len(w)))
def enumerate_words(weight,prefix=()):
 if not weight:yield prefix;return
 for g in sorted(G):
  if wt[g]<=weight:yield from enumerate_words(weight-wt[g],prefix+(g,))
ws=sorted(w for w in words(11)if lyndon(w));ix={w:i for i,w in enumerate(ws)};ker=json.load(gzip.open(P/'weight11-integral-kernel-v1.json.gz'));free=ker['free_columns'];expected=json.load(gzip.open(P/'weight11-all-boundaries-v1.json.gz'));nonzero=0;count=0
for w in enumerate_words(11):
 if not lyndon(w):continue
 count+=1;z=basis(w)
 # Apply each linear projector to the actual Lie element, rather than expanding eight endomorphism substitutions.
 for k in [2,1,0]:z=add(z,sub(sub(z,f[k+1]),deg[k]),-1)
 z=sub(z,f[0])
 if z:
  assert not any(sub(z,face)for face in faces);coordinates={}
  while z:
   first=min(z);a=z[first];assert a in ZZ;coordinates[ix[first]]=int(a);z=add(z,basis(first),-a)
  assert list(w)==expected['column_labels'][nonzero]
  coord={i:coordinates[c]for i,c in enumerate(free)if c in coordinates};assert sorted(coord.items())==[tuple(x)for x in expected['boundary_kernel_coordinates'][nonzero]];nonzero+=1
 if count%1000==0:print(count,nonzero,round(time.monotonic()-start,2),flush=True)
assert count==10410 and nonzero==2196
out={'status':'checked','all_allowed_integral_inputs':count,'all_nonzero_boundary_columns_reconstructed':nonzero,'method':'Independent suffix-test Lyndon enumeration and sequential linear Moore projection on each actual Lie element; inherited generator faces and Lyndon Lie expansion retained as receiver definitions. Every resulting coordinate compared to sealed image.','coefficient_guard':'Z; denominator-cleared inherited filler generators','automatic_promotions':0,'seconds':time.monotonic()-start}
(D/'independent-moore-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('complete',flush=True)
