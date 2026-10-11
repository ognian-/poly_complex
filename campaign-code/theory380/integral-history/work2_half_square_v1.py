from pathlib import Path
from fractions import Fraction as Q
import runpy,json,gzip
from sage.all import Polyhedron,QQ
D=Path(__file__).resolve().parent;M=runpy.run_path('campaign-code/theory373/integral-history/work2_generic_v1.py');C,P=M['C'],M['P'];s=M['sections'];cycles=M['cycles'];h=Q(1,243)
harm=C.add(*[({C.cell_address(v,I):q/27 for v in C.VERTICES},1)for I,q in zip(C.AXIS_SETS[3],[Q(1,9),Q(-1,10),Q(1,11),Q(-1,12)])]);baseieq=[[0,1,0],[0,0,1],[Q(1,2),-1,0],[Q(1,2),0,-1],[0,1,-1]]
regions=[('floor-side',[[0,3,-4],[8*h,-1,0]],'floor',0),('single-star',[[0,3,-4],[-8*h,1,0]],'star',0),('floor-overlap',[[0,-3,4],[7,-11,-4],[14*h,-1,-1]],'floor',0),('overlap',[[0,-3,4],[7,-11,-4],[-14*h,1,1]],'overlap',0),('integer-switch',[[-7,11,4]],'switch',1)]
rows=[];cache={}
for swapped in[False,True]:
 for name,extra,law,shift in regions:
  poly=Polyhedron(ieqs=baseieq+extra,base_ring=QQ);verts=[]
  for v in poly.vertices_list():
   a,b=[Q(int(x.numerator()),int(x.denominator()))for x in v];A,B=(b,a)if swapped else(a,b);key=(A,B,shift,swapped)
   j=C.add((s['boundary',1 if swapped else 0],shift),(s['boundary',41 if swapped else 40],-shift));f=C.add((harm,1),(s['boundary',0],A),(s['boundary',1],B),(s['boundary',40],-A),(s['boundary',41],-B));rhs=[Q(C.evaluate(C.add((f,1),(j,-1)),c))for c in cycles];r=M['exact_sector'](rhs,[Q(1)]*324,True);expected=h if law=='floor'else a/8 if law=='star'else(a+b)/14 if law=='overlap'else(1-a)/8
   assert r['radius']==expected,(name,A,B,r['radius'],expected)
   diff=C.add((f,1),(j,-1),(r['primal'],-1));prim=P.arithmetic_dual_contraction(3,diff);assert P.arithmetic_delta(2,prim)==diff
   verts.append(dict(a=str(A),b=str(B),radius=str(expected),integral_J=M['enc'](j),primitive=M['enc'](prim),residual=M['enc'](r['primal']),dual=list(map(str,r['dual']))));print(swapped,name,A,B,expected,flush=True)
  rows.append(dict(name=('swap-'if swapped else'')+name,coordinate_order='b>=a'if swapped else'a>=b',sector_shift=shift,law=law,inequalities=[[str(x)for x in row]for row in baseieq+extra],vertices=verts))
out=dict(schema='Theory380OriginalWork2PositiveHalfSquare-v1',domain='0<=a,b<=1/2',law='R=max(1/243,max(a,b)/8,min((a+b)/14,(1-max(a,b))/8))',regions=rows,global_lower_argument='For arbitrary integral correction, if either marked integer n0 or n1 is nonzero, single-star radius >=(1-max(a,b))/8; if both vanish then two-star radius >=(a+b)/14 and max-star radius>=max(a,b)/8. Every sector also has harmonic >=1/243. All other integer periods are unrestricted in this lower argument.',global_upper_argument='Exact original324/486/85 vertex certificates interpolate within each fixed-integer-sector convex region.',arbitrary_integral_J_and_exact_shift_invariant=True,automatic_promotions=0,unrestricted_full84_classification=False)
(D/'work2-half-square-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,sort_keys=True)+'\n').encode(),mtime=0));print('complete',len(rows),sum(len(x['vertices'])for x in rows))
