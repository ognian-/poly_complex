"""An actual multi-arrow gasket diagram with a common positive metric."""
from pathlib import Path
import json
from sage.all import QQ,matrix,vector
D=Path(__file__).parent;R=D.parents[2]
def enc(A):return [[str(x)for x in row]for row in A.rows()]
def main():
 z=json.loads((R/'campaign-code/theory391/root/experiments/positive-c-input-v1.json').read_bytes());o=json.loads((D/'experiments/reducing-observations-v1.json').read_bytes());B=matrix(QQ,z['boundary']);p=matrix(QQ,z['projection']);G=matrix(QQ,z['metric']);I=matrix.identity(QQ,6)
 H0=matrix(QQ,o['harmonic_projectors'][0]);H1=matrix(QQ,o['harmonic_projectors'][1]);Pair=matrix(QQ,o['pair_projectors'][0]);mean=p.transpose()/3
 base=[H0,H0+H1,I-Pair,I];Fs=[];rows=[]
 for vertex in range(3):
  e=matrix(QQ,6,1,{(vertex,0):1});v=e-mean;F=I+v*p;Fi=I-v*p;H=Fi.transpose()*Fi;assert F*Fi==I and F*B==B*F and F*mean==e
  Ps=[F*A*Fi for A in base]
  for i,P in enumerate(Ps):
   assert P*P==P and P*B==B*P and P.transpose()*H==H*P
   for j,Q in enumerate(Ps):assert P*Q==Q*P==Ps[min(i,j)]
  assert all(H[:k,:k].det()>0 for k in range(1,7))
  # H is a literal Gram matrix of the six columns of Fi; all simplex
  # Cayley--Menger minors thus have the appropriate Euclidean sign.
  simplex=[]
  for k in range(1,7):
   Gram=H[:k,:k];dist=matrix(QQ,k+1)
   for i in range(k):dist[0,i+1]=dist[i+1,0]=Gram[i,i]
   for i in range(k):
    for j in range(k):dist[i+1,j+1]=Gram[i,i]+Gram[j,j]-2*Gram[i,j]
   CM=matrix(QQ,k+2);CM[0,1:]=matrix(QQ,1,k+1,[1]*(k+1));CM[1:,0]=matrix(QQ,k+1,1,[1]*(k+1));CM[1:,1:]=dist
   assert (-1)**(k+1)*CM.det()==2**k*Gram.det()
   simplex.append(dict(dimension=k,gram_det=str(Gram.det()),cayley_menger_det=str(CM.det())))
  rows.append(dict(retained_vertex=vertex,chain_automorphism=enc(F),common_metric=enc(H),ordered_projection_ranks=[int(P.rank())for P in Ps],projections=list(map(enc,Ps)),all_arrows_metric_orthogonal=True,original_metric_adjoint_defect_ranks=[int((P.transpose()*G-G*P).rank())for P in Ps],euclidean_simplex_certificates=simplex))
  Fs.append(F)
 transitions=[Fs[(i+1)%3]*Fs[i].inverse()for i in range(3)];assert transitions[2]*transitions[1]*transitions[0]==I
 for i,T in enumerate(transitions):assert T.transpose()*matrix(QQ,rows[(i+1)%3]['common_metric'])*T==matrix(QQ,rows[i]['common_metric'])
 out=dict(schema='Theory394CompatibleSections-v1',automatic_promotions=0,rows=rows,cycle_transitions=list(map(enc,transitions)),holonomy_identity=True,classification='For these nested commuting retained idempotents, all common symmetric positive metrics are exactly independent positive forms on the four successive joint eigenspaces, transported by F. Cross blocks vanish by self-adjointness.',guards=['This is a genuinely different four-arrow diagram, not simultaneous minimization by distinct sections for one fixed objective.','The source and target metrics are transported coherently. A cycle of prescribed transition maps must preserve the starting form; this constructed cycle has identity holonomy.','The Euclidean Gram/CM realization is explicit finite linear geometry; it is not an identification with the original Work2 sheared metric or a geometric Hodge polarization.','Underlying chain automorphisms are rational, not automatically integral or positive on all chains. Retained point sections are positive vertices.'])
 (D/'experiments/compatible-sections-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print([(r['retained_vertex'],r['ordered_projection_ranks'],r['original_metric_adjoint_defect_ranks'])for r in rows])
if __name__=='__main__':main()
