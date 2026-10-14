"""Actual L81 killed potential with the exact source PF reference as Q-process."""
from sage.all import QQ,QuadraticField,PolynomialRing,matrix,vector,AA
from pathlib import Path
import json
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
K=QuadraticField(1609,'r');rr=K.gen();Pk=PolynomialRing(K,'z');z=Pk.gen();F=K.extension(z*z-10,'s');ss=F.gen()
embed=F.hom([AA(10).sqrt()],AA,base_map=K.hom([AA(1609).sqrt()],AA))
lam=(67+rr)/150;other=(67-rr)/150;Qkill=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]])
h=(Qkill-other*matrix.identity(K,2))*vector(K,[1,1])/(lam-other)
g=vector(F,[3*h[0]if i<40 else ss*h[1]for i in range(81)])
pi=vector(F,[x*x for x in g]);pi/=sum(pi)
L=matrix(F,[[F(QQ(x))for x in row]for row in json.loads((ROOT/'campaign-code/theory398/root/marked-flux-metric-v1.json').read_text())['boundary_capacitance']])
w=vector(F,[v/g[i]for i,v in enumerate(L*g)]);lambda0=max(w,key=embed);V=vector(F,[lambda0-v for v in w]);H=matrix.diagonal(g)
G=H.inverse()*(L+matrix.diagonal(V))*H-lambda0*matrix.identity(F,81)
assert G*vector(F,[1]*81)==0 and pi*G==0 and all(embed(v)>=0 for v in V)
assert all(embed(G[i,j])<=0 for i in range(81)for j in range(81)if i!=j)
assert matrix.diagonal(pi)*G==G.transpose()*matrix.diagonal(pi)
assert G!=L
cross=next((i,j)for i in range(40)for j in range(40,81)if L[i,j]!=0)
i,j=cross
out={'schema':'Theory407OriginalL81KilledDoobAdapter-v1','automatic_promotions':0,
 'original_receiver':'Literal symmetric81-state L81 and the actual source Doob40/41 reference pi_i proportional9h0² or10h1².',
 'coefficient_field':'Q(sqrt1609,sqrt10), positive real embeddings; the extra sqrt10 is required by the original uniform L81 reference.',
 'ground_state':list(map(str,g)),'reference':list(map(str,pi)),'killing_potential':list(map(str,V)),'decay_eigenvalue':str(lambda0),
 'construction':'g_i=sqrt(pi_i) up to common scalar; w_i=(L81 g)_i/g_i; lambda=max_i w_i; V_i=lambda-w_i>=0. Then(L81+V)g=lambda g and G=diag(g)^-1(L81+V)diag(g)-lambda I is a conservative reversible positive generator with reference pi.',
 'exact_checks':['G1=0','pi G=0','diag(pi)G=Gtranspose diag(pi)','V>=0','positive groundstate','G!=L81'],
 'changed_cross_edge':{'i':i,'j':j,'old_positive_jump_rate':str(-L[i,j]),'new_positive_jump_rate':str(-G[i,j]),'ratio':str(g[j]/g[i])},
 'clock_boundary':'This is the Q-process of an explicitly killed originalL81 process using physical time unchanged. It changes the process by the exact nonconstant killing potential; it does not prove original un-killedL81 preserves pi. Applying Psi to the transformed generator is a new declared clock, not an interchange of killing and subordination.',
 'infinite_boundary':'All81finite state and coefficient hypotheses are exact. The original infinite AF/PF domain and modular/complete noncommutative comparison remain separate.','native_composable':False}
(D/'pf-doob-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual81 source-state Q-process from explicit originalL81 killing potential')
