"""Whole unequal-mass cone: exact coarse polytope and every native lift."""
import sys,json
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from sage.all import Polyhedron,QQ
sys.path.insert(0,str(Path.cwd()/'apoly'))
sys.path.insert(0,str(Path.cwd()/'campaign-code/theory361/work2-frontier'))
import work2_probe as P
import theory348_integral as n
import theory349_integral as p
OUT=Path(__file__).resolve().parent
# Four coarse masses are a0, sum(other a), b8, sum(other b).
forms=[(Q(1,8),Q(1,8),0,0),(0,0,Q(1,8),Q(1,8)),(0,Q(1,14),Q(1,14),0),(Q(1,14),0,0,Q(1,14))]
regions=[];unique={}
for winner,f in enumerate(forms):
 inequalities=[[0]+[int(i==j) for i in range(4)] for j in range(4)]
 inequalities += [[0]+[QQ(f[i]-g[i]) for i in range(4)] for g in forms if g!=f]
 poly=Polyhedron(ieqs=inequalities,eqns=[[-1,1,1,1,1]],base_ring=QQ,backend='ppl')
 vs=sorted(tuple(Q(str(a)) for a in v) for v in poly.vertices_list())
 regions.append(dict(winner=winner,forms=[str(v) for v in f],coarse_vertices=[[str(a) for a in v] for v in vs]))
 for v in vs:unique.setdefault(v,[]).append(winner)
rows=[]
for k,(v,winners) in enumerate(sorted(unique.items())):
 aa=[i for i in P.L if i!=0] if v[1] else [None];bb=[j for j in P.R if j!=8] if v[3] else [None]
 for i,j in product(aa,bb):
  a={0:v[0]} if v[0] else {};b={8:v[2]} if v[2] else {}
  if i is not None:a[i]=v[1]
  if j is not None:b[j]=v[3]
  base=n.add(({u:P.B0[u]*val for u,val in a.items()},1),({u:-P.B1[u]*val for u,val in b.items()},1))
  r=P.solve(base,f'coarse{k}-a{i}-b{j}',Q(1));radius=max(sum(x*y for x,y in zip(v,f)) for f in forms)
  assert Q(r['exact_upper'])==radius
  g={u:Q(z) for u,z in r['g']};h=p.arithmetic_dual_contraction(3,n.add((g,1),(base,-1)))
  assert p.arithmetic_delta(2,h)==n.add((g,1),(base,-1))
  r.update(a=P.enc(a),b=P.enc(b),coarse_masses=[str(t) for t in v],winning_regions=winners,unmodded_radius=str(radius),h=P.enc(h),global_modular_optimum_proved=False,scope='unit unmodded upper family only; modular exactness uses centered dual and supplied full f,h0,J0')
  rows.append(r)
 print('coarse',k,list(map(str,v)),'lifts',len(aa)*len(bb),'radius',radius,flush=True)
summary=dict(schema='Theory364UnbalancedNonuniformCoarsePolytope-v1',automatic_promotions=0,coarse_mass_order=['a0','sum_a_rest','b8','sum_b_rest'],forms=[[str(t) for t in f] for f in forms],regions=regions,coarse_vertex_count=len(unique),native_lift_count=len(rows),all_native_lifts_full85_periods_and324_correction_equations=True,unmodded_only=True)
(OUT/'unbalanced-coarse-polytope-v1.json').write_text(json.dumps(summary,indent=2)+'\n')
(OUT/'unbalanced-all-vertices-v1.json').write_text(json.dumps(rows,indent=2)+'\n')
print('PASS coarse',len(unique),'native lifts',len(rows),flush=True)
