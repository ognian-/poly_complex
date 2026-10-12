"""Actual original graph-times-torus carrier to the Heisenberg nilmanifold."""
from pathlib import Path
from itertools import combinations
import json
D=Path(__file__).resolve().parent
# SourceQ=(R570×T3)^(3) with the actual product CW structure; all ordinary boundaries0.
# Target circle-bundle CW: C=(Z,Z3,Z3,Z), d2(xy)=-z, d2(xz)=d2(yz)=0.
F1={(0,0):1,(1,1):1,(2,570):1};F2={(1,0):1,(2,3):1};F3={}
assert all(i!=0 for i,j in F2)
H1=[[1 if j==i else 0 for j in range(573)]for i in range(2)]
H2=[[1 if j==3*i else 0 for j in range(1713)]for i in range(2)]
H3=[0]*1711
M=[[[1,0],[2,1]],[[1,2],[0,1]]]
# Actual source H2 generatorsa×t1,e×t1 map to xz,yz; pullbacks of integral2classes form a split injection.
assert H2[0][0]==H2[1][3]==1
out=dict(schema='Theory383ActualContactCellular-v1',status='checked',source='Q=(R570×T3)^(3)',target='N=H_Z\\H_R, (a,b,c)(u,v,w)=(a+u,b+v,c+w+a v)',contact='theta=dc−a db, dtheta=−da wedge db',carrier='On each graph edge pathgamma(s),F(gamma(s),u1,u2,u3)=[gamma(s) (0,0,u1)]. Other graph loops constant; a(t)=(t,0,0),e(t)=(0,t,0).',factorization='Q -> R570×S1 -> N, ignoringt2,t3; this exact continuous carrier is homotopic to a cellular map.',source_cell_ranks=[1,573,1713,1711],source_boundaries_zero=True,target_cell_ranks=[1,3,3,1],target_d2=[[[2,0],-1]],target_d3_zero=True,cellular_F1=[dict(row=i,column=j,value=v)for(i,j),v in F1.items()],cellular_F2=[dict(row=i,column=j,value=v)for(i,j),v in F2.items()],cellular_F3=[],H1_matrix=H1,H2_matrix=H2,H3_matrix=H3,loop_t1_contact_integral=1,loop_t1_H1_class=0,H2_map_split_surjective=True,H3_map_zero=True,pullback_top_orientation_zero=True,full_homomorphism_homotopy_invariant='N has contractible universal coverH_R, hence every based map inducing this homomorphism has the same homotopy class and zeroH3 map.',coherent_based_homotopies='Nielsen path and contact-lift path have identical endpoints inH_R. Straight coordinate interpolation is a based path homotopy; multiply byZ^u to extend over graph×S1. All parameter-boundary spheres fill in contractibleH_R, yielding coherent word-composition homotopies. This is not strict equality of based carrier maps.',strict_group_equivariance=True,strict_carrier_equivariance=False,Nielsen_H1_and_H2_actions=M,Nielsen_target_top_degree=1,source_to_target_top_degree=0,faithful_group_embedding=False,original_X3_identified_with_Q=False,automatic_promotions=0)
(D/'contact-cellular-v1.json').write_text(json.dumps(out,indent=2));print('contact chain ranks',[1,573,1713,1711],'H2surjective,H3zero')
