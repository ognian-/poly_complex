"""Execute the DGR source section-generation obstruction on two actual fibres."""
from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent
R=PolynomialRing(QQ,names=('q','Q','p','P'),order='degrevlex');q,Q,p,P=R.gens()
H=(p*p-P*P/3)/2+q**3-QQ(3)/2*q*Q**2+Q**3/2
G=(p-P/2)*P**3/9-QQ(3)/2*Q**3*p*p-QQ(3)/2*q*Q**2*p*P-QQ(3)/2*Q**3*p*P+(-q*q*Q-q*Q**2+Q**3/2)*P**2-QQ(3)/2*q**3*Q**3+QQ(9)/8*q*q*Q**4+QQ(9)/4*q*Q**5-QQ(15)/8*Q**6
def bracket(f,g):return f.derivative(p)*g.derivative(q)+f.derivative(P)*g.derivative(Q)-f.derivative(q)*g.derivative(p)-f.derivative(Q)*g.derivative(P)
assert bracket(H,G)==0
phi=[R(1),Q,Q*p+QQ(2)/3*q*P+Q*P/3,QQ(9)/2*q*Q**2-QQ(9)/2*Q**3+P**2,q*q*Q**2-q*Q**3/2-Q**4/2-QQ(2)/3*Q*p*P-QQ(2)/9*q*P**2-Q*P**2/9,QQ(3)/2*q*Q**2*p+2*q*q*Q*P+q*Q**2*P/2-Q**3*P-p*P**2/3+P**3/9]
products=[phi[i]*phi[j]for i in range(6)for j in range(i,6)]
extra=[q,P,p*P+QQ(3)/2*Q**3+QQ(3)/2*q*Q**2-3*q*q*Q]
assert bracket(H,phi[1])*phi[0]-bracket(H,phi[0])*phi[1]==-P/3
def rank(fs):
 mon=sorted(set(m for f in fs for m in f.monomials()),key=str)
 return matrix(QQ,[[f.monomial_coefficient(m)for m in mon]for f in fs]).rank()
# Preserve the source's proposed basis failure and construct a replacement.
relation=G*(Q-2*q)-QQ(2)/3*H*Q*phi[3]-phi[2]*phi[5]+phi[3]*phi[4]/6
assert relation==0
W04=-bracket(H,phi[4]);assert W04==-Q**3*p/2-q*Q**2*P/2-P**3/27
rows=[]
for h,g in [(1,1),(1,2),(2,3),(0,1)]:
 I=R.ideal(H-h,G-g);nf=[I.reduce(f)for f in products+extra];repaired=products+[P,extra[2],W04];rf=[I.reduce(f)for f in repaired]
 assert I.dimension()==2 and rank(nf[:21])==21 and rank(nf)==23 and rank(rf)==24
 assert rank(nf[:21]+[-nf[22]/3])==22
 rel=I.reduce(g*(Q-2*q)-QQ(2)/3*h*Q*phi[3]-phi[2]*phi[5]+phi[3]*phi[4]/6);assert rel==0
 rows.append(dict(h=h,g=g,source_smoothness_discriminant=g*(3*h*h+2*g),affine_dimension=int(I.dimension()),product_rank=21,printed_section_list_rank=23,repaired_section_list_rank=24,first_H_Wronskian='-P/3',first_Wronskian_augmented_rank=22,printed_list_normal_forms=[str(f)for f in nf],repaired_list_normal_forms=[str(f)for f in rf]))
out=dict(schema='Theory430DGRActualSections-v2',status='EXACT-SOURCE-BASIS-CORRECTION-PENDING-INDEPENDENT-REVIEW',primary_source='Semmel–vanStraten1211.6200v2 Sections6-7, a=0',poisson_commuting=True,H=str(H),G=str(G),linear_sections=[str(f)for f in phi],printed_extra_sections=[str(f)for f in extra],exact_universal_relation='G*(Q-2q)-(2H/3)*Q*phi3-phi2*phi5+phi3*phi4/6=0',universal_identity_verified=True,replacement_for_q=str(W04),replacement_pole_bound='Derivative along theHamiltonian Laurentparameter ofphi4, which haspole<=1, haspole<=2.',rows=rows,conclusion='Theprinted21products+q,P,psi23 have rank23. Replaceq byW04; allfour tested smoothfibres have rank24. P/3 is a literal missedHamiltonianWronskian. Genericopen independence follows from one nonzero finite matrixminor; fullparameter exceptional set notyetclassified.',guards=['Sourcepole-order mechanism supplies sectionmembership; exactquotient calculations supply ranks and identity.','No change to theabstractpolarizedisomorphism proof; literal DGR/originalmarking and completeprojectiveequations stillpending.','V1 expectedrank24 assertion failed and is preserved; its exploratory failed JSON prediction fields have no authority.','No globalclaim that the replacement is a basis at every smoothparameter; no formal/nativepromotion.'],automatic_promotions=0,root_adjudicated=False)
(D/'dgr-sections-probe-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status=out['status'],fibres=4,products_rank=21,printed_rank=23,repaired_rank=24)))
