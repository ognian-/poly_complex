"""Exact companions to a length-three geometric slice; not a universal producer."""
from fractions import Fraction as F
from copy import deepcopy
import json
from theory257_adjudication import ROOT,install,json_data,file_sha

def fixture():
 return {'receiver':'elliptic-completed-length3-slice','parameter':'1/2','epsilon':'1/2',
  'alpha':'1/3','moment_order':4,'coefficient':'C-with-Q-parameters','basis':['1','a','b'],
  'metric':'coefficient-Euclidean','trace':'alpha-Tr','measure':'normalized-uniform-parameter'}
def rat(x):
 if type(x) is not str or len(x)>40:raise ValueError('canonical rational string required')
 try:v=F(x)
 except (ValueError,ZeroDivisionError) as e:raise ValueError('rational required') from e
 if str(v)!=x:raise ValueError('canonical rational required')
 return v
def mm(a,b):return [[sum((x*y for x,y in zip(row,col)),F(0)) for col in zip(*b)] for row in a]
def tr(a):return sum(a[i][i] for i in range(len(a)))
def trans(a):return list(map(list,zip(*a)))
def scale(c,a):return [[c*x for x in row] for row in a]
def plus(a,b):return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]
def encode(a):return [[str(x) for x in row] for row in a]
def matrices(t):
 return ([[F(0)]*3,[F(1),t,F(0)],[F(0)]*3],
         [[F(0)]*3,[F(0)]*3,[F(1),F(0),2*t]])
def padd(a,b):
 n=max(len(a),len(b));return [(a[i] if i<len(a) else F(0))+(b[i] if i<len(b) else F(0)) for i in range(n)]
def pmul(a,b):
 c=[F(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return c
def moment_polys(n):
 rows=[[F(2)],[F(2),F(5)]]
 for k in range(2,n+1):rows.append(padd(pmul([F(2),F(5)],rows[-1]),[-x for x in pmul([F(0),F(5),F(4)],rows[-2])]))
 return rows[:n+1]
def receive_packet(p):
 f=fixture()
 if type(p) is not dict or set(p)!=set(f):raise ValueError('exact literal fields required')
 for k in ('receiver','coefficient','basis','metric','trace','measure'):
  if p[k]!=f[k] or type(p[k]) is not type(f[k]):raise ValueError('named geometric receiver and analytic choices required')
 t,e,a=map(rat,(p['parameter'],p['epsilon'],p['alpha']));n=p['moment_order']
 if not(abs(t)<=1 and 0<e<=1 and 0<a<=64):raise ValueError('bounded supplied parameters required')
 if type(n) is not int or not 1<=n<=12:raise ValueError('moment order1..12 required')
 A,B=matrices(t);C=plus(A,B);L=mm(trans(C),C);zero=[[F(0)]*3 for _ in range(3)]
 assert mm(A,A)==scale(t,A) and mm(B,B)==scale(2*t,B)
 assert mm(A,B)==mm(B,A)==zero
 T,D=2+5*t*t,t*t*(5+4*t*t)
 assert tr(L)==T and (tr(L)**2-tr(mm(L,L)))/2==D
 assert plus(plus(mm(mm(L,L),L),scale(-T,mm(L,L))),scale(D,L))==zero
 V=[[F(1),F(0),F(0)],[F(1),t,F(0)],[F(1),F(0),2*t]]
 diag=[[F(0),F(0),F(0)],[F(0),t,F(0)],[F(0),F(0),2*t]]
 assert mm(V,C)==mm(diag,V)
 polys=moment_polys(n)
 moments=[3*a]+[a*sum(c*e**(2*j)/F(2*j+1) for j,c in enumerate(row)) for row in polys[1:]]
 return {'input':deepcopy(p),'slice_length':3,'central_hilbert_profile':[1,2],
 'monogenic_length3_hilbert_profile':[1,1,1],'same_length_implies_same_algebra':False,
 'central_selected_Jordan_partition':[2,1],'A':encode(A),'B':encode(B),'C':encode(C),'laplacian':encode(L),
 'positive_quadratic_coefficients':['1',str(-T),str(D)],'evaluation_matrix':encode(V),
 'evaluation_Gram_determinant':str(F(4,27)*t**4),
 'fibre_kernel_trace':str(a*(2 if t==0 else 1)),'diffuse_kernel_trace':str(a),
 'special_fibre_kernel_trace':str(2*a),'trace_mass':str(3*a),
 'diffuse_moments':list(map(str,moments)),
 'moment_polynomials_in_t_squared':[[str(v) for v in row] for row in polys],
 'full_determinant_zero':True,'reduced_logdet_formula':'alpha*(2*log(epsilon)+log(5+4*epsilon^2)-4+sqrt(5)/epsilon*atan(2*epsilon/sqrt(5)))',
 'reduced_logdet_limit':'-infinity','special_fibre_reduced_logdet':'alpha*log(2)',
 'uniform_log_control_inferred_from_samples':False,'trace_or_metric_canonical':False,
 'global_elliptic_finite_family_claimed':False,'higher_regulator_computed':False,
 'authority':'exact finite matrices and rational moments; local geometry and measure limits are written proofs','automatic_promotions':0}
def build():
 cases=[receive_packet({**fixture(),'parameter':t,'epsilon':e}) for t in ('0','1/3','1/2','-1','1') for e in ('1/4','1/2','1')]
 install('theory323-specialization.json',json_data({'schema':'Theory323GeometricSpecialization-v1',
  'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in ('theory323-specialization.md','apoly/theory323_specialization.py','theory321-joint.md')],
  'cases':cases,'example':receive_packet(fixture()),'automatic_promotions':0}))
if __name__=='__main__':build()
