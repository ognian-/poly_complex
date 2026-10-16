from sage.all import *
from pathlib import Path
import json,importlib.util
D=Path(__file__).parent
s=importlib.util.spec_from_file_location('head','campaign-code/theory416/analytic/quantum_haar_v1.py');head=importlib.util.module_from_spec(s);s.loader.exec_module(head);pi,G,_,_=head.head();K=G.base_ring()
x=json.load(open('campaign-code/theory422/analytic/head-observability-output-v1.json'));out=[]
for row in x['rows']:
 Q=matrix(K,[[K(a)for a in rr]for rr in row['quotient_rows']]);cols=list(dict.fromkeys(tuple(c)for c in Q.columns()));print(row['actions'],'rank',Q.nrows(),'cols',cols,flush=True)
 # Find column simplex whose convex hull contains every original column.
 found=None
 import itertools
 for ids in itertools.combinations(range(len(cols)),Q.nrows()):
  V=matrix(K,[cols[j]for j in ids]).transpose()
  if V.det()==0:continue
  P=V.inverse()*Q
  # Entries are rational for these actual rowspaces.
  if all(QQ(a)>=0 for a in P.list()) and all(sum(P.column(j))==1 for j in range(81)):
   found=(ids,P);break
 assert found is not None
 ids,P=found
 # Positive row normalization gives a UCP observable map C^81 -> C^r.
 Qp=diagonal_matrix(K,[1/sum(rr)for rr in P.rows()])*P
 assert all(sum(rr)==1 for rr in Qp.rows()) and all(a>=0 for a in Qp.list())
 maps=[]
 gens=[G,diagonal_matrix(K,[4]*40+[1]*41)] if Q.nrows()==5 else [diagonal_matrix(K,[4]*40+[1]*41)]
 for A in gens:
  B=Qp.solve_left(Qp*A);assert B*Qp==Qp*A;maps.append(B)
 if Q.nrows()==5:
  B=maps[0];assert B*vector(K,[1]*5)==0
  assert all(AA(B[i,j])<=0 for i in range(5)for j in range(5)if i!=j)
 reduced=Qp.solve_left(matrix(K,[pi]));assert all(AA(z)>=0 for z in reduced.list()) and sum(reduced.list())==1
 if Q.nrows()==5:assert reduced*maps[0]==0
 old=json.load(open('campaign-code/theory418/analytic/clock-rescaling-output-v1.json'));v=vector(K,[K(z)for z in old['witness_v']]);w=vector(K,[K(z)for z in old['witness_w']]);J=matrix(K,81,lambda i,j:pi[j])+K(old['epsilon'])*v.column()*w.row()
 dec=Qp.solve_left(J);assert dec*Qp==J and all(AA(z)>=0 for z in dec.list()) and all(sum(rr)==1 for rr in dec.rows())
 # Choi matrices of diagonal measure/prepare maps are diagonal positive;
 # no numerical eigenvalue test is needed. This extends Qp to M81 by pinching.
 out.append(dict(actions=row['actions'],rank=Q.nrows(),column_vertex_ids=list(ids),ucp_observable_rows=[[str(a)for a in rr]for rr in Qp.rows()],row_stochastic=True,maps=[[[str(a)for a in rr]for rr in B.rows()]for B in maps],reduced_stationary_state=[str(z)for z in reduced.list()],positive_decoder_rows=[[str(a)for a in rr]for rr in dec.rows()],J_CP_factorization=True,source_G_row_sums_zero=True,source_G_column_sums_zero=False,variance='Q:C81 observables -> C^r observables; its CPTP dual embeds reduced densities into original densities. This is not deterministic lumping of arbitrary original densities.',full_quantum_extension='Q(A)=Qp*diag(A) is UCP. For r5 it intertwines matrix-unit head Lindblad and D X_n coupling with r5 classical head and rates4,4,4,1,1; offdiagonal head data is deliberately forgotten.'))
(D/'positive-port-output-v1.json').write_text(json.dumps(dict(schema='Theory423PositivePort-v1',status='PASS-EXACT-UCP-INTERTWINING',rows=out,hostile='Using Qp as a column-stochastic forward density map reverses variance and is rejected: originalG has row sums0 but nonzero column sums.',remaining='This supplies actual observable CP ports retaining J and PF state; faithful reconstruction, cable domain/energy, original physical clock and full source actions remain.',automatic_promotions=0,root_adjudicated=False,native_composable=False),indent=2)+'\n')
