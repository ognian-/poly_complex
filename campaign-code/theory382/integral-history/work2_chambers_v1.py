"""New opposite mixed quadrant and negative quarter-square on actual Work2."""
from pathlib import Path
from fractions import Fraction as Q
import runpy,json,gzip
from sage.all import Polyhedron,QQ
M=runpy.run_path('campaign-code/theory373/integral-history/work2_generic_v1.py');C,P,s,cycles=(M[k]for k in('C','P','sections','cycles'));D=Path(__file__).resolve().parent
harm=C.add(*[({C.cell_address(v,I):q/27 for v in C.VERTICES},1)for I,q in zip(C.AXIS_SETS[3],[Q(1,9),Q(-1,10),Q(1,11),Q(-1,12)])])
def cochain(a,b):return C.add((harm,1),(s['boundary',0],a),(s['boundary',1],b),(s['boundary',40],-a),(s['boundary',41],-b))
rows=[]
for name,L,forms in [('opposite-mixed',Q(1,2),[(0,Q(1,8),0),(0,0,Q(1,8)),(Q(1,243),Q(1,27),0)]),('negative-quarter',Q(1,4),[(0,Q(1,8),0),(0,0,Q(1,8)),(0,Q(1,14),Q(1,14)),(Q(1,243),Q(1,27),0),(Q(1,243),0,Q(1,27)),(Q(1,270),Q(1,27),Q(1,27))])]:
 regions=[];cache={}
 for k,f in enumerate(forms):
  ieqs=[(0,1,0),(0,0,1),(L,-1,0),(L,0,-1)]+[tuple(x-y for x,y in zip(f,g))for g in forms]
  poly=Polyhedron(ieqs=ieqs,base_ring=QQ)
  if poly.is_empty():continue
  vertices=[]
  for v in poly.vertices_list():
   c,d=[Q(int(x.numerator()),int(x.denominator()))for x in v];a,b=(-c,d)if name=='opposite-mixed'else(-c,-d)
   if(c,d)not in cache:
    z=cochain(a,b);rhs=[Q(C.evaluate(z,t))for t in cycles];r=M['exact_sector'](rhs,[Q(1)]*324,True);expect=max(t[0]+t[1]*c+t[2]*d for t in forms);assert r['radius']==expect,(name,c,d,r['radius'],expect)
    diff=C.add((z,1),(r['primal'],-1));prim=P.arithmetic_dual_contraction(3,diff);assert P.arithmetic_delta(2,prim)==diff
    cache[c,d]=dict(a=str(a),b=str(b),radius=str(expect),integral_J=[],primitive=M['enc'](prim),residual=M['enc'](r['primal']),dual=[str(x)for x in r['dual']]);print(name,c,d,expect,flush=True)
   vertices.append(cache[c,d])
  regions.append(dict(active_form_index=k,inequalities=[[str(x)for x in z]for z in ieqs],vertices=vertices))
 rows.append(dict(domain=name,coordinate_rule='a=-c,b=d'if name=='opposite-mixed'else'a=-c,b=-d',box_upper=str(L),affine_forms=[[str(x)for x in t]for t in forms],regions=regions,unique_vertices=len(cache)))
# Exact all-sector probe at outside-quarter hostile corner and genuinely changed anisotropic norm.
extra=[]
for a,b,weights in [(Q(-1,2),Q(-1,2),[Q(1)]*324),(Q(-1,20),Q(-1,20),[Q(1)+Q(i%3,4)for i in range(324)])]:
 r=M['solve'](cochain(a,b),weights=weights,sector_budget=512,node_budget=100000,allow_ppl=True);extra.append(r);print('allsectors',a,b,r['status'],r['feasible_radius'],flush=True)
out=dict(schema='Theory382SignedWork2Chambers-v1',rows=rows,extra_all_sector_probes=extra,upper='Exact J0 witnesses interpolate affinely on each max-affine polygon, retaining full486primitive and324residual.',lower='Opposite mixed: stars c/8,d/8 and translated coordinate cycle(1/9+c)/27; its period above1/2 only where star dominates. Negative quarter: stars, adjacent two-star cut(c+d)/14, translated axis0 cuts(1/9+c)/27,(1/9+d)/27, axis1 cut(1/10+c+d)/27. Last period above1/2 only where two-star cut dominates; all other active periods are within[0,1/2]. Thus every lower certificate applies to every integral sector.',all84classification=False,automatic_promotions=0)
(D/'work2-chambers-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,sort_keys=True)+'\n').encode(),mtime=0))
