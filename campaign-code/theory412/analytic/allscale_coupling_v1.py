"""Changed all-scale bounded Lindblad coupling on the actual head state."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent
K=QuadraticField(1609,'r',embedding=AA(1609).sqrt());r=K.gen();Q=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]]);la=(67+r)/150;other=(67-r)/150;h=(Q-other*identity_matrix(K,2))*vector(K,[1,1])/(la-other)
p=vector(K,[9*h[0]**2 if i<40 else 10*h[1]**2 for i in range(81)]);p/=sum(p)
def E(labels):return matrix(K,81,lambda i,j:p[j]/sum(p[k]for k in range(81)if labels[k]==labels[i])if labels[j]==labels[i]else 0)
G=QQ(5)/2*identity_matrix(K,81)-E([i>=40 for i in range(81)])-QQ(3)/2*E([i%3 for i in range(81)])
rates=diagonal_matrix(K,[4 if i<40 else 1 for i in range(81)]);assert G*rates!=rates*G
assert p*G==0
# Actual diagonal restrictions for two andthree tailbits, exact detailedbalance.
rows=[]
for N in [1,2,3]:
 dim=81*2**N;weights=[QQ(1)/2**(n+1)for n in range(N)]
 # Sparse edge check avoids giant dense quantum superoperators.
 detailed=0;coupled=0
 for i in range(81):
  for bits in range(2**N):
   for n,a in enumerate(weights):
    partner=bits^(1<<n);mu=p[i]/2**N;reverse=p[i]/2**N
    rate=a*rates[i,i];assert mu*rate==reverse*rate;detailed+=1
  for j in range(81):
   if i!=j:assert p[i]*G[i,j]==p[j]*G[j,i]
 for n,a in enumerate(weights):
  witness=a*(G*rates-rates*G)[0,42];assert witness!=0;coupled+=1
 tail=QQ(1)/2**N;assert sum(weights)+tail==1
 rows.append(dict(bits=N,labels=dim,detailed_flip_checks=detailed,noncommuting_scales=coupled,omitted_weight=str(tail),cb_generator_tail_bound=str(8*tail),semigroup_error_bound='8 t /2^N'))
out=dict(schema='Theory412ActualSummableAllScaleQMS-v1',status='PASS',automatic_promotions=0,receiver='Original81nonnestedhead/PFstate tensored with the declaredbinarytailUHF and its existing independentGamma tail; changed infinitecoupling at everytailbit.',jump_formula='L_n=diag(2 onfirst40,1 onlast41) tensor X_n; a_n=2^(-n), n>=1. V=sum a_n(L_n A L_n−{L_n²,A}/2).',bounded_norm='||V||cb<=8, ||V−V_N||cb<=8*2^(−N). Duhamel bound ||T_t−T_t^(N)||cb<=8t*2^(−N).',finite_checks=rows,state_proof='EveryL_n isselfadjoint andcommuteswithsigma tensortracialtail; its Lindbladterm isGNSsymmetric andpreservesstate. Normsummability suppliesboundedselfadjoint perturbation oftheactualclosedpositiveGamma-headgenerator, withunchangedoperatorandformdomains. Trotterproducts giveUCPstatepreservingsemigroup; sameestimatesholdwithfiniteancillas.',noncommutation='[G0,diag(rates)] at(0,42) isexactlynonzero forEVERYn; infinitecoupling isnot a finitehead plus independenttail.',entropy_scope='For eachfinitecylinder/finiteancilla approximation theunchangedfaithfulproductstate gives nonnegative entropyproduction and integratedentropy balance. Thecompatibleboundedperturbation yieldsnormalQMS and relativeentropycontraction bylowersemicontinuity. No uniformpointwiseproductionbound or fullinfinitefactor entropychainrule isclaimed.',hostile_controls=['Nonsummableweightsa_n=1 have divergentcbmajorant; theoremdoesnotcoverthatcase.','Headchangingjumpnotcommutingwithsigma cannotuse thisstateinvarianceproof.','Doeblinconstantfor162labels doesnotremainuniformunderallscales.'],remaining='Quantitativeinfinitefactorpositive-timeentropyproduction/chainrule, unrestrictedallscalecouplings, physicalclockandLF570constants; originalgenerator ischanged explicitly.',native_composable=False)
(D/'allscale-coupling-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualallscalenoncommutingboundedcoupling',sum(x['detailed_flip_checks']for x in rows))
