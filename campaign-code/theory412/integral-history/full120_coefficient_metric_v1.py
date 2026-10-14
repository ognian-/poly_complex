from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent;o=json.load(gzip.open('campaign-code/theory400/integral-history/outer-smith-cup-v1.json.gz','rt'));m=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'))['quotient_multiplication'];R=matrix(ZZ,json.load(open('campaign-code/theory402/integral-history/arithmetic-cyclic-transgression-v1.json'))['relation_matrix']);K=R.right_kernel_matrix().T;acts=[]
for r in o['all120actions']:
 C=matrix(ZZ,r['C2']);A=matrix(ZZ,K.solve_right(C*K));assert abs(A.det())==1;acts.append(A)
for i in range(120):
 for j in range(120):assert acts[i]*acts[j]==acts[m[i][j]]
G=sum((A.T*A for A in acts),matrix(ZZ,9));assert G.is_positive_definite();assert all(A.T*G*A==G for A in acts)
# Dualcohomology metric isG^-1; originalH2 metriccannotbeusedwithoutcontravariantchange.
Gi=G.inverse();assert all(A.inverse()*Gi*A.inverse().T==Gi for A in acts)
orders=[]
for i,A in enumerate(acts):orders.append(next(n for n in divisors(120)if A**n==1))
out={'schema':'Theory412ActualFull120IntegralCoefficientMetric-v1','status':'PASS','automatic_promotions':0,'actual_original_rank9_basis':list(map(list,K.T.rows())),'all120_H2_actions':[list(map(list,A.rows()))for A in acts],'all14400_multiplication_checks':True,'invariant_integral_metric':list(map(list,G.rows())),'metric_determinant':str(G.det()),'action_order_histogram':{str(n):orders.count(n)for n in sorted(set(orders))},'cohomology_metric':'G^-1 fordualactionA^-T; checkedwithactualbasis','new_result':'TheactualfiniteSL2F5quotientactionontheoriginalfreeH2(N,Z)admitsanexplicitpositiveintegralmetric, viaunscaledaveraging. Thismetricisnotclaimedunimodular. ItgivesactualunitaryrepresentationafterchoosingaG-orthonormalcomplexbasis.','hostile':'Thisfreecoefficientmetricdoesnotinvert120on5/15torsion, doesnotunitarizethebuildinginfiniteunipotent3space, anddoesnotgiveafull120inneractioncommutingtheoriginalM81Work2jump. Thoseareseparatereceivers.','remaining':'Weight11integralcoefficientactions,fullquotientbar/originalsectioncells, buildingboundary/PFandstateclockinterfaces.'}
(D/'full120-coefficient-metric-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actualfull120H2metric',out['action_order_histogram'])
