"""Separate the actual quotient-weighted section objective from its unweighted variant."""
from pathlib import Path
import json, sys
from sage.all import QQ, matrix, vector
ROOT=Path(__file__).resolve().parents[3]; D=Path(__file__).parent
sys.path.insert(0,str(ROOT/'campaign-code/theory392/root'))
from quotient_metric_sections_v1 import source, solve, splitmetric, enc, raw

def main():
 rows=[]
 for name in ['a','b','c']:
  z=source(name); p=matrix(QQ,z['projection']); G=matrix(QQ,z['metric']); T=matrix(QQ,z['feasible_section']); S,_=solve(z)
  data=raw(dict(z,schema='ChainCompositionCorrectionInput-v1'))
  W=matrix(QQ,data['kernel_basis']); N=matrix(QQ,data['homogeneous_coordinate_basis']); n,m=T.dimensions(); Es=[]
  for a,j in data['graded_variables']:
   E=matrix(QQ,n,m); E.set_column(j,W.column(a)); Es.append(E)
  Zs=[sum((c*E for c,E in zip(col,Es)),matrix(QQ,n,m)) for col in N.columns()]
  forced=[(i,j) for i in range(n) for j in range(m) if z['degrees'][i]==z['small_degrees'][j]==0 and p[j,i]!=1]
  F=matrix(QQ,len(forced),len(Zs),lambda a,j:Zs[j][forced[a]])
  x0=F.solve_right(vector(QQ,[-T[i,j] for i,j in forced])); K=F.right_kernel().basis_matrix().transpose()
  base=T+sum((c*Z for c,Z in zip(x0,Zs)),matrix(QQ,n,m))
  tangents=[sum((c*Z for c,Z in zip(col,Zs)),matrix(QQ,n,m)) for col in K.columns()]
  R=p*G.inverse()*p.transpose()
  def inner(A,B,weight): return (weight*A.transpose()*G*B).trace()
  solved=[]
  for label,weight in [('quotient-weighted',R),('unweighted',matrix.identity(QQ,m))]:
   gram=matrix(QQ,len(tangents),len(tangents),lambda i,j:inner(tangents[i],tangents[j],weight))
   pair=vector(QQ,[inner(Z,base,weight) for Z in tangents]); co=-gram.solve_right(pair)
   U=base+sum((c*Z for c,Z in zip(co,tangents)),matrix(QQ,n,m))
   assert all(inner(Z,U,weight)==0 for Z in tangents)
   assert p*U==matrix.identity(QQ,m) and matrix(QQ,z['boundary'])*U==U*matrix(QQ,z['small_boundary'])
   positive=all(U[i,j]>=0 for i in range(n) for j in range(m) if z['degrees'][i]==z['small_degrees'][j]==0)
   assert positive
   if label=='quotient-weighted': assert U==S
   solved.append(dict(objective=label,section=enc(U),positive=True,full_tangent_stationary=True,energy=str(inner(U,U,weight)),retained_energy=str(inner(T,T,weight))))
  H=splitmetric(z,matrix.identity(QQ,m)); delta=S-T
  energy=lambda A:(R*A.transpose()*G*A).trace()
  assert energy((S+T)/2)==(energy(S)+energy(T))/2-energy(delta)/4
  assert T.transpose()*H*delta==0
  unweighted=matrix(QQ,solved[1]['section'])
  rows.append(dict(name=name,target_weight=enc(R),tangent_dimension=len(tangents),objectives=solved,weighted_unweighted_difference_rank=int((S-unweighted).rank()),weighted_minimizer_retained_difference_rank=int(delta.rank()),weighted_midpoint_identity=True,split_retained_minimizer=True))
 out=dict(schema='Theory393SectionObjectiveCorrection-v1',automatic_promotions=0,rows=rows,correction='The frozen base section S minimizes tr(R_G S^t G S), R_G=p G^{-1}p^t. Its unweighted energies were valid comparisons only. Both objectives are now solved independently on the full feasible positive-support affine tangent.',guard='Source and target weights are held fixed inside each minimization. Positive feasible stationary points of these strictly convex quadratics are unique global minima on the retained positive chain-section cone.')
 (D/'experiments/section-objective-correction-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
 print([(r['name'],r['tangent_dimension'],r['weighted_unweighted_difference_rank']) for r in rows],flush=True)
if __name__=='__main__':main()
