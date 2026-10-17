"""Literal integral push/transfer to the actual elliptic quotient.

Recover coordinates from a proved quotient projector and actual old-loop images,
not by identifying two modules of the same rank.
"""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json

D=Path(__file__).resolve().parent; ROOT=D.parents[2]
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def serial(M):return [[str(x)for x in row]for row in M.rows()]
p0='campaign-code/theory424/root/ns-ribbon-homology-output-v2.json'
p1='campaign-code/theory425/root/ns-old-loop-coordinates-output-v1.json'
p2='campaign-code/theory427/root/polarized-closure-output-v1.json'
d=read(p0);J=matrix(ZZ,d['basis_intersection'])
h,s,p=[matrix(ZZ,x['matrix'])for x in d['deck_generators']]
Id=identity_matrix(QQ,98)
e=sum((h**a*s**b*p**c for a in range(2)for b in range(3)for c in range(3)),zero_matrix(QQ,98))/18
C=matrix(ZZ,read(p1)['coordinates'])
R=matrix(QQ,[C[0]*e,C[3]*e]);assert R.rank()==2
cols=R.pivots()
F=6*e.matrix_from_columns(cols)*R.matrix_from_columns(cols).inverse()
assert F*R==6*e and all(x in ZZ for x in F.list())
F=matrix(ZZ,F)
assert C*F==matrix(ZZ,[[6,0]]*3+[[0,6]]*3)
J0=matrix(ZZ,[[0,-1],[1,0]])
transfer=J0*F.T*J.inverse()
assert all(x in ZZ for x in transfer.list())
transfer=matrix(ZZ,transfer)
assert transfer*F==18*identity_matrix(ZZ,2)
assert F*transfer==18*e
assert transfer*J==J0*F.T and transfer*J*transfer.T==18*J0
assert R*J*R.T==2*J0
duals=matrix(ZZ,read(p2)['integral_duals_geometric98'])
V=duals*F
push_factors=[abs(int(x))for x in F.smith_form(transformation=False).diagonal()if x]
pull_factors=[abs(int(x))for x in transfer.smith_form(transformation=False).diagonal()if x]
out=dict(schema='Theory428ActualC49EllipticTransfer-v1',status='PASS-PENDING-REVIEW',
 inputs=[pin(q)for q in [p0,p1,p2]],receiver='Actual degree18 C49→E0, with geometric A,B basis and complex intersection sign',
 push_geometric98_to_E0=serial(F),transfer_E0_to_geometric98=serial(transfer),E0_intersection=serial(J0),
 degree=18,push_smith=push_factors,transfer_smith=pull_factors,
 six_dual_cycle_elliptic_period_coefficients=serial(V),
 period_formula='integral_Dj dv/w = F_Dj,0 * integral_A dv/w + F_Dj,1 * integral_B dv/w; A and B are one-turn actual elliptic loops',
 geometric_derivation_required=True,automatic_promotions=0,root_adjudicated=False,
 guards=['Transfer is adjoint for the recorded geometric intersection forms and satisfies push-transfer18.',
 'Only the pullback elliptic differential is evaluated on the six dual cycles; remaining48 differentials are pending.',
 'Actual C49/E0 maps do not identify original Work2/poly/object18/84/134 receivers.'])
(D/'c49-elliptic-transfer-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k]for k in ['status','push_smith','transfer_smith','six_dual_cycle_elliptic_period_coefficients']},indent=2))
