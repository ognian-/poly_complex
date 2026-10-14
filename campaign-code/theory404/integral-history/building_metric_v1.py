from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent
old=json.load(gzip.open('campaign-code/theory403/integral-history/building-coefficient-extension-v1.json.gz','rt'));vs=[matrix(ZZ,x)for x in old['full_lattice_vertices']]
bs=[diagonal_matrix(ZZ,v)for v in[[64,1,1],[64,1,2],[128,1,2]]];chamb=[]
for B in bs:chamb.append(not any(B.column_module()==v.column_module()for v in vs))
assert any(chamb)
# L2 subset L1 subset L0, successive2indices, plus2L0subsetL2 index2.
assert all((bs[i].inverse()*bs[i+1]).det()==2 for i in[0,1]);assert(bs[2].inverse()*(2*bs[0])).det()==2
h=identity_matrix(ZZ,3);h[0,1]=128;acts=[B.inverse()*h*B for B in bs];assert all(C in MatrixSpace(ZZ,3) and C.det()==1 for C in acts);assert any(C!=identity_matrix(ZZ,3)for C in acts)
# Coefficient restrictions are inclusions of actual intersections; same ambient h gives face naturality.
for i in range(3):
 for j in range(i+1,3):assert acts[i]*(bs[i].inverse()*bs[j])==(bs[i].inverse()*bs[j])*acts[j]
# Transport actual Work2 marked quotient energy into the minimal retained residue overlattice.
p=json.load(open('campaign-code/theory403/integral-history/residue-minimal-enlargement-v1.json'));T=matrix(QQ,p['exact_basis']);M=matrix(QQ,json.load(open('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'))['full_marked_comparison']['columns']);N=M[:,:80].augment(M[:,81:]);W=diagonal_matrix(QQ,[(1+QQ(j%3)/5)**2 for j in range(324)]);G=(N.T*W*N).inverse();Z=block_diagonal_matrix(T,identity_matrix(QQ,4));Gp=Z.T*G*Z;assert Z.det()**2==QQ(1)/81;assert Gp!=G
# A literal changed residue vector displays positive rational metric cost.
e=vector(QQ,[1]+[0]*83);cost=(Z*e)*G*(Z*e);assert cost>0
enc=lambda A:[[str(v)for v in r]for r in A.rows()]
out={'schema':'Theory404ActualBuildingChamberMetricOverlattice-v1','new_chamber_lattices':[enc(B)for B in bs],'vertices_not_in_old_carrier':chamb,'successive_indices':[2,2,2],'actual_stabilizer':enc(h),'actual_coefficient_actions':[enc(C)for C in acts],'coefficient_naturality_all_faces':True,'building_guard':'Actual new Q2 chamber with exact stabilizer; no identification with source complex Tits boundary, full PGL3 building or graphCstar operator.','original84_quotient_energy_Gram':enc(G),'changed84_overlattice_Gram':enc(Gp),'Gram_determinant_ratio':'1/81','first_changed_residue_energy':str(cost),'original_lattice_guard':'The invariant split exists only after index9 enlargement. Actual original Work2 quotient metric changes by congruence; no original integral split or same-open nearby functor follows.','automatic_promotions':0}
(D/'building-metric-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS newchamber',chamb,'full84originalmetric transport')
