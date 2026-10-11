"""New mixed-sign continuum certificates on the original addressed receiver."""
from pathlib import Path
from fractions import Fraction as Q
import runpy,json,gzip
from sage.all import Polyhedron,QQ
D=Path(__file__).resolve().parent
M=runpy.run_path('campaign-code/theory373/integral-history/work2_generic_v1.py')
C,P,s,cycles=(M[k] for k in ('C','P','sections','cycles'));h=Q(1,243)
harm=C.add(*[({C.cell_address(v,I):q/27 for v in C.VERTICES},1)for I,q in zip(C.AXIS_SETS[3],[Q(1,9),Q(-1,10),Q(1,11),Q(-1,12)])])
base=[[0,1,0],[0,0,1],[Q(1,2),-1,0],[Q(1,2),0,-1]]
rows=[]
for swap in (False,):
 for name,extra in [('compact-slice',[[Q(8,171),0,-1],[Q(8,9),-27,8]]),('star-a',[[0,1,-1],[Q(-8,9),27,-8]]),('star-c',[[0,-1,1],[Q(-8,171),0,1]])]:
  poly=Polyhedron(ieqs=base+extra,base_ring=QQ);vs=[]
  for v in poly.vertices_list():
   a,c=[Q(int(x.numerator()),int(x.denominator()))for x in v]
   a,b=(-c,a)if swap else(a,-c)
   f=C.add((harm,1),(s['boundary',0],a),(s['boundary',1],b),(s['boundary',40],-a),(s['boundary',41],-b))
   rhs=[Q(C.evaluate(f,z))for z in cycles];r=M['exact_sector'](rhs,[Q(1)]*324,True)
   expected=max((Q(1,9)-b)/27,abs(a)/8,abs(b)/8);assert r['radius']==expected,(a,b,r['radius'],expected)
   diff=C.add((f,1),(r['primal'],-1));prim=P.arithmetic_dual_contraction(3,diff);assert P.arithmetic_delta(2,prim)==diff
   vs.append(dict(a=str(a),b=str(b),radius=str(expected),integral_J=[],primitive=M['enc'](prim),residual=M['enc'](r['primal']),dual=list(map(str,r['dual']))))
   print('signed',a,b,expected,flush=True)
  rows.append(dict(name=name,swap=swap,inequalities=[[str(x)for x in z]for z in base+extra],vertices=vs))
out=dict(schema='Theory381SignedWork2-v1',domain='0<=a<=1/2 and -1/2<=b<=0',formula='R=max(a/8,-b/8,(1/9-b)/27)',regions=rows,global_integer_sector_bound='Star bounds a/8,-b/8 hold for all integral corrections. The compact translated slice with dual coefficient1/27 on rows2,5,...,80 and81 has period1/9-b and norm27. When this period<=1/2 its distance equals itself; when greater than1/2 the star bound already dominates the raw slice term. Thus max of the three raw expressions is a global integer-sector lower bound.',upper='J=0 at every vertex; interpolate original full cochain primitives/residuals on each polygon.',integer_translates=True,all84phases=False,automatic_promotions=0)
(D/'work2-signed-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,sort_keys=True)+'\n').encode(),mtime=0))
