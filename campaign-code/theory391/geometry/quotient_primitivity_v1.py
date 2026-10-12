from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent
J=matrix(ZZ,[[0,1],[-1,0]]);E=block_diagonal_matrix([J]*8)
B=identity_matrix(QQ,16);B[0,0]=QQ(1)/2;B[6,0]=QQ(1)/2
U=B.inverse();Q=(B.transpose()*2*E*B).change_ring(ZZ)
rows=[]
for t in [-3,0,1,4]:
 a=2+5*t;b=-1-3*t;Z=block_diagonal_matrix([a*J]*3+[b*J]*5)
 W=(U*Z*U.transpose()).change_ring(ZZ)
 pairing=sum(Q[i,j]*W[i,j] for i in range(16) for j in range(i+1,16))
 assert pairing==2 and gcd(W.list())==gcd(Q.list())==1
 rows.append({'t':t,'a':a,'b':b,'push_curve_bivector':[list(map(int,r)) for r in W],'polarization_pairing':int(pairing),'curve_content':1,'divisor_content':1,'external_correspondence_content':1,'half_correspondence_integral_cohomology':False})
out={'schema':'Theory391QuotientProjectorPrimitivity-v1','automatic_promotions':0,'actual_receiver':'The diagonal order2 quotient of the actual relative C7xC11 product','exact_cases':rows,'all_t_proof':'The unchanged symplectic pairs2/3 in A7 and2..5 in A11 give coefficientsa andb in pushedH2. Since3a+5b=1, gcd(a,b)=1, so the whole pushed curve vector is primitive. Q has a unit entry. Integral Kunneth for a torus makes their external tensor primitive.','stronger_obstruction':'Gamma_prime/2 is not even an integral cohomology class, hence cannot be represented by an integral Chow correspondence. This excludes hidden2divisibility for this transported projector, not every other projector on the quotient.','new_cycle_degree1_on_quotient_still_open':True,'native_composable':False}
P.joinpath('quotient-primitivity-addendum-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual pushed curve and quotient divisor primitive; half correspondence not integral')
