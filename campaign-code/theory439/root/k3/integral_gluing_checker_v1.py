#!/usr/bin/env python3
"""Finite exact source adapter; geometry/Torelli authority is in reviewed prose."""
from sage.all import *
from itertools import product,combinations
from pathlib import Path
import argparse,json,hashlib
I=list(combinations(range(4),2))
def wedge(B):
 return matrix(QQ,[[B[i,k]*B[j,l]-B[i,l]*B[j,k] for k,l in I] for i,j in I])
def pairing(e,f):
 if len(set(e+f))<4:return 0
 s=list(e+f);return (-1)**sum(s[i]>s[j] for i in range(4) for j in range(i+1,4))
G=matrix(ZZ,[[pairing(e,f) for f in I] for e in I])
def lists(M):return [[str(x) if x not in ZZ else int(x) for x in row] for row in M]
def pin(p):
 b=Path(p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def run(a,mode):
 if a in [0,1,-1]:raise ValueError('excluded singular parameter a=0,+1,-1')
 if mode=='cm' and a!=QQ(1)/3:raise ValueError('CM computation is only marked at a=1/3')
 D_value=a*a-1
 E=EllipticCurve(QQ,[0,9,0,-24/D_value,16/D_value**2])
 assert E.discriminant()!=0
 J=matrix(ZZ,[[0,-1],[1,-1]]);assert J**2+J+1==0
 # p_*tau p^*=-id from dihedral trace; the identity factor has trace2.
 trace=2*(2*identity_matrix(ZZ,4)-identity_matrix(ZZ,2).tensor_product(J+J**2))
 assert trace==6*identity_matrix(ZZ,4)
 # W tensor basis e1f1,e1f2,e2f1,e2f2; negative cup tensor sign.
 B=matrix(ZZ,[[0,1],[-1,0]]);GW=-B.tensor_product(B)
 action=identity_matrix(GF(3),2).tensor_product(J.change_ring(GF(3)))
 def canon(v):
  v=vector(GF(3),v); first=next(x for x in v if x);return tuple(int(x/first) for x in v)
 lines=sorted({canon(v) for v in product(range(3),repeat=4) if any(v)})
 stable=[v for v in lines if canon(action*vector(GF(3),v))==v]
 assert len(lines)==40 and len(stable)==4
 assert all((vector(ZZ,v)*GW*vector(ZZ,v))%3==0 for v in stable)
 # Remaining cubic's exact coefficients and Newton polygon over unramified k cover.
 R=PolynomialRing(QQ,'a'); aa=R.gen();K=R.fraction_field();S=PolynomialRing(K,'x');x=S.gen();D=aa**2-1
 a2=9;a4=-24/D;a6=16/D**2
 psi3=3*x**4+4*a2*x**3+6*a4*x**2+12*a6*x+(4*a2*a6-a4**2)
 cubic=x**3+12*x*x-48*x/D+64/D**2
 assert psi3==3*x*cubic
 shifted=cubic(x-4)
 expected=x**3-(48*aa**2/D)*x+64*aa**2*(2*aa**2-1)/D**2
 assert shifted==expected
 vals={i:int(shifted[i].numerator().valuation(aa)-shifted[i].denominator().valuation(aa)) for i in [0,1,3]}
 assert vals=={0:2,1:2,3:0}
 # All four candidates have same index/Gram; monodromy is genuinely necessary.
 candidate=[]
 for v in stable:
  gen=identity_matrix(QQ,4).stack(matrix(QQ,1,4,[QQ(t)/3 for t in v]))
  lattice=ZZ**4
  HH=(3*gen).change_ring(ZZ).row_module().basis_matrix().change_ring(QQ)/3
  gram=HH*(3*GW)*HH.transpose();assert gram.det()==9
  assert all(t in ZZ for t in gram.list());assert all(gram[i,i]%2==0 for i in range(4))
  candidate.append(dict(line=list(v),gram=lists(gram),determinant=int(gram.det())))
 # Literal quotient H1 wedge with a canonical symplectic torsion marking.
 L=identity_matrix(QQ,4);L.set_column(0,vector(QQ,[1,0,1,0])/3)
 W=wedge(L);Wi=W.inverse();pure=matrix(ZZ,[[1,0,0,0,0,0],[0,0,0,0,0,1]])
 N=matrix(ZZ,[(Wi*row).list() for row in pure.rows()]);T=(N*G).right_kernel_matrix()
 gram=T*G*T.transpose();assert abs(gram.det())==9
 if mode=='cm':
  L=identity_matrix(QQ,4);L.set_column(0,vector(QQ,[1,0,1,-1])/3);Wi=wedge(L).inverse()
  curves=[matrix(ZZ,4,2,[1,0,0,1,0,0,0,0]),matrix(ZZ,4,2,[0,0,0,0,1,0,0,1]),block_matrix([[identity_matrix(ZZ,2)],[identity_matrix(ZZ,2)]]),block_matrix([[identity_matrix(ZZ,2)],[J]])]
  cols=[]
  for C in curves:
   c=vector(QQ,[C[i,0]*C[j,1]-C[i,1]*C[j,0] for i,j in I]);cols.append(Wi*c)
  N=matrix(ZZ,cols);T=(N*G).right_kernel_matrix();gram=T*G*T.transpose()
  change=matrix(ZZ,[[1,1],[0,-1]]);reduced=change*gram*change.transpose()
  assert reduced==matrix(ZZ,[[6,3],[3,6]])
  cm=dict(parameter='1/3',H1_quotient_basis=lists(L),algebraic_generators=lists(N),transcendental_basis=lists(T),gram=lists(gram),reduced_gram=lists(reduced),kummer_gram=lists(2*reduced),kummer_determinant=int((2*reduced).det()))
 else:cm=None
 return dict(schema='Theory439IntegralGluingFiniteCheck-v1',status='PASS',parameter=str(a),mode=mode,specialized_plus_curve_coefficients=[str(t) for t in E.ainvs()],specialized_plus_discriminant=str(E.discriminant()),specialized_plus_j=str(E.j_invariant()),operator_multiplier=6,generic_correspondence_index=3,total_projective_mod3_lines=40,zeta_stable_lines=stable,candidate_extensions=candidate,division_polynomial=str(psi3),depressed_cubic=str(shifted),a0_newton_valuations=vals,root_valuation='2/3',cube_cover_unramified_at_a0=True,quotient_generic_gram=lists(gram) if mode!='cm' else None,cm=cm,authority='exact finite algebra supporting a separately reviewed geometric proof; not automatic Torelli or field-descent verification',generic_lattice_requires_nonisogeny=True,old_H1_comparison_verified_by_this_finite_checker=False,arithmetic_Y_isomorphism=False,automatic_promotions=0)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--a',default='2');p.add_argument('--mode',choices=['gluing','cm'],default='gluing');p.add_argument('--output');a=p.parse_args()
 try:r=run(QQ(a.a),a.mode)
 except (ValueError,TypeError,ZeroDivisionError) as e:print(json.dumps(dict(status='REJECT',reason=str(e),automatic_promotions=0)));raise SystemExit(2)
 t=json.dumps(r,indent=2)+'\n';print(t,end='')
 if a.output:Path(a.output).write_text(t)
