"""Source2609.23941v1 graph/fiber NS constructor on actual marked quotient.
Invocation bash campaign-code/theory361/run-python.sh THIS_FILE
"""
from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;K=QQbar
E=EllipticCurve(K,[-1,0]);x3=(1+K(3).sqrt()*2/3).sqrt();P3=E(x3,(x3**3-x3).sqrt());P3.set_order(3);phi3=E.isogeny(P3);F=phi3.codomain();i=K.zeta(4)
def cm(P):return E(0)if P.is_zero()else E(-P[0],i*P[1])
Q3=phi3(cm(P3));Q3.set_order(3);eta3=F.isogeny(Q3)
def dual3(P):
 T=eta3(P);return E(0)if T.is_zero()else E(T[0]/9,T[1]/27)
def mu(P):return phi3(cm(dual3(P)))
x4=1+K(2).sqrt();P=E(x4,-(x4**3-x4).sqrt());R=-phi3(P);S=phi3(cm(P));T=2*R+2*S;T.set_order(2);eta=F.isogeny(T);G=eta.codomain();Q2=eta(2*R);assert not Q2.is_zero();Q2.set_order(2);eta2=G.isogeny(Q2)
assert eta2.codomain().a4()==16*F.a4() and eta2.codomain().a6()==64*F.a6()
def dual2(P):
 T=eta2(P);return F(0)if T.is_zero()else F(T[0]/4,T[1]/8)
def ph(P):return 2*mu(dual2(P))
def graph(P):return P,-ph(P)
checks=[]
for x in [2,3,5,7]:
 U=phi3(E(K(x),(K(x)**3-x).sqrt()));V=eta(U)
 assert dual2(V)==2*U and ph(V)==4*mu(U)
 assert graph(V)[1]==-ph(graph(V)[0]);checks.append(dict(x=x,dual2eta_equals2=True,graph_equals_minus_phi=True))
Mmu=matrix(ZZ,[[0,-9],[1,0]]);Md=matrix(ZZ,[[1,0],[1,2]]);M=2*Mmu*Md;assert M.det()==72
J=matrix(ZZ,[[0,1],[-1,0]]);Z=zero_matrix(ZZ,2);Kgraph=block_matrix([[M.T*J*M,M.T*J],[J*M,J]]) # graphofminusphi = pullbackofzero by(v+phi(u))
Kdiv=Kgraph+block_diagonal_matrix([-63*J,8*J]);old=json.load(open('campaign-code/theory422/integral-history/central-polarization-transport-v1.json'));target=matrix(QQ,old['target_Riemann_form']);assert Kdiv==target
Kbad=block_matrix([[M.T*J*M,-M.T*J],[-J*M,J]])+block_diagonal_matrix([-63*J,8*J]);assert Kbad!=target
assert Kdiv!=block_diagonal_matrix([J,J]);assert Kdiv.det()==81
Jc=matrix(QQ,old['target_complex_structure']);H=Kdiv*Jc;assert H==H.T and all(H[:j,:j].det()>0 for j in range(1,5))
# Exact local graph equations through four Velu/group stages. Each is algebraic over the pinned embeddings.
def alg(a):return dict(minpoly=str(a.minpoly()),embedding=str(a.n(160)))
def velu(C,Q,deg,name,scale=(1,1)):
 r=Q[0];t=3*r*r+C.a4();y2=Q[1]**2
 return dict(name=name,degree=deg,source_a4=alg(C.a4()),source_a6=alg(C.a6()),r=alg(r),t=alg(t),y2=alg(y2),equations=['(X-x)*(x-r)-t','(Y-y)*(x-r)^2+y*t']if deg==2 else ['(X-x)*(x-r)^2-2*t*(x-r)-4*y2','(Y-y)*(x-r)^3+2*y*t*(x-r)+8*y*y2'],denominator='x-r',postscale=list(scale))
stages=[velu(G,Q2,2,'dualeta_normalized_then_scale',(4,8)),velu(F,Q3,3,'dualphi3_normalized_then_scale',(9,27)),dict(name='CMi',equations=['X+x','Y-i*y'],degree=1),velu(E,P3,3,'phi3'),dict(name='negative_doubling',degree=4,equations=['ell*(2*y)-(3*x^2+a4F)','X-ell^2+2*x','Y-y+ell*(x-X)'],denominator='2*y')]
# Source graph intersection formula onactual D(9,9,phi): degree72, square18.
out=dict(schema='Theory423ActualCentralGraphDivisor-v1',status='PASS-EXPLICIT-ALGEBRAIC-CARTIER-DIVISOR',automatic_promotions=0,root_adjudicated=False,receiver='Actualmarkedcentralvector1,2,2 quotientG×F with retained complex embeddings andKmatrix.',source='2609.23941v1 arxiv.tex1347-1367 mainisomorphism/intersectionoftwodivisors; generalproduct theorem only.',Hom='phi=[2]∘mu∘dual(eta):G→F',Hom_degree=72,Hom_period_matrix=[list(map(int,r))for r in M],divisor='D=Gamma_(−phi)−63({0G}×F)+8(G×{0F})',NS_coordinates=[9,9,'phi'],Riemann_form=[list(map(int,r))for r in Kdiv],self_intersection=18,polarization_type=[1,9],ample=True,degree_of_associated_polarization=81,h0=9,graph_stages=stages,graph_ideal_description='On the dense affine chart impose each source/target Weierstrass equation and the displayed stages, with named output/input identifications and scale divisions. Saturate by product of all displayed denominators; eliminate intermediatecoordinates and take multiprojectiveclosure. This is the graph of the actual morphism −phi, not all raw cleared-denominator components. Γ is smoothisomorphictoG; fibers are actualCartierdivisors.',changed_points=checks,wrong_graph_sign_rejected=True,principal_product_rejected=True,guards=['SignedCartier divisor determinesactualamplelinebundle andprescribedNSclass; displayed expression itself isnot effective.','h0=9 usesstandardamplelinebundle RiemannRoch/Kodaira vanishing incharacteristic0, not an explicitlycomputedbasis.','No Pic0normalization/canonicaltheta section, projectiveembedding, rationaldescent or originalE²/Work2comparison asserted.','The saturated graph ideal is specified compositionally; expanded eliminationideal not computed.'],remaining='Construct explicitglobal sections/effective representative orprojective equations; compare originalE²/Work2/V/K/L markedperiod/cupdata, preservePic0normalization and threecenterbundle.')
(D/'central-divisor-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual degree72 graph divisor D²18 type1,9 h0=9')
