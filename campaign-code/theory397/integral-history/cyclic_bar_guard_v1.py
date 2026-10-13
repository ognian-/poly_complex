from pathlib import Path
from itertools import product
from collections import Counter
import json
D=Path(__file__).parent;I=(1,0,0,1);S=(0,4,1,0)
def mul(g,h):a,b,c,d=g;e,f,k,l=h;return((a*e+b*k)%5,(a*f+b*l)%5,(c*e+d*k)%5,(c*f+d*l)%5)
def inv(g):a,b,c,d=g;return(d,-b%5,-c%5,a)
G=[g for g in product(range(5),repeat=4)if(g[0]*g[3]-g[1]*g[2])%5==1]
def order(g):
 h=g;n=1
 while h!=I:h=mul(h,g);n+=1
 return n
counts=Counter(order(g)for g in G);rows=[]
for g in G:
 if order(g)==4:
  h=next(h for h in G if mul(mul(h,S),inv(h))==g);rows.append(dict(element=g,conjugator=h));assert mul(mul(h,S),inv(h))==g
out=dict(schema='Theory397AllCyclicTwoPrimaryTransgressionGuard-v1',test=4,actual_group='SL2(F5)',element_order_counts=dict(counts),all_order4_conjugators=rows,exact_argument='Everyorder4elementisconjugatetoS. Liftitsconjugator throughsurjectiveSL2(Z)->SL2(F5); theconjugatedintegerS hasorder4and givesasplittingofthatcyclicextension. Theuniqueorder2element-I liftswithorder2. ThereforetheLHSd2onH3ofeverycyclic2subgroupiszero. The2primarypartofacyclicorder6or10groupisgeneratedfromitsC2subgroupandalsohaszerotransgression bynaturality.',consequence='No search restrictedtonormalizedcyclicfundamental3cyclescanproducethemissingnonzero2primaryglobaltransgression. Anactualnoncyclicbarcycle, forexamplefromthequaternionSylow2subgroup, isrequired.',bound='This is anexactcyclic-sourceobstruction, notavanishingoftheglobalSL2(F5)incomingimage. TheglobalimageZ10anditsnonzero2partremaininheritedproveddata.',next='ConstructanexplicitQ8normalized3cycleanditsliftedcoefficienttransgression, thenincludeitintotheactualglobalcomplex; no newcyclicliftchoicecanreplace thisproducer.',automatic_promotions=0)
(D/'cyclic-two-primary-bar-obstruction-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('elementorders',dict(counts),'allorder4conjugators',len(rows))
