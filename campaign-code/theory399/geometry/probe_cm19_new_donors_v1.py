from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;p=191;E=CyclotomicField(19);z=E.gen();lams=[-1,2,4,5];rows={a:[]for a in lams}
for n in[1,2]:
 F=GF(p**n,'a');g=F.multiplicative_generator();N=F.cardinality()-1;roots={g**((N//19)*j):j for j in range(19)};counts={a:[0]*19 for a in lams}
 for x in F:
  for a in lams:
   y=x*(x-1)*(x-a)**5
   if y:counts[a][roots[y**(N//19)]]+=1
 for a in lams:rows[a].append(counts[a])
F1=GF(p);F2=GF(p*p,'a');r=int(discrete_log(F1(F2.multiplicative_generator()**(p+1)),F1.multiplicative_generator()))%19
out=[]
for a in lams:
 t=-sum(rows[a][0][j]*z**j for j in range(19));t2=-sum(rows[a][1][j]*z**(r*j)for j in range(19));d=(t*t-t2)/2;disc=t*t-4*d;ratio=t*t/d
 out.append({'lambda':a,'counts':rows[a],'trace':str(t),'determinant':str(d),'discriminant_square':bool(disc.is_square()),'trace_squared_over_determinant_integral':bool(ratio.is_integral()),'denominator':int(ratio.denominator()),'E_CM_factor_excluded_all_extensions_by_this_test':not disc.is_square() and not ratio.is_integral()})
(P/'cm19-new-donors-v1.json').write_text(json.dumps({'schema':'Theory399CM19NewDonors-v1','actual_family':'y^19=x(x-1)(x-lambda)^5; each lambda listed a distinct smooth characteristic-zero curve','prime':p,'character_relabel':r,'results':out,'bounds':'Only four literal donors and selected character at good prime191; no universal donor exclusion.','automatic_promotions':0},indent=2)+'\n');print([(x['lambda'],x['discriminant_square'],x['denominator'])for x in out])
