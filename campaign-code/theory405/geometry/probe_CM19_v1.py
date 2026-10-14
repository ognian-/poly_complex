from sage.all import *
from pathlib import Path
import json,time
P=Path(__file__).parent;start=time.time();p=191;E=CyclotomicField(19);z=E.gen();lams=[6,8,12];counts={a:[]for a in lams}
for n in [1,2]:
 F=GF(p**n,'a');g=F.multiplicative_generator();N=F.cardinality()-1;roots={g**((N//19)*j):j for j in range(19)};ct={a:[0]*19 for a in lams}
 for t in F:
  base=t*(1-t)**18
  for a in lams:
   y=base*(1-a*t)
   if y:ct[a][roots[y**(N//19)]]+=1
 for a in lams:counts[a].append(ct[a])
 print('counted',n,flush=True)
F1=GF(p);F2=GF(p*p,'a');r=int(discrete_log(F1(F2.multiplicative_generator()**(p+1)),F1.multiplicative_generator()))%19
rows=[]
for a in lams:
 tr=-sum(counts[a][0][j]*z**j for j in range(19));tr2=-sum(counts[a][1][j]*z**(r*j)for j in range(19));det=(tr*tr-tr2)/2;disc=tr*tr-4*det;ratio=tr*tr/det
 rows.append({'lambda':a,'counts':counts[a],'trace':str(tr),'determinant':str(det),'discriminant_square':bool(disc.is_square()),'trace_squared_over_det_integral':bool(ratio.is_integral()),'ratio_denominator':int(ratio.denominator()),'E_linear_CM19_factor_excluded_all_extensions':not disc.is_square() and not ratio.is_integral()})
out={'schema':'Theory405ChangedCM19Donors-v1','family':'Y^19=t(1-t)^18(1-lambda*t), original four-branch family of402','prime':p,'character_relabel':r,'rows':rows,'scope':'Three new literal characteristic-zero rational parameter fibres only; exact character point counts at one good prime give the displayed necessary CM-factor test, not all isolated fibres.','automatic_promotions':0,'seconds':time.time()-start};(P/'cm19-donors-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print([(x['lambda'],x['E_linear_CM19_factor_excluded_all_extensions'])for x in rows],flush=True)
