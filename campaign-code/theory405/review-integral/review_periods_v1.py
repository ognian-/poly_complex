from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;src=json.load(open('campaign-code/theory405/integral-history/elliptic-periods-v1.json'));rows=[];CB=ComplexBallField(512);CC=ComplexField(320);P=PolynomialRing(QQ,'x');x=P.gen()
for r in src['rows']:
 a2,a4,a6=map(QQ,r['coefficients']);sg=-1 if r['curve']=='Eplus'else 1
 roots=sorted((x**3+a2*x*x+a4*x+a6).roots(QQbar,multiplicities=False),key=lambda a:(float(a.real()),float(a.imag())),reverse=True)
 e1,e2,e3=[CB(a+a2/3)for a in roots];scale=(e1-e3).sqrt();m=(e2-e3)/(e1-e3)
 w=[m.elliptic_k()/scale,CB.gen(0)*((1-m).elliptic_k())/scale]
 eta=[scale*m.elliptic_e()-e1*w[0],-CB.gen(0)*scale*(1-m).elliptic_e()-e3*w[1]]
 mat=matrix(CB,[[sg*4*t for t in w],[sg*(-h-a2*t/3)for h,t in zip(eta,w)]]);assert(mat.det()-2*CB.pi()*CB.gen(0)).contains_zero()and not mat.det().contains_zero()
 # Independent Sage/PARI elliptic lattice, then recover an integer symplectic basis change.
 basis=EllipticCurve(QQ,[0,a2,0,a4,a6]).period_lattice().basis(prec=320)
 B=matrix(RealField(320),[[CC(v).real()for v in basis],[CC(v).imag()for v in basis]]);change=[]
 for h in w:
  target=CC(2*h);coeff=B.solve_right(vector(RealField(320),[target.real(),target.imag()]));ints=vector(ZZ,[round(z)for z in coeff]);assert max(abs(coeff[i]-ints[i])for i in range(2))<RealField(320)(2)**(-290)
  assert abs(sum(CC(basis[i])*ints[i]for i in range(2))-target)<RealField(320)(2)**(-285);change.append(ints)
 C=matrix(ZZ,change).T;assert C.det()==1
 rows.append({'curve':r['curve'],'independent_lattice_basis_change':[[int(a)for a in rr]for rr in C.rows()],'det_basis_change':1,'512_bit_period_matrix':[[str(a)for a in rr]for rr in mat.rows()],'determinant':str(mat.det()),'independent_basis_comparison_bits':285})
out={'schema':'Theory405IndependentActualEllipticPeriodReview-v1','status':'PASS','rows':rows,'boundary':'Actual two elliptic Betti/de Rham bases only. No original Pham-to-elliptic marking inferred. PARI crosscheck is independent high-precision numerical reconstruction; 512-bit ball determinant is rigorous local special-function computation.','automatic_promotions':0};(D/'period-review-receipts-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent elliptic lattices and 512-bit period determinant',[(r['curve'],r['independent_lattice_basis_change'])for r in rows])
