from sage.all import ZZ,QQ,GF,matrix,identity_matrix,PolynomialRing
import json,pathlib,runpy,itertools,math
P=pathlib.Path(__file__).parent;rows={}
# New full integral boundary cone rather than rational logarithm.
J=matrix(ZZ,4,4,lambda i,j:1 if j==i+1 else 0);T=identity_matrix(ZZ,4)+J;N=J.change_ring(QQ)-J**2/2+J**3/3
assert identity_matrix(QQ,4)+N+N**2/2+N**3/6==T
rows['boundary4']=dict(T=[list(map(int,r))for r in T.rows()],logN=[list(map(str,r))for r in N.rows()],TminusI_smith=list(map(int,J.elementary_divisors())),sixN_smith=list(map(int,matrix(ZZ,6*N).elementary_divisors())),original_affine_boundary_map_constructed=False)
# Actual richer NS observation and old-observer collision.
G=matrix(ZZ,[[0,1,1,1],[1,0,1,1],[1,1,0,2],[1,1,2,0]]);v=matrix(ZZ,1,4,[-1,-1,0,1]);assert (v*G*v.transpose())[0,0]==-2;assert list((v*G).row(0))==[0,0,0,-2]
scale=matrix.diagonal(ZZ,[1,1,3,1]);G4=scale*G*scale;gc=runpy.run_path(str(P/'cycle_gram_checker_v1.py'))['check']
a=dict(schema='SuppliedCycleGramInput-v1',gram=[list(map(int,r))for r in G4.rows()],target_pairings=[0,0,0,-2],receiver='E_i squared; basis A,B,3Delta,Gamma_i; target Gamma_i-A-B')
(P/'gram-full-CM-fourth-observer-v1.json').write_text(json.dumps(a,indent=2)+'\n');gr=gc(a);assert gr['coordinates']==['-1','-1','0','1']
rows['full_NS_observer']=dict(actual_unscaled_gram=[list(map(int,r))for r in G.rows()],determinant=int(G.det()),eta_pairings=[0,0,0,-2],eta_square=-2,actual_fourth_observer_result=gr,whole_NS_identification_requires_Hermitian_line_bundle_proof=True,Chow_kernel_not_removed=True)
# Original cubic residual target in actual V.
c=dict(schema='SuppliedCycleGramInput-v1',gram=[[3,3],[3,7]],target_pairings=[3,-1],receiver='Actual cubic329 basis h^2,S; actual residualT')
(P/'gram-cubic329-residual-v1.json').write_text(json.dumps(c,indent=2)+'\n');cr=gc(c);assert cr['coordinates']==['2','-1'];rows['cubic_gram']=cr
# Ordered full even Clifford action in dimension6 with rational inverse2.
n=6;even=[s for s in range(1<<n)if s.bit_count()%2==0];odd=[s for s in range(1<<n)if s.bit_count()%2]
def mul(a,b):return a^b,(-1)**sum((b&((1<<i)-1)).bit_count()for i in range(n)if a&(1<<i))
W=[(1,1),(2,1)];R=matrix(ZZ,32,32)
for j,a in enumerate(even):
 for b,c in W:
  s,k=mul(a,b);R[odd.index(s),j]+=c*k
assert R.det()!=0 and R.rank()==32 and R.change_ring(GF(2)).rank()==16
maps=[]
for i in range(6):
 M=matrix(ZZ,32,32)
 for j,a in enumerate(even):
  aa,ka=mul(1<<i,a)
  for b,c in W:
   s,k=mul(aa,b);M[even.index(s),j]+=ka*k*c
 maps.append(M.list())
