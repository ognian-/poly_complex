"""All forward powers of actual depth1 projective compression."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;K=QuadraticField(2,'r',embedding=AA(2).sqrt());r=K.gen();basis=[(0,0,1),(0,1,0),(0,1,1),(1,0,0),(1,0,1),(1,1,0),(1,1,1)];a0=3

def formula(n):
 if n==0:return identity_matrix(K,7)
 M=matrix(K,7)
 for i,b in enumerate(basis):
  if b[0]:M[i,a0]=K(2)**(-n)
  else:
   M[i,i]=r**(-n);M[i,basis.index((1,b[1],b[2]))]=r**(-n)
   M[i,a0]=K(2)**(-n)*sum(r**j for j in range(1,n))
 return M
G=formula(1)
checks=[]
for n in [1,2,3,4,7,12,31,63]:
 M=formula(n);assert M==G**n;assert formula(n+1)==M*G;checks.append(n)
loss=identity_matrix(K,7)-G.T*G;assert loss*loss==loss and loss.rank()==3
# Finite-source input n2,n3 is a necessary fixed reconstruction input, not replay credit.
q=json.load(open('campaign-code/theory417/source-surprise/exact-probes-v1.json'))['compression'];P=PolynomialRing(QQ,'rt');
# Compare every displayedG2 entry by eval under exact Qsqrt2.
for i in range(7):
 for j in range(7):assert K(str(q['G2'][i][j]).replace('rt','r'))==formula(2)[i,j]
# Norm bound does not turn G into group unitary: inverse word produces projection loss.
out={'schema':'Theory417ProjectiveAllForwardPowers-v1','status':'PASS','basis7':basis,'G':list(map(list,G.rows())),'closed_formula':'For n>=1: rows x0odd have sole column(1,0,0) coefficient2^-n. For rowb=(0,b1,b2), coefficients at b and(1,b1,b2) are2^(-n/2), and at(1,0,0) is2^-n sum_(r=1)^(n-1)2^(r/2).','actual_source_proof':'Conditional on a depth1 x0even cylinder, r=v2(x0)>=1 has probability2^-r. For r>n sourceg^n remains inb with multiplier2^(n/2); forr=n lands in(1,b1,b2) with the same multiplier; forr<n lands in(1,0,0) with multiplier2^(r/2)2^(-(n-r)). For x0odd all n land in(1,0,0) with multiplier2^-n. Summing gives the displayed matrix. Its recurrence isG_(n+1)=G_nG. Thus P1 rho(g)^n P1=G^n for every integer n>=0.','exact_changed_n_checks':checks,'full_group_inverse_word_defect_rank':3,'all_positive_power_memory_defect':0,'source_Ando_pair':'Still fails: actual shear does not commute withG andG is not strict. One-contraction forward power law uses a different source hypothesis.','nonclaims':['fullgroup representation on7labels','allmixedsourceword compression','originaldepth6buildingmarking','PFstate/physicalclock map'],'automatic_promotions':0,'native_composable':False}
(D/'projective-forward-output-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print('PASS exact actual all-forward-power formula; inverse defect remains3')
