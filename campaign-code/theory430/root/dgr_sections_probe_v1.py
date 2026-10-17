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
rows=[]
for h,g in [(1,1),(1,2)]:
 I=R.ideal(H-h,G-g);nf=[I.reduce(f)for f in products+extra]
 assert I.dimension()==2 and rank(nf[:21])==21 and rank(nf)==24
 assert rank(nf[:21]+[-nf[22]/3])==22
 rows.append(dict(h=h,g=g,source_smoothness_discriminant=g*(3*h*h+2*g),affine_dimension=int(I.dimension()),product_rank=21,with_three_extra_rank=24,first_H_Wronskian='-P/3',first_Wronskian_augmented_rank=22,source_products=[str(f)for f in products],extra_sections=[str(f)for f in extra],normal_forms=[str(f)for f in nf]))
out=dict(schema='Theory430DGRActualSections-v1',status='EXACT-COMPUTATION-PENDING-INDEPENDENT-REVIEW',primary_source='Semmel–vanStraten1211.6200v2 Sections6-7, a=0',poisson_commuting=True,H=str(H),G=str(G),linear_sections=[str(f)for f in phi],rows=rows,conclusion='On both actual smooth source fibres the21 products and3 extra functions are independent. The first Hamiltonian Wronskian is not in the quadratic product span; enlarging the section carrier is necessary.',guards=['Sourcepole-order theorem supplies section membership; exact quotient calculations supply independence and failure on the literal fibres.','No explicit DGR-to-original marking or rational coordinate comparison, fullprojective ideal transcription, or RDIC dynamics identification.','Established source obstruction implemented on changed actual inputs; no literature novelty or nativeatlasexecution claim.'],automatic_promotions=0,root_adjudicated=False)
(D/'dgr-sections-probe-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status=out['status'],fibres=2,products_rank=21,enlarged_rank=24,missing_Wronskian=True)))
