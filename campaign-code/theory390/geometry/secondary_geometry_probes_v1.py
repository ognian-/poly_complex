from sage.all import *
from pathlib import Path
from itertools import product
import os,json
os.chdir('/home/ogi-agent/github/poly_complex');P=Path('campaign-code/theory390/geometry')
# New determinantal (Segre-section) surface on the literal cubic, no seed linkage.
d=json.load(open('theory329-scroll-receiver.json'));R=PolynomialRing(QQ,'x',6);x=R.gens();F=R(d['integral_cubic']);minors=[x[0]*x[4]-x[1]*x[3],x[0]*x[5]-x[2]*x[3],x[1]*x[5]-x[2]*x[4]];I=R.ideal([F]+minors);assert I.dimension()==3
hp=I.hilbert_polynomial();assert 2*hp[2]==9
cubic={'equations':[str(t)for t in I.gens()],'Hilbert_polynomial':str(hp),'pure_surface':'Segre P1xP2 is integral ACM and F restricts nonzero, so Cartier cubic section is pure','class_in_X':'3 h^2 by Thom-Porteous for O_X^3→O_X(1)^2','Betti_projection_mod_V':0,'all_changed_linear_matrix_family':'Every proper expected-codimension2 rank1 2x3 linear determinantal surface has same3h² class','literal_containment':True,'nonlinkage_constructor':True}
# K3 lattice-only3-primary candidate; an independent integral marking is still required.
k=json.load(open('campaign-code/theory389/geometry/K3-primitive-object-v1.json'));G=matrix(ZZ,k['graph_half_marking']['full_gram']);ker=G.change_ring(GF(3)).left_kernel().basis_matrix();chosen=None
for v0 in ker.rows():
 v=vector(ZZ,[int(c)if int(c)<2 else -1 for c in v0]);q=(v*G*v)/9
 if q.denominator()==1 and q%2==0:
  chosen=v;break
assert chosen is not None
lat=matrix(QQ,list(identity_matrix(ZZ,16).rows())+[chosen/3]);den=lat.denominator();basis=(den*lat).change_ring(ZZ).row_module().basis_matrix()/den;GG=basis*G*basis.transpose();assert GG.denominator()==1 and all(GG[i,i]%2==0 for i in range(16))
k3={'candidate_v':list(map(int,chosen)),'candidate_class':'sum(v_i half_graph_i)/3','even_norm':str(chosen*G*chosen/9),'integral_pairings':list(map(int,chosen*G/3)),'formal_overlattice_index':3,'formal_new_residual_index':str(3**11),'actual_integral_class_produced':False,'obstruction':'Even integral pairing and norm certify only abstract overlattice admissibility; map into actual K3 H2 and marking needed','hostile':'Reject pairing-integral fractional class as already algebraic/integral on surface'}
# Actual new contraction Hermitian cubic -> degree4 del Pezzo, all Picard operations.
h=json.load(open('campaign-code/theory388/geometry/Hermitian-q2-v1.json'));field=GF(4,'a');lines=[matrix(field,[[field(str(c))for c in row]for row in m])for m in h['lines']];J=matrix(ZZ,h['gram']);ids=h['basis_line_indices'];AG=matrix(ZZ,27,27,lambda i,j:-1 if i==j else int(lines[i].stack(lines[j]).rank()==3));coords=AG.matrix_from_columns(ids)*J.inverse();fro=matrix(ZZ,h['frobenius']);fixed=[i for i in range(27)if matrix(field,[[a*a for a in r]for r in lines[i]]).row_space()==lines[i].row_space()];assert fixed
line_index=fixed[0];ell=coords.row(line_index);assert ell*J*ell==-1 and ell*fro==ell
Proj=identity_matrix(ZZ,7)+(J*ell.column())*ell.row();assert Proj*Proj==Proj and ell*Proj==0 and Proj*fro==fro*Proj
Q=(J*ell.column()).transpose().change_ring(ZZ).right_kernel().basis_matrix();Qgram=Q*J*Q.transpose();assert abs(Qgram.det())==1 and Q*Proj==Q
contraction={'contracted_F2_line_index':line_index,'contracted_line_marking':list(map(int,ell)),'pullpush_full_picard_matrix':[list(map(int,r))for r in Proj],'target_pullback_basis':[list(map(int,r))for r in Q],'target_Picard_gram':[list(map(int,r))for r in Qgram],'target_discriminant':int(Qgram.det()),'rank_source':7,'rank_target':6,'kernel_rank':1,'Frobenius_square':True,'target':'Smooth degree4 del Pezzo from Castelnuovo contraction of the displayed F2 (-1)-line','not_isomorphic_by_K_square':[3,4],'target_equations_serialized':False,'actual_morphism_authority':'written geometric contraction theorem with exact full integral Picard action','original_char3_or_K3_target_bridge':False}
# Changed nearby chain operand and finite base change.
n=json.load(open('campaign-code/theory389/geometry/Rees-nearby-integral-extension-v1.json'))['maps'];inc=matrix(ZZ,n['special_to_nearby']);q=matrix(ZZ,n['nearby_to_vanishing_quotient']);T=matrix(ZZ,n['monodromy']);s=matrix(ZZ,n['chosen_integral_section']);v=vector(ZZ,[2,1,-1,3]);J2=matrix(ZZ,[[0,1],[-1,0]]);pairing=block_diagonal_matrix(J2,J2)
assert q*T*v==-q*v and inc.transpose()*pairing*inc==2*J2 and T*T==1
near={'new_marked_nearby_cycle':list(map(int,v)),'vanishing_quotient':list(map(int,q*v)),'monodromy_image':list(map(int,T*v)),'specialization_intersection_factor':2,'basechange_t_equals_tau_squared':'T²=I allows the same integral section as a map after restricting monodromy to trivial subgroup; no C2-equivariant splitting before base change','integral_section_image':list(map(int,s*q*v)),'original_84_95_realization':False,'source_support_orientation':'Supp(p*B) subset Supp(q*Bprime); no same-open log-CY map asserted for genus2 family'}
# Actual genus2 banana wall, E unionP1 with two nodes, smoothing twister.
wall=[]
for eps in [QQ(-1)/3,QQ(1)/3]:
 stable=[d for d in range(-3,4)if d>eps and (1-d)>-1-eps]
 wall.append({'qE':str(eps),'qP1':str(-1-eps),'stable_E_degrees':stable})
