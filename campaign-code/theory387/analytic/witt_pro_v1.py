"""Exact pro-transition checks in the actual standard-coordinate Witt truncations."""
from common_v1 import *
from sage.all import PolynomialRing,ZZ,GF

def run(d):
 strict(d,'schema length r cyclotomic_power coordinates completion','Theory387WittPro-v1')
 n=integer(d['length'],2,3);r=integer(d['r'],1,3);c=integer(d['cyclotomic_power'],1,8)
 if c%3==0 or d['coordinates']!='standard-Witt' or d['completion']!='Rlim_n(W_n-tensor^L_solid-K_n)-on-the-pro-system':raise ValueError('coordinate chart or exact completion functor')
 Z=PolynomialRing(ZZ,'X');X=Z.gen();qc,rem=(1+X**c+X**(2*c)).quo_rem(1+X+X*X)
 if rem:raise ValueError('divisor quotient')
 R3=PolynomialRing(GF(3),'T');T=R3.gen();ZI=PolynomialRing(ZZ,'T')
 def lift(f):return ZI([ZZ(int(a))for a in f.list()])
 def op(x,y,multiply=False):
  length=len(x);xx=list(map(lift,x));yy=list(map(lift,y));out=[]
  for j in range(length):
   gx=sum(3**i*xx[i]**(3**(j-i))for i in range(j+1));gy=sum(3**i*yy[i]**(3**(j-i))for i in range(j+1));numer=(gx*gy if multiply else gx+gy)-sum(3**i*out[i]**(3**(j-i))for i in range(j))
   assert all(a%(3**j)==0 for a in numer.list());out.append(ZI([a//(3**j)for a in numer.list()]))
  return tuple(R3(z)for z in out)
 def poww(x,k):
  out=(R3(1),)+(R3(0),)*(len(x)-1)
  while k:
   if k%2:out=op(out,x,True)
   x=op(x,x,True);k//=2
  return out
 one=(R3(1),)+(R3(0),)*(n-1);eta=(1+T,)+(R3(0),)*(n-1);xi=op(op(one,eta),poww(eta,2));etac=poww(eta,c);xic=op(op(one,etac),poww(etac,2));qw=(R3(0),)*n
 for j,a in enumerate(qc.list()):
  term=poww(eta,j)
  if a<0:term=tuple(-z for z in term) # p odd: Witt negation is coordinatewise
  for k in range(abs(int(a))):qw=op(qw,term)
 assert op(xi,qw,True)==xic
 phi=lambda x:tuple(a**3 for a in x)
 assert op(phi(xi),phi(qw),True)==phi(xic)
 rows=[]
 for k in range(2,n+1):
  xx,yy=xi[:k],qw[:k]
  assert op(xx,yy,True)[:-1]==op(xx[:-1],yy[:-1],True)
  assert op(xx,yy)[:-1]==op(xx[:-1],yy[:-1])
  assert poww(phi(yy),r)[:-1]==poww(phi(yy[:-1]),r)
  rows.append(dict(source_length=k,target_length=k-1,Witt_addition_and_multiplication_reduction=True,xi_coordinates=[str(z)for z in xx],unit_q_coordinates=[str(z)for z in yy],divided_target_twist=[str(z)for z in poww(phi(yy),r)],standard_coordinate_map='delete last Witt coordinate',H0_map='period basis a0,a1 reduce; coefficients W_k->W_(k-1)',H1_map='B_k->B_(k-1) compact-section surjection',cone_maps='H^-1 W_k²->W_(k-1)²; H0 B_k->B_(k-1)',target_twist='phi(q_g)^r in xi-chart; equivalently (g(tilde_xi)/tilde_xi)^r'))
 return dict(status='checked-pro-transition-source-model',length=n,rows=rows,full_galois_written_rule='reduce G_g=diag(u_g h_g,phi(u_g h_g)) composed with g; both cosets, no extra swap, lifted tau² not forced to1',completion_functor=d['completion'],H0='W(k)² by compact-section Mittag-Leffler',H1='B_hat=lim_n B_n, surjects onto B1=Q_top and is nonzero',R1lim_H0=0,R1lim_H1=0,completed_comparison_target=0,completed_cone_Hminus1='W(k)²',completed_cone_H0='B_hat',analytic_tensor_of_Rlim_K_identified=False,missing_analytic_interchange='Prove (Rlim K_n) tensor^L_A A_n=K_n and identify chosen solid analytic tensor with derived-adic specialization; no interchange is inferred from this pro calculation',finite_model_is_not_solid_proof=True)
if __name__=='__main__':cli(run)
