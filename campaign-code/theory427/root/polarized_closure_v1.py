"""Literal nondegenerate extension of the observed C49 eight-lattice."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
d=json.loads((D/'expanded-prym-lattice-output-v1.json').read_text());S=matrix(ZZ,d['saturated_basis'])
J=matrix(ZZ,json.loads((ROOT/'campaign-code/theory424/root/ns-ribbon-homology-output-v2.json').read_text())['basis_intersection'])
G=S*J*S.T;rc=G.left_kernel().basis_matrix();R=rc*S
assert R.nrows()==6 and R*J*S.T==0 and all(abs(x)==1 for x in R.smith_form(transformation=False).diagonal()if x)
# Literal integral duals, not abstract dimensions: U(RJ)^T=I6.
H,U=(R*J).T.hermite_form(transformation=True,include_zero_rows=False)
assert H==identity_matrix(ZZ,6) and R*J*U.T==H
C=S.stack(U);CG=C*J*C.T;assert C.rank()==14 and CG.rank()==14
assert all(abs(x)==1 for x in C.smith_form(transformation=False).diagonal()if x)
O=(C*J).right_kernel().basis_matrix();OG=O*J*O.T
assert O.nrows()==84 and C*J*O.T==0 and abs(C.stack(O).det())==1 and OG.det()==1
def serial(M):return[[int(x)for x in row]for row in M]
out=dict(schema='Theory427ActualC49NondegenerateExtension-v1',status='PASS',old_dimension=8,old_radical_dimension=6,minimum_possible_nondegenerate_extension_dimension=14,radical_in_saturation=serial(rc),radical_geometric98=serial(R),integral_duals_geometric98=serial(U),dual_pairing=serial(R*J*U.T),extended_geometric98=serial(C),extended_gram=serial(CG),extended_gram_determinant=int(CG.det()),extended_gram_smith=[abs(int(x))for x in CG.smith_form(transformation=False).diagonal()],ambient_saturated=True,orthogonal_complement_geometric98=serial(O),orthogonal_complement_rank=84,orthogonal_complement_gram_determinant=int(OG.det()),full_lattice_decomposition_determinant=int(C.stack(O).det()),hodge_stability_proved=False,original_in_house_comparison=False,automatic_promotions=0,root_adjudicated=False)
(D/'polarized-closure-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print({k:out[k]for k in ['status','extended_gram_determinant','extended_gram_smith']})
