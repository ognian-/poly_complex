from sage.all import *
from pathlib import Path
import json,itertools
P=Path(__file__).parent
# Actual CM15 Hermitian form at each of the four real places above29.
p=29;k=GF(p);R=PolynomialRing(k,'u');K=GF(p*p,'u',modulus=R.gen()**2-2);u=K.gen()
bar=lambda A:A.apply_map(lambda a:a**p)
rows=[]
for t in [4,14,20,21]:
 H=diagonal_matrix(K,[2,2,3-2*k(t)])
 assert H.det()!=0
 basis=[]
 for i in range(2):
  M=zero_matrix(K,3);M[i,i]=u;M[2,2]=-u;basis.append(M)
 for i,j in itertools.combinations(range(3),2):
  for a in [K(1),u]:
   M=zero_matrix(K,3);M[i,j]=a;M[j,i]=-H[i,i]/H[j,j]*a**p;basis.append(M)
 assert all(bar(M).transpose()*H+H*M==0 and M.trace()==0 for M in basis)
 flatten=lambda M:vector(k,sum(([k(a.polynomial()[0]),k(a.polynomial()[1])] for a in M.list()),[]))
 Bs=matrix(k,[flatten(M) for M in basis]);assert Bs.rank()==8
 comm=matrix(k,[flatten(A*B-B*A) for A in basis for B in basis]);assert comm.rank()==8
 piv=list(comm.transpose().pivots());inds=[divmod(i,8) for i in piv]
 assert len(inds)==8
 rows.append({'t_mod29':t,'H_diagonal':list(map(str,H.diagonal())),'su_dimension':8,'commutator_rank':8,'bracket_basis_indices':inds,'chosen_brackets_coordinates':[list(map(int,Bs.solve_left(comm.row(i)))) for i in piv]})
