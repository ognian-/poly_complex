from sage.all import *
from pathlib import Path
from itertools import combinations
import json
D=Path(__file__).parent
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
# Actual Weil restriction affine equations over F3, not a guessed odd isogeny.
F=GF(3);R=PolynomialRing(F,names=('x0','x1','x2','y0','y1','y2','a'));x0,x1,x2,y0,y1,y2,a=R.gens();I=R.ideal(a**3-a-1);xx=x0+x1*a+x2*a*a;yy=y0+y1*a+y2*a*a;res=(yy**2-xx**3-xx).reduce(I.groebner_basis());eq=[res.coefficient({a:i})for i in range(3)]
# Base-change split and source divided-polynomial construction attempts.
rows=[]
for q in [27,729]:
 K=GF(q,'b');P=PolynomialRing(K,names=('x','z'));x,z=P.gens();p=x**7-1-z**3-z;fac=p.factor();assert len(fac)==1 and fac[0][1]==1
 rows.append({'field_size':q,'difference':str(p),'factor_degrees':[int(f.total_degree())for f,n in fac],'single_irreducible_factor':True})
save('twisted-target-equations-output-v1.json',{'schema':'Theory409TwistedTargetEquations-v1','target':'Res_F27/F3 Eprime, Eprime:y²=x³+x','basis':'1,a,a² with a³-a-1=0','affine_equations':[str(z)for z in eq],'compactification':'Weil restriction of the smooth projective elliptic curve, not naive projective closure of these affine equations','polarization':'Canonical principal polarization descends the product of the three conjugate elliptic principal polarizations; type(1,1,1).','source_mechanism':'2609.32065 Theorem Smith: a proper factor of f_source(x)-f_target(z) supplies a curve correspondence','attempts':rows,'geometric_irreducibility_proof':'Over algebraic closure rescale z to put z³+z into Artin-Schreier form. A rational root would have no finite poles and an infinity pole of order7/3, impossible. An Artin-Schreier cubic is irreducible unless it has a root. Thus the full fibre product is the only factor, and its correspondence factors through P1, acting by zero on H1.','odd_isogeny_equations':False,'degree':None,'remaining':'Find a different correspondence or explicit Hom generator to realize the408 odd isogeny; target equations and its principal polarization do not compute f or f*lambda.','automatic_promotions':0})
# A genuinely different CM15 donor, with actual quotient maps and H1 pullbacks.
R=PolynomialRing(QQ,names=('x','z'));x,z=R.gens();cm=[]
for n in [2,3]:
 assert (x**(15*n)-z**15).quo_rem(x**n-z)[1]==0
 g=(15*n-1)//2;pull=[n*j for j in range(1,8)];assert max(pull)<=g
 cm.append({'donor':f'D_{15*n}: y²=x^{15*n}-1','donor_genus':g,'map_to_original_C15':[f'x^{n}','y'],'degree':n,'ramification_total':int(2*g-2-n*12),'H10_character_pullbacks':pull,'Jacobian_H1_image_dimension':14,'connected_kernel_dimension':g-7,'pushed_Abel_curve_cycle':f'{n}*[C15]','pushed_Pontryagin_surface_coefficient':n*n,'exceptional_supports_produced':0})
save('CM15-new-donor-output-v1.json',{'schema':'Theory409CM15ActualDifferentDonors-v1','rows':cm,'source_mechanism':'2609.32065 divided-polynomial correspondences and explicit pullback dx','bounded_conclusion':'These are actual different donors and actual morphisms, but their pushed Abel/Pontryagin surfaces have the old paired supports. This does not exclude non-tautological cycles on these donors or other maps.','additional_nontautological_surface_attempt':'The smooth degree15 Fermat surface in P3 has H1(O)=0 by the hypersurface exact sequence and P3 line-bundle cohomology. Every morphism to original J15 is constant by its Albanese, so this concrete nonproduct surface supplies none of the required four H1 maps.','actual_four_H1_switch':False,'automatic_promotions':0})
# A complete new nonplanar surface class obstruction on literal cubic329.
R=PolynomialRing(QQ,names=('x','y','z','w'));x,y,z,w=R.gens();quad=x*w-y*z;lin=x+y+z+w;J=R.ideal(lin*quad);assert J.quotient(R.ideal(quad))==R.ideal(lin)
save('cubic-no-quadrics-output-v1.json',{'schema':'Theory409CubicNonplanarQuadricObstruction-v1','receiver':'Literal cubic329 over characteristiczero','completed_input':'All algebraic planes excluded in Theory402, consumed without re-credit','new_class_excluded':'Every reduced irreducible degree2 surface (smooth quadric or quadric cone) inside X','proof':'Such a surface spans P3 and has one irreducible quadratic equation q there. Since X is cubic, F|P3=q*l, including possible l=0. If l is nonzero, l=0 is an actual plane inside X; if l=0, all P3 lies in X and contains a plane. Either contradicts the completed no-plane result.','exact_residual_colon_verified':True,'nonclaim':'No obstruction to higher-degree nonplanar surfaces, virtual classes, or arbitrary Chow classes outside the old span.','automatic_promotions':0})
# Actual conductor matrix family: independent tangent directions modulo maximal ideal.
R=PolynomialRing(QQ,names=('x','y','s','a','b'));x,y,s,a,b=R.gens();M=matrix(R,[[y+b-s*x,x*x+a*x+a*a+s*b],[x-a,y-b]])
for sv in [0,1,2]:
 da=M.derivative(a).subs({x:0,y:0,a:0,b:0,s:sv});db=M.derivative(b).subs({x:0,y:0,a:0,b:0,s:sv});assert matrix(QQ,[da.list(),db.list()]).rank()==2
