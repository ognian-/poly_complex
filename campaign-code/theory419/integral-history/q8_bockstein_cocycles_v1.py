from sage.all import *
from pathlib import Path
from random import Random
import json
D=Path(__file__).parent;m=json.load(open('campaign-code/theory416/root/marking/work2-q8-NS-module-v1.json'));r=json.load(open('campaign-code/theory418/root/marking/q8-preimage-h2-output-v1.json'));e,z=m['original_identity_label'],m['original_central_minus1_label'];labels=sorted(map(int,m['right_representation']));sec=[s for s in labels if s not in[e,z]];rho={s:matrix(ZZ,m['right_representation'][str(s)]).inverse().T for s in labels};assert rho[z]==-identity_matrix(ZZ,8)
# Generatorids0..21 originalN,22..27 sixnoncentralQ8sections,28centralminusI.
R=[identity_matrix(ZZ,8)]*22+[rho[s]for s in sec]+[rho[z]];reps=[vector(GF(2),v)for v in r['cocycle_representatives']]
def evalword(w,rep):
 act=identity_matrix(ZZ,8);val=vector(GF(2),8)
 for letter in w:
  j=abs(letter)-1;rr=R[j];vv=vector(GF(2),rep[8*j:8*j+8])if j<28 else vector(GF(2),8)
  if letter<0:rr=rr.inverse();vv=-rr.change_ring(GF(2))*vv
  val+=act.change_ring(GF(2))*vv;act=act*rr
 return act,vector(ZZ,[ZZ(x)for x in val])
def beta(g,h,rep):
 A,a=evalword(g,rep);_,b=evalword(h,rep);_,c=evalword(g+h,rep);v=A*b-c+a;assert all(x%2==0 for x in v);return vector(ZZ,[x//2 for x in v])
rng=Random(419);rows=[]
for i,rep in enumerate(reps):
 checks=0;nonzero=None
 for _ in range(300):
  ws=[[rng.choice([-1,1])*rng.randint(1,29)for j in range(rng.randrange(0,8))]for k in range(3)];g,h,k=ws;A,a=evalword(g,rep)
  d=A*beta(h,k,rep)-beta(g+h,k,rep)+beta(g,h+k,rep)-beta(g,h,rep);assert d==0;checks+=1
  central=[29];fg=evalword(g,rep)[1];assert beta(central,g,rep)==-fg and beta(g,central,rep)==0
  if fg and nonzero is None:nonzero=dict(word=g,f=list(map(int,fg)),central_beta=list(map(int,beta(central,g,rep))))
 assert nonzero
 rows.append(dict(class_index=i,exact_changed_word_checks=checks,nonzero_central_edge=nonzero))
# Incorrectdivision or trivializedcentralaction isguardedby anactualnonzerocentralword.
out=dict(schema='Theory419ActualQ8IntegralBocksteinCocycles-v1',status='PASS-WRITTEN-AND-EXACT',automatic_promotions=0,receiver='ActualQ8preimageGwithoriginal22Ngenerators,6retainedsections,centralminusIandcontragredientE8(-2)module.',construction='Foroneof4actualH1(H,M/2)representatives, evaluatef onwords modulo2, choose0/1integerlift ftilde. beta(g,h)=[rho(g)ftilde(h)-ftilde(gh)+ftilde(g)]/2∈M.',proof='Numeratorisevenbecausefiscrossed1cocycle. delta(beta)=delta²(ftilde)/2=0 integrally;2beta=delta(ftilde). Oncentralz, f(z)=0,rho(z)=-I,so beta(z,g)=-ftilde(g),beta(g,z)=0. ThecentralLHSedgeextracts f mod2, recoveringthefourindependent418classes.',rows=rows,full2cocycle_exists_on_actualG='Inheritedpresentationchecks showfdescends; integer0/1liftisdefinedfromitsgroupvalue,notanunreducedwordchoice. MatrixactiondescendstooriginalG.',hostile='DiscardingcentralminusIactionmakesbeta(z,g)=0 andlosestheactualLHSedge; omittingdivision2double-countstheclass.',remaining='Explicitcellular/barchaincomparisonandcup/highertransgression/full120action,degree6andoriginalgeometriccochainmap remain. Thisgivesactualgroupcocycles,notthosemissingmaps.')
(D/'q8-bockstein-cocycles-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS4actualintegraldegree2cocycles,1200wordtriplesandcentraledge')
