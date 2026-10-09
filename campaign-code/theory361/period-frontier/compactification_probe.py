"""Integral SNC boundary MayerVietoris maps for the literal Fermat receiver.

Standard integral topological source premises are explicit in the written
proof. This is not an assertion of integral weight-spectral-sequence splitting.
"""
from sage.all import ZZ, matrix, vector, identity_matrix
from itertools import combinations
from pathlib import Path
import json
import theory348_integral as n

D=Path('campaign-code/theory361/period-frontier')
edges=list(combinations(range(5),2)); triples=list(combinations(range(5),3))
edge_index={e:i for i,e in enumerate(edges)}
B1=matrix(ZZ,5,10)
for k,(i,j) in enumerate(edges): B1[i,k]=-1;B1[j,k]=1
B2=matrix(ZZ,10,30)
for k,t in enumerate(triples):
    for sheet in range(3):
        for s in range(3):
            face=t[:s]+t[s+1:]
            B2[edge_index[face],3*k+sheet]=(-1)**s
assert B1*B2==0

# The H2-class of D_i∩D_j is the primitive hyperplaneclass in both cubic
# surfaces. Put that class first in each chosen integral H2 basis (rank7).
H2edge=matrix(ZZ,35,10)
for i in range(5):
    for j in range(10):H2edge[7*i,j]=B1[i,j]

def smith(M):
    S,U,V=M.smith_form();assert U*M*V==S
    ds=[int(S[i,i]) for i in range(min(S.dimensions())) if S[i,i]]
    return dict(rank=len(ds),smith_nonzero=ds)
assert smith(B1)=={'rank':4,'smith_nonzero':[1]*4}
assert smith(B2)=={'rank':6,'smith_nonzero':[1]*6}
assert smith(H2edge)=={'rank':4,'smith_nonzero':[1]*4}
H3D=H2edge.right_kernel_matrix(); assert H3D.rank()==6
H2Dpoints=B2.right_kernel_matrix();assert H2Dpoints.rank()==24
H2surfquot_rank=35-H2edge.rank();assert H2surfquot_rank==31

x=json.load(open('campaign-code/theory360/period-hodge/integral-weight-deck-comparison.json'))
W3=matrix(ZZ,x['rational_weight_steps'][0]['basis'])
S,U,V=W3.smith_form();assert U*W3*V==S and all(S[i,i]==1 for i in range(10))
# Homology j_* to the target basis dual to the compactcohomology basis whose
# j* image is W3. The target marking is retained, not a physical cycle recipe.
J=W3; kernel=J.right_kernel_matrix()
assert kernel.rank()==74 and J*kernel.transpose()==0
Ds=[matrix(ZZ,a) for a in x['full_deck_matrices']]
target=[]
for d in Ds:
    h=W3.transpose().solve_right((W3*d).transpose()).transpose()
    assert all(c.denominator()==1 for c in h.list())
    h=h.change_ring(ZZ);assert J*d==h*J and h**3==identity_matrix(ZZ,10)
    target.append(h)
assert all(a*b==b*a for a in target for b in target)

def rows(M):return [[int(c) for c in r] for r in M.rows()]
out={'schema':'Theory361IntegralFermatCompactificationMV-v1',
     'automatic_promotions':0,'boundary_components':5,'boundary_pair_curves':10,
     'boundary_triple_points':30,'boundary_fourfold_intersections':0,
     'component_homology_input':{'surfaces_H1_H3':0,'surfaces_H2_rank_each':7,
         'surface_H2_torsionfree':True,'hyperplane_class_primitive':'degree1 explicit Fermatline witnesses pairing1; retained completion to rank7basis'},
     'H0_edge_boundary':rows(B1),'H0_point_triangle_boundary':rows(B2),
     'H2_pair_to_surface_boundary':rows(H2edge),
     'H0_edge_smith':smith(B1),'H0_points_smith':smith(B2),'H2_pair_smith':smith(H2edge),
     'boundary_H3':{'rank':6,'torsionfree':True,'basis_edge_coordinates':rows(H3D),'deck_action':'trivial because every oriented elliptic fundamentalclass and surfacehyperplaneclass is fixed'},
     'boundary_H2':{'rank':75,'torsionfree':True,'MV_graded_ranks':[31,20,24],
                      'point_kernel_basis':rows(H2Dpoints),'higher_differentials':'only possible d2 lands in H1(surface)=0; source(2,1) for other d2 is zero'},
     'support_LES_integral':'0→H3(barX,Z)→H3(X,Z)→H2(D,Z)→H2(barX,Z)→0',
     'support_LES_first_zero_reason':'H3(D,Z)decktrivial and H3(barX,Z)torsionfree has no trivial deckcharacter; equivariant mapzero integrally',
     'support_LES_last_surjection_reason':'literal Fermatline in a boundarycubicsurface has degree1 in H2(barX)=Z',
     'image_jstar_equals_saturated_native_W3':'sourcepremised rationalSNC identifies rationalspan; supportLES with H2(D)free proves primitiveness integrally, hence equalitywith primitiveintersection',
     'compact_H3_rank':10,'compact_H3_torsionfree':True,
     'marked_jstar_cohomology_rows':rows(W3),'marked_jpush_homology_matrix':rows(J),
     'marked_jpush_kernel_basis':rows(kernel),'marked_compact_deck_matrices':list(map(rows,target)),
     'retained_target_marking':'Choose compactcohomology basis uniquely pulling back to these W3rows; compacthomology basis dual to it. Any GL10(Z) change is retained. No explicit physical compactcyclebasis or compactintersectionmatrix is supplied.',
     'literal_singular_map':'j(z1,z2,z3,z4)=[1:z1:z2:z3:z4]; coefficientZ, complexorientation, degree3 retained',
     'literal_boundary_normal_circle_map':'For Yi=Di minus otherboundary in chartZj=1, epsilon^3<1, let qi=epsilon exp(2piit), h=(1+qi^3)^(1/3) in analytic diskbranch h(0)=1. Set Zi=qi,Zj=1,Zk=hYk for k!=i,j. Equation sums exactlyzero and every coordinate nonzero. DomainYi×S1; orientation cycle then positivenormalcircle.',
     'integral_MHS_split_claim':False,'full_integral_boundary_weight_comparison_claim':False,
     'physical_compact_cycle_basis_supplied':False,
     'authority':'advisory receiverlocal integralboundary proof under explicitly imported integral topological premises and rationalSNC/Griffiths; independent reconstruction/root adjudication required'}
(D/'integral-compactification-maps.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('H0_edge_boundary','H0_point_triangle_boundary','H2_pair_to_surface_boundary','marked_jstar_cohomology_rows','marked_jpush_homology_matrix','marked_jpush_kernel_basis','marked_compact_deck_matrices') and k!='boundary_H2'},indent=2))
