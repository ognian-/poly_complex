from sage.all import *
from pathlib import Path
from itertools import product,combinations
import json,sys
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/signed_composition_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('def pwr(')],ns);C=ns['C'];delta=ns['bdy'](3,[1]*4).T
r=json.load(open(D/'work2-fill-v1.json'));z=vector(ZZ,r['integral_zero_period_difference']);f=vector(ZZ,r['actual486_integral_filler']);branch=json.load(open(D/'work2-next-branch-v1.json'));group=[tuple(t['translation'])for t in branch['all81_deck_stabilizers']if t['weight_preserving']];verts=list(product(range(3),repeat=4));axes={k:list(combinations(range(4),k))for k in[2,3]}
def tr(v,k,a):
 out=vector(ZZ,len(v))
 for x in verts:
  y=tuple((x[i]+a[i])%3 for i in range(4))
  for I in axes[k]:out[C.cell_address(y,I)]=v[C.cell_address(x,I)]
 return out
orbit={};rows=[]
for a in group:
 za,fa=tr(z,3,a),tr(f,2,a);assert delta*fa==za
 if tuple(za)in orbit:assert orbit[tuple(za)]==fa
 orbit[tuple(za)]=fa;rows.append({'translation':a,'filler_l1':str(sum(abs(x)for x in fa)),'same_integral_coboundary_identity':True})
for a in group:
 for b in group:
  aa=tuple((a[i]+b[i])%3 for i in range(4));assert tr(tr(f,2,a),2,b)==tr(f,2,aa)
out={'schema':'Theory405ActualWork2OrbitEquivariantIntegralFilling-v1','metric_preserving_group_size':len(group),'orbit_size':len(orbit),'stabilizer_size':len(group)//len(orbit),'orbit_rows':rows,'equivariant_section':'F(g*z)=g*f on this actual finite orbit, using literal torus translation on486two-cells and324three-cells. Everytranslatedfiller isintegral anddelta F(gz)=gz; allgroupcompositions checked.','source_guard':'No averaging bygrouporder occurs. Freenessofthisorbit makessectionwell-defined; a new receiverwithnontrivialstabilizerrequiresanindependent invariantfiller solve. No global equivariantlinearsection oroptimalcoefficientbound claimed.','new_wall':'H3 toH4 uses353-digit denominator, not a smallcoefficient orasymptoticstatement.','automatic_promotions':0}
(D/'work2-equivariant-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualmetricgroup',len(group),'orbit',len(orbit),'stabilizer',len(group)//len(orbit))
