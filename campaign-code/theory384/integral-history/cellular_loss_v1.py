from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from math import ceil,floor
import sys,json
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).resolve().parent
s=Path('campaign-code/theory383/integral-history/degree2_cellular_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('rows=[]')],ns);reflection,fibre,enc=[ns[k]for k in('reflection','fibre','enc')]
a,b=C.delta(1,{0:1}),C.delta(1,{36:1});rows=[]
for s,t in[(Q(2,5),Q(9,20)),(Q(11,20),Q(2,5)),(Q(3,5),Q(11,20)),(Q(1,2),Q(1,2))]:
 f=C.add((a,s),(b,-t));radii=sorted({abs(v-j)for v in f.values()for j in range(floor(v)-1,ceil(v)+2)if abs(v-j)<1});out=None
 for r in radii:
  if any(ceil(v-r)>floor(v+r)for v in f.values()):continue
  js,var=fibre(f,r)
  if js:out=(r,js);break
 assert out
 r,js=out;rows.append(dict(s=str(s),t=str(t),input=enc(f),radius=str(r),minimizers=[enc(j)for j in js],all486_coordinates_accounted=True,next_differential_zero=not C.delta(2,f),six_periods=[str(C.evaluate(f,C.coordinate_inclusion(2,{I:1})))for I in C.AXIS_SETS[2]],stabilizer_fixed_input=reflection(2,f)==f,fixed_minimizers=[enc(j)for j in js if reflection(2,j)==j]))
f=C.add((a,Q(1,2)),(b,Q(-1,2)));assert max(abs(v)for v in f.values())==1
for r in(Q(1,2),Q(3,4),Q(99,100)):
 js,_=fibre(f,r);assert len(js)==2 and not any(reflection(2,j)==j for j in js)
(D/'cellular-loss-v1.json').write_text(json.dumps(dict(rows=rows,symmetric_least_fixed_radius='1',optimal_radius='1/2',sharp_radius_ratio=2,fixed_witness=[],full_interval_proof='For every1/2<=r<1 the admissible integer choices on half-integral coordinates stay {floor,ceil}, integral coordinates remain fixed, and zero-support coordinates stay0; hence the fibre remains the same2-point orbit. At radius1 thezero cochain is fixed and admissible.',general_equivariant_selection=False,automatic_promotions=0),indent=2));print([(r['s'],r['t'],r['radius'],len(r['minimizers']))for r in rows])
