"""Independent transcription of printed DGR sections and changed-fibre rank test."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent
# Different variable order and term order from the producer.
R=PolynomialRing(QQ,names=('P','p','Q','q'),order='lex');P,p,Q,q=R.gens()
H=p**2/2-P**2/6+q**3-3*q*Q**2/2+Q**3/2
G=p*P**3/9-P**4/18-3*Q**3*p**2/2-3*q*Q**2*p*P/2-3*Q**3*p*P/2-q**2*Q*P**2-q*Q**2*P**2+Q**3*P**2/2-3*q**3*Q**3/2+9*q**2*Q**4/8+9*q*Q**5/4-15*Q**6/8
ph=[R(1),Q,Q*p+2*q*P/3+Q*P/3,9*q*Q**2/2-9*Q**3/2+P**2,q**2*Q**2-q*Q**3/2-Q**4/2-2*Q*p*P/3-2*q*P**2/9-Q*P**2/9,3*q*Q**2*p/2+2*q**2*Q*P+q*Q**2*P/2-Q**3*P-p*P**2/3+P**3/9]
poisson=lambda f,g:f.derivative(p)*g.derivative(q)-f.derivative(q)*g.derivative(p)+f.derivative(P)*g.derivative(Q)-f.derivative(Q)*g.derivative(P)
identity=G*(Q-2*q)-2*H*Q*ph[3]/3-ph[2]*ph[5]+ph[3]*ph[4]/6
assert identity==0 and poisson(H,G)==0
W04=-poisson(H,ph[4]);assert W04==-Q**3*p/2-q*Q**2*P/2-P**3/27
psi=p*P+3*Q**3/2+3*q*Q**2/2-3*q**2*Q
prods=[ph[i]*ph[j]for i in range(6)for j in range(i,6)]
def rank(fs):
 mons=set(m for f in fs for m in f.monomials());mons=sorted(mons,key=str);return matrix(QQ,[[f.monomial_coefficient(m)for m in mons]for f in fs]).rank()
rows=[]
for h,g in [(1,1),(2,5)]:
 I=R.ideal(H-h,G-g);fs=[I.reduce(f)for f in prods+[q,P,psi,W04]]
 old=rank(fs[:24]);new=rank(fs[:21]+fs[22:25]);productrank=rank(fs[:21]);qrank=rank(fs[:22]);wrank=rank(fs[:21]+[-fs[22]/3])
 assert productrank==21 and old==23 and qrank==21 and new==24 and wrank==22
 assert g*(3*h*h+2*g)!=0
 rows.append(dict(H=h,G=g,product_rank=productrank,printed_24_list_rank=old,products_with_q_rank=qrank,corrected_24_list_rank=new,first_Wronskian_augmented_rank=wrank,smoothness_source_discriminant=g*(3*h*h+2*g)))
(D/'dgr-sections-review-output-v1.json').write_text(json.dumps(dict(schema='Theory430IndependentDGRSections-v1',status='PASS-WITH-SOURCE-CORRECTION',transcription='Independently read primary printed2982/2984 rendered pages and H/G on printed2976; opposite variable order and lex Groebner order.',universal_polynomial_identity_zero=True,poisson_commutator_zero=True,correction_W04=str(W04),fibres=rows,guard='This refutes the printed explicit basis assertion on these actual smooth fibers. It neither independently re-proves nor invalidates the source abstract abelian surface theorem. Repaired membership uses the source poleorder/flow identity; full compactified section theorem and global vectorfield extension are not rechecked here.',automatic_promotions=0),indent=2)+'\n');print('PASS DGR identity, source rank23 and corrected24 on2fibres',flush=True)