save('conductor-tangent-output-v1.json',{'schema':'Theory409ConductorTangentAndGlobalGuard-v1','receiver':'Same proper node-to-cusp family; ideals(x-a,y-b) at normalization module','independent_local_tangent_directions':2,'proof':'Minimal presentation has entries in the local maximal ideal. Infinitesimal row/column gauge corrections U*M+M*V vanish after modding out that ideal. Derivatives in a,b have independent constant matrices, so neither direction nor a nonzero combination is gauge trivial. Exact test at cusp and two nodal values.','global_Pic0_direction':1,'family_tangent_dimension':3,'base_equation':'b²-sab-a³=0 times smooth Pic0 elliptic direction','obstruction_hull_claim':False,'remaining':'Formal versality and full fine compactified-Jacobian/theta descent still require a deformation-classification argument; tangent independence does not prove a hull.','automatic_promotions':0})
# Arithmetic receiver: semilinear 1-F differs from fibre(F) on actual A5.
fdata=json.load(open('campaign-code/theory406/geometry/A5-derham-output-v1.json'));M=matrix(GF(3),fdata['rows'][0]['F']);dims=[]
for j in range(5):
 ids=list(combinations(range(4),j));T=matrix(GF(3),len(ids),len(ids),lambda i,k:M.matrix_from_rows_and_columns(ids[i],ids[k]).det());U=identity_matrix(GF(3),len(ids))-T
 dims.append({'degree':j,'dimension':len(ids),'kernel_1minusF':int(U.right_kernel().dimension()),'cokernel_1minusF':int(len(ids)-U.rank()),'kernel_F':int(T.right_kernel().dimension())})
assert [r['kernel_1minusF']for r in dims]==[1,0,0,0,0]
save('A5-frobenius-operator-guard-output-v1.json',{'schema':'Theory409A5FrobeniusOperatorGuard-v1','receiver':'Actual smooth proper A5/F3 graded deRham cohomology','rows':dims,'new_conclusion':'The unscaled1-F fibre and F fibre have different kernels even on this actual receiver; positive-degree1-F is invertible because Frobenius is nilpotent. A syntomic or nearby proposal must state its operator, filtration and Tate twist; the old F-fibre dimensions cannot be transferred.','not_actual_integral_chain_fibre':True,'original_rank10_full95_pending':True,'automatic_promotions':0})
# Local Floer: true nonexact deformation of the same moment L.
R=PolynomialRing(QQ,'t');t=R.gen();poly=(1+t)**5*(1+t*t);assert list(poly)==[1,5,11,15,15,11,5,1]
F=GF(5);v=vector(F,[1,0,0,0,0]);ranks=[]
for j in range(6):
 src=list(combinations(range(5),j));tar=list(combinations(range(5),j+1));A=zero_matrix(F,len(tar),len(src))
 for k,I in enumerate(src):
  for a in range(5):
   if a in I or v[a]==0:continue
   J=tuple(sorted(I+(a,)));sg=(-1)**sum(b<a for b in I);A[tar.index(J),k]=sg*v[a]
 ranks.append(A.rank())
assert all(binomial(5,j)-ranks[j]-(ranks[j-1]if j else 0)==0 for j in range(6))
save('moment-nonexact-local-output-v1.json',{'schema':'Theory409MomentNonexactAndLocalSystem-v1','actual_receiver':'Weinstein neighborhood of the same compact moment L=S1xS2xA','actual_nonexact_deformation':'graph(epsilon*(df_k+eta)), eta a nonzero constant1form on one A circle; epsilon small','no_intersections':True,'proof':'df_k has only the S1 component, whereas eta has a nonzero independent A component everywhere. Thus df_k+eta never vanishes. The two compact Lagrangians are disjoint inside the actual neighborhood, and their local Floer complex is zero.','nonexact_Floer_rank':0,'exact_Floer_total_rank':64,'twisted_local_system_check':{'field':'F5','torus_holonomy':[2,1,1,1,1],'Koszul_differential_ranks':list(map(int,ranks)),'twisted_cohomology_total':0},'guards':'Local cotangent Floer only. A nonexact Lagrangian isotopy is not Hamiltonian continuation. This computes neither global ambient disk bubbling nor the six physical insertions/quilt-Cech maps.','automatic_promotions':0})
print('PASS new source divided-polynomial target and donor attempts, nonplanar quadric obstruction, conductor tangent, A5 operator guard, actual nonexact local Floer')
