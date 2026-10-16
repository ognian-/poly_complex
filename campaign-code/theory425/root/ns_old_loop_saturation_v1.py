from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent
data=json.load(open(D/'ns-old-loop-coordinates-output-v1.json'))
base=json.load(open(D.parents[1]/'theory424/root/ns-ribbon-homology-output-v2.json'))
M=matrix(ZZ,data['coordinates']);J=matrix(ZZ,base['basis_intersection'])
L=M.row_module();Sat=L.saturation();S=Sat.basis_matrix();inclusion=S.solve_left(M)
assert all(x in ZZ for x in inclusion.list()) and abs(inclusion.det())==2
form=S*J*S.transpose();sf=form.smith_form(transformation=False);factors=[int(abs(x))for x in sf.diagonal()if x]
rad=form.left_kernel().basis_matrix()*S
differences=matrix(ZZ,[M[1]-M[0],M[2]-M[0],M[4]-M[3],M[5]-M[3]])
assert differences.rank()==4 and differences*J*M.transpose()==0
R=rad.row_module();assert R.rank()==4 and differences.row_module().is_submodule(R)
coeff=S.solve_left(differences)
out=dict(schema='Theory425OldLoopSaturation-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,
    saturated_basis=[list(map(int,row))for row in S],original_in_saturation=[list(map(int,row))for row in inclusion],index=2,
    saturated_pairing=[list(map(int,row))for row in form],nonzero_pairing_smith=factors,
    pairing_radical_basis=[list(map(int,row))for row in rad],four_prym_differences=[list(map(int,row))for row in differences],
    difference_index_in_pairing_radical=int(abs(R.basis_matrix().solve_left(differences).det())),
    guard='The four difference classes project to zero under C49->E0 since each component maps with degree6 to the same corresponding A or B loop. This identifies an actual Prym kernel sublattice, without a full Prym marking or period comparison.')
(D/'ns-old-loop-saturation-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k]for k in ['status','index','nonzero_pairing_smith','difference_index_in_pairing_radical']}),flush=True)
