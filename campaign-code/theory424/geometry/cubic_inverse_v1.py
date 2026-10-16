"""Separately callable exact inverse on the recorded cubic Hilbert chart."""
from sage.all import *
from pathlib import Path
import json,sys
D=Path(__file__).parent

def forward(parameters):
 R=PolynomialRing(QQ,8,'a');a=R.gens();K=R.fraction_field();S=PolynomialRing(K,6,'x');old=json.load(open('campaign-code/theory421/geometry/cubic-coordinates-output-v1.json'));G=list(map(S,old['equations']));mons=list(S.monomials_of_degree(2));M=matrix(K,[[f.monomial_coefficient(m)for m in mons]for f in G]);b=list(map(QQ,parameters))
 if len(b)!=8 or 1+3*b[4]==0:raise ValueError('Original flat chart requires eight rational parameters and1+3a4 nonzero')
 ev=lambda x:QQ(x.numerator()(b))/QQ(x.denominator()(b));return matrix(QQ,[[ev(x)for x in row]for row in M])

def inverse(coefficient_basis,receiver='original-four-quadrics'):
 if receiver!='original-four-quadrics':raise ValueError('Original cubic Hilbert receiver required')
 N=matrix(QQ,coefficient_basis)
 if N.dimensions()!=(4,21)or N.rank()!=4:raise ValueError('Rank-four basis of quadrics in the recorded21monomial order required')
 A=PolynomialRing(QQ,names=tuple('a'+str(i)for i in range(8))+('inv',));aa=A.gens()[:8];iv=A.gen(8);K=A.fraction_field();S=PolynomialRing(K,6,'x');old=json.load(open('campaign-code/theory421/geometry/cubic-coordinates-output-v1.json'));G=list(map(S,old['equations']));mons=list(S.monomials_of_degree(2));M=matrix(K,[[f.monomial_coefficient(m)for m in mons]for f in G]);ker=N.right_kernel_matrix();eqs=[A(c.numerator())for c in(M*ker.T).list()if c];eqs.append((1+3*aa[4])*iv-1)
 for extra in [0,1,2]:
  mults=sum(([A(1)]if i==0 else list(A.monomials_of_degree(i))for i in range(extra+1)),[]);polys=[m*f for f in eqs for m in mults];mon=sorted({m for f in polys for m in f.monomials()},key=lambda m:(m.degree(),m),reverse=True);C=matrix(QQ,[[f.monomial_coefficient(m)for m in mon]for f in polys]);E=C.echelon_form();linear=[]
  for row in E:
   if any(c and m.degree()>1 for c,m in zip(row,mon)):continue
   f=sum(c*m for c,m in zip(row,mon))
   if f:linear.append(f)
  if not linear:continue
  L=matrix(QQ,[[f.monomial_coefficient(a)for a in A.gens()]for f in linear]);rhs=vector(QQ,[-f.constant_coefficient()for f in linear])
  if L.rank()!=9:continue
  try:v=L.solve_right(rhs)
  except ValueError:continue
  b=list(v[:8])
  if 1+3*b[4]==0:continue
  NN=forward(b)
  if NN.row_space()!=N.row_space():continue
  return dict(schema='Theory424CubicInverse-v1',status='PASS',parameters=list(map(str,b)),macaulay_multiplier_degree=extra,macaulay_rows=C.nrows(),macaulay_columns=C.ncols(),rank=C.rank(),exact_forward_rowspace_verified=True,native_composable=False,automatic_promotions=0)
 return dict(schema='Theory424CubicInverse-v1',status='BOUNDED-REFUSAL',scope='No inverse certified by multiplierdegree<=2 on this original chart; no nonexistence assertion',native_composable=False,automatic_promotions=0)
if __name__=='__main__':
 q=json.loads(Path(sys.argv[1]).read_text());print(json.dumps(inverse(**q),indent=2))
