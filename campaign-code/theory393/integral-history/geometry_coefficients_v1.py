from pathlib import Path
from itertools import product,combinations
import json,sys
import sympy as s
from sage.all import matrix,vector,ZZ
D=Path(__file__).parent;save=lambda n,o:(D/(n+'.json')).write_text(json.dumps(dict(o,automatic_promotions=0),indent=2,sort_keys=True,default=str)+'\n')
x,y=s.symbols('x y');rho=1+x;V=-x*x/4+x/2-s.log(1+x)/2;assert s.simplify(s.diff(rho*s.diff(V,x),x)+x)==0
vel=s.Matrix([0,V]);force=s.Matrix([0,x]);conv=rho*vel.jacobian([x,y])*vel;vis=s.Matrix([sum(s.diff(rho*s.diff(a,b),b)for b in[x,y])for a in vel]);assert (force-conv+vis).applyfunc(s.simplify)==s.zeros(2,1)
save('relaxed-seam-pressure-solution-v1',dict(schema='Theory393RelaxedSeam-v1',tests=[36],density='1+x',force=['0','x'],domain='x>-1, any bounded y strip',velocity=['0',str(V)],pressure='constant0',boundary_jets_at_x0=[str(s.diff(V,x,k).subs(x,0))for k in range(4)],exact_pressure_residual=['0','0'],continuity_equation='div(rho v)=0',changed_seam='Replace C3-zero velocity jets on the curvedseam by the actual traceofthisshear. In particular V(0)=Vprime(0)=Vsecond(0)=0 but Vthird(0)=-1, precisely supplyingthemissingviscouscurl.',guard='This is the same explicit hostile force anddensity with a changed seam. It is not automatically the original prescribed force itinerary or a compact-support patch. At x=-1 densityandlogguards fail.'))
# The original marked integral chain complex and a genuine aspherical target cellular chain receiver.
sys.path.insert(0,'apoly');import theory348_integral as C
labels=C.top_labels();duals=C.top_dual();cycles=C.top_basis();chosen=labels[:4];P=matrix(ZZ,4,324,lambda i,j:duals[chosen[i]].get(j,0));d=matrix(ZZ,324,486,{(i,j):a for j in range(486)for i,a in C.delta(2,{j:1}).items()})
for j,lab in enumerate(chosen):assert P*vector(ZZ,[cycles[lab].get(i,0)for i in range(324)])==vector(ZZ,[int(i==j)for i in range(4)])
B=matrix(ZZ,[[1,1,0,0],[0,0,1,0],[0,0,0,1]])
save('derived-aspherical-residue-comparison-v1',dict(schema='Theory393DerivedResidue-v1',tests=[39],source='Actual original three-skeleton with324topcells,84 independent topmarks and81star+4harmonic85-period presentation',target='Cellular K=(rose4)xT², a deformationretractof(P1 minus{0,t,2,3,infinity})xGm²; cellranks(1,6,9,4), allcellulardifferentials0. It is aspherical andhasH3=Z4.',top_chain_map=list(map(list,P.rows())),marked_source_labels=chosen,lower_chain_maps='f0 sends every original vertex totheunique targetvertex; f1=f2=0. Targetd3=0 and f2=0; theoriginalthree-skeletonhasnoC4, so everytopchain squarecommutes. This is an actual integral chain map indegrees0..3.',collision_B=list(map(list,B.rows())),central_top_map=list(map(list,(B*P).rows())),mapping_cone_free_homology={'H4':80,'H3':6,'H2':13,'H1':6,'H0':0},topological_alternative='Thefourmaps T³->Y_t givenbyoneorientedpunctureloop andthetwo unitcircles areactualnonzero primitiveH3maps. Theirsource topologyis eligible, unlikeS³. The displayed chainmap fromtheoriginalCWreceiver remains derivedonly becauseits sphericalclasses cannot mapnontrivially intoan asphericaltarget.',MHS_guard='TargetH3 ispureTate weight6; no sourceMHS, original95 geometricmarking or algebraic realizationofthischainmap is fabricated.',hostile='Calling this chain map continuous ontheoriginal spherical topclasses contradicts pi3(Y_t)=0. Forgetting oppositevariance sends B instead ofBtranspose oncohomology.',next='Compare actual original nonspherical pi1-marked3cycles withthefourtorusmaps, or supplya justifiedsourcefiltered/MHS realizationofthisderivedmap.'))
# Actual degree3 torus self-map with sign local system, including a natural mod2 coefficient square.
chi=(-1,1,1,1)
def bd(k,signs):
 out=matrix.zero(ZZ,len(C.CELLS[k-1]) if hasattr(C,'CELLS')else 81*len(list(combinations(range(4),k-1))),81*len(list(combinations(range(4),k))))
 for h in range(out.ncols()):
  v,I=C.decode_cell(k,h)
  for r,a in enumerate(I):
   J=I[:r]+I[r+1:];w=list(v);w[a]=(w[a]+1)%3;out[C.cell_address(tuple(w),J),h]+=(-1)**r*(signs[a]if v[a]==2 else 1);out[C.cell_address(v,J),h]-=(-1)**r
 return out
def power(k,signs):
 size=81*len(list(combinations(range(4),k)));F=matrix.zero(ZZ,size)
 for j in range(size):
  v,I=C.decode_cell(k,j);c=1
  for a in range(4):c*=signs[a]**v[a]
  for off in product(range(3),repeat=k):
   w=[0]*4
   for a,q in zip(I,off):w[a]=q
   F[C.cell_address(tuple(w),I),j]+=c
 return F
Fs=[power(k,chi)for k in range(4)];Fo=[power(k,(1,1,1,1))for k in range(4)];checks=[]
for k in range(1,4):
 ds=bd(k,chi);do=bd(k,(1,1,1,1));assert ds*Fs[k]==Fs[k-1]*ds and do*Fo[k]==Fo[k-1]*do;assert all(a%2==0 for a in(Fs[k]-Fo[k]).list());checks.append(k)
save('actual-cubic-power-signed-mod32-v1',dict(schema='Theory393CubicSignedPower-v1',tests=[16,46],actual_map='f:T4->T4, x↦3x onallfourmarkedcircles, cellularonperiod3subdivision. Onvertexv coefficientchi^v; onkcell sumall3^k addressed targetcellswithsameaxesandcoefficientchi^v.',signed_character=list(chi),pullback_character='chi^3=chi, so the actual geometricmap preserves therankone sign local system.',chain_degrees_checked=checks,ordinary_H3_action='27 I onthefourharmonic topclasses; starclasses requirethecomplete3skeletonmatrix, preservedinexplicitcellformula.',signed_mod32='Allsignedchainidentities hold overZ, hence modulo32. This isa changed actualcoefficient-correctpoweraction, not theexcludedoldordinary topaction.',coefficient_square='Reduction Z32_chi->Z2_trivial is equivariant andcommuteswithall fourchainmaps, checkedentrywise. Itdoesnotgivea primitiveintegral map Z_chi->Z_trivial.',primitive_observer='For unchanged negativechi, a rankoneordinaryintegral observerstill vanishes. In the changed mod2coefficientreceiver theidentity isprimitive; integral claimsremain separate.',matrix_digest_method='The public power(k,signs) formula reconstructs every entry onall81verticesandaxes; no incidence-only sphericalmap is inferred.',doubled_action_probe='Separate changed-action-signed-v1.json still obstructs L=I+2S(T-I)P with1210 modular incompatibilities; it is not repaired by simplydoubling theoldaction.'))
print('seam derived residue and actual signed cubic power')
