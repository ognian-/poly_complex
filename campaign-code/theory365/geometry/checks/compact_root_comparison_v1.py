from sage.all import *
import json,pathlib
R=pathlib.Path(__file__).resolve().parents[4];O=pathlib.Path(__file__).parent
D=json.loads((O/'exact-geometry-receipt-v1.json').read_text());I=identity_matrix(QQ,10);Bs=[];Ps=[]
for row in D['compact_deck']['projectors']:
 P=matrix(QQ,row['projector']).transpose();Ps.append(P);Bs.append(matrix(ZZ,P.denominator()*(I-P)).right_kernel().basis_matrix().transpose())
L=block_matrix(1,5,Bs).transpose().row_module(ZZ)
p=R/'campaign-code/theory361/period-frontier/graph-product-projective.json';F=json.loads(p.read_text());hnf=matrix(ZZ,F['family_hnf']);M=json.loads((R/'campaign-code/theory361/period-frontier/integral-compactification-maps.json').read_text());J=matrix(ZZ,M['marked_jpush_homology_matrix']);print('hnfshape',hnf.dimensions(),'jpush',J.dimensions())
# familyHNF rows are native84-coordinate generator rows.
if hnf.ncols()==84:C=J*hnf.transpose()
else:C=J*hnf
N=C.transpose().row_module(ZZ);equal=L==N;Sum=L+N
out=dict(schema='Theory365CompactDeckRootComparison-v1',automatic_promotions=0,projector_homology_bases=[[[int(x)for x in row]for row in B.rows()]for B in Bs],deck_sum_basis=[list(map(int,row))for row in L.basis_matrix().rows()],root_compact_basis=[list(map(int,row))for row in N.basis_matrix().rows()],deck_sum_index=int(abs(L.basis_matrix().det())),root_compact_index=int(abs(N.basis_matrix().det())),embedded_lattices_equal=bool(equal),sum_index=int(abs(Sum.basis_matrix().det())),root_compact_basis_projector_entry_denominators=[int((P*N.basis_matrix().transpose()).denominator())for P in Ps],physical_marking_supplied=False,authority='exact existing physically premised native homology matrices compared; no new physical basis or arbitrary cycle production')
(O/'compact-root-comparison-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if 'basis'not in k and 'bases'not in k},indent=2))
