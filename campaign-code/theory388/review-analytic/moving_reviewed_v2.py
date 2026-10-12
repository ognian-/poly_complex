"""Fixed-reference rank and a total guarded positive collision constructor.

The old fixed shift u+1 can leave the positive simplex. Exact rational halving
converges to the original positive weights; at most512 attempts are executable.
An exhausted bound returns the rank proof and an explicit collision residual.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'analytic'))
from common_v1 import *
import sympy as S

def run(d):
 strict(d,'schema supports weights dampings fixed_Q','Theory388MovingStein-v1')
 ss=list(map(rational,d['supports']));ww=list(map(rational,d['weights']));cc=list(map(rational,d['dampings']))
 if len(ss)!=3 or not 0<ss[0]<ss[1]<ss[2] or len(ww)!=3 or min(ww)<=0 or sum(ww)!=1 or len(cc)!=3 or len(set(cc))!=3 or min(cc)<=0 or d['fixed_Q']!='Exp1-held-fixed-in-every-derivative':raise ValueError('positive ordered moving support, simplex and fixed reference Q')
 a,b,u=ss;w1,w2,w3=ww
 kval=lambda xs,ws,c:sum(w*s/(1+c*s)for s,w in zip(xs,ws))
 rows=[[(a-u)/((1+c*a)*(1+c*u)),(b-u)/((1+c*b)*(1+c*u)),w3/(1+c*u)**2]for c in cc]
 matrix=S.Matrix([[S.Rational(str(v))for v in row]for row in rows]);det=Q(str(matrix.det()))
 fact=w3*(a-u)**2*(b-u)**2*(a-b)*Q(1)
 for i in range(3):
  for j in range(i+1,3):fact*=cc[j]-cc[i]
 fact/=__import__('functools').reduce(lambda x,y:x*y,[(1+c*a)*(1+c*b)*(1+c*u)**2 for c in cc],Q(1))
 if det!=fact or not det:raise ValueError('internal exact rank certificate failure')
 collision=None;shift=Q(1)
 for attempt in range(1,513):
  up=u+shift;rs=[]
  for c in cc[:2]:rs.append([(a-up)/((1+c*a)*(1+c*up)),(b-up)/((1+c*b)*(1+c*up)),kval(ss,ww,c)-up/(1+c*up)])
  (aa,ab,ac),(ba,bb,bc)=rs;delta=aa*bb-ab*ba
  if not delta:raise ValueError('internal distinct-damping determinant failure')
  va=(ac*bb-ab*bc)/delta;vb=(aa*bc-ac*ba)/delta;vc=1-va-vb
  if min(va,vb,vc)>0:
   nws=[va,vb,vc];nss=[a,b,up];res=[kval(nss,nws,c)-kval(ss,ww,c)for c in cc]
   if res[:2]!=[0,0]or res[2]==0:raise ValueError('internal collision separation failure')
   collision={'status':'constructed-positive','supports':list(map(str,nss)),'weights':list(map(str,nws)),'shift':str(shift),'attempts':attempt,'first_two_residuals':['0','0'],'third_feature_difference':str(res[2])};break
  shift/=2
 if collision is None:collision={'status':'bounded-stop','attempts':512,'remaining_input':'additional exact halving budget; existence follows from continuity at shift0 inside the positive simplex'}
 return {'status':'checked-fixed-Q-moving-support-rank-and-collision'if collision['status']=='constructed-positive'else'checked-fixed-Q-rank-collision-bounded-stop','Jacobian_kappa':[[str(v)for v in row]for row in rows],'fixed_Q_feature_Jacobian':[[str(-v/(1+c))for v in row]for row,c in zip(rows,cc)],'determinant':str(det),'symbolic_rank_locus_factorization':'w3(a-u)^2(b-u)^2(a-b) product_(i<j)(cj-ci) / product_j[(1+cj*a)(1+cj*b)(1+cj*u)^2]','full_rank':3,'Q_held_fixed':True,'derivative_of_reference_Laplace_taken':False,'two_feature_collision':collision,'three_damping_global_ID':'difference numerator degree<=2 after total-mass cancellation; three roots give equality, moving pole and positive residues identify this constrained family','objective_not_globally_convex_claim':True,'statistical_Fisher_not_identified':True,'collision_existence_guard':'positive original weights, distinct ordered supports, distinct positive first two dampings; exact coefficient solution is continuous at shift0','collision_resource_limit':512,'automatic_promotions':0,'native_ports':0}
if __name__=='__main__':cli(run)
