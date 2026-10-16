"""Smallest linear action/state port containing the actual retained comparison."""
from sage.all import *
from pathlib import Path
import json,importlib.util
D=Path(__file__).parent
s=importlib.util.spec_from_file_location('head','campaign-code/theory416/analytic/quantum_haar_v1.py');head=importlib.util.module_from_spec(s);s.loader.exec_module(head);pi,G,_,_=head.head();K=G.base_ring()
x=json.load(open('campaign-code/theory418/analytic/clock-rescaling-output-v1.json'));v=vector(K,[K(z)for z in x['witness_v']]);w=vector(K,[K(z)for z in x['witness_w']]);J=matrix(K,81,lambda i,j:pi[j])+K(x['epsilon'])*v.column()*w.row();R=diagonal_matrix(K,[4]*40+[1]*41)
def hull(gens):
 Q=J.row_space().basis_matrix();ranks=[Q.nrows()]
 while True:
  P=Q
  for A in gens:P=P.stack(Q*A)
  Q1=P.row_space().basis_matrix();ranks.append(Q1.nrows())
  if Q1.nrows()==Q.nrows():return Q1,ranks
  Q=Q1
rows=[]
for name,gens in [('D_squared',[R]),('head_G_and_D_squared',[G,R])]:
 Q,ranks=hull(gens);maps=[Q.solve_left(Q*A)for A in gens];decode=Q.solve_left(J)
 assert all(B*Q==Q*A for A,B in zip(gens,maps))and decode*Q==J
 state=Q.solve_left(matrix(K,[pi]));assert state*Q==matrix(K,[pi])
 rows.append(dict(actions=name,rank_sequence=ranks,minimal_retained_dimension=Q.nrows(),new_coordinates_over_rank2=Q.nrows()-2,quotient_rows=[[str(a)for a in rr]for rr in Q.rows()],target_operators=[[[str(a)for a in rr]for rr in A.rows()]for A in maps],decoder=[[str(a)for a in rr]for rr in decode.rows()],state_row=[[str(a)for a in rr]for rr in state.rows()],exact_intertwining=True))
assert rows[0]['minimal_retained_dimension']==3
out=dict(schema='Theory422HeadObservability-v1',status='PASS',actual_receiver='Original81 PF head and fixed rank2 J from418, original G and D² couplings',rows=rows,proof='Any linear port Qprime factoring J and intertwining every declared source action has rowspace containing rows(J) and invariant under right multiplication by those actions. Induction forces it to contain the computed Krylov word span. The span stabilizes exactly, and its basis Q realizes all actions by the displayed unique matrices; this attains the minimal dimension. Original PF state is a decoded row.',guard='Linear action-and-state observability only. No positivity or complete positivity, Hilbert/cable domain, generator Dirichlet form or geometric/physicalclock identification is inferred from target matrices.',remaining='Construct a positive/state-compatible realization of the minimal port and compare with original cable energy/domain; full sourceaction and physicalclock remain.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'head-observability-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',[(x['actions'],x['rank_sequence'])for x in rows])
