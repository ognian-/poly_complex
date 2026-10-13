"""Actual disjoint-J11 ring retract and retained odd-interface families."""
from pathlib import Path
import json,hashlib
from sage.all import QQ,matrix
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent

def enc(A):return [[str(x)for x in row]for row in A.rows()]
def main():
 src='campaign-code/theory394/root/experiments/rank14-chow-v1.json';raw=(R/src).read_bytes();old=json.loads(raw);M=matrix(QQ,old['projector']);assert M.dimensions()==(50,50)and M*M==M and M.rank()==14
 I=matrix.identity(QQ,25);Z=matrix(QQ,25);G=matrix.block([[I,Z],[I,Z]])
 assert G*G==G and G.rank()==25 and G.denominator()==1
 inter=M.column_space().intersection(G.column_space()).dimension()
 C=[matrix(QQ,[[1,s],[0,0]])for s in [0,1,-1,QQ(1)/3]]
 for a in C:
  assert a*a==a and a.rank()==1
  for b in C:assert a*b==b
 diag=matrix(QQ,[[1,0],[1,0]]);assert diag*diag==diag
 out=dict(schema='Theory396OddCorrespondenceInterfaces-v1',automatic_promotions=0,actual_receiver=old['receiver'],
  prior_NS_projector=dict(path=src,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()),
  actual_integral_morphism='r:J11 disjoint-union J11 -> itself sends both components by the identity to the first component; r²=r. Contravariant graph action r*(a,b)=(a,a).',
  ring_retract_H1_copy_matrix=enc(diag),ring_retract_NS_matrix=enc(G),ring_retract_NS_rank=25,
  old_NS_rank=14,old_NS_new_NS_image_intersection_dimension=int(inter),NS_change_rank=int((G-M).rank()),
  ring_retract_H1_rank=10,ring_retract_H2_rank=45,
  integral_descent='The identical two components and identity morphisms have the same field of definition as the original X. Graph transpose is integral; no new inverse-degree denominator.',
  minimality='The previously proved geometric-simplicity obstruction gives NSrank>=25 for any nonzero H1 block compatible with every cup. This actual graph attains25 after changing the specified rank14 NS action.',
  retained_nonmultiplicative_family='For any rational2x2 idempotent C acting by identity-graph component correspondences, f_C=C(Delta-graph[-1])/2 is idempotent and f_C e=0. E_C=e+(Delta-e)f_C is idempotent, has the originalNS14 action and H1= C tensor identity10.',
  rational_slope_matrices=[enc(a)for a in C],slope_composition='C_s C_t=C_t; hence E_s E_t=E_t. Different slopes have the same odd image and different kernels.',
  H1_possible_ranks_in_this_rational_component_family=[0,10,20],
  nonmultiplicativity='Every nonzeroH1 member retainsNS14, so violates the actual NS>=25 fullcup guard; an idempotent Chow interface is not a DGA map.',
  guards=['The ring retract changes the prescribed NS projectorM; it does not repair the original simultaneous NS14/H1/cup specification.',
   'The E_C classification covers rational scalar2x2 component graph coefficients, not every End^0(J11) or all algebraic correspondences.',
   'Rational odd projectors invert2 and retain the old NS denominator10; the integral graph retract is a different constructor.',
   'No original characteristic-zero CM15 H1 donor, field-changing map, primitive Hodge cycle or native composition is supplied.'],native_composable=False,whole_parent_closed=False)
 (D/'odd-correspondence-interfaces-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 print('PASS originaldisjoint ringretractNS25; retainedNS14 oddfamily; imageintersection',inter)
if __name__=='__main__':main()