assert matrix(QQ,maps).rank()==6
rows['ordered_Clifford6']=dict(even_dimension=32,w='e1+e2',w_square=2,rational_right_multiplication_rank=32,mod2_rank=16,ordered_V_to_End_rank=6,actual_KS_correspondence_supplied=False)
# Explicit nontrivial integral central fibre, a genuine changed Rees receiver.
A=PolynomialRing(QQ,names=('x','y','z','w','t'));x,y,z,w,t=A.gens();F=x*y-z*z-t*t*w*w;I=A.ideal(F);assert I.dimension()==4
B=PolynomialRing(QQ,names=('x','y','z','w'));x,y,z,w=B.gens();F0=x*y-z*z;assert len(F0.factor())==1 and F0.factor()[0][1]==1;S=B.ideal(F0);Jsing=S+B.ideal([F0.derivative(q)for q in B.gens()]);assert Jsing==B.ideal(x,y,z)
rows['nontrivial_Rees']=dict(family='Proj Q[t,x,y,z,w]/(xy-z^2-t^2w^2)',generic='smoothquadric for t!=0',central='integral quadriccone xy=z^2',central_singular_point=[0,0,0,1],flatness='Primitive polynomial quotient embeds into generic fibre; t nonzerodivisor; torsionfree overPID Q[t]',weight='v(w)=1 at initial degeneration; initialrelation xy-z^2; associatedgraded domain',boundary=['w=0','t*w=x+y'],central_boundary='One smooth conic away vertex plus two generator rulings throughvertex',central_resolution='Minimal resolution F2; each ruling has exceptional coefficient1/2, total secondboundary exceptionalcoefficient1',logCY='K=-2H,B=2H; B ample; discrepancy of coneexceptional for(1-epsilon)B is -(1-epsilon)>-1, and remaining boundary SNC' ,one_parameter_only=True,original_multi_Rees_and_crepant_native_comparison_supplied=False)
# Actual new ordered branch sequence.
branch=[]
for n in range(7,0,-1):
 # z^2=v(v+u^n), v=u*s,z=u*z1
 branch.append(dict(tangency_order=n,branch_multiplicity=2,exceptional_in_branch=False,new_chart=f'z1^2=s*(s+u^{n-1})',remaining_tangency_order=n-1))
rows['ordered_tangent_double_cover']=dict(initial='z^2=v(v+u^7)',initial_A_singularity='A13 via (2v+u^7-2z)(2v+u^7+2z)=u^14',ordered_charts=branch,other_charts_and_global_source_model_not_claimed=True)
# Fixed marked nilpotent maps, changed char and nilpotence length.
rows['nilpotent_full_map']=dict(coefficient_ring='F5[lambda]/lambda^4',Hopf_object='alpha5 with coordinate x^5=0',maps=['x->lambda*x','x->2lambda*x'],same_image_ideal='(lambda*x)',different_fixed_marked_maps=True,iteration_orders=[4,4],both_third_iterates_nonzero=True,derived_resolution_or_native_splitting_claimed=False)
# New fifth ramified-character centering replaced by order7 with exact norm.
rows['character_centering7']=dict(surface_group='genus2 with chi(a1)=zeta7, other chars1; s(a1)=1, others0',relator_value=0,uniform8law_Echi='(6+zeta7+zeta7^-1)/8',Es='(1-zeta7^-1)/8',centering='1/(1-zeta7)',norm='1/7',integral_gauge=False,character_cover_index=7,original_harmonic_target_or_cycle_not_supplied=True)
# Relative separating-node Jacobian, actual varying receiver.
rows['varying_separating_Jacobian']=dict(base='B=P1 minus{0,1,infinity}',curve='E_t:y^2=x(x-1)(x-t), glued atorigin to fixedE_i',genus=2,relative_Pic0='E_t times E_i',global_nonzero_line_bundle='O_Et((0,0)-infinity) onfirstcomponent, O onsecond; nodegluing1 underchosenrigidifications',order=2,rigidification_retained=True,monodromy_convention='Oriented vanishingcycle yields firstfactorT=[[1,2],[0,1]] near t0; otherfactoridentity',global_flat_basis=False,original_marked_closure_cycles_unidentified=True)
(P/'changed-receiver-source-probes-v1.json').write_text(json.dumps(dict(schema='Theory378GeometryChangedReceiverSourceProbes-v1',probes=rows,automatic_promotions=0),indent=2)+'\n');print('PASS changed source receiver probes',list(rows));print(rows['boundary4'])
