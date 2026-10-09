"""Literal contravariant constraints on every new full-box recorder branch."""
import json,gzip
from pathlib import Path
from fractions import Fraction as Q
ROOT=Path.cwd();OUT=Path(__file__).resolve().parent
def main():
 packet=json.load(gzip.open(OUT/'allbox-literal-operands-v1.json.gz','rt'));scale=Q(packet['grid_scale']);rows=[]
 for raw in packet['rows']:
  e=raw['move'];A=(Q(49)**(-e),Q(49)**e);b=tuple(map(Q,raw['affine_translation']))
  slo,ss=[tuple(Q(v)*scale for v in row)for row in raw['source_grid']]
  tlo,ts=[tuple(Q(v)*scale for v in row)for row in raw['target_grid']]
  n=(Q(2),Q(-3));tcenter=tuple(tlo[j]+ts[j]/2 for j in range(2));c=sum(n[j]*tcenter[j]for j in range(2))
  pulled=tuple(n[j]*A[j]for j in range(2));threshold=c-sum(n[j]*b[j]for j in range(2))
  for bits in[(0,0),(0,1),(1,0),(1,1)]:
   x=tuple(slo[j]+bits[j]*ss[j]for j in range(2));target=tuple(tlo[j]+bits[j]*ts[j]for j in range(2))
   assert sum(n[j]*target[j]for j in range(2))-c==sum(pulled[j]*x[j]for j in range(2))-threshold
  # Independently specified target x>=impossible remains empty in the
  #source rectangle. The affine map alone has no empty global point fibre.
  impossible=tlo[0]+ts[0]+1;ipull=impossible-b[0]
  assert A[0]*(slo[0]+ss[0])<ipull
  if raw['index']in[161,500,14592]:rows.append(dict(index=raw['index'],target_normal=list(map(str,n)),target_relation='<=',target_threshold=str(c),source_normal=list(map(str,pulled)),source_relation='<=',source_threshold=str(threshold),empty_target_constraint=str(impossible),empty_target_relation='target_x>=empty_target_constraint',equivalent_empty_target_halfspace='-target_x<=-empty_target_constraint',empty_source_relation='A_x*source_x>=empty_target_constraint-b_x',empty_source_threshold=str(ipull),independent_empty_source_bound=str(A[0]*(slo[0]+ss[0]))))
 out=dict(schema='Theory365LiteralAffineConstraintPullback-v2',automatic_promotions=0,literal_branch_count=len(packet['rows']),contravariant_corner_equalities=4*len(packet['rows']),empty_constraint_tests=len(packet['rows']),fixtures=rows,
  preserved_guards=['originalsource/targetcontrolandcompletecellprefix','everypointinsideclaimedclosedroutingrectangle','validCantortailcheckpointguardretainedseparately','rationaldiagonalmapandphysicaltranslation','nonemptyspecifiedbasepointversusemptyconstraintfibre','centered targetnormal(2,-3) uses <=; impossible rightward target x constraint uses >='],
  actual_compiler_backend_port=False,filtered_Tor_adapter='separate genuinecentralcoverderivedreceipt supplies actualnonflatTor input;no affineconstraintTor identification')
 (OUT/'affine-constraint-pullback-receipt-v2.json').write_text(json.dumps(out,indent=2)+'\n')
 print('all14592 literal contravariant constraints and emptyfibre controls PASS',flush=True)

if __name__=='__main__':main()
