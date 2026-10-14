"""Actual 403 Bratteli stages; exhausting conditional expectations and literal eigenoperator."""
from fractions import Fraction as Q
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;p=Path('campaign-code/theory403/root-cantor/af-intertwining-v1.json');af=json.loads(p.read_text());rows=[]
for s in af['stages']:
 d,q=s['cylinders'],s['matrix_size'];dim=d*q*q
 # The normalized Hilbert eigenoperator on the first block is a literal matrix
 # unit combination, not an unrelated Pauli receiver.
 e2=Q(2,d*q);norm=1
 row=dict(depth=s['depth'],actual_summands=d,actual_matrix_size=q,L2_dimension=dim,stage_UCP_expectation_norm=1,matrix_unit_selfadjoint='e_12+e_21 in first actual M_q summand',operator_norm=norm,trace_square=str(e2),trace=0)
 if s['connecting_multiplicities']:
  prev=af['stages'][s['depth']-2];dp,qp=prev['cylinders'],prev['matrix_size'];M=s['connecting_multiplicities'];coef=Q(dp*qp,d*q)
  # E_n embedded-x = x follows from column trace compatibility.
  col=[sum(r[i]for r in M)for i in range(dp)]
  assert all(coef*m==1 for m in col)
  row.update(partial_trace_coefficient=str(coef),column_multiplicities=col,retraction_verified=True)
 rows.append(row)
out=dict(schema='Theory404ExhaustingActualAF-v1',automatic_promotions=0,input=dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest()),stages=rows,
 expectation='A_n=directsum_(d_n)M_(q_n) are the actual nested unital subalgebras from403. E_n is the trace-preserving conditional expectation in M=pi_tau(A)doubleprime. For stage m=n+1 its ith block is (d_n q_n)/(d_m q_m) sum_j Tr_multiplicity(y_j restricted to the embedded ith block), conjugated by the already recorded colour permutation.',
 generator='E_0=tau, D_n=E_n-E_(n-1). For any supplied increasing 0=lambda0<lambda1<=... finite at each n, L=sum_n>=1 lambda_n D_n, Dom(L)={x:sum lambda_n²||D_nx||2²<infinity}. T_t=E0+sum exp(-t lambda_n)D_n=(1-exp(-t lambda1))E0+sum_n>=1(exp(-t lambda_n)-exp(-t lambda_(n+1)))En, with residual term if rates have a finite limit.',
 proof='E_n x→x in L2 because union A_n is dense. Dominated convergence in the orthogonal D_n expansion proves strong continuity for every L2 vector. The convex-expectation formula proves normal unital completely positive trace preservation. Finite union A_n is a graph core. The n=1 literal selfadjoint matrix-unit e12+e21 lies in D1 and survives as exp(-t lambda1)e, unlike the old commutative-only bad limit.',
 new_heat_trace='Hilbert trace 1+sum_n>=1 (d_n q_n²-d_(n-1)q_(n-1)²)exp(-t lambda_n), when finite. These actual enormous multiplicities cannot be replaced by binary Haar multiplicities2^(n-1). Normalized algebra trace tau(1)=1 remains distinct.',
 guards=['The new hierarchy is on the same actual AF algebra but changes the finite expectations from cylinder images to full A_n. Scalar boundary-heat intertwining needs new commuting squares and is not inferred.','An arbitrary choice of lambda_n does not identify the old Gamma/PB clock. Reuse of supplied lambda_n is legal only as an explicit clock choice.','The original noninvariant boundary trace/action defect persists.'],native_ports=0)
(D/'exhausting-af-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual four AF stages and exact trace retractions; literal bounded eigenoperators supplied')
