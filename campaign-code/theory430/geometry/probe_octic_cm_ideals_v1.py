from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();R=PolynomialRing(QQ,names=('x0','x1','x2','x3','x4','x5','k','l','ee','ff'));x0,x1,x2,x3,x4,x5,k,l,ee,ff=R.gens();A=x0*x1;B=x3*x4;U=x0**4+ee*x1**4;V=x3**4+ff*x4**4;C=x2**4;DD=x5**4;K=k*k*A*A;L=l*l*B*B;Q1=k*A*x5*x5-l*B*x2*x2;Q2=K*U-C*V;Q3=K*K-V*V+L*L;F=U*U-K*K+V*V-L*L-C*C-DD*DD
assert K*K*F==Q2*(K*U+C*V)-(C*C+K*K)*Q3-Q1*(k*A*x5*x5+l*B*x2*x2)*(K*DD+L*C)
chars=json.load(open('campaign-code/theory428/geometry/octic-constant-geometry-output-v1.json'))['constant_characters'];cm=[r for r in chars if r['surface_beta'][0]]
for r in cm:
 a=r['alpha'];assert (a[0]+a[1])%8!=0 and(a[3]+a[4])%8!=0
rows=[]
for kval,lval in [(1,1),(2,3)]:
 S=PolynomialRing(QQ,6,'x');xs=S.gens();ev=R.hom(list(xs)+[S(kval),S(lval),S(1),S(1)],S);qs=list(map(ev,[Q1,Q2,Q3]));I=S.ideal(qs);sat=I.saturation(S.ideal(prod(xs)))[0];hp=sat.hilbert_polynomial();assert sat.dimension()==3;assert sat.reduce(ev(F))==0
 rows.append(dict(k=kval,l=lval,s=2-kval**4,t=2-lval**4,e=1,f=1,homogeneous_native_equations=list(map(str,qs)),saturation_by=str(prod(xs)),saturated_generators=list(map(str,sat.gens())),Hilbert_polynomial=str(hp),projective_dimension=2,degree=int(2*hp[2]),F_in_saturated_ideal=True));print('nativeCMcandidate',kval,lval,'hp',hp,time.time()-start,flush=True)
out=dict(schema='Theory430OcticCMCorrespondenceNativeIdeals-v1',status='PASS-NEW-NATIVE-SURFACES-PENDING-MARKED-SPAN',general_equations=list(map(str,[Q1,Q2,Q3])),parameter_relation='k4=2e-s,l4=2f-t,e²=f²=1;k,l nonzero; saturate by productx_i',containment_identity=str(K*K*F),certificate='K²F=Q2(KU+CV)−(C²+K²)Q3−Q1(kAx5²+lBx2²)(KD+LC)',changed_valid_native_receivers=rows,construction='Pull back twoactualelliptic diagonalcorrespondences along C_s→E_k andC_t→E_l, C4quotient(a,c)↦(a,c²), then theactualC4²→T4←T8 domination andnativeocticmap. On thedensechart theeliminationyieldsthethreeequationsabove.',four_CM_outside_full_binary_plane_span=cm,plane_language_support='Every512binary-pairplane determinant has exponentpair sums6,6,6; allfourCMcharacters violatefirsttwosums.',degree_bound_unsaturated=256,remaining='Compute centralmarked primitiveclasses andtheircoefficientmatrix againsttheactualoldfourCMclasses; provewhichprojectedcombinations spanandretainexceptionalcorrections,multiplicities,degree anddescent. Theprintedidealsalone donot yetcompletefouroldCMinverseclasses.',hostile='k0 orl0 leaves theellipticquotient singular andinvalidates localization;F cannotbeclaimedin theunsaturatedideal merelyfrom K²F membership.',automatic_promotions=0,root_adjudicated=False)
(D/'octic-cm-ideals-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS nativeCMcorrespondenceideals, nooldmarkingclaim')
