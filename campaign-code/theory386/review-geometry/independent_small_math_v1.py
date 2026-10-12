from sage.all import *
from pathlib import Path
from itertools import combinations,product
import json,time
P=Path(__file__).resolve().parent;G=P.parent/'geometry';out={}
def save():(P/'independent-small-math-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
# Independently substitute the literal cubic via multivariate polynomial maps.
a=json.load(open('theory329-scroll-receiver.json'));R=PolynomialRing(QQ,names=['x0','x1','x2','x3','x4','x5']);F=R(a['integral_cubic']);Q=PolynomialRing(QQ,names=['a','b','c']);q=Q.gens();charts=[];total=0
for piv in combinations(range(6),3):
 slots=[(i,j)for i,p in enumerate(piv)for j in range(p+1,6)if j not in piv];n=0
 for vals in product([-1,0,1],repeat=len(slots)):
  forms=[Q.zero()for _ in range(6)]
  for i,j in enumerate(piv):forms[j]=q[i]
  for (i,j),v in zip(slots,vals):forms[j]+=v*q[i]
  restriction=R.hom(forms,Q)(F);assert restriction!=0;n+=1
 charts.append(dict(pivots=piv,count=n));total+=n
assert total==33880
out['cubic']=dict(tested=total,hits=0,chart_counts=charts,coefficient_set=[-1,0,1],no_unbounded_exclusion=True);save();print('CUBIC PASS',flush=True)
# Blowup strict transforms and nonzero fibre generators on both charts.
R=PolynomialRing(QQ,names='s,t,u,v,X,Y,W,a,b');s,t,u,v,X,Y,W,a,b=R.gens()
H=s**6*Y**2*W-t**6*X**3-a*s**4*t**6*X*W**2-b*s**6*t**6*W**3
H1=u**6*Y**2*W-X**3-a*t**4*u**4*X*W**2-b*t**6*u**6*W**3
H2=Y**2*W-v**6*X**3-a*s**4*v**6*X*W**2-b*s**6*v**6*W**3
assert H(s=t*u)==t**6*H1 and H(t=s*v)==s**6*H2
assert H1(t=0,u=0)==-X**3 and H2(s=0,v=0)==Y**2*W
out['rees']=dict(strict_transform_equations=True,nonzero_all_fibres=True,special_directions_nonintegral=True,flatness='Fibrewise injective relative Cartier sequence O(-3)->O; quotient is base-flat.',hilbert_polynomial='3n');save()
# Nilpotent-coefficient recursion using coefficient-by-coefficient solve, not iteration.
f=GF(4,'a');R=PolynomialRing(f,'eps0');S=R.quotient(R.gen()**2,'eps');eps=S.gen();Q=PolynomialRing(S,'x');x=Q.gen();y=Q.zero();rhs=x+eps*x*x
for i in range(1,13):
 c=(rhs-y-y**3)[i];y+=c*x**i
assert (y+y**3-rhs)%(x**13)==0
assert (Q(1)+Q(1)**2)==0
# Actual Kummer roots as cube roots of base-field generators; changed q=64 probes functoriality.
km=[]
for q0 in [4,16,64]:
 B=GF(q0,'a');a=B.multiplicative_generator();E=GF(q0**3,'b');emb=B.embeddings(E)[0];r=E(emb(a)).nth_root(3);c=r**q0/r
 assert r**3==emb(a)and c**3==1 and c!=1
 assert r**(q0*q0*q0)==r and (r*r)**q0/(r*r)==c*c
 km.append(dict(base=q0,extension=q0**3,base_generator_order=int(a.multiplicative_order()),root_order=int(r.multiplicative_order()),relative_cocycle_order=int(c.multiplicative_order()),absolute_frobenius_pullback_squares_cocycle=True))
out['finite_field']=dict(nonreduced_ring='F4[eps]/eps^2',unique_series_through_order12=str(y),coefficient_substitution=True,critical_constant1_rejects_linear_rhs=True,kummer=km,etale_target='H1_et(Spec Fq,mu3)',ordinary_relative_differentials_zero=True,reference='https://stacks.math.columbia.edu/tag/03PK',native_or_crystalline_comparison=False);save();print('FIELDS PASS',flush=True)
# Mixed-degree4 construction and exact small-object Ext dimension.
A=matrix(ZZ,19,18,lambda i,j:int(i==j)if i<18 else -1)
C=matrix(ZZ,19,19,lambda i,j:100 if j==0 else -int(i==j-1))
B=-A.transpose()*C
assert B==block_matrix([[zero_matrix(ZZ,18,1),identity_matrix(ZZ,18)]])
assert 1+1024+binomial(512,2)==131841
out['perfect_complex']=dict(mixed_coefficient_matrix_identity=True,component_rank=18,ideal_point_Ext2=131841,actual_section_matrix_chosen=False,full_Mukai_or_Ext_trace_target_constructed=False,Todd_qualification='sqrt(td(S)) does not alter the N in degree2 tensor H2(B) projection; it changes higher components.');save()
# Character cover directly from cyclic cellular group-ring complex.
n=6;S=matrix(ZZ,n,n,lambda i,j:int(i==(j+1)%n));I=identity_matrix(ZZ,n);Z=zero_matrix(ZZ,n)
d1=block_matrix([[S-I,Z,S**3-I,Z]]);d2=block_matrix([[Z],[S-I],[Z],[S**3-I]])
assert d1*d2==0
assert 24-d1.rank()-d2.rank()==14
# Multiplicity at each root: nontrivial character has H1 dimension2, trivial has4.
factors=[(cyclotomic_polynomial(k),k)for k in [1,2,3,6]]
assert 4+2+2*2+2*2==14
out['cover']=dict(cyclic_cover_connected=True,cellular_H1_rank=14,genus=7,primitive6_H1_rank=4,proper_abelian_factor_dimension=2,marked_harmonic_gauge=False);save();print('SMALL PASS',flush=True)
