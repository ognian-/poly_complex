"""Actual marked order-eight central quotient via an elliptic endomorphism graph.
Public invocation: bash campaign-code/theory361/run-python.sh THIS_FILE
The output is an exact QQbar instance, not a rational-field descent claim.
"""
from sage.all import *
from pathlib import Path
from itertools import product
import json,hashlib
D=Path(__file__).parent;K=QQbar;E=EllipticCurve(K,[-1,0]);x3=(1+K(3).sqrt()*2/3).sqrt();P3=E(x3,(x3**3-x3).sqrt());P3.set_order(3);phi=E.isogeny(P3);F=phi.codomain();i=K.zeta(4)
def cm(P):return E(0) if P==E(0) else E(-P[0],i*P[1])
Q3=phi(cm(P3));Q3.set_order(3);eta3=F.isogeny(Q3);assert eta3.codomain().a_invariants()==(0,0,0,-81,0)
def dual(P):
 T=eta3(P);return E(0) if T.is_zero() else E(T[0]/9,T[1]/27)
def mu(P):return phi(cm(dual(P)))
x4=1+K(2).sqrt();P=E(x4,-(x4**3-x4).sqrt());R=-phi(P);S=phi(cm(P));T=2*R+2*S;T.set_order(2);eta=F.isogeny(T);G=eta.codomain()
assert mu(R)==S and mu(S)==-R
old=json.load(open('campaign-code/theory421/integral-history/central-marked-four-torsion-v1.json'));ker=[]
for row in old['marked_kernel']:
 a,b,c,d=[int(4*QQ(z))for z in row['period_coordinates']];U=a*R+b*S;V=c*R+d*S;assert V==mu(U);assert eta(2*U)==G(0);ker.append((U,V))
def point(a,b):return a*R+b*S
def f(U,V):return eta(2*U),V-mu(U)
# Exhaust the entire actual 4-torsion square: kernel exactly eight, not merely containment.
found=[]
for a,b,c,d in product(range(4),repeat=4):
 U,V=point(a,b),point(c,d)
 if f(U,V)==(G(0),F(0)):found.append([a,b,c,d])
assert len(found)==8
expected=[[int(4*QQ(z))for z in row['period_coordinates']]for row in old['marked_kernel']];assert sorted(found)==sorted(expected)
# Changed inputs beyond torsion: explicit points on Ei transported to F, with all eight translations checked.
U=phi(E(K(2),K(6).sqrt()));V=phi(E(K(3),K(24).sqrt()));image=f(U,V)
assert all(f(U+A,V+B)==image for A,B in ker)
assert mu(mu(U))==-9*U and dual(phi(E(K(2),K(6).sqrt())))==3*E(K(2),K(6).sqrt())
# Marking hostile: replacing mu by identity preserves neither the marked kernel nor the surface map.
bad=[j for j,(A,B)in enumerate(ker)if B-A!=F(0)];assert bad
jF=F.j_invariant();jG=G.j_invariant();assert jF!=jG and jF+jG==153542016 and jF*jG==-1790957481984
# Algebraic coefficients encoded by minimal polynomial + isolated embedding, rational maps retained symbolically.
def alg(x):return dict(minpoly=str(x.minpoly()),embedding=str(x.n(160)))
def enc(P):return dict(infinity=True)if P.is_zero()else dict(infinity=False,xy=[alg(x)for x in P.xy()])
def velu_data(C,Q,degree):
 r=Q[0];y2=Q[1]**2;t=3*r*r+C.a4()
 return dict(degree=degree,r=alg(r),t=alg(t),y_squared=alg(y2),X='x+t/(x-r)' if degree==2 else 'x+2t/(x-r)+4y_squared/(x-r)^2',Y='y*(1-t/(x-r)^2)' if degree==2 else 'y*(1-2t/(x-r)^2-8y_squared/(x-r)^3)')
def velu_eval(C,Q,degree,W,target):
 if W.is_zero()or W[0]==Q[0]:return target(0)
 x,y=W.xy();r=Q[0];y2=Q[1]**2;t=3*r*r+C.a4();d=x-r
 if degree==2:return target(x+t/d,y*(1-t/d**2))
 return target(x+2*t/d+4*y2/d**2,y*(1-2*t/d**2-8*y2/d**3))
for W in [E(K(2),K(6).sqrt()),E(K(3),K(24).sqrt())]:assert velu_eval(E,P3,3,W,F)==phi(W)
for W in [U,V,R,S,R+S]:
 assert velu_eval(F,T,2,W,G)==eta(W)
 assert velu_eval(F,Q3,3,W,eta3.codomain())==eta3(W)
out=dict(schema='Theory422CentralGraphQuotient-v1',status='PASS-EXACT-QQBAR-INSTANCE',automatic_promotions=0,root_adjudicated=False,receiver='Actual marked central vector(1,2,2) surface; F=Ei/<positive-real3torsion>, retained period basis(1,3i).',source='2609.09509v2 lines587-593 finite stable subgroup→isogeny; exact graph splitting and CMendomorphism locally reconstructed. No application of source rational graph classification.',field='QQbar with pinned complex embeddings; no Q-descent asserted',CM_j_F=alg(jF),CM_j_G=alg(jG),CM_j_sum=153542016,CM_j_product=-1790957481984,distinct_elliptic_factors=True,source_curve_a_invariants=[alg(a)for a in F.a_invariants()],quotient_first_factor_a_invariants=[alg(a)for a in G.a_invariants()],quotient_surface_equations=['Y1^2=X1^3+a4(G)*X1+a6(G)','Y2^2=X2^3+a4(F)*X2+a6(F)'],map='(U,V)↦(eta(2U),V−mu(U)); mu=phi∘[(x,y)↦(−x,iy)]∘dual(phi), eta quotient by2R+2S',map_degree=8,endomorphism_degree=9,endomorphism_square='mu²=[−9]',mu_on_marked4torsion={'R':'S','S':'−R'},eta_kernel=enc(T),eta_rational_maps=velu_data(F,T,2),phi_rational_maps=velu_data(E,P3,3),dual_phi_rational_maps=dict(normalized_degree3=velu_data(F,Q3,3),postcomposition='(x,y)↦(x/9,y/27)'),kernel_exhaustion=found,kernel_graph_domain='H=<R+S,2S>=[2]^-1<2R+2S>',changed_non_torsion_input=[enc(U),enc(V)],changed_image=[enc(x)for x in image],all8translations_preserve_changed_image=True,hostile_identity_mu_failed_kernel_indices=bad,polarization_type=[1,9],polarization_guard='Unpolarized target is a product. Transport the original type(1,9) polarization through this isomorphism; no principal or product-polarization identification.',proof='mu has derivative3i and degree9, and muR=S,muS=−R on retained4torsion. The actual K equals graph(mu|H). Triangular automorphism(U,V)↦(U,V−muU) sends K toH×0. eta∘[2] has degree8 and kernelH. Therefore the displayed degree8 surface homomorphism has kernel exactlyK and induces an algebraic isomorphism of the actual quotient withG×F. Completeness uses degree8 as well as all256four-torsion pairs. It retains all branch labels.',remaining='OriginalE²/Work2/V/K/L period/cochain comparison, actual explicit transported polarization divisor and fullthree-center bundle remain. No arbitrary period matrix substituted.')
(D/'central-graph-quotient-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS degree8 exact marked quotient GxF, all256 torsion pairs,8 non-torsion translate checks')
