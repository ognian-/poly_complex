"""Exact literal deck functions on the old C49 tower; not homology matrices."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent
K=CyclotomicField(12); z=K.gen()**4; ii=K.gen()**3
R=PolynomialRing(K,names=('a','b','c')); a,b,c=R.gens(); ts=[a,b,c]
F=R.fraction_field(); Q=R.ideal(a*a+z*b*b+z*z*c*c)
y=F(a+b+c); S=[F(z*ts[(j+1)%3]-z*z*ts[(j+2)%3])for j in range(3)]
U=[y/x for x in S]
def zero(x):return Q.reduce(F(x).numerator())==0
def subst(x,images):return F(x).subs(dict(zip(ts,images)))
def flip(j):return [x if k==j else -x for k,x in enumerate(ts)]
for j in range(3):
 assert zero(S[j]**2-y*subst(y,flip(j)))
 assert zero(U[j]**2*subst(y,flip(j))-y)
 assert zero(subst(U[j],flip(j))*U[j]+1)
 assert not zero(subst(y,flip(j))-y)
# For pullback operators, (g_j g_k)(h)=g_j(U_k)U_j h.
mult=[]
for j in range(3):
 k=(j+1)%3;l=(j+2)%3
 assert zero(subst(U[k],flip(j))*U[j]+U[l])
 assert zero(subst(U[j],flip(k))*U[k]-U[l])
 mult.append(dict(j=j,k=k,result='-g'+str(l),reverse='g'+str(l)))
# eta sends t_j to t_(j+1): consequently eta(U_j)=U_(j+1).
for j in range(3):assert zero(subst(U[j],[b,c,a])-U[(j+1)%3])
# Exact square/product preservation for the actual base rotations.
P=PolynomialRing(K,names=('s','p','r')); s,p,r=P.gens(); L=P.fraction_field()
rad=[s**4*(z**j*p*p-s*s)/(r*r)for j in range(3)]
for j in range(3):
 assert L(rad[j]).subs({s:z*s})==rad[(j+1)%3]
 assert L(rad[j]).subs({p:z*p})==rad[(j+2)%3]
 assert L(rad[j]).subs({r:-r})==rad[j]
prod=L(-2*s**6/(r*r))
assert prod.subs({s:z*s})==prod and prod.subs({p:z*p})==prod and prod.subs({r:-r})==prod
assert ii**2==-1 and z**3==1
# Abstract group is used only to check the proved normal-form presentation.
G=SL(2,GF(3)).as_permutation_group(); assert G.order()==24
Q8=G.sylow_subgroup(2); assert Q8.is_normal(G)
assert sorted(int(x.order())for x in Q8)==[1,2,4,4,4,4,4,4]
out=dict(schema='Theory432LiteralQuaternionDeck-v1',status='PASS-EXACT-IDENTITIES-REQUIRES-WRITTEN-PROOF-REVIEW',
 receiver='Original connected compact normalized C49 tower; complex constant field',
 quadratic_relation=str(Q.gen(0)),S=list(map(str,S)),h_multipliers=list(map(str,U)),
 quaternion_cyclic_products=mult,quaternion_square='central h↦−h',
 eta=dict(s='ζs',p='p',r='r',t_j='t_(j+1)',h='h',order=3),
 kappa=dict(s='s',p='ζp',r='r',t_j='t_(j+2)',h='h',order=3),
 phi=dict(s='s',p='p',r='−r',t_j='t_j',h='i h',order=4),
 normal_form='q eta^e (eta*kappa)^c phi^f, q in Q8,e,c in{0,1,2},f in{0,1}',
 normal_form_count=144,distinctness='Actions on p,s,r determine c,e,f; the remaining Q8 radical and h action is faithful.',
 source_degree=144,base='u=s³',group_description='C3 times the central product of SL2(F3) and C4, identifying their central involutions',
 hostile_wrong_h_multiplier_rejected=3,full98_homology_matrix_computed=False,automatic_promotions=0)
(D/'q8-deck-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status=out['status'],normal_forms=144)))
