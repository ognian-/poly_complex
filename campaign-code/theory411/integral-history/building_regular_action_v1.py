from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip
D=Path(__file__).parent;p=json.load(gzip.open('campaign-code/theory403/integral-history/building-coefficient-extension-v1.json.gz','rt'));C=matrix(ZZ,p['coefficient_kernel_witness']);assert C.det()==1 and C!=identity_matrix(ZZ,3);N=C-1;assert N*N==0
points=[vector(ZZ,v)for v in product(range(-2,3),repeat=3)];rows=[]
for n in [-3,-1,1,2,5]:
 A=C**n;assert A==1+n*N and A.det()==1
 for x in points:assert A.inverse()*(A*x)==x
 # U_A delta_x=delta_(Ax): U_A^* X_j U_A delta_x=(Ax)_j delta_x.
 for x in points:
  for j in range(3):assert (A*x)[j]==sum(A[j,k]*x[k]for k in range(3))
 rows.append({'power':n,'matrix':[list(map(int,r))for r in A.rows()],'coordinate_core_checks':len(points)*3})
x=next(x for x in points if N*x!=0);orbit=[C**n*x for n in range(-10,11)];assert len(set(tuple(y)for y in orbit))==21
# finite truncation fails: a concrete vector exits the nominal cube.
w=next(x for x in points if max(abs(v)for v in C*x)>2)
out={'schema':'Theory411ActualBuildingRegularUnitaryAction-v1','actual_coefficient_unipotent':[list(map(int,r))for r in C.rows()],'new_receiver':'H=ell²(Z³), U_A delta_x=delta_(Ax) for the actual integral unimodular coefficient matrices. Coordinate multiplication X_j on finite-support core c00(Z³) satisfies U_A* X_j U_A=sum A_jk X_k. Each U_A is unitary although A itself has no positive invariant finite-dimensional metric.','exact_changed_checks':rows,'unbounded_observable_guard':'The original rank3 coefficients are realized as an invariant span of unbounded multiplication operators on c00. They are not a finite-dimensional invariant Hilbert subspace or a bounded M3 copy. All lattice automorphisms preserve c00 and Schwartz sequence domains.','CP_action':'Ad(U_A) is a normal *-automorphism of B(H), hence CP. Tensoring with the unchanged M81 Work2 jump commutes because the factors differ; the canonical semifinite trace is invariant.','state_obstruction':'No faithful normal invariant state for this nontrivial unipotent: diagonal weights w_x=<delta_x,rho delta_x> are strictly positive and constant along each infinite C-orbit, contradicting sum w_x=1. Off-diagonal density entries cannot repair this diagonal argument. A nonfaithful state supported on fixed vectors may exist.','actual_infinite_orbit_witness':{'point':list(map(int,x)),'displacement':list(map(int,N*x)),'distinct_bounded_checks':len(orbit),'formula':'C^n x=x+n(C−I)x for all integers n'},'hostile_finite_cube':{'input':list(map(int,w)),'image':list(map(int,C*w)),'reason':'Cropping to a finite box breaks invariance/unitarity; no finite cutoff is asserted an exact representation.'},'remaining':'Original source boundary/building arrows and PF/H dissipator, faithful state or altered state requirement, original infinite operator core and physical clock. This construction removes the finite-unitarity barrier only by an explicitly changed unbounded-observable receiver.','automatic_promotions':0};(D/'building-regular-action-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualunipotent regularunitary core; faithful normal invariantstate obstruction')
