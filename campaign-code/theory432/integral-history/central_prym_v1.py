"""Integral central-cover comparison in an adapted geometric marking."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=D.parents[2]
producer=json.load(open(R/'campaign-code/theory432/root/q8-deck-output-v1.json'))
assert producer['status'].startswith('PASS')
# Cut the genus25 base along a nonseparating loop dual to its nonzero C2 character.
# Gluing two copies crosswise yields one fixed handle and24 exchanged handlepairs.
g=25;N=4*g-2;J=block_diagonal_matrix([matrix(ZZ,[[0,1],[-1,0]]) for _ in range(2*g-1)])
S=identity_matrix(ZZ,N)
for k in range(g-1):
 a=2+4*k
 for j in range(4):S[a+j,a+j]=0
 for j in range(2):S[a+j,a+2+j]=S[a+2+j,a+j]=1
assert S*S==identity_matrix(ZZ,N) and S.T*J*S==J
vp=[vector(ZZ,N,{0:1}),vector(ZZ,N,{1:1})];vm=[]
for k in range(g-1):
 for j in range(2):
  a=2+4*k+j;vp.append(vector(ZZ,N,{a:1,a+2:1}));vm.append(vector(ZZ,N,{a:1,a+2:-1}))
P=matrix(ZZ,vp).T;M=matrix(ZZ,vm).T
assert S*P==P and S*M==-M and P.T*J*M==0
Jp=P.T*J*P;Jm=M.T*J*M;joined=P.augment(M)
assert Jm==2*block_diagonal_matrix([matrix(ZZ,[[0,1],[-1,0]])for _ in range(24)])
assert abs(joined.det())==2**48
assert set(abs(M.smith_form(transformation=False)[i,i])for i in range(48))=={1}
assert set(abs(P.smith_form(transformation=False)[i,i])for i in range(50))=={1}
# Projection is rational, and its half-integral coefficients must not be suppressed.
E=(identity_matrix(QQ,N)-S)/2;assert E*E==E and E.denominator()==2
hostile=(Jm==block_diagonal_matrix([matrix(ZZ,[[0,1],[-1,0]])for _ in range(24)]));assert not hostile
out=dict(schema='Theory432ActualCentralCoverIntegralPrym-v1',status='PASS',actual_function_involution='h_old -> -h_old = g_j squared = phi squared',source_curve_genus=49,quotient_genus=25,free_involution=True,adapted_geometric_marking=True,original_98_marking=False,deck_matrix=[list(map(int,row))for row in S],intersection_matrix=[list(map(int,row))for row in J],anti_invariant_basis=[list(map(int,row))for row in M],invariant_basis=[list(map(int,row))for row in P],anti_invariant_rank=48,invariant_rank=50,anti_invariant_primitive=True,invariant_primitive=True,anti_restricted_polarization_type=[2]*24,invariant_polarization_type=[1]+[2]*24,orthogonal_sum_index=str(2**48),integral_module='Z^2 plus Z[C2]^48',projector_denominator=2,restricted_principal_polarization_hostile_rejected=True,source_mechanism='2609.17703v1 Prym polarisation monodromy and induced-versus-canonical principal distinction; actual topological cut-and-paste realizes an adapted integral comparison',guard='Central actual cover only. No original98 ribbon adapter, fullQ8 integral representation, oldrank4 inclusion, or oldHodge/polarized map is asserted.',automatic_promotions=0)
(D/'central-prym-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualcentralPrym integralrank48 type2^24 index2^48',flush=True)
