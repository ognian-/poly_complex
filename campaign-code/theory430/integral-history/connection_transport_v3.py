"""Source iterated-integral transport on the literal original rank8 connection."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=D.parents[2];old=json.load(open(R/'campaign-code/theory429/integral-history/connection-induction-output-v1.json'));q8=json.load(open(R/'campaign-code/theory428/integral-history/affine-q8-full-output-v1.json'));Q=[matrix(QQ,r['linear'])for r in q8['rows']];reps=old['coset_representatives'];A=matrix(QQ,[[0,1],[0,0]]);B=A.T
Ds=[block_diagonal_matrix([Q[g][0,j]*A+Q[g][1,j]*B for g in reps])for j in range(4)];lifts=[matrix(QQ,r['lift'])for r in old['lift_rows']]
P=PowerSeriesRing(QQ,'t',default_prec=9);t=P.gen();eye=identity_matrix(P,8)
def exp8(M):
 N=sum(((t*M)**k/QQ(factorial(k))for k in range(9)),zero_matrix(P,8));return matrix(P,8,8,lambda i,j:N[i,j].add_bigoh(9))
def word(mats):
 out=eye
 for M in mats:out=exp8(M)*out
 return out
rows=[]
for a,b in [(QQ(1)/19,QQ(1)/23),(QQ(2)/29,QQ(-1)/31)]:
 # All rectangles lie in a small coordinate plane through0, which avoids the actual punctures.
 loop=[-a*Ds[0],-b*Ds[1],a*Ds[0],b*Ds[1]];Hol=word(loop);rev=word([-M for M in reversed(loop)]);assert all((rev*Hol-eye)[i,j]==0 for i in range(8)for j in range(8))
 assert Hol!=eye
 for j,M in enumerate(loop):assert exp8(M/2)*exp8(M/2)==exp8(M)
 gaugechecks=0
 for g,L in enumerate(lifts):
  transformed=[sum((Q[g][k,j]*Ds[k]for k in range(4)),zero_matrix(QQ,8))for j in[0,1]]
  H2=word([-a*transformed[0],-b*transformed[1],a*transformed[0],b*transformed[1]])
  assert H2==L.change_ring(P)*Hol*L.inverse().change_ring(P);gaugechecks+=1
 # Exact original rank2 block closed expression from nilpotence.
 H=(identity_matrix(QQ,2)+b*B)*(identity_matrix(QQ,2)+a*A)*(identity_matrix(QQ,2)-b*B)*(identity_matrix(QQ,2)-a*A);assert H.det()==1 and H!=identity_matrix(QQ,2)
 # Norm of each actual exponent is at most1 on these selected rectangles.
 Ls=[max(sum(abs(x)for x in row)for row in M.rows())for M in loop];assert max(Ls)<=1
 # Homogeneous total-degree tail is bounded by exp(L)*L^9/9!, L=sum segment norms.
 Ltot=sum(Ls);tail=QQ(3)**ceil(Ltot)*Ltot**9/factorial(9)
 rows.append(dict(a=str(a),b=str(b),exact_original_rank2_holonomy=[[str(x)for x in row]for row in H],full_rank8_formal_holonomy=[[str(x)for x in row]for row in Hol],all8_gauge_transport_squares=True,segment_subdivision_identities=4,reverse_identity_order=8,segment_norms=list(map(str,Ls)),degree8_total_truncation_operator_error_bound=str(tail),total_segment_norm=str(Ltot),curvature_coefficient=[[str(x[2])for x in row]for row in Hol]))
out=dict(schema='Theory430OriginalConnectionTransport-v1',status='PASS',rows=rows,source='1607.03654v2 Theorem1.3 iterated-integral coefficients; exact constant coefficient specialization and ordered products. 2609.23831 nonflat thin holonomy guard separately inspected.',receiver='Actual original-U global rank8 connection, with four retained pullback gauge branches',authority='Exact rational rank2 holonomies; formal rank8 transport throughdegree8 with exact total-degree analytic remainder bound for selected inputs. No formal-kernel proof.',guard='Nonflat transport, not ordinary homotopy-invariant holonomy or a representation ofpi1. No originalV/cylinder/PF or physicalclock map. The source23831 whole-fibre supremum metric is not automatically finite for distinct unbounded linear maps; no direct invocation of its general sewing theorem.',automatic_promotions=0)
(D/'connection-transport-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS sourceiteratedintegrals rank8 gauge16 changed2',flush=True)
