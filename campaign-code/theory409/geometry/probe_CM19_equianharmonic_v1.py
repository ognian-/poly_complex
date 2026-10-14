from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();p=229;F1=GF(p);ri=F1(-3).sqrt();lams=[int((1+ri)/2),int((1-ri)/2)];counts={a:[] for a in lams};E=CyclotomicField(19);z=E.gen()
for n in [1,2]:
 F=GF(p**n,'a');g=F.multiplicative_generator();N=F.cardinality()-1;roots={g**((N//19)*j):j for j in range(19)};ct={a:[0]*19 for a in lams}
 for t in F:
  base=t*(1-t)**18
  for a in lams:
   y=base*(1-a*t)
   if y:ct[a][roots[y**(N//19)]]+=1
 for a in lams:counts[a].append(ct[a])
F2=GF(p*p,'a');rel=int(discrete_log(F1(F2.multiplicative_generator()**(p+1)),F1.multiplicative_generator()))%19;rows=[]
for a in lams:
 tr=-sum(counts[a][0][j]*z**j for j in range(19));tr2=-sum(counts[a][1][j]*z**(rel*j)for j in range(19));det=(tr*tr-tr2)/2;disc=tr*tr-4*det;ratio=tr*tr/det
 rows.append({'lambda_residue':a,'trace':str(tr),'determinant':str(det),'disc_square':bool(disc.is_square()),'ratio_integral':bool(ratio.is_integral()),'denominator':int(ratio.denominator()),'counts':counts[a]})
out={'schema':'Theory409CM19EquianharmonicDonor-v1','literal_donor':'lambda²-lambda+1=0, both equianharmonic embeddings; smooth lambda not0,1','prime':p,'rows':rows,'conclusion':'Each displayed good place with nonsquare discriminant and nonintegral eigenvalue-ratio trace excludes prescribed E-linear rankone CM19 factor after finite extension on this donor.','all_isolated_CM_excluded':False,'automatic_promotions':0,'seconds':time.time()-start};(D/'CM19-equianharmonic-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print([(r['lambda_residue'],r['disc_square'],r['ratio_integral'])for r in rows])
