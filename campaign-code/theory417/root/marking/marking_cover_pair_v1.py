"""Explicit two-conic coefficient presentation of the full NS marking cover."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json,time
D=Path(__file__).resolve().parent;ROOT=D.parents[3];t0=time.time()
mp='campaign-code/theory416/root/marking/anti-monodromy-candidate-v2.json';catp='campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'
x=json.loads((ROOT/mp).read_text())['results'];PG=PermutationGroup([Permutation([i+1 for i in r['anti_conic_permutation']])for r in x]);assert PG.order()==144
assert len(PG.orbit(1))==48 and PG.stabilizer(1).order()==3 and PG.stabilizer(1).stabilizer(13).order()==1
orbit=sorted({(int(g(1))-1,int(g(13))-1)for g in PG});assert len(orbit)==144
R=PolynomialRing(QQ,['a','A0','A1','A2','B0','B1','B2','B3']);a,A0,A1,A2,B0,B1,B2,B3=R.gens();T=PolynomialRing(R,'t');t=T.gen()
A=A0*t*t+A1*t+A2;B=B0*t**3+B1*t*t+B2*t+B3;P=t*(t*t-1)*(t*t-a*a);eq=(B*B-A**3-P).list();eq += [R(0)]*(7-len(eq));assert len(eq)==7
J=matrix(R,[[f.derivative(v)for v in R.gens()[1:]]for f in eq]);res=A.resultant(B);det=J.det();ratio=det/res**2;assert ratio in QQ and ratio!=0
# Exact source coefficient map is a pair of retained literal ideals at a=2.
cat=json.loads((ROOT/catp).read_text())['generators'];inputpairs=[dict(index=i,ideal_generators=cat[i]['ideal_generators'],coefficient_field=cat[i]['coefficient_field'])for i in [0,12]]

def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory417NSMarkingCoverTwoConicEquations-v1',status='EXPLICIT_SELECTED_COMPONENT_WITH_WRITTEN_NORMALIZATION',automatic_promotions=0,
 inputs=[pin(ROOT/p)for p in [mp,catp,'campaign-code/theory416/root/marking/anti-monodromy-certificate-v7.json','campaign-code/theory416/root/marking/anti-monodromy-outer-certificate-v1.json','campaign-code/theory416/root/marking/anti-conic-family-v2.json','campaign-code/theory416/root/marking/monodromy-group-probe-v1.json']]+[pin(Path(__file__))],
 affine_base='Spec C[a,1/(a(a-1)(a+1))]',single_conic_variables=list(R.variable_names()[1:]),
 single_conic_equations=list(map(str,eq)),homogeneous_interpretation='A=A0t²+A1tz+A2z²; B=B0t³+B1t²z+B2tz²+B3z³; B²-A³=t z(t²-z²)(t²-a²z²). Actual conic ideal (u²+A,V-B).',
 pair_presentation='Two copies of the seven equations in14 coefficient variables, sharing a. Retain the connected component through the exact ordered catalog pair(0,12) overa=2.',
 chosen_initial_point=inputpairs,exact_Jacobian_determinant_constant=str(ratio),Jacobian_identity='det(d(eq0,...,eq6)/d(A0,A1,A2,B0,B1,B2,B3))='+str(ratio)+'*Res_t(A,B)^2',
 etale_guard_proof='If A and B share a projective zero, P=B²-A³ has a multiple zero. P has six simple projective roots on U; thus Res(A,B) nonzero, and the coefficient equations are etale in each branch. Homogeneous resultant includes the infinity chart.',
 single_orbit_degree=48,first_stabilizer_order=3,pair_stabilizer_order=1,pair_component_degree=144,ordered_pair_orbit=[list(p)for p in orbit],
 faithful_NS_cover_argument='The actual certified anti-conic monodromy group has order144, equal to the faithful fullNS18 image. The pair stabilizer is trivial. Thus its connected coefficient component has the same kernel as fullNS monodromy, not a larger auxiliary r-coordinate cover.',
 compactification='Normalize the closure of this selected component over P1_a in its function field. This specifies the smooth projective curve uniquely; explicit normalized boundary charts are not computed.',
 inertia_orders={'1':3,'0':2,'-1':3,'infinity':6},compactification_genus=49,
 tau_comparison='The rank10 quotient remainsdegree9 genus1, withdegree16 nonabelian normal kernel. Its exact rational functions in these14 coefficients and normalized ramification charts remain to be constructed.',
 guards=['No expanded prime ideal separating this connected component from other components is claimed; the exact initial point and certified continuation are retained selection data.','No explicit compactified boundary equations, tau rational functions or function-level Chow descent yet.','No trivialization of transcendentalrank4 periods, originalrelative18/special84/integral134 marking or arbitrary family cycles.'],elapsed_seconds=time.time()-t0)
p=D/'marking-cover-pair-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n')
print('PASS144 paircover; Jacobian constant',ratio,'elapsed',time.time()-t0)
