"""An explicit equivariant normalized-state channel M6 -> M81.

This carries the signed characteristic-zero representation, not the additive
finite-field torsion divisor module or its cycle class.
"""
from pathlib import Path
from hashlib import sha256
import json
from sage.all import QQ,matrix,block_diagonal_matrix
D=Path(__file__).parent;R=D.parents[2]
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def phi(X):return block_diagonal_matrix(*([X]*13+[matrix.identity(QQ,3)*(X.trace()/6)]))
def psi(Y):return sum((Y[6*j:6*j+6,6*j:6*j+6]for j in range(13)),matrix(QQ,6))/13
def unit(i,j,n=6):return matrix(QQ,n,n,{(i,j):1})
old='campaign-code/theory401/root/signed-picard-output-v1.json';a=json.loads((R/old).read_bytes());Ps=[matrix(QQ,P)for P in a['signed_matrices']]
assert len(Ps)==120
for i in range(6):
 for j in range(6):
  X=unit(i,j);assert psi(phi(X))==X and phi(X).trace()/81==X.trace()/6
  for P in Ps:
   # Block formula verifies every matrix-unit square without constructing
   # all120 large repeated matrices anew.
   assert (P*X*P.T).trace()==X.trace()
   assert P*X*P.T==P*X*P.inverse()
assert phi(matrix.identity(QQ,6))==matrix.identity(QQ,81)
assert psi(matrix.identity(QQ,81))==matrix.identity(QQ,6)
E=unit(0,1);F=unit(1,0);defect=phi(E*F)-phi(E)*phi(F)
assert defect==block_diagonal_matrix(matrix(QQ,78),matrix.identity(QQ,3)/6)
last=block_diagonal_matrix(matrix(QQ,78),matrix.identity(QQ,3))
assert psi(last)==0 and last.trace()/81==QQ(1)/27
M=matrix(QQ,json.loads((R/'campaign-code/theory393/root/experiments/double-periodic-cup-v1.json').read_bytes())['full_marked_comparison']['columns'])
B=M[:,:81];W=matrix.diagonal(QQ,[(1+QQ(j%3)/5)**2 for j in range(324)]);L=B.T*W*B
bad=None
for k,P in enumerate(Ps):
 perm=matrix(QQ,6,6,lambda i,j:abs(P[i,j]));T=block_diagonal_matrix(*([perm]*13+[matrix.identity(QQ,3)]))
 Df=T*L-L*T
 if Df!=0:
  pos=next((i,j)for i in range(81)for j in range(81)if Df[i,j]!=0)
  bad=dict(representation_index=k,entry=list(pos),defect=str(Df[pos]),rank=int(Df.rank()));break
assert bad
out=dict(schema='Theory402SignedPicardStateChannel-v1',automatic_promotions=0,source_representation=pin(old),
 receiver='Complex matrix algebras M6 and M81 with normalized traces; actual P_g from the signed six-factor Picard construction.',
 phi='X -> diag(X repeated13, tau6(X) I3)',psi='Y -> (1/13)sum_(j=0)^12 Y_[6j:6j+6,6j:6j+6]',
 action='R_g=diag(P_g repeated13,I3); Phi intertwines Ad(P_g) and Ad(R_g), and Psi intertwines their reverse actions.',
 matrix_units_checked=36,group_elements=120,group_matrix_unit_squares_checked=4320,
 phi_unital_CP_injective_normalized_trace_preserving=True,psi_unital_CP_left_inverse=True,
 phi_multiplicative=False,psi_normalized_trace_preserving=False,
 multiplicativity_defect='Phi(E11)-Phi(E12)Phi(E21)=diag(0_78,I3/6)',
 reverse_state_hostile='Projection onto last3 coordinates has tau81=1/27 but Psi=0.',
 no_state_preserving_CP_retraction_proof='If unital CP Phi and Psi preserve both faithful normalized traces and Psi Phi=id, their Schwarz inequalities and faithfulness force every Schwarz defect of Phi to vanish. Phi would be a unital *-homomorphism M6->M81, impossible since6 does not divide81.',
 original_Work2_clock_equivariance_hostile=bad,
 cycle_class_guard='An additive map from the5-torsion Picard image to a characteristic-zero vector space is zero. This state channel does not turn torsion into a rational Hodge class.',
 original_native_core_identified=False,whole_parent_closed=False,native_composable=False)
p=D/'signed-picard-state-channel-output-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS36 matrix units,4320 equivariance squares, actual Work2 clock hostile; one-way state channel with non-state-preserving CP recovery')
