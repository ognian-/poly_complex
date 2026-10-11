from pathlib import Path
from itertools import product,combinations
from collections import defaultdict
import json,gzip
D=Path(__file__).resolve().parent;V=list(product(range(3),repeat=4));cells={k:[(a,I)for a in V for I in combinations(range(4),k)]for k in range(5)}
def add(a,b,c=1):
 r=a.copy()
 for t,x in b.items():r[t]=r.get(t,0)+c*x
 return{t:x for t,x in r.items()if x}
def shift(a,j):return tuple(x+int(i==j)for i,x in enumerate(a))
def bd(c):
 a,I=c;r={}
 for i,j in enumerate(I):r=add(r,{(shift(a,j),I[:i]+I[i+1:]):(-1)**i,(a,I[:i]+I[i+1:]):(-1)**(i+1)})
 return r
def F(c):
 a,I=c;r={}
 for es in product(range(2),repeat=len(I)):
  b=tuple(2*x+sum(e for j,e in zip(I,es)if i==j)for i,x in enumerate(a));r[b,I]=1
 return r
def app(c,fn):
 r={}
 for t,v in c.items():r=add(r,fn(t),v)
 return r
def enc(c):return[dict(vertex=[x%3 for x in a],deck=[x//3 for x in a],axes=list(I),coefficient=v)for(a,I),v in sorted(c.items())]
rows=[];checks=0
for k in range(5):
 for c in cells[k]:
  if k:assert app(F(c),bd)==app(bd(c),F);checks+=1
  rows.append(dict(source=enc({c:1})[0],image=enc(F(c)),auxiliary_only=k==4))
selected=((0,0,0,0),(0,1,2,3));higher=F(selected);boundary=app(higher,bd);assert boundary and len(higher)==16
# Exact signed carry naturality for all fixed deck pairs; nonzero translations survive2I.
carry_checks=0
for a,b in product(V,repeat=2):
 for i in range(4):
  assert (2*((a[i]+b[i])%3))//3+2*((a[i]+b[i])//3)==(2*a[i])//3+(2*b[i])//3+(((2*a[i])%3+(2*b[i])%3)//3);carry_checks+=1
out=dict(schema='Theory379NativeFullRankPower2-v1',A=[[2*int(i==j)for j in range(4)]for i in range(4)],actual_X3_map=True,chain_boundary_columns=checks,original_nonauxiliary_columns=1215,auxiliary_four_columns=81,pi1_injective_index=16,compact_actions={'H1':2,'H2':4,'H3':8},semilinear_deck='t_i maps to t_i^2',selected_pi3_image=enc(higher),selected_attaching_sphere_image=enc(boundary),selected_fourcell_extension_into_X3=False,original_four_cells_attached=False,carry_coordinate_checks=carry_checks,retained_quarter_translation_test='On image 2Z4 a source quarter translation factors as image generator 2e3 ->1/4; extending to allZ4 needs a choice 1/8 or5/8 modulo1, so injectivity removes kernel obstruction but does not select the extension.',Hodge_native_fourcup_zero='H4(X3)=0 remains, despite even rank4 H1 map.',automatic_promotions=0)
(D/'native-power2-matrices-v1.json.gz').write_bytes(gzip.compress((json.dumps(rows,sort_keys=True)+'\n').encode(),mtime=0));(D/'native-power2-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(checks,len(boundary),carry_checks)
