"""Integral saturation, actual symmetry and enlarged period observation."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json

D=Path(__file__).resolve().parent
ROOT=D.parents[2]
def read(p):return json.loads((ROOT/p).read_text())
def serial(m):return [[str(x)for x in row]for row in m.rows()]
oldpath='campaign-code/theory425/root/ns-old-loop-coordinates-output-v1.json'
newpath='campaign-code/theory427/root/ns-phi-loop-coordinates-output-v1.json'
C=matrix(ZZ,read(oldpath)['coordinates'])
N=matrix(ZZ,read(newpath)['coordinates'])
J=matrix(ZZ,read('campaign-code/theory424/root/ns-ribbon-homology-output-v2.json')['basis_intersection'])
assert N[:3]==C[:3] and sum(N.rows()[3:])==sum(C.rows()[3:])
B=C.stack(N[3:5])
assert B.rank()==8
factors=[abs(x)for x in B.smith_form(transformation=False).diagonal()if x]
assert factors==[1]*7+[2]
h=sum(C.rows())/2
assert all(x in ZZ for x in h)
S=matrix(ZZ,[h]+C.rows()[1:]+N.rows()[3:5])
assert S.rank()==8 and all(abs(x)==1 for x in S.smith_form(transformation=False).diagonal()if x)
O=B.matrix_from_columns(S.pivots())*S.matrix_from_columns(S.pivots()).inverse()
assert O*S==B and abs(O.det())==2 and all(x in ZZ for x in O.list())
# Normalized observation: E0 push /6; omega_A/I_A, omega_B/I_B,
# omega_C/I_C encoded in rational basis (1,zeta), with zeta^2+zeta+1=0.
chars=[(1,0),(0,1),(-1,-1)]
cols=[]
for i in range(3):cols.append([1,0,*chars[i],0,0,0,0])
for i in range(3):cols.append([0,1,0,0,*chars[i],*chars[i]])
for i in range(2):cols.append([0,1,0,0,*[-x for x in chars[i]],*chars[i]])
observer=matrix(QQ,cols).transpose()
assert observer.det()!=0
sat_observer=observer*O.inverse().transpose()
# The geometric image of S is derived using phi^2=h-deck and actual425
# h-deck identity on the old six; phi fixes h and A_i.
phiS=matrix(ZZ,[h]+N.rows()[1:]+C.rows()[3:5])
phi=phiS.matrix_from_columns(S.pivots())*S.matrix_from_columns(S.pivots()).inverse()
assert phi*S==phiS and all(x in ZZ for x in phi.list())
assert phi**2==identity_matrix(QQ,8)
G=S*J*S.transpose()
assert phi*G*phi.transpose()==G
assert G.rank()==2
# Every Wj is now a literal ambient integral vector; their span has rank2.
W=matrix(ZZ,[3*N[3+j]+3*C[3+j]-2*sum(C.rows()[3:])for j in range(3)])
assert W.rank()==2 and sum(W.rows())==0 and W*J*S.transpose()==0
wcoords=W.matrix_from_columns(S.pivots())*S.matrix_from_columns(S.pivots()).inverse()
assert wcoords*S==W
responses=sat_observer*wcoords.transpose()
assert responses[:6]==zero_matrix(QQ,6,3)
assert responses[6:]==6*matrix(QQ,chars).transpose()
# Old observer loses exactly two directions on the actual eight-span.
assert sat_observer[:6].rank()==6 and sat_observer[:6].right_kernel().dimension()==2
# Hostile: invert the new form's phi sign. It then duplicates the old B
# character and cannot distinguish any W_j.
wrong=matrix(QQ,observer)
for c in [6,7]:
    wrong[6,c]*=-1;wrong[7,c]*=-1
assert wrong.det()==0 and wrong.rank()==6
boxes=[]
for p in ['campaign-code/theory426/root/prym-period-A2-output-v4.json',
          'campaign-code/theory426/root/prym-period-B54-output-v4.json',
          'campaign-code/theory427/root/prym-even-B54-output-v1.json']:
    box=list(map(QQ,read(p)['primitive_period_rational_box']))
    assert not(box[0]<=0<=box[1] and box[2]<=0<=box[3])
    boxes.append(dict(path=p,sha256=sha256((ROOT/p).read_bytes()).hexdigest()))
out=dict(schema='Theory427ExpandedPrymLattice-v1',status='PASS-PENDING-REVIEW',
         generated_basis=['A0','A1','A2','B0','B1','B2','phiB0','phiB1'],
         integral_generated_basis=serial(B),generated_smith=list(map(int,factors)),
         saturated_basis_labels=['h','A1','A2','B0','B1','B2','phiB0','phiB1'],
         saturated_basis=serial(S),generated_in_saturation=serial(O),saturation_index=2,
         saturation_is_ambient_integral=True,restricted_gram=serial(G),restricted_gram_rank=2,
         actual_phi_on_saturation=serial(phi),actual_phi_order_on_this_span=2,
         observer_on_generated_basis=serial(observer),observer_determinant=str(observer.det()),
         observer_on_saturation=serial(sat_observer),saturated_observer_determinant=str(sat_observer.det()),
         old_observer_kernel_dimension=2,new_observer_kernel_dimension=0,
         W_ambient98=serial(W),W_in_saturation=serial(wcoords),W_observer_responses=serial(responses),
         W_span_rank=2,W_sum_zero=True,W_in_restricted_pairing_radical=True,
         wrong_phi_character_observer_rank=6,nonzero_actual_periods=boxes,
         guards=['Eight-dimensional saturated actual geometric sublattice; not full98 symmetry or full49x98 periods.',
                 'Normalized rational output encodes actual complex periods over R using certified nonzero constants and independent1,zeta.',
                 'No arbitrary caller existence or original in-house marking; no algebraic-cycle conclusion.',
                 'W pairing-radical membership is a new exact geometric computation on this enlarged span, not inferred from the previous observer kernel.'],
         root_adjudicated=False,automatic_promotions=0)
(D/'expanded-prym-lattice-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k]for k in ['status','saturation_index','restricted_gram_rank','observer_determinant','saturated_observer_determinant','W_span_rank']}))
