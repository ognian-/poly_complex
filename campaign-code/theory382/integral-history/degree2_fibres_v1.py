"""All exact closest integral closed corrections in selected original fibres."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from math import ceil,floor
import runpy,json
O=runpy.run_path('campaign-code/theory380/integral-history/cubical_power_homotopy_v1.py');delta,add=O['delta'],O['add'];D=Path(__file__).resolve().parent
def enc(c):return[[i,str(v)]for i,v in sorted(c.items())if v]
def fibre(f,r):
 df=delta(f,2,0);choices=[(i,list(range(ceil(v-r),floor(v+r)+1)))for i,v in sorted(f.items())];assert r<1
 variable=sum(len(v)>1 for _,v in choices);assert variable<=16
 out=[]
 for vv in product(*(v for _,v in choices)):
  J={i:n for(i,_),n in zip(choices,vv)if n}
  if delta(J,2,0)==df:out.append(J)
 return out,variable
rows=[]
for edge in[0,137]:
 z=delta({edge:1},1,0)
 for t in[Q(2,5),Q(1,2),Q(3,5)]:
  f={i:t*v for i,v in z.items()};r=min(t,1-t);js,var=fibre(f,r)
  assert js==[{}]if t<Q(1,2)else (len(js)==2 if t==Q(1,2)else js==[z])
  if t==Q(1,2):assert all(add((z,1),(J,-1))in js for J in js)and all(add((z,1),(J,-1))!=J for J in js)
  rows.append(dict(edge=edge,t=str(t),input=enc(f),radius=str(r),variable_coefficients=var,all_minimizers=[enc(J)for J in js],next_coboundary_zero=True))
old=json.loads(Path('campaign-code/theory381/integral-history/degree2-correction-v1.json').read_text())
for r in old['rows']:
 f={i:Q(v)for i,v in r['input']};js,var=fibre(f,Q(3,5));assert js
 rows.append(dict(seed=r['seed'],input=r['input'],radius='3/5',variable_coefficients=var,all_minimizers=[enc(J)for J in js],next_coboundary_zero=False,optimality_input='Theory381 exact nearest-rounding obstruction'))
out=dict(schema='Theory382OriginalDegreeTwoMinimizerFibres-v1',rows=rows,all486_coefficients_enumerated=True,proof='Outside support, radius<1 forces integer coefficient0. On support enumerate all integer coefficients in[f_i-r,f_i+r] and retain exact actualnextcoboundary. For f=t delta(edge), coordinate distance bounds r>=min(t,1-t), attained by0 or delta(edge).',equivariant_selector_obstruction='At t1/2 the affine lattice isometry J -> delta(edge)-J fixes f and the prescribed next coboundary, exchanges the two minimizers, and has no integral fixed point. No selector equivariant under this affine stabilizer exists.',geometric_cellular_stabilizer_claim=False,arbitrary_fibre_classification=False,automatic_promotions=0)
(D/'degree2-minimizer-fibres-v1.json').write_text(json.dumps(out,indent=2));print([(r.get('edge',r.get('seed')),r.get('t'),len(r['all_minimizers']))for r in rows])
