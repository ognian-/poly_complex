from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();rows=[]
for kval,lval in [(1,1),(QQ(3)/2,QQ(4)/3)]:
 R=PolynomialRing(QQ,6,'x');x0,x1,x2,x3,x4,x5=R.gens();A=x0*x1;B=x3*x4;U=x0**4+x1**4;V=x3**4+x4**4;C=x2**4;DD=x5**4;K=kval**2*A*A;L=lval**2*B*B
 F=U*U-K*K+V*V-L*L-C*C-DD*DD;q1=kval*A*x5*x5-lval*B*x2*x2;q3=K*K-V*V+L*L;qplus=K*U-C*V;qminus=K*U+C*V
 loc=R.ideal(prod(R.gens()));Sp=R.ideal([q1,q3,qplus]).saturation(loc)[0];Sm=R.ideal([q1,q3,qminus]).saturation(loc)[0];J=R.ideal([F,q1,q3]);union=Sp.intersection(Sm)
 hp=[I.hilbert_polynomial()for I in [Sp,Sm,J,union]]
 equal=J==union
 assert all(I.reduce(F)==0 for I in [Sp,Sm]);assert Sp!=Sm
 print('residual',kval,lval,'hp',hp,'equal',equal,'sec',time.time()-start,flush=True)
 # Cartier intersection may include an exceptional boundary; retain its exact quotient if so.
 residual=J.quotient(union)
 rows.append(dict(k=str(kval),l=str(lval),s=str(2-kval**4),t=str(2-lval**4),F=str(F),divisors=[str(q1),str(q3)],plus_generators=list(map(str,Sp.gens())),minus_generators=list(map(str,Sm.gens())),hilbert_polynomials=list(map(str,hp)),degrees=[int(2*h[2])for h in hp],scheme_union_equals_complete_intersection=equal,extra_boundary_quotient=list(map(str,residual.gens())),generic_identity='K²F=(KU-CV)(KU+CV)-(C²+K²)Q3-Q1(kAx5²+lBx2²)(KD+LC)',guard='Exact named fibers only; radicality and geometric irreducibility are separate from ideal equality. Degree and multiplicity statements require receiver-local proof.'))
 (D/'octic-residual-output-v1.json').write_text(json.dumps(dict(schema='Theory431OcticResidualIntersection-v1',rows=rows,automatic_promotions=0,root_adjudicated=False,seconds=time.time()-start),indent=2)+'\n')
