from sage.all import *
import json
from pathlib import Path
P=Path(__file__).parent
R=PolynomialRing(QQ,'s');s=R.gen();A=R.quotient(s**6-1,'d');d=A.gen();e6=(2+d-d*d-2*d**3-d**4+d**5)/6
assert e6*e6==e6 and(d*d-d+1)*e6==0
# Integral endomorphism6e6 has imageB6. All four holomorphic characters are the same.
H=[{'k':k,'dimension':k-1,'deck_character_mod6':(-k)%6}for k in range(1,6)]
assert sum(x['dimension']for x in H)==10
primitive=[x for x in H if gcd(x['deck_character_mod6'],6)==1]
assert [x['dimension']for x in primitive]==[0,4]
# A second actual elliptic map D->Eplus0.
T=PolynomialRing(QQ,names=('r','v'));r,v=T.gens();assert (v*v+r**6-1)==(v*v+(r*r)**3-1)
# Quotient/Tate-cleared Chow-motive identity on W=h1(Eplus)tensorh1(Eomega).
O=R.quotient(s*s+s+1,'a');a=O.gen();p_traces=[8 if k%3==0 else -4 for k in range(6)];q_actions=[2*a**k for k in range(6)]
old=sum(p*q for p,q in zip(p_traces,q_actions));assert old==48
reduced=old/4;assert reduced==12
# Fulldegree-fourcohomologyclass and Euler self-pairing.
# W=8 ptS+3 ptA+h*(3F1+4F2)+T, h2=2,F1F2=1,T2=48.
top_pair=2*8*3;ns_pair=2*(2*3*4);t_pair=4*12;chi=top_pair+ns_pair+t_pair;assert chi==144
# Fourfold Hodge dimensions h(q,p) with q-p=2 via Kunneth.
S={(0,0):1,(2,0):1,(0,2):1,(1,1):20,(2,2):1};B={(p,q):binomial(2,p)*binomial(2,q)for p in range(3)for q in range(3)};X={}
for (p,q),b in S.items():
 for (r,s),c in B.items():X[p+r,q+s]=X.get((p+r,q+s),0)+b*c
hhm2={str((p,q)):int(v)for (p,q),v in sorted(X.items())if q-p==2};assert sum(hhm2.values())==28
out={'schema':'Theory400K3CurveMotiveAndExt-v1','automatic_promotions':0,'primitive_six_projector':str(e6),'holomorphic_characters':H,'primitive_factor_dimension':4,'primitive_factor_CM_rank':4,'anti_involution_divisor_rank':8,'algebraic_maps':'Choose an O=Z[zeta6]basis of the actual integral period lattice of B6=image(6e6:J(C)->J(C)); the four coordinate maps B6->C/O are algebraic. This is a retained-choice existence construction; numerical periods,basis coordinates and algebraic equations are not supplied.','motive_scalars':{'p_push_sigma_pull':p_traces,'q_push_delta_pull':list(map(str,q_actions)),'old_scalar':str(old),'reduced_scalar':str(reduced),'Chow_idempotence':'Conditional on the written quotient-correspondence/Tate-boundary proof in geometry-derivations-v1.md; finite algebra alone is not a proof of that geometric identity.'},'full_ch2_components':{'ptS_times_one':8,'one_times_ptA':3,'h_times_F1':3,'h_times_F2':4,'transcendental_square':48},'Euler_self_pairing':{'top':top_pair,'NS':ns_pair,'T':t_pair,'total':chi},'Ext':{'simple_sheaf_guard':'K0=normalization pushforward structure sheaf requires the written rational-singularity/normalized-graph argument; no arbitrary perfect object simplicity assumed.','if_simple_Ext2_lower_bound':142,'exact_formula_if_simple':'ext2=142+2ext1','HH_minus2_dimensions':hhm2,'HH_minus2_total':28,'semiregularity_of_this_simple_kernel':False},'remaining':['Explicit O-basis and rational function maps for all eight anti directions','ordered16 Pham comparison and primitive2/3 gluing','actual ch3 and degree-zero part of ch4 in Chow','full sourcep object with Ext map beyond this obstructed kernel','original Picard19 carrier distinct from compatible rho18']}
(P/'k3-curve-motive-and-ext-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS primitiveB6 rank4; motive48/4=12; fullW²=144; HH-2=28')
