from pathlib import Path
from fractions import Fraction as Q
import json,sympy as s
D=Path(__file__).parent;old=json.load(open('campaign-code/theory392/integral-history/new-outside-cylinder-route-v1.json'));conds={int(k):v for k,v in old['conditions'].items()};p=Q(4,9);q=1-p
# Branch1 isleft interval[0,p), branch0 isright[p,1).
def interval(bits):
 lo,hi=Q(0),Q(1)
 for b in reversed(bits):
  lo,hi=(p*lo,p*hi)if b else(p+q*lo,p+q*hi)
 return lo,hi
future=interval([conds[k]for k in range(13)]);past=interval([conds[-k]for k in range(1,12)]);mass=(future[1]-future[0])*(past[1]-past[0]);assert mass==Q(old['mass'])
z,u,h=s.symbols('z u h');Fz=s.Rational(15,16)*(z-s.Rational(2,3)*z**3+z**5/5+s.Rational(8,15));Fu=s.Rational(3,4)*(u-u**3/3+s.Rational(2,3));rho=s.Rational(45,128)*(1-z*z)**2*(1-u*u);assert s.expand(s.diff(Fz,z)*s.diff(Fu,u)/2-rho)==0
assert Fz.subs(z,-1)==Fu.subs(u,-1)==0 and Fz.subs(z,1)==Fu.subs(u,1)==1
# Nonlinear event cut inside a new cylinder, avoiding an inherited symmetryevent.
cut=(future[0]+2*future[1])/3;child=(cut-future[0])*(past[1]-past[0]);assert child==mass*Q(2,3)
checks=[]
for bit in[1,0]:
 sx,tx=(1/p,0)if bit else(1/q,-p/q);sy,ty=(p,0)if bit else(q,p);assert sx*sy==1;checks.append(dict(bit=bit,x_affine=[str(sx),str(tx)],y_affine=[str(sy),str(ty)],Jacobian=1))
o=dict(schema='Theory394PositiveVolumeBernoulliCoding-v1',tests=[6,7],source_actions=[15,16,17,22,33],original_density=str(rho),domain='(-1,1)^3; independenthuniform',CDFs=[str(Fz),str(Fu)],new_cylinder_conditions=old['conditions'],future_interval=list(map(str,future)),past_interval=list(map(str,past)),physical_preimage='Fz(z) inIfuture, Fu(u) inIpast, -1<h<1. BothCDFsstrictlyincreasingontheopeninterval; thisisoneconnectedpositivevolumeboxwithalgebraicendpoints.',exact_mass=str(mass),new_asymmetric_child={'Fz_upper_cut':str(cut),'conditional_probability':'2/3','mass':str(child)},actual_declared_map={'name':'density-conjugatedgeneralizedbaker','branches':checks,'formula':'Use x=Fz(z),y=Fu(u);B1=(x/p,p*y)whenx<p;B0=((x-p)/q,p+q*y)otherwise. ConjugatebythetwoCDFinverses, andkeeph. Inversebranchisdeterminedbyy<p. Determinant1in(x,y)andthecomputedCDFJacobianprovepreservationofrho.'},initialized_itinerary='FuturebitsaretheBbranchlabels fromx; pastbitscome fromtheinversebranchlabelsiny. CylinderpreimageshavethedisplayedBernoulliproductmasses. Boundarycodingchooseshallf-openintervals; boundarieshavezeroabsolutelycontinuousmass.',native_and_force_guard='This isanexplicitnewmeasurablepiecewise-diffeomorphiccodinganddensity-preservingmap. Itisnotthespecifiedsmoothprescribed-forceflow,anddoesnotyetintertwinetagmacroswithitsclock. Thoseoriginalmap/force/regularitytestsremainpending. Radix49endpointimageisstillsingularandisnotthispreimage.',source15_component_guard='Eachfinitephysicalcylindercomponentisretainedbyitsintervalproductandallorientedcodimension1faces; noidentificationofthetwointervalendpoints occurs.',remaining='Actualoriginalsmoothforceflowsemiconjugacy tothiscoding oranotherpositive-volumepreimageproducer, withall95marks andclock/nativeoperationcompatibility.',automatic_promotions=0)
(D/'positive-volume-baker-coding-v1.json').write_text(json.dumps(o,indent=2,sort_keys=True)+'\n');print('positiveoriginaldensitycylinder',mass,'child',child)
