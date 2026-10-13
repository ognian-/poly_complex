from sage.all import *
from itertools import product,combinations
import json,pathlib
P=pathlib.Path(__file__).parent;data=json.load(open('theory329-scroll-receiver.json'));R=PolynomialRing(GF(101),names=('x0','x1','x2','x3','x4','x5'));F=R(data['integral_cubic']);T=PolynomialRing(GF(101),names=('a','b','c'));a,b,c=T.gens();lin=[i*a+j*b+k*c for i,j,k in product([-1,0,1],repeat=3)];rows=[]
for piv in combinations(range(6),3):
 free=[j for j in range(6)if j not in piv];found=[]
 for ids in product(range(27),repeat=3):
  xs=[None]*6
  for j,t in zip(piv,[a,b,c]):xs[j]=t
  for j,k in zip(free,ids):xs[j]=lin[k]
  if not F(*xs):found.append(ids)
 rows.append({'identity_rows':piv,'count':27**3,'mod101_candidates':found})
print('charts complete',sum(len(r['mod101_candidates'])for r in rows),flush=True)
E=EllipticCurve(GF(3),[-1,0]);fg=E.formal_group();p3=fg.mult_by_n(3,prec=30);assert p3.valuation()==9
out={'schema':'Theory401CubicAndPunctureProbe-v1','cubic':{'receiver':'literal cubic329 overQ','charts':rows,'total_chart_representations':20*27**3,'new_charts':19,'bound':'All 20 Grassmann graphcharts withfreecoefficients in{-1,0,1}; modular101 sieve. No arbitrary algebraic coefficient or nonplane exclusion.'},'puncture':{'changed_receiver':'A=E²/F3, E:y²=x³−x, formal parameters t=−x/y on eachfactor','actual_p_series':str(p3),'valuation':9,'A3_formal_algebra':'F3[t1,t2]/(t1^9,t2^9), exact completedideal afterunitdivision ofboth pseries','length':81,'geometric_support_points':1,'cotangent_complex':'[A3^2 --0--> A3^2] in degrees−1,0, since d(t_i^9)=0 incharacteristic3','negative_cohomology_rank_over_A3':2,'ordinary_etale_complement':'Removing A[3] oritsreducedsupport gives the sameopen; ordinaryetalecomplement alone cannot retain80distinctcharacteristiczero puncturelabels. Nearby/derivedcomparisonmustcarrytheirvanishingdata.','original_A5_identification':False,'remaining':'OriginalA5integralmodel, full95filteredcup/recorderand3adicnearbycycle map; thisactualsupersingularmodelisachangedguardedreceiver.'},'automatic_promotions':0};(P/'cubic-puncture-probe-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
