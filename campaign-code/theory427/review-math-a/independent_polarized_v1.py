"""Independent cheap matrix identities for the added C49 polarization bound."""
from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2];pins={}
def read(p):
    raw=(ROOT/p).read_bytes();pins[p]=hashlib.sha256(raw).hexdigest();return json.loads(raw)
d=read('campaign-code/theory427/root/polarized-closure-output-v1.json');old=read('campaign-code/theory427/root/expanded-prym-lattice-output-v1.json');rib=read('campaign-code/theory424/root/ns-ribbon-homology-output-v2.json')
S=matrix(ZZ,old['saturated_basis']);Q=matrix(ZZ,rib['basis_intersection']);R=matrix(ZZ,d['radical_geometric98']);U=matrix(ZZ,d['integral_duals_geometric98']);C=matrix(ZZ,d['extended_geometric98']);O=matrix(ZZ,d['orthogonal_complement_geometric98'])
assert R==matrix(ZZ,d['radical_in_saturation'])*S and R.rank()==6 and R*Q*S.T==0
assert (S*Q*S.T).rank()==2 and R*Q*U.T==identity_matrix(ZZ,6)
assert C==S.stack(U) and C.rank()==14 and C*Q*C.T==matrix(ZZ,d['extended_gram'])
assert (C*Q*C.T).det()==1 and O.rank()==84 and C*Q*O.T==0 and (O*Q*O.T).det()==1 and abs(C.stack(O).det())==1
assert [abs(x) for x in C.smith_form(transformation=False).diagonal() if x]==[1]*14
out={'status':'PASS','pins':pins,'rank14_integral_unimodular_extension':True,'rank84_orthogonal_complement':True,'dimension_bound_proof':'For a nondegenerate W containing S, W maps onto rad(S)^* by the symplectic pairing. S is in this map kernel, so dim(W/S)>=dim rad(S)=6 and dimW>=14.','Hodge_obstruction_proof':'If S were a weight-one polarized Hodge substructure, its real span would be stable under the Weil complex structure C_W. For a nonzero radical x, Q(x,C_W x)=0 contradicts positivity (up to the fixed overall polarization sign). Thus the eight-span itself cannot be a Hodge substructure.','guards':['Nondegenerate14extension is not proved Hodge-stable.','The symplectic direct decomposition is not an algebraic or polarized Hodge decomposition.','Rank84 complement is not identified with any original84 receiver.'],'automatic_promotions':0}
(D/'independent-polarized-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent14plus84 matrix identities and weight-one obstruction')
