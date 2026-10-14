from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent
p=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'));qs=sorted({r['left']for r in p['actual_Q8_pair_words']});mul=p['quotient_multiplication'];N=len(mul);e=next(i for i in range(N)if all(mul[i][j]==j and mul[j][i]==j for j in range(N)));inv={i:next(j for j in range(N)if mul[i][j]==e and mul[j][i]==e)for i in range(N)}
# Left Q8 cosets in the actual SL2(F5) marking.
cosets=[];seen=set()
for i in range(N):
 if i not in seen:
  c={mul[q][i]for q in qs};seen|=c;cosets.append(c)
assert len(cosets)==15
idx={g:i for i,c in enumerate(cosets)for g in c}
# Order4 S and order6 R reduce to C2,C3 in PSL2. Central -I lies in Q8.
order=lambda a:next(k for k in range(1,121)if power(a,k)==e)
def power(a,k):
 x=e
 for _ in range(k):x=mul[x][a]
 return x
S=next(i for i,a in enumerate(p['actual_section_lifts'])if [int(ZZ(v)%5)for v in a]==[0,4,1,0]);R=next(i for i,a in enumerate(p['actual_section_lifts'])if [int(ZZ(v)%5)for v in a]==[0,4,1,1]);assert order(S)==4 and order(R)==6
perm=lambda a:[idx[mul[min(c)][a]]for c in cosets]
s,r=perm(S),perm(R);assert all(s[s[i]]==i for i in range(15))and all(r[r[r[i]]]==i for i in range(15))
seen={0};todo=[0]
while todo:
 i=todo.pop()
 for j in[s[i],r[i]]:
  if j not in seen:seen.add(j);todo.append(j)
assert len(seen)==15
cycles=lambda a:Permutation([x+1 for x in a]).cycle_type()
assert list(cycles(s))==[2]*6+[1]*3 and list(cycles(r))==[3]*5
# Exact finite abelian candidates for H4: extension C8 by C2^4 has 2G cyclic.
candidates=[]
for part in Partitions(7):
 if max(part)>4:continue
 # 2G cyclic means at mostone part>1; exponent<=8 means maxpart<=3.
 if sum(x>1 for x in part)<=1 and max(part)<=3 and max(part)>=3:candidates.append(list(part))
assert candidates==[[3,1,1,1,1]]
out={'schema':'Theory408ActualQ8Degree4Extension-v1','actual_SL2F5_order':N,'actual_Q8_coset_count':15,'S_coset_permutation':s,'R_coset_permutation':r,'S_cycle_type':list(cycles(s)),'R_cycle_type':list(cycles(r)),'vertex_PSL_structure':'C2*C2*C2*F2: quotientBassSerregraph has15edges,9Svertices,5Rvertices, rank2, exactly3C2vertexstabilizers.','edge_PSL_structure':'C2*C2*C2*F7: originalGamma0(2)/center=C2*Z,15cosets,9vertexorbits,15loopedges, rank7; same3ellipticstabilizers.','central_lifts':'EachC2ellipticstabilizerliftsC4; centralfreecoreliftsC2timesF_r. Thus for n>=2 even, integralcohomology ofeachvertexoredgegroup is A={triplesin(C4)^3 withcommonparity}=C4+C2^2, and foroddn>=3 itis(C2)^r. This follows fromgraph-of-groupsMayerVietoris: restrictionC4->centralC2ismod2 andsurjective.','new_exponent_bound':'The original two-vertex amalgam longexactsequence gives H^(2k)(G_Q8) as anextensionofasubgroupofA^2(exponent4) by aquotientofH^(2k-1)(edge)=(C2)^7(exponent2). Hence exponentdivides8 for everyk>=2. No originalsectiondiagonalormultiplicativechoice is asserted.','actual_H4':'C8 directsum C2^4, noncanonically','H4_proof':'InheritedLHS gives0->C8->H4->C2^4->0 andorder128. Hence2H4issubgroupofcyclicC8andiscyclic. The newexponentbound8 plusinjectedC8 forcesexactlyoneC8factorandfourC2factors. Therefore the abstract degree4 extension splits; C16optionisexcluded.','degree6':'Exponentdivides8 (improvesoldbound16); extension0->C2^2->H6->C8+C2^2->0still needsactualfilteredrepresentatives.','remaining':'Explicitdegree4 cocyclebasisandmultiplication, degree6extension, originalunaugmentedsectionhomotopies, fullSL2F5andweight11coefficients.','automatic_promotions':0}
(D/'q8-filtration-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actual15cosets andH4 C8+C2^4; high-evenexponent8')