assert wall[0]['stable_E_degrees']==[0,1]and wall[1]['stable_E_degrees']==[1,2]
wallout={'actual_curve':'E union P1 at two distinct points on each, with one additional smooth marked point on P1; stable marked nodal genus2, regular one-parameter smoothing','chambers':wall,'changed_line_bundle':'L of multidegree(0,0) transforms to L tensor O(-E) of multidegree(2,-2)','twister_restrictions':['O_E(p+q)','O_P1(-p-q)'],'local_wall_stability_verified':True,'twister_squared_multidegree':[4,-4],'degree0_two_torsion_not_preserved':True,'global_CH2_map':'Not supplied: extension through universal wall must carry the twister/conductor and boundary cycle, plus psi/rational-tail corrections','source_separating_gluing_hypothesis_fails':'two-node dual graph has cycle, so source Lemma L:prod does not apply'}
# Relative obstruction line over critical-value disk distinguishes compatible boundary sections.
disk={'actual_local_m2_obstruction_real_rank':2,'oriented_slice':'critical-value disk D, normal complex obstruction line','new_boundary_sections':[{'section':'exp(i k t)','k':k,'relative_Euler_number':k}for k in [0,1,-1,2]],'exact_missing_operand':'Global boundary evaluation/perturbation identifies which winding and all d b2,m0,2,m1,1(b1),m2,0(b1,b1) terms; local normal operator does not','source_retraction_guard':'Killed H2 prohibits retraction only; pi1-injectivity is separate','signed_global_disk_count':None}
out={'schema':'Theory390SecondaryGeometryProbes-v1','automatic_promotions':0,'cubic329':cubic,'K3_3primary':k3,'Hermitian_contraction':contraction,'Rees_changed_cycle':near,'genus2_wall':wallout,'disk_relative_boundary':disk}
P.joinpath('secondary-geometry-probes-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS Segre cubic degree9; K3 abstract index3; Hermitian Picard7→6; nearby and wall')
