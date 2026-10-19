"""Literal Shioda map from products of Aoki standard octic curves to Z_c."""
from sage.all import *
from pathlib import Path
import importlib.util,json,time
D=Path(__file__).resolve().parent;started=time.time()
sp=importlib.util.spec_from_file_location('ci',D/'check_complete_intersection_v1.py');ci=importlib.util.module_from_spec(sp);sp.loader.exec_module(ci)
L,R,x,F,z,c,sqrt2=ci.setup();ii=z**2
P=PolynomialRing(L,names=('a0','a1','a2','r','b0','b1','b2','ss','eta'));a0,a1,a2,r,b0,b1,b2,ss,eta=P.gens()
A=a0*a1;B=b0*b1;U=a0**4+a1**4;V=b0**4+b1**4
mapx=[ss*a0,ss*a1,ss*a2,eta*r*b0,eta*r*b1,eta*r*b2];ev=R.hom(mapx,P)
curveR=PolynomialRing(L,names=('u0','u1','u2','u3'));u0,u1,u2,u3=curveR.gens();rows=[]
for j,cc in enumerate([c,-c,ii*c,-ii*c]):
 t=cc**2/sqrt2
 src=P.ideal(a2**2-cc*A,U-ii*r**4,b2**2-cc*B,V+t*ss**4,eta**4-ii)
 fs=[x[2]**2-cc*x[0]*x[1],x[5]**2-cc*x[3]*x[4],x[0]**4+x[1]**4-t*(x[3]**4+x[4]**4)]
 assert all(src.reduce(ev(f))==0 for f in [F,*fs])
 curves=[]
 for tau in [ii,-t]:
  eqs=[u2**2-cc*u0*u1,u0**4+u1**4-tau*u3**4];I=curveR.ideal(eqs)
  FF=u0**8+u1**8-u2**8+u3**8;assert I.reduce(FF)==0
  jac=matrix(curveR,[[f.derivative(v)for v in curveR.gens()]for f in eqs])
  assert (I+curveR.ideal(jac.minors(2))).dimension()==0
  hp=I.hilbert_polynomial();assert hp[1]==8 and hp[0]==-8
  curves.append(dict(equations=list(map(str,eqs)),Hilbert_polynomial=str(hp),smooth_projective=True,genus=9))
 # A fixed eta with eta^8=-1 turns u2 into y3=eta*u2; then
 # (eta^2*c)^4=2, exactly Aoki's fourth-root-of-2 coefficient.
 assert (-1)*cc**4==2
 rows.append(dict(c=str(cc),t=str(t),source_curves=curves,target_equations=list(map(str,fs)),containment=True,
  generic_reconstruction='r=ss=1; lambda^4=i/U_target; a=lambda*x_left; b=lambda*x_right/eta',
  degree=4,coefficient_fourth_power_after_signed_conversion=2))
# Changed c→i*c is executed above. Hostile: eta^4=1 makes the signed-Fermat map invalid.
cc=c;t=cc**2/sqrt2
bad=P.ideal(a2**2-cc*A,U-ii*r**4,b2**2-cc*B,V+t*ss**4,eta**4-1)
wrong=bad.reduce(ev(F));assert wrong!=0
out=dict(schema='Theory435AokiShiodaActualSurfaceComparison-v1',status='PASS-EXPLICIT-MAP-COMPARISON',
 source=['Aoki1987 Some new algebraic cycles on Fermat varieties, DOI10.2969/jmsj/03930385',
         'Miranda-Movasati-Rufino-Villaflor2609.27301v2 Definition3.8 for p2,d8 and join/delete operations'],
 map='([a0:a1:a2:r],[b0:b1:b2:ss]) -> [ss*a0:ss*a1:ss*a2:eta*r*b0:eta*r*b1:eta*r*b2], eta^4=i',
 source_surfaces='a0^8+a1^8-a2^8+r^8=0 and b0^8+b1^8-b2^8+ss^8=0',rows=rows,
 proper_graph_pushforward='For each c, resolved graph pushforward of [C_c x D_c] equals4[Z_c], by the generic degree4 reconstruction.',
 comparison='Each source curve is an Aoki p2,d8 standard curve after diagonal phases and coordinate permutation; Z_c is its explicit Shioda product-image cycle.',
 nonclaim='Not a new algebraicity result for the character; no original24 marking and no unresolved rational-map pullback identity used.',
 hostile_eta4_equals1=dict(rejected=True,target_F_remainder=str(wrong)),
 authority='exact polynomial map checks plus written generic-degree proof, no formal verification',automatic_promotions=0,
 elapsed_seconds=time.time()-started)
(D/'aoki-shioda-map-comparison-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':out['status'],'elapsed_seconds':out['elapsed_seconds']},indent=2))
