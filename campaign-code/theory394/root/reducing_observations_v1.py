"""Actual six-cell gasket: whole differential pairs, volume and cup guards."""
from pathlib import Path
from itertools import combinations
from hashlib import sha256
import json
from sage.all import QQ,matrix,vector
D=Path(__file__).parent;R=D.parents[2]
def enc(A):return [[str(x)for x in row]for row in A.rows()]
def outer(v):return v.column()*v.row()/(v*v)
def main():
 pth=R/'campaign-code/theory391/root/experiments/positive-c-input-v1.json';z=json.loads(pth.read_bytes())
 B=matrix(QQ,z['boundary']);p=matrix(QQ,z['projection']);I=matrix.identity(QQ,6);H0=p.transpose()*p/3;K=I-H0
 vs=[vector(QQ,[0,0,0,1,1,0]),vector(QQ,[0,0,0,1,-1,-2])]
 h=vector(QQ,[0,0,0,1,-1,1]);H1=outer(h);pairs=[];rows=[]
 for v in vs:
  u=B*v;assert B.transpose()*u==3*v and B*u==0
  P=outer(u)+outer(v);pairs.append(P)
  assert P*P==P and B*P==P*B and P*H0==P*H1==0
 assert pairs[0]*pairs[1]==0 and H0+H1+sum(pairs,matrix(QQ,6))==I
 for selected in [(0,),(1,),(0,1)]:
  P=sum((pairs[i]for i in selected),matrix(QQ,6));Q=K-P;Ret=I-P
  O=matrix(QQ,[w for i in selected for w in [B*vs[i],vs[i]]])
  # Unnormalized orthogonal observation rows; normalizing them defines a
  # changed orthonormal observation basis, not an old cell-coordinate event.
  C=O*K*O.transpose();assert C==O*O.transpose()
  Schur=K-K*O.transpose()*C.inverse()*O*K;assert Schur==Q
  assert Q*Q==Q and B*Q==Q*B and Ret*H0==H0 and Ret*H1==H1
  hom=B.transpose()*P/3;assert B*hom+hom*B==P
  weights=[dict(subset=list(S),weight=str(Q.matrix_from_rows_and_columns(S,S).det()))for S in combinations(range(6),Q.rank())]
  assert all(QQ(w['weight'])>=0 for w in weights)and sum(QQ(w['weight'])for w in weights)==1
  # Ordered simplicial cochain cup on the actual triangle graph.
  d=B.transpose();assert Ret*d==d*Ret
  f=vector(QQ,[1,0,0,0,0,0]);rf=Ret*f
  def degree0cup(a,b):return vector(QQ,[a[i]*b[i]if i<3 else 0 for i in range(6)])
  defect=Ret*degree0cup(f,f)-degree0cup(rf,rf)
  rows.append(dict(selected_pairs=list(selected),unnormalized_observation=enc(O),observation_gram=enc(C),normalized_observation_event_weight='1 in the changed mode basis',conditioned_kernel=enc(Q),rank=int(Q.rank()),chain_commutator_rank=int((Q*B-B*Q).rank()),positive_coordinate_volume_law=weights,retained_projection=enc(Ret),retained_homology_ranks=[1,1],homotopy=enc(hom),projector_denominator=str(Ret.denominator()),strict_degree0_cup_defect=list(map(str,defect)),cup_preserved_on_this_control=not bool(defect)))
 harmonic=K-H1;assert harmonic*B==B*harmonic and harmonic*h==0
 assert any(not r['cup_preserved_on_this_control']for r in rows)
 out=dict(schema='Theory394ReducingObservations-v1',automatic_promotions=0,input=dict(path=str(pth.relative_to(R)),bytes=pth.stat().st_size,sha256=sha256(pth.read_bytes()).hexdigest()),boundary=enc(B),harmonic_projectors=[enc(H0),enc(H1)],pair_projectors=list(map(enc,pairs)),rows=rows,harmonic_removal=dict(kernel=enc(harmonic),original_H1_generator=list(map(str,h)),generator_lost=True),guards=['The observation basis changes; these are not conditionals on the original literal cell-coordinate events.','The residual Q is a positive projection DPP in the original cell coordinates. I minus the observed pair projector is the separate unital cochain retraction Ret.','Rational orthogonal contraction preserves homology but need not preserve the integral lattice or strict cup. Removing the harmonic line destroys H1.','No original85/95 attachment, physical receiver or native atlas port follows.'])
 (D/'experiments').mkdir(exist_ok=True);(D/'experiments/reducing-observations-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 print([(r['selected_pairs'],r['rank'],r['projector_denominator'],r['strict_degree0_cup_defect'])for r in rows])
if __name__=='__main__':main()
