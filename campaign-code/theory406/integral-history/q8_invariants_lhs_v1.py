from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip
D=Path(__file__).parent
p=json.load(gzip.open('campaign-code/theory400/integral-history/outer-smith-cup-v1.json.gz','rt'));o=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'));R=matrix(ZZ,json.load(open('campaign-code/theory402/integral-history/arithmetic-cyclic-transgression-v1.json'))['relation_matrix']);S,U,V=R.T.smith_form();assert U*R.T*V==S
rank=R.rank();ds=[int(abs(S[i,i]))for i in range(rank)];ti=[i for i,x in enumerate(ds)if x>1];qs=sorted({r['left']for r in o['actual_Q8_pair_words']});Bs={g:U*matrix(ZZ,p['all120actions'][g]['C2']).T*U.inverse()for g in qs}
fixed=[]
for vals in product(*(range(ds[i])for i in ti)):
 v=vector(ZZ,31)
 for i,x in zip(ti,vals):v[i]=x
 if all(all((B*v-v)[i]%ds[i]==0 for i in range(rank))and all((B*v-v)[i]==0 for i in range(rank,31))for B in Bs.values()):fixed.append(vals)
orders=[]
for v in fixed:orders.append(int(lcm(ds[i]//gcd(x,ds[i])for i,x in zip(ti,v))))
assert len(fixed)>0
free=matrix(ZZ,[r for B in Bs.values()for r in (B[rank:,rank:]-identity_matrix(ZZ,9)).rows()]).right_kernel_matrix();assert free.nrows()==3
out={'schema':'Theory406ActualQ8UCTInvariantsAndLHSCollapse-v1','H2_cohomology_presentation':'Z31 / image(R^t), contravariant relation-disk pullback. Fixed vectors are independent of replacing eachg byinverseg.','smith_torsion':[ds[i]for i in ti],'actual_torsion_fixed_vectors':fixed,'fixed_vector_orders':orders,'H0_free_rank':3,'H0_noncanonical_abelian_splitting':'Z^3 plus the explicitly enumerated torsion invariants; exactness follows H1(Q8,T)=0 since8invertible on exponent15 torsion. This is not a canonical Q8-equivariant UCT splitting.','LHS_collapse':{'extension':'Actual preimage ofQ8 in the retained principal5 arithmetic extension','coefficients':'Trivial integral cohomology','rows':'q0=Z, q1=0 becauseH1(N,Z)isfinite, q2=H²(N,Z), q>2=0 bytheactual aspherical2complex.','only_possible_differential':'d3:E3^(p,2)->E3^(p+3,0)','all_differentials_zero':'For p odd the source vanishes bythe reviewed dual/UCT permutation calculation. For p even including0 the targetH^(p+3)(Q8,Z)is odd positive andvanishes. d2 landsinrow1 orstarts there; r>=4 leaves the firstquadrant. Therefore E2=Einf as gradedgroups.','first_nonzero_requested_differential':'Absent in this literalQ8 integralcohomological restriction; not a missing normalization.','remaining':'Filtration extensions andmultiplicative structure, explicit originalunaugmentedsectionchainhomotopies and fullSL2F5/weight11 questions remain.'},'hostile':'Use homology instead of cohomology, use p-torsion withp2 instead of the actualoddUCTtorsion, or introduceanonzeroH1(N,Z)freepart: the paritycollapse proof no longer applies.','automatic_promotions':0}
(D/'q8-invariants-lhs-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS H0 rank',free.nrows(),'torsion fixed',len(fixed),'orders',sorted(set(orders)),'cohomologicalLHS parity collapse')
