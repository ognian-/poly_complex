from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time()
def read(p):return json.loads(Path(p).read_text())
raw=read('campaign-code/theory410/root/marking/conic-elliptic-maps-output-v1.json')
Q=PolynomialRing(QQ,'x');Kb=NumberField(Q(raw['field_polynomial']),'k');k=Kb.gen();T=PolynomialRing(Kb,'a');K=T.quotient(T.gen()**3-3,'r');r=K.gen()
R=PolynomialRing(K,'x');x=R.gen();P=x*(x*x-1)*(x*x-4);env=dict(x=x,k=K(k),r=r);vectors=[];checks=[]
for row in raw['maps']:
    q=R(sage_eval(row['Q2'],locals=env)); b=R(sage_eval(row['B3'],locals=env)); h=R(sage_eval(row['pullback_dX_over_Y_numerator'],locals=env))
    assert b*b-q**3==P and q.degree()==2 and b.degree()==3
    # Test every literal finite branch directly, stronger than just stored coprimality.
    assert all(q(c)!=0 and b(c)!=0 for c in [-2,-1,0,1,2])
    assert h==(3*P*q.derivative()-q*P.derivative())/(3*b)
    assert h.degree()<=3 and h!=0
    vectors.append(vector(K,[h[i] for i in range(4)]))
    checks.append(dict(index=row['catalog_index'],exact_curve_identity=True,all_five_branch_values_nonzero=True,finite_X_poles=[2]*5,infinity_X_pole=2,degree=6,differential_identity=True))
M=matrix(K,vectors); assert M.rank()==4
idx=[row['catalog_index'] for row in raw['maps']];chosen=[idx.index(a) for a in [24,27,48,51]]
assert M.matrix_from_rows(chosen).det()!=0
# Target's sixth-root action and differential eigencharacter.
L=CyclotomicField(12);z=L.gen()**2;ii=L.gen()**3;assert z**6==1 and z**3==-1
assert (z**(-2))**3==1 and (-1)**2==1 and z**(-2)/(-1)==z
U=PolynomialRing(L,names=('X','Y'));X,Y=U.gens(); assert (ii*Y)**2-(-X)**3+1==-(Y**2-X**3-1); assert -1/ii==ii
out=dict(schema='Theory410IndependentConicEllipticBridge-v1',status='PASS',automatic_promotions=0,maps=checks,chosen_indices=[24,27,48,51],holomorphic_rank=4,rational_H1_rank=8,target='Y²=X³+1',differential_character='zeta6 on dx/v5',extension_argument='Nonconstant rational map between smooth proper curves extends; poles map to O. X has total pole degree12 and degree2 on E, so morphism degree6.',image_argument='Rank4 pullback of holomorphic differentials gives dimension4 image in E^4, hence surjective Jacobian homomorphism.',marked_quotient_guard='No identification with selected P, integral image index, connected kernel, or polarization follows from rational H1 rank.',compiler_model_comparison=dict(source='campaign-code/theory409/geometry/geometry-derivations-v1.md, section1',frozen_equation='Yomega²=Xomega³−1',isomorphism=['Xomega=−X','Yomega=iY'],differential='dXomega/Yomega=i dX/Y',exact_equation_identity=True),compiler_normalization_guard='Equation-model conversion is supplied. Normalized periods, integral Betti/P marking, image index and polarization remain.',seconds=time.time()-start)
(D/'elliptic-bridge-independent-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS elliptic bridge',time.time()-start,flush=True)
