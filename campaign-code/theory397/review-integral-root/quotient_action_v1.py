"""Bounded reviewer discovery: the actual H1/cup quotient action already exists."""
from pathlib import Path
from itertools import product,combinations
import json,hashlib
from sage.all import GF,QQ,matrix,vector
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def enc(M):return [[int(x) for x in r] for r in M.rows()]
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def main():
 F=GF(5);E=[matrix(F,[[1,0],[0,-1]]),matrix(F,[[0,1],[0,0]]),matrix(F,[[0,0],[1,0]])]
 K=matrix(F,[[0,0,-1],[-2,0,0],[0,2,0]]);pairs=list(combinations(range(3),2));out=[]
 mp='campaign-code/theory397/integral-history/s-integer22-matrices-v1.json'
 gens=[matrix(QQ,r['matrix']) for r in json.loads((R/mp).read_bytes())['coordinates']]
 for tup in product(range(5),repeat=4):
  g=matrix(F,2,2,tup)
  if g.det()!=1:continue
  cols=[]
  for e in E:
   z=g*e*g.inverse();cols.append(vector(F,[z[0,0],z[0,1],z[1,0]]))
  A=matrix(F,cols).transpose();W=matrix(F,[[A[i,k]*A[j,l]-A[i,l]*A[j,k] for k,l in pairs] for i,j in pairs])
  assert A*K==K*W and A.det()==1
  for e in E:
   for f in E:
    assert g*(e*f-f*e)*g.inverse()==(g*e*g.inverse())*(g*f*g.inverse())-(g*f*g.inverse())*(g*e*g.inverse())
  for n in gens:
   z=((n-matrix.identity(QQ,2))/5).change_ring(F)
   zn=g*z*g.inverse()
   assert A*vector(F,[z[0,0],z[0,1],z[1,0]])==vector(F,[zn[0,0],zn[0,1],zn[1,0]])
  out.append(dict(g=list(tup),conjugation_pullback_on_basis_rows=enc(A),on_ordered_cup_basis_rows=enc(W),beta_equivariant=True))
 assert len(out)==120
 # Quotient centre acts trivially; the exact projective action has 60 images.
 actions={tuple(x for row in q['conjugation_pullback_on_basis_rows'] for x in row) for q in out}
 assert len(actions)==60
 result=dict(schema='Theory397ReviewerDiscoveredQuotientCupAction-v1',status='PASS-advisory',automatic_promotions=0,
  inputs=[pin(mp),pin('campaign-code/theory397/root/sl2-bockstein-v1.json'),pin('campaign-code/theory397/root/original-relator-cups-v1.json')],
  receiver='Actual principal-5 subgroup N of SL2(Z[1/2]); conjugation descends to quotient action on cohomology because inner N acts trivially.',
  convention='For C_g(n)=g*n*g^-1, each saved matrix row gives C_g^*(a_i) as coefficients of (a,b,c). Pullback is contravariant. A left quotient representation is obtained by C_(g^-1)^*. No contragredient convention is suppressed.',
  proof='The exact identity (g*n*g^-1-I)/5=g*((n-I)/5)*g^-1 gives the congruence action. The literal coordinate basis spans H1. Naturality of cup and coefficient Bockstein makes its rank-three cup image invariant; all 120 matrices explicitly satisfy A*K=K*Exterior2(A).',
  quotient_elements_checked=120,literal_coordinate_generator_checks=2640,Lie_bracket_checks=1080,action_image_order=60,rows=out,
  H2_cup_image_dimension=3,H2_remaining_quotient_dimension=9,
  residuals=['This supplies only H1 and its cup/Bockstein image, not the full 22/31 cellular lift.', 'No action on, or equivariant splitting of, the other nine H2 directions is constructed.', 'No integral 3-primary action, global bar3 transgression, original building or recorder adapter follows.'],
  root_adoption_required=True,whole_parent_closed=False)
 (D/'quotient-cup-action-v1.json').write_text(json.dumps(result,indent=2)+'\n')
 print('PASS exact SL2(F5) action on H1 and 3D cup/Bockstein image; 9D quotient remains',flush=True)
if __name__=='__main__':main()
