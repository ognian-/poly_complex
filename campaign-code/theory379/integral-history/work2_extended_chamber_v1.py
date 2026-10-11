from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
import runpy,json,gzip,time
from sage.all import Polyhedron,QQ
D=Path(__file__).resolve().parent;M=runpy.run_path('campaign-code/theory373/integral-history/work2_generic_v1.py');C,P=M['C'],M['P'];s=M['sections'];cycles=M['cycles']
# Exact polygon candidate frozen before vertex checks; no inferred LP theorem.
ieqs=[[0,4,-3],[0,-3,4],[7,-11,-4],[7,-4,-11],[-Q(14,243),1,1]]
poly=Polyhedron(ieqs=ieqs,base_ring=QQ)
vertices=[tuple(Q(int(x.numerator()),int(x.denominator()))for x in v)for v in poly.vertices_list()]
h={i:Q((19*i+379)%47-23,53)for i in range(486)if(19*i+379)%47!=23};j={i:(11*i+379)%17-8 for i in range(324)if(11*i+379)%17!=8};harm=C.add(*[({C.cell_address(v,I):q/27 for v in C.VERTICES},1)for I,q in zip(C.AXIS_SETS[3],[Q(1,9),Q(-1,10),Q(1,11),Q(-1,12)])]);base=C.add((harm,1),(P.arithmetic_delta(2,h),1),(j,1));rows=[]
for a,b in vertices:
 f=C.add((base,1),(s['boundary',0],a),(s['boundary',1],b),(s['boundary',40],-a),(s['boundary',41],-b));rhs=[Q(C.evaluate(C.add((f,1),(j,-1)),c))for c in cycles];r=M['exact_sector'](rhs,[Q(1)]*324,True);assert r['radius']==(a+b)/14,(a,b,r['radius']);d=C.add((f,1),(j,-1),(r['primal'],-1));hh=P.arithmetic_dual_contraction(3,d);assert P.arithmetic_delta(2,hh)==d
 rows.append(dict(a=str(a),b=str(b),radius=str(r['radius']),f=M['enc'](f),integral_J=M['enc'](j),primitive=M['enc'](hh),residual=M['enc'](r['primal']),dual=list(map(str,r['dual']))));print(a,b,r['radius'],flush=True)
# Point outside the overlap cone tests phase change without dropping native constraints.
a,b=Q(2,5),Q(1,5);f=C.add((base,1),(s['boundary',0],a),(s['boundary',1],b),(s['boundary',40],-a),(s['boundary',41],-b));r=M['solve'](f,sector_budget=128,node_budget=200000,allow_ppl=True)
out=dict(schema='Theory379Work2ExtendedPolygon-v1',inequalities=['4a-3b>=0','4b-3a>=0','11a+4b<=7','4a+11b<=7','a+b>=14/243'],law='R=(a+b)/14',vertices=rows,outside_control=r,outside_phases=['2/5','1/5'],full_original_constraints=True,automatic_promotions=0,maximal_phase_chamber_claimed=False)
(D/'work2-extended-chamber-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,sort_keys=True)+'\n').encode(),mtime=0));print('outside',r['feasible_radius'],r['status'])
