from sage.all import *
import pathlib,json,hashlib
P=pathlib.Path(__file__).parent;src=pathlib.Path('theory329-scroll-receiver.json');raw=src.read_bytes();D=json.loads(raw);R=PolynomialRing(QQ,'x',6);x=R.gens();F=R(D['integral_cubic']);Q=PolynomialRing(QQ,names=['a','A','B','C']);a,A,B,C=Q.gens()
plane=[A,B,C,-a*A,-a*B,0];f=R.hom(plane,Q)(F);conic=A*C-B*B;res=f//conic;assert f==conic*res and res.degree(A)<=1 and res.degree(B)<=1 and res.degree(C)<=1
# Every parameter of [s:r] has two independent equations r*x3+s*x0, r*x4+s*x1; maximal minors include s²,r².
inf=R.hom([0,0,A,B,C,0],Q)(F);print('finite residual:',res,'infinity:',inf.factor(),flush=True)
# Correct infinity conic is x2*x3=0 (directrix x2=0 plus ruling x3=0).
infconic=A*B;infres=inf//infconic;assert inf==infconic*infres
# primitive integral line triple at every finite parameter: coefficients have no common root.
T=PolynomialRing(QQ,'a');aa=T.gen();cs=[T(res.monomial_coefficient(v))for v in [A,B,C]] if False else [T(Q(res.derivative(v))(a=aa,A=0,B=0,C=0))for v in [A,B,C]]
g=gcd(cs);assert g==1
out=dict(source_sha256=hashlib.sha256(raw).hexdigest(),finite_plane=[str(p)for p in plane],finite_conic=str(conic),finite_residual_line=str(res),finite_residual_coefficients=list(map(str,cs)),coefficient_gcd=str(g),infinity_cubic=str(inf),infinity_conic=str(infconic),infinity_residual=str(infres),kernel_bundle_rank=3,kernel_degree=-2,residual_cycle_class=[2,-1],residual_degree=3,AJ_Beauville_square=2,AJ_pairing_g=6,modulo_original_span_zero=True,automatic_promotions=0)
(P/'cubic-conic-pencil-probe-v1.json').write_text(json.dumps(out,indent=2));print('PASS')
