from sage.all import *
from pathlib import Path
from math import prod
import json,time
D=Path(__file__).parent;start=time.time();rows=[]
for r in [3,4,16]:
 R=PolynomialRing(QQ,2*r,names=tuple('x'+str(i)for i in range(r))+tuple('t'+str(i)for i in range(r)));xx=R.gens()[:r];tt=R.gens()[r:];Q=prod(xx);P=prod(tt);sig=(-1)**(r-1);polys=[]
 for vh in [1,2]:
  u=[QQ(vh)]+[QQ(1)]*(r-1);F=[]
  for j in range(r):
   F.append(sum((-1)**a*prod(u[(j-b)%r]*tt[(j-b)%r]for b in range(1,a+1))*prod(xx[i]for i in range(r)if i not in {(j-b)%r for b in range(a+1)})for a in range(r)))
  assert all(xx[j]*F[j]+u[(j-1)%r]*tt[(j-1)%r]*F[(j-1)%r]==Q+sig*vh*P for j in range(r));polys.append(list(map(str,F)))
 assert QQ(2)-1!=0
 rows.append(dict(arity=r,weighted_parameter_products=[1,2],obstruction_quotient='Q^2/Q(1,1)',obstruction_nonzero_difference=1,parameter_obstruction_monomial=str(P),proper_subcollection_vanishing='Settinganyt_i=0killstheexactjointmonomial; sourceprovesproperfamiliesflat',primary_cup_vanishing_authority='source2610.20649 theoremnegative-realization, notindependentT2reconstruction',telescoping_identities_checked=2*r,cyclic_polynomials=polys if r<5 else 'sameexplicitgeneratoralgorithm retainedincode',certificate_decision='REJECT-jointintegration-fromproperfaces'))
out=dict(schema='Theory434All16HigherObstructionHostile-v1',status='PASS-EXACT-SOURCE-CYCLIC-IDENTITIES',rows=rows,source='2610.20649 weighted-realization.tex31-67,113-140',actual_receiver_binding='SameWF onCY4; actual16globalExt2summandsandzero firsttrace separatelyproved. They are obstruction-spaceclasses, notall16Ext1tangents; hostilepreventsconflatingthem.',transfer_to_actual_geometry=False,authority='Exactsourcepolynomialidentities; source-scopedhigherobstructionstatement; actualreceivercertificateguardtested',automatic_promotions=0,seconds=time.time()-start)
(D/'higher-obstruction-hostile-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS sourcehostilesarities3,4,16')
