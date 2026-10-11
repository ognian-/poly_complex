from pathlib import Path
from fractions import Fraction as Q
import runpy,json,gzip,time
from itertools import product
O=Path(__file__).resolve().parent;old=runpy.run_path('campaign-code/theory373/integral-history/work2_generic_v1.py');C,P=old['C'],old['P'];sec=old['sections'];cycles=old['cycles']
h={i:Q((i*17+378)%41-20,43)for i in range(486)if(i*17+378)%41!=20};j={i:(i*7+378)%13-6 for i in range(324)if(i*7+378)%13!=6};compact=[Q(1,9),Q(-1,10),Q(1,11),Q(-1,12)];harmonic=C.add(*[({C.cell_address(v,I):q/27 for v in C.VERTICES},1)for I,q in zip(C.AXIS_SETS[3],compact)])
base=C.add((harmonic,1),(P.arithmetic_delta(2,h),1),(j,1));rows=[]
for a,b in product([Q(1,4),Q(1,3)],repeat=2):
 f=C.add((base,1),(sec['boundary',0],a),(sec['boundary',1],b),(sec['boundary',40],-a),(sec['boundary',41],-b));rhs=[Q(C.evaluate(C.add((f,1),(j,-1)),c))for c in cycles];st=time.monotonic();r=old['exact_sector'](rhs,[Q(1)]*324,True);assert r['radius']==(a+b)/14;d=C.add((f,1),(j,-1),(r['primal'],-1));hh=P.arithmetic_dual_contraction(3,d);assert P.arithmetic_delta(2,hh)==d
 rows.append(dict(a=str(a),b=str(b),radius=str(r['radius']),f=old['enc'](f),J=old['enc'](j),primitive=old['enc'](hh),residual=old['enc'](r['primal']),dual=list(map(str,r['dual'])),elapsed_seconds=time.monotonic()-st))
union=C.add((cycles[0],1),(cycles[1],1));assert len(union)==14 and sum(abs(x)for x in union.values())==14
# Enumerate all minimizer integer sectors at one new interior point.
a=Q(2,7);b=Q(1,3);f=C.add((base,1),(sec['boundary',0],a),(sec['boundary',1],b),(sec['boundary',40],-a),(sec['boundary',41],-b));st=time.monotonic();sol=old['solve'](f,sector_budget=512,node_budget=200000,allow_ppl=True);sol['elapsed_seconds']=time.monotonic()-st
assert sol['status']=='EXACT_GLOBAL_OPTIMUM';minsectors=[r['integer_periods']for r in sol['solved_sectors']if Q(r['radius'])==Q(sol['feasible_radius'])]
out=dict(schema='Theory378Work2TwoParameterChamber-v1',domain='1/4<=a,b<=1/3',law='R(f_(a,b))=(a+b)/14',corners=rows,active_union_cycle=old['enc'](union),arbitrary_integral_sector_lower_proof='Any competitor radius<=1/21 forces allstar integer corrections0: nonzero integer at positive/negative phase<=1/3 has magnitude>=2/3>8/21; at zero phase>=1>8/21. Union0+1 then hasperioda+b andnorm14.',shared_integer_J=True,interpolation='Bilinear cornerweights preserve affinef and fixedJ; weightedradius=(a+b)/14. Actual486primitives and324residuals retained.',minimizer_integer_sectors_at_2over7_1over3=minsectors,minimizer_integer_sector_count=len(minsectors),selected_point_complete_solver=sol,full_cochain_minimizer_orbits_classified=False,automatic_promotions=0)
(O/'work2-chamber-receipt-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,sort_keys=True)+'\n').encode(),mtime=0));print(json.dumps(dict(corners=[(r['a'],r['b'],r['radius'])for r in rows],minimizer_integer_sector_count=len(minsectors),solved_sectors=len(sol['solved_sectors']),cost_seconds=sol['elapsed_seconds'])))
