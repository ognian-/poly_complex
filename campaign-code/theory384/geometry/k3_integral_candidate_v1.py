"""Integral candidate cut-cycle model for sixfold product; marking remains explicit debt."""
from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent
S=lambda n:matrix(ZZ,n,n,lambda i,j:1 if i==j else -1 if j==i+1 else 0)
V=S(4).tensor_product(S(5));J1=V.transpose()-V;T1=identity_matrix(ZZ,4).tensor_product(-S(5).inverse()*S(5).transpose());assert abs(J1.det())==1 and T1.transpose()*J1*T1==J1 and T1**6==1
# Hexagon arcs delta0..delta3, with delta4=-delta0-delta2, delta5=-delta1-delta3.
R=matrix(ZZ,4,4,lambda i,j:1 if i==j+1 else -1 if j==3 and i in(0,2)else 0);J2=matrix(ZZ,4,4,lambda i,j:1 if j==i+1 else -1 if i==j+1 else 0);T2=-R.inverse();assert T2.transpose()*J2*T2==J2 and T2**6==1 and J2.det()==1
T1=T1.change_ring(ZZ);T2=T2.change_ring(ZZ);D=T1.tensor_product(T2);ambient=-J1.tensor_product(J2);K=(D-1).right_kernel_matrix();G=K*ambient*K.transpose();assert K.nrows()==16
sn=G.smith_form(transformation=False);sf=[int(abs(sn[i,i]))for i in range(16)];det=abs(int(G.det()));out=dict(schema='Theory384K3IntegralTensorCandidate-v1',source_C1_pairing=[list(r)for r in J1.rows()],source_C1_deck=[list(r)for r in T1.rows()],source_C2_pairing=[list(r)for r in J2.rows()],source_C2_deck=[list(r)for r in T2.rows()],invariant_basis=[list(r)for r in K.rows()],invariant_Gram=[list(r)for r in G.rows()],invariant_Gram_smith=sf,determinant=det,determinant_factorization=str(factor(det)),integral_invariant_rank=16,curve_pairing_determinants=[int(J1.det()),int(J2.det())],actual_product_graph_degree=6,conditional_index_squared_if_K3_discriminant81=6**16*81//det if(6**16*81)%det==0 else None,authority='Exact candidate cut-cycle lattice arithmetic; actual topological path identification and graph pullback matrix remain unproved in this packet.',full_K3_pullback_smith_computed=False,automatic_promotions=0)
(P/'k3-integral-tensor-candidate-v1.json').write_text(json.dumps(out,indent=2,default=int));print(sf,det,factor(det),out['conditional_index_squared_if_K3_discriminant81'],flush=True)
