"""Independent lex quotient multiplication and 2-adic Smith reconstruction."""
from sage.all import *
from pathlib import Path
from itertools import combinations_with_replacement
import json,time
D=Path(__file__).resolve().parent
checks=[]
def check(name,ok,hostile=False):
 assert ok,name
 checks.append(dict(name=name,passed=True,hostile=hostile))
R=PolynomialRing(QQ,names=('P','p','Q','q'),order='lex');P,p,Q,q=R.gens()
H=p*p/2-P*P/6+q**3-3*q*Q**2/2+Q**3/2
G=p*P**3/9-P**4/18-3*Q**3*p*p/2-3*q*Q**2*p*P/2-3*Q**3*p*P/2+(-q*q*Q-q*Q**2+Q**3/2)*P**2-3*q**3*Q**3/2+9*q*q*Q**4/8+9*q*Q**5/4-15*Q**6/8
sections=[R(1),Q,Q*p+2*q*P/3+Q*P/3,9*q*Q**2/2-9*Q**3/2+P**2,q*q*Q**2-q*Q**3/2-Q**4/2-2*Q*p*P/3-2*q*P**2/9-Q*P**2/9,3*q*Q**2*p/2+2*q*q*Q*P+q*Q**2*P/2-Q**3*P-p*P**2/3+P**3/9]
extra=[P,p*P+3*Q**3/2+3*q*Q**2/2-3*q*q*Q,-Q**3*p/2-q*Q**2*P/2-P**3/27]
quad=[a*b for a,b in combinations_with_replacement(sections,2)]
cubic=[a*b*c for a,b,c in combinations_with_replacement(sections,3)]
rows=[]
for hv,gv in [(1,1),(2,5)]:
 I=R.ideal(H-hv,G-gv)
 n2=[I.reduce(a)for a in quad+extra]
 n3=[I.reduce(a)for a in cubic]
 nmult=[I.reduce(a*b)for a in sections for b in extra]
 mons=sorted(set(m for f in n3+nmult for m in f.monomials()),key=str)
 def vec(f):return vector(QQ,[f.monomial_coefficient(m)for m in mons])
 C=matrix(QQ,[vec(f)for f in n3]);M=matrix(QQ,[vec(f)for f in nmult])
 check('coordinate-cubic-rank-%s-%s'%(hv,gv),C.rank()==52)
 B=C.matrix_from_rows(C.pivot_rows())
 # Choose a complement from multiplication itself, not the producer's chosen P,QP.
 chosen=[]
 for i in range(M.nrows()):
  cand=B.stack(matrix(QQ,[M.row(i)]))
  if cand.rank()>B.rank():B=cand;chosen.append(i)
 check('full-R1R2-rank-%s-%s'%(hv,gv),B.nrows()==54)
 coords=[B.solve_left(row)for row in M.rows()]
 check('all-18-product-witnesses-%s-%s'%(hv,gv),all(c*B==r for c,r in zip(coords,M.rows())))
 action=matrix(QQ,[[coords[3*i+j][52+k]for j in range(3)for k in range(2)]for i in range(6)])
 check('linear-conductor-zero-%s-%s'%(hv,gv),action.rank()==6)
 # Every coordinate basis section fails to annihilate the deficit.
 check('all-linear-basis-hostiles-%s-%s'%(hv,gv),all(v!=0 for v in action.rows()),True)
 m2=sorted(set(m for f in n2 for m in f.monomials()),key=str)
 rank2=matrix(QQ,[[f.monomial_coefficient(m)for m in m2]for f in n2]).rank()
 check('repaired-R2-rank-%s-%s'%(hv,gv),rank2==24)
 rows.append(dict(h=hv,g=gv,monomial_order='lex with reversed P,p,Q,q variable order',R2_rank=rank2,coordinate_cubic_rank=52,R1R2_rank=54,chosen_mult_complement_indices=chosen,linear_deficit_action=[[str(v)for v in row]for row in action.rows()],action_determinant=str(action.det())))
 print('MULT',hv,gv,'PASS',flush=True)

# Integer matrix from tensor identity, independent of label-equality entry loop.
I8=identity_matrix(ZZ,8);J8=ones_matrix(ZZ,8,8)
def kron(a,b,c):return a.tensor_product(b).tensor_product(c)
G=64*kron(I8,I8,I8)-8*(kron(J8,I8,I8)+kron(I8,J8,I8)+kron(I8,I8,J8))+(kron(I8,J8,J8)+kron(J8,I8,J8)+kron(J8,J8,I8))
check('plane-entry-types',[G[0,j]for j in [73,9,1,0]]==[0,1,-6,43])
check('plane-projector',G*G==64*G)
check('plane-rank-from-trace',G.trace()/64==344)
# Unit Schur complements over Z/128, divide residual matrix by2 at each stage.
A=G.change_ring(Integers(128));m=128;valuation_counts=[]
for level in range(7):
 F=A.change_ring(GF(2));cols=list(F.pivots());rows0=list(F.matrix_from_columns(cols).transpose().pivots())
 r=len(cols);valuation_counts.append(r)
 if r:
  rr=[i for i in range(A.nrows())if i not in rows0];cc=[i for i in range(A.ncols())if i not in cols]
  pivot=A.matrix_from_rows_and_columns(rows0,cols)
  residual=A.matrix_from_rows_and_columns(rr,cc)-A.matrix_from_rows_and_columns(rr,cols)*pivot.inverse()*A.matrix_from_rows_and_columns(rows0,cc)
 else:residual=A
 check('plane-even-residual-level%d'%level,all(int(x)%2==0 for x in residual.list()))
 if m>2:A=matrix(Integers(m//2),residual.nrows(),residual.ncols(),[int(x)//2 for x in residual.list()]);m//=2
 print('SMITH level',level,'count',r,flush=True)
check('plane-smith-valuation-counts',valuation_counts==[20,0,0,108,0,0,216])
check('plane-free-rank',512-sum(valuation_counts)==168)
check('plane-torsion-exponent',sum(i*c for i,c in enumerate(valuation_counts))==1620)
# Haar basis contains row differences plus constant: determinant8 already in one factor.
haar=matrix(ZZ,[vector(ZZ,[1]*8)]+[vector(ZZ,[int(i==j)-int(i==7)for i in range(8)])for j in range(7)])
check('haar-not-unimodular',abs(haar.det())==8,True)
# Source specialization warning executed in a fresh minimal receiver.
S=PolynomialRing(QQ,names=('x','a'),order='lex');x,a=S.gens();II=S.ideal(x*x-a);JJ=S.ideal(x)
pre=II.quotient(JJ);post=S.ideal(x*x).quotient(JJ)
check('biroth-quotient-before-specialization',pre==II)
check('biroth-quotient-after-specialization',post==JJ)
check('biroth-noncommutation-hostile',S.ideal([f(a=0)for f in pre.gens()])!=post,True)
out=dict(schema='Theory431IndependentMultiplicationAndSmith-v1',independent=True,status='PASS',multiplication=rows,smith_method='2-adic unit Schur complements modulo128, divided at each valuation; rank fixed independently by trace of projector',plane_smith_valuation_multiplicities=valuation_counts,plane_rank=344,plane_free_rank=168,plane_torsion_log2=1620,checks=checks,check_count=len(checks),hostile_count=sum(c['hostile']for c in checks),automatic_promotions=0)
(D/'independent-mult-smith-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(checks),'checks',flush=True)
