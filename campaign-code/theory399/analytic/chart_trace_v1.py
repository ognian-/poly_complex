"""Third-jet overlap composition and atomic-speed trace of the current cable."""
from pathlib import Path
from fractions import Fraction as Q
import sympy as s,json,hashlib
D=Path(__file__).parent
x,y,z=s.symbols('x y z');coords=s.Matrix([x,y,z]);t=s.Rational(1,7);u=s.Rational(1,5)
F=s.Matrix([x/(1-t*x),y+x*x,z+x*y]);G=s.Matrix([x+y*y,y/(1-u*y),z+x*y]);GF=G.subs(dict(zip([x,y,z],F)),simultaneous=True)
def jets(M,p,v,a,b):
 J=M.jacobian(coords).subs(dict(zip(coords,p)));H=[s.hessian(f,coords).subs(dict(zip(coords,p)))for f in M]
 second=J*a+s.Matrix([(v.T*h*v)[0]for h in H]);third=J*b+3*s.Matrix([(v.T*h*a)[0]for h in H])
 for k,f in enumerate(M):third[k]+=sum(s.diff(f,coords[i],coords[j],coords[l]).subs(dict(zip(coords,p)))*v[i]*v[j]*v[l]for i in range(3)for j in range(3)for l in range(3))
 return M.subs(dict(zip(coords,p))),J*v,second,third,J
rows=[]
for k in [1,2,3]:
 p=s.Matrix([s.Rational(k,11),s.Rational(1,9+k),s.Rational(2,13)]);v=s.Matrix([1,s.Rational(k,3),-1]);a=s.Matrix([2,-1,s.Rational(1,k)]);b=s.Matrix([1,2,3]);fp,fv,fa,fb,JF=jets(F,p,v,a,b);gp,gv,ga,gb,JG=jets(G,fp,fv,fa,fb);hp,hv,ha,hb,JH=jets(GF,p,v,a,b)
 assert gp==hp and gv==hv and ga==ha and gb==hb and JG*JF==JH
 metric=s.Matrix([[2,s.Rational(1,3),s.Rational(1,5)],[s.Rational(1,3),3,s.Rational(1,7)],[s.Rational(1,5),s.Rational(1,7),4]])
 first=JF.inv().T*metric*JF.inv();second=JG.inv().T*first*JG.inv();direct=JH.inv().T*metric*JH.inv();assert second==direct and JH.T*direct*JH==metric
 rows.append({'sample':k,'Jacobian_determinant':str(JH.det()),'third_jet_composition_exact':True,'full_cross_metric_composition_exact':True,'density_factor':str(1/JH.det())})
# The source's weight5generator is invariant only with itscoefficient3.
v1,v2,v3,a1,a2,a3,b1,b2,b3,c,d,e=s.symbols('v1 v2 v3 a1 a2 a3 b1 b2 b3 c d e');v=s.Matrix([v1,v2,v3]);a=s.Matrix([a1,a2,a3]);b=s.Matrix([b1,b2,b3]);vp=c*v;ap=c*c*a+d*v;bp=c**3*b+3*c*d*a+e*v
def gen(v,a,b,k):return v[2]*(v[0]*b[1]-v[1]*b[0])-k*a[2]*(v[0]*a[1]-v[1]*a[0])
assert s.expand(gen(vp,ap,bp,3)-c**5*gen(v,a,b,3))==0
wrong=s.factor(gen(vp,ap,bp,2)-c**5*gen(v,a,b,2));assert wrong!=0
p=Path('campaign-code/theory399/root/cable-metric-output-v1.json');raw=p.read_bytes();cable=json.loads(raw)
out={'schema':'Theory399NonlinearJetAndAtomicCableTrace-v1','tests':[52,34,62],'changed_chart':'Compose F_(1/7)=(x/(1-x/7),y+x²,z+xy) withG_(1/5)=(x+y²,y/(1-y/5),z+xy). Three changed rational basepoint/jets verify the full composed thirdjet, including3H(v,a), inverse-Jacobian metric anddensity conventions.',
 'jet_checks':rows,'source_weight5_invariance':True,'wrong_coefficient_hostile':str(wrong),'global_guard':'These are compatible local transition operands, not a global markedvariety or a quotient/ample argument for every sourcebundle.',
 'root_cable_pin':{'path':str(p),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()},
 'atomic_speed_receiver':'Take the actual324edge cable with edgeconductancec_e=1/length_e. Trace its Dirichletenergy to the81 original vertices with atomiccounting speedmeasure. The harmonicextension on e is affine and itsenergy is c_e(f(v)-f(w))²; summing gives the literal finite Work2 LaplacianL.',
 'normalization':'With uniformprobabilityspeed1/81 and energy scaledby1/81, the sameoperatorL results. All85 markedflux/period observables and the root84energy comparison stay retained; thisdoes not change their flux-dependent periodshift.',
 'clock_comparison':'Thistraceprocess observes cableBrownianmotion in vertexlocaltime. Ordinarylength-measurecableheat has a nontrivial lowfrequency massmatrix andis different. Original physicalGamma or deterministicclock must still be compared separately.',
 'domain':'Atomic-speedtraceform domain isallR81, realised by harmonic representatives modulozero-traceedgefunctions. Rootretained240unobservedcyclecurrents are additionalmarkeddata; taking onlyvertexfunctions doesnot encodeall85constraints.',
 'remaining':'Original smooth/nonradial/cup/force/global-law map and originalphysicalclock; no scalarheat probabilitylaw inferred from static metricmatching.',
 'automatic_promotions':0,'native_composition':False}
(D/'chart-trace-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('composedjets3 and exactactualatomictrace')
