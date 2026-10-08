"""Actual circle-constraint perturbation and exact all-point residual bound."""
from copy import deepcopy
from fractions import Fraction as Q
from theory318_ruler import constraints,elimination_identity,local_modulus,serial
from theory317_transfer import rational
from theory257_adjudication import ROOT,install,json_data,file_sha

def fixture():return {'receiver':'native-ruler-circle-perturbation','coefficient':'Q','epsilon':'1',
 'delta':'289/10368','radius':'1/4','point':['145/144','17/144','9/8']}

def det3(A):return sum(A[0][j]*(A[1][(j+1)%3]*A[2][(j+2)%3]-A[1][(j+2)%3]*A[2][(j+1)%3]) for j in range(3))

def receive_packet(p):
 if type(p)is not dict or set(p)!=set(fixture()):raise ValueError('exact perturbed ruler fields')
 if p['receiver']!=fixture()['receiver'] or p['coefficient']!='Q':raise ValueError('fixed rational receiver')
 e,d,delta=(rational(p[k]) for k in ('epsilon','radius','delta'))
 if not 0<=e<=8 or not 0<d<=Q(1,4) or abs(delta)>d*d/2:raise ValueError('local parameter bounds')
 if type(p['point'])is not list or len(p['point'])!=3:raise ValueError('three coordinates')
 X,Y,s=[rational(v) for v in p['point']]
 if any(abs(v-c)>d for v,c in zip((X,Y,s),(1,0,1))):raise ValueError('outside marked box')
 F=list(constraints((X,Y,s)));F[2]-=delta
 ident=elimination_identity((X,Y,s));g=ident['scalar_residual'];cs=ident['coefficients']
 assert sum(c*f for c,f in zip(cs,F))==g-delta
 C=local_modulus(d)['identity_coefficient_absolute_bounds'];mu=e*e
 lower=1/(2*(1+(C[0]**2+C[1]**2)/mu)) if mu else Q(0)
 E=(mu*(F[0]**2+F[1]**2)+F[2]**2)/2
 assert E>=lower*(g-delta)**2
 J=[[-(2*s-1),1,2*s-1-2*X],[-1,-(2*s+1),2*s+1-2*Y],[2*X,2*Y,0]]
 det=det3(J)
 if F==[0,0,0]:assert det==4*(s**3-1/s)
 return serial({'schema':'NativePerturbedRuler-v1','input':deepcopy(p),'constraints':F,'energy':E,
  'elimination_residual':g-delta,'all_point_bound_coefficient':lower,'bound_slack':E-lower*(g-delta)**2,
  'positive_s_zero_count':(0 if delta<0 else 1 if delta==0 else 2) if e else None,
  'zero_count_scope':'s>0, epsilon>0, reconstructed configurations; both positive-delta branches in box',
  'Jacobian_determinant':det,'zero_energy':E==0,'regular_geometric_solution':F==[0,0,0] and det!=0,
  'Hessian_determinant_at_geometric_zero':e**4*det**2 if F==[0,0,0] else None,
  'uniform_inverse_at_delta_zero':False,'automatic_promotions':0})

if __name__=='__main__':
 cases=[receive_packet(fixture()),receive_packet({**fixture(),'point':['145/144','-17/144','8/9']}),
  receive_packet({**fixture(),'delta':'0','point':['1','0','1']}),
  receive_packet({**fixture(),'delta':'-1/64','point':['1','0','1']}),receive_packet({**fixture(),'epsilon':'0'})]
 install('theory320-metric.json',json_data({'schema':'Theory320Metric-v1','cases':cases,
  'proof':{'path':'theory320-metric.md','sha256':file_sha(ROOT/'theory320-metric.md')},'automatic_promotions':0}))
 print('PASS actual positive/zero/negative perturbation and reconstructed branch controls')