# Explicit target equations for contraction of line x0=x3,x1=x2.
S=PolynomialRing(GF(2),'u,v,a,b,w');uu,vv,a,b,w=S.gens()
q1=uu*w+vv**2+vv*b+b**2;q2=vv*w+uu**2+uu*a+a**2
I=S.ideal([q1,q2]);hp=I.hilbert_polynomial();assert I.dimension()==3 and 2*hp[2]==4
Jac=matrix(S,[[f.derivative(y) for y in S.gens()] for f in [q1,q2]])
sing=I+S.ideal(Jac.minors(2));assert sing.dimension()==0
F=uu**3+uu**2*a+uu*a*a+vv**3+vv**2*b+vv*b*b
assert uu*q2+vv*q1==F
# Literal cubic nonlinear degeneracy family.
data=json.load(open('theory329-scroll-receiver.json'));Q=PolynomialRing(QQ,'x',6);x=Q.gens();cub=Q(data['integral_cubic'])
mins=[x[0]**2*x[4]**2-x[1]**2*x[3]**2,x[0]**2*x[5]**2-x[2]**2*x[3]**2,x[1]**2*x[5]**2-x[2]**2*x[4]**2]
Jideal=Q.ideal(mins);CI=Q.ideal([cub]+mins);assert Jideal.dimension()==4 and CI.dimension()==3
hpc=CI.hilbert_polynomial();assert 2*hpc[2]==36
# Close previous candidate under the actual order3 automorphism, not an arbitrary marking.
old=json.load(open('campaign-code/theory390/geometry/secondary-geometry-probes-v1.json'))['K3_3primary']
G=matrix(ZZ,json.load(open('campaign-code/theory389/geometry/K3-primitive-object-v1.json'))['graph_half_marking']['full_gram'])
T=matrix(ZZ,json.load(open('campaign-code/theory388/geometry/K3-changed-object-v1.json'))['graph']['sigma_action'])
v=vector(ZZ,old['candidate_v']);W=matrix(QQ,[v/3,v*T/3,v*T*T/3]);WG=W*G*W.transpose()
assert WG==matrix(ZZ,[[-4,2,2],[2,-4,2],[2,2,-4]])
C=matrix(QQ,list(identity_matrix(ZZ,16).rows())+list(W.rows()));d=C.denominator();L=(d*C).change_ring(ZZ).row_module().basis_matrix()/d
LG=L*G*L.transpose();assert LG.denominator()==1 and all(LG[i,i]%2==0 for i in range(16));assert abs(L.det())==QQ(1)/9
TS=L*T*L.inverse();assert TS.denominator()==1 and TS**3==1
# Actual branched-cover topological specialization model, retaining every degree.
near=json.load(open('campaign-code/theory389/geometry/Rees-nearby-integral-extension-v1.json'))['maps'];inc=matrix(ZZ,near['special_to_nearby']);swap=matrix(ZZ,near['monodromy']);quot=matrix(ZZ,near['nearby_to_vanishing_quotient'])
J2=matrix(ZZ,[[0,1],[-1,0]]);Jn=block_diagonal_matrix(J2,J2)
assert inc.transpose()*Jn*inc==2*J2 and swap*inc==inc
# Cone(i: Z^2→Z^4) at degree1 has primitive quotient rank2; adding H2 map
# (2,1,1) makes H2 surjective with kernel rank2. Every boundary is retained.
top=matrix(ZZ,1,3,[2,1,1]);assert top.elementary_divisors()==[1]
topker=top.right_kernel().basis_matrix();assert topker.nrows()==2
out={'schema':'Theory391SecondaryExact-v1','automatic_promotions':0,
'CM15_nonsplit29':{'actual_form':'diag(2,2,3-2t)','four_places':rows,'common_input_depth':1,'continuous_comparison_character_trivial_on_depth':2,'conductor_bound_not_exact_conductor':True,'proof_operand':'Integral su Lie bracket basis; p-adic exp at29 and Hensel solve product commutators to cover K(2). No split SL3 assumption.','remaining':['Values on K(1)/K(2)','ramified3/5 scalar comparison','actual rational ball-surface H1/Hecke maps and cup']},
'Hermitian_delPezzo':{'field':'F2','line':'x0=x3,x1=x2','coordinates':'u=x0+x3,v=x1+x2,a=x3,b=x2','quadrics':[str(q1),str(q2)],'target_projective_dimension':2,'degree':4,'singular_affine_cone_dimension':0,'smooth_projective':True,'contracted_point':[0,0,0,0,1],'projection_elimination_identity':'u Q2+v Q1 = original transformed cubic','rational_w':['(u²+ua+a²)/v','(v²+vb+b²)/u'],'map':'The inverse of projection from contracted point is the contraction of the displayed (-1)-line; extension by |-K_X+ell|.','original_CM_K3_target_map':False},
'cubic329_nonlinear':{'matrix':'[[x0²,x1²,x2²],[x3²,x4²,x5²]]','ideal_equations':[str(cub)]+[str(f) for f in mins],'Hilbert_polynomial':str(hpc),'degree':36,'cycle_class':'12h²','projection_mod_V':0,'purity':'Expected-height2 maximal-minor ideal is Cohen-Macaulay; cubic is a nonzerodivisor because expected intersection dimension drops1.','mechanism_scope':'All expected-codimension degeneracy loci of maps between sums of O_X(d) have Chern-polynomial class in Q[h], so cannot produce a primitive complement.','no_all_surface_obstruction':True},
'K3_sigma_closed_3primary':{'candidate_orbit':[list(map(str,r)) for r in W],'orbit_Gram':[list(map(int,r)) for r in WG],'abstract_overlattice_basis':[list(map(str,r)) for r in L],'abstract_Gram':[list(map(int,r)) for r in LG],'sigma_on_overlattice':[list(map(int,r)) for r in TS],'index':9,'new_formal_residual_index':3**10,'actual_integral_H2_membership_produced':False,'precise_original_producer_probe':'For two independent orbit generators v,v sigma, decide their membership in the actual image F*H2 inside K; quotient K/F*H2=(F3)^4. Rationality, evenness and sigma stability are insufficient.'},
'Rees_cellular_specialization':{'actual_family':'w²=t f on E, ordered centers(P,0),(Q,0); normalized quadratic basechange constant genus2 cover','cochain_ranks_source':[1,2,3],'cochain_ranks_nearby':[1,4,1],'degree0_map':[[1]],'degree1_map':[list(map(int,r)) for r in inc],'degree2_map':[[2,1,1]],'degree2_kernel':[list(map(int,r)) for r in topker],'cup_square_H1':True,'C2_equivariance':True,'supported_E_top_class_maps_to':2,'exceptional_top_classes_map_to':[1,1],'cone_H1_free_rank':4,'cone_H2_free_rank':0,'cone_H1_filtration':'0→coker(H1sp)=Z2→H1(Cone(sp))→ker(H2sp)=Z2→0; free, so abstract rank4, no canonical equivariant splitting','equivariant_section_descent_obstruction':'2X=-I still blocks section descent. After basechange the section exists on constant C but residual tau→-tau acts by deck swap.','scope':'Cellular/cohomological specialization model from actual branched family and central multiplicities; not full derived sheaf nearby cycles or original84/95 adapter.'},
'native_composable':False}
P.joinpath('secondary-exact-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS nonsplit29 bracket8 at4places; explicit smooth degree4target; nonlinear cubic degree36; K3 sigma index9; Rees all-degree model')
