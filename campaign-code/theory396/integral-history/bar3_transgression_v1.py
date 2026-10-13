from pathlib import Path
from collections import defaultdict,deque
from itertools import product
from sage.all import *
import json
D=Path(__file__).parent
s=Path('campaign-code/theory394/integral-history/sl2_actual_module_v1.py').read_text().replace('R[g]=J.inverse().transpose()', 'R[g]=matrix(ZZ,J.inverse().transpose())').replace('Z=d1.transpose().right_kernel_matrix()', 'assert d1.base_ring() is ZZ;Z=d1.transpose().right_kernel_matrix()');ns={'__file__':str(D/'bar3_transgression_v1.py')};exec(s[:s.index('enc=lambda')],ns)
G,I,S,T,A,mul,inv,E,K,d,R,g,b=[ns[k]for k in['G','I','S','T','A','mul','inv','E','K','d','R','g','b']]
def edge(x):return next(i for i,c in enumerate(E)if x in c)
cyc=vector(ZZ,60);tt=I
for i in range(5):cyc[edge(mul(tt,inv(S)))]+=1;cyc[edge(mul(tt,T))]-=1;tt=mul(tt,T)
assert d*cyc==0
m=vector(ZZ,K.row_module().coordinate_vector(cyc));assert m*R[T]==m
classes=[]
for name,obj in[('B',b),('G',g)]:
 c=vector(ZZ,[0]*11+list(m));assert c*obj['d1']==0
 coords=vector(ZZ,obj['Z'].row_module().coordinate_vector(c));sm=obj['U']*coords;tors=[(i,int(q),int(sm[i]%abs(q)))for i,q in enumerate(obj['S'].diagonal())if abs(q)>1];assert all(abs(q)//gcd(abs(q),v)==5 for i,q,v in tors);classes.append(dict(group=name,coefficient_cycle=list(map(int,c)),saturated_kernel_coordinates=list(map(int,coords)),smith_class=tors))
# Actual normalized bar3 fundamentalcycle of C5, inclinto each finitegroup.
def powers(x,n):
 out=[I]
 for _ in range(n-1):out.append(mul(out[-1],x))
 return out
p=powers(T,5);z3={(T,p[i],T):1 for i in range(1,5)}
def bd(z):
 out=defaultdict(int)
 for (a,b,c),q in z.items():
  for key,sg in[((b,c),1),((mul(a,b),c),-1),((a,mul(b,c)),1),((a,b),-1)]:
   if I not in key:out[key]+=sg*q
 return{k:v for k,v in out.items()if v}
assert not bd(z3)
# Changed named sourceeligible base: Z[1/2], mod5 samequotient; Sunitgroup infinite.
out=dict(schema='Theory396ActualBar3C5Transgression-v1',test=4,actual_normalized_bar3=[dict(group_elements=key,coefficient=v)for key,v in z3.items()],bar_boundary_zero=True,actual_Gamma5_cycle=list(map(int,cyc)),Gamma5_coordinates=list(map(int,m)),transgression_classes=classes,derivation='Use thecyclicsubextension generatedbytheactualintegerT=[[1,1],[0,1]] overC5. Its kernelisgeneratedbyT^5. The periodicresolutiontransgression sends theorientednormalizedbarcycle sum_i[T|T^i|T] to [T]tensor[T^5], withthesignfixedbythischosenperiodicresolution. NaturalityincludesitintotheactualB/Gcoefficientcomplexes. TheBass-SerrecycleforT^5 is sum_j(e_(T^j S^-1)-e_(T^(j+1))); its endpoints telescope. TheactualsaturatedFoxSmithcoordinates giveorder5 ineachZ10.',scope='Thisconstructsanactualnormalized3cycleanditschain-leveltransgressiononbothoriginalfinitequotients. ItgeneratesthewholeB incomingimage2Z10. Itdoesnotgenerate thefullG H3=Z120 norcompute its2primarytransgression; thatrequiresagenuineglobal3cycle beyondcyclicC5.',source_eligible_comparison={'ring':'Z[1/2]','ideal':'5Z[1/2]','units':'±2^n, infinite','finite_quotient':'F5','changed_group':'SL2(Z[1/2]) acts on the2adicBruhatTits tree; its principal5kernel isnot theoldfreeGamma(5)','guard':'The cyclicTsubextension persists andtheexplicitbarcyclestillhas a naturaltransgression. The11dimensionaloldcoefficientmodulecannotbereusedasitsnewkernelabelianization; actualSintegercellularresolution isregisteredmissingproducer.'},hostile='Rationalkernels, left/rightcoefficientreversal, orassumingtheoldrank11modulefortheSintegergroupwoulderaseorcorrupttheorder5image. FullG imageZ10 remainsprovedinput butnotnewnormalizedbar3claim.',automatic_promotions=0)
(D/'bar3-transgression-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('actualC5bar3 transgression',classes)
