"""Independent scheme-theoretic reconstruction of bounded octic claims."""
from sage.all import *
from pathlib import Path
from itertools import product,combinations
import json,time
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).parent;start=time.time()
P=PolynomialRing(QQ,['A','B','U','V','C','D','k','l']);A,B,U,V,C,DD,k,l=P.gens();K=k*k*A*A;L=l*l*B*B
F=U*U-K*K+V*V-L*L-C*C-DD*DD;q1sq=K*DD-L*C;q3=K*K-V*V+L*L
assert K*K*F==(K*U-C*V)*(K*U+C*V)-(C*C+K*K)*q3-q1sq*(K*DD+L*C)
P=PolynomialRing(QQ,'a');K0=NumberField(P.gen()**4-2,'a');P=PolynomialRing(K0,'i');rel=K0.extension(P.gen()**2+1,'i');Field=rel.absolute_field('b');back,forward=Field.structure();a=forward(rel(K0.gen()));ii=forward(rel.gen());z=(1+ii)/a**2
R=PolynomialRing(Field,6,'x');x0,x1,x2,x3,x4,x5=R.gens();A=x0*x1;B=x3*x4;C=x2**4;DD=x5**4;F=x0**8+x1**8-x2**8+x3**8+x4**8-x5**8;torus=R.ideal(prod(R.gens()));rows=[]
for e,f in product([1,-1],repeat=2):
    kk=a if e==1 else a*z;ll=a if f==1 else a*z;K=kk**2*A*A;L=ll**2*B*B;U=x0**4+e*x1**4;V=x3**4+f*x4**4
    q1=kk*A*x5*x5-ll*B*x2*x2;q3=K*K-V*V+L*L;rawplus=[q1,q3,K*U-C*V];rawminus=[q1,q3,K*U+C*V]
    plus=R.ideal(rawplus).saturation(torus)[0];minus=R.ideal(rawminus).saturation(torus)[0];intersection=plus.intersection(minus);complete=R.ideal(F,q1,q3)
    assert intersection==complete and plus!=minus
    assert plus.dimension()==minus.dimension()==complete.dimension()==3
    assert plus.hilbert_polynomial()==minus.hilbert_polynomial()
    assert plus.hilbert_polynomial()[2]==64 and complete.hilbert_polynomial()[2]==128
    # A common surface component would leave cone dimension3 in plus+minus.
    shared=(plus+minus).dimension();assert shared<=2
    for ideal,eq in [(plus,rawplus),(minus,rawminus)]:
        jac=matrix(R,[[f.derivative(x) for x in R.gens()] for f in eq]);sing=(ideal+R.ideal(jac.minors(3))).saturation(torus)[0];assert sing==R.ideal(1)
    # Actual equations remain saturated, not merely their Hilbert polynomial.
    assert plus.saturation(torus)[0]==plus and minus.saturation(torus)[0]==minus
    rows.append({'sector':[e,f],'component_degrees':[128,128],'union_degree':256,'shared_cone_dimension':int(shared),'torus_smooth':True,'union_ideal_exact':True,'cycle_sum':'32 h^2','component_irreducibility':'not asserted'})
    if e==1 and f==1:first=plus
# Check a phase translate actually has excess dimension, with exact positive HP.
ev=R.hom([x*z**w for x,w in zip(R.gens(),[0,0,1,0,0,0])],R);other=R.ideal([ev(f) for f in first.gens()]);excess=first+other;assert excess.dimension()==2 and excess.hilbert_polynomial().degree()==1
resolution=first.free_resolution();assert len(resolution)==5
# Independent finite diagonal group enumeration and character filtering.
group=[]
for tail in product(range(8),repeat=5):
    w=(0,)+tail
    equations=[2*(w[0]-w[1]),2*(w[3]-w[4]),w[0]+w[1]+2*w[5]-w[3]-w[4]-2*w[2],6*w[0]+2*w[1]-4*w[2]-4*w[3]]
    # First equalities compare fourth powers, so require 4*(w0-w1)=0 mod8.
    equations[0]=4*(w[0]-w[1]);equations[1]=4*(w[3]-w[4])
    if all(e%8==0 for e in equations):group.append(w)
assert len(group)==1024
# Filter all characters against every group element, using early short-circuiting.
chars=[a for a in product(range(1,8),repeat=6) if sum(a)==24 and all(sum(x*y for x,y in zip(a,w))%8==0 for w in group)]
assert len(chars)==14
assert all(not((a[0]+a[1])%8==0 and (a[2]+a[5])%8==0 and (a[3]+a[4])%8==0) for a in chars)
candidate=json.loads((ROOT/'campaign-code/theory431/geometry/octic-central-output-v1.json').read_text());assert set(chars)==set(map(tuple,candidate['Hodge22_characters_allowed_by_subgroup']))
out={'schema':'Theory431IndependentOcticReview-v1','status':'PASS','universal_factor_identity':True,'rows':rows,'one_actual_excess_intersection':str(excess.hilbert_polynomial()),'affine_ring_resolution_length':len(resolution),'stabilizer_order':len(group),'necessary_Hodge_characters':chars,'individual_character_coefficients':'not calculated','finite_length_pairing_hostile':True,'seconds':time.time()-start,'automatic_promotions':0}
(D/'octic-review-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent octic',time.time()-start)
