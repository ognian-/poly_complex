"""Exact SPD metric pullback on the actual resolved ruler curve."""
from copy import deepcopy
from fractions import Fraction as Q
from theory317_transfer import rational
from theory320_metric import det3
from theory318_ruler import constraints
from theory257_adjudication import ROOT,install,json_data,file_sha

def fixture():return {'receiver':'resolved-ruler-SPD-metric','coefficient':'Q','s':'9/8','epsilon':'1','metric':[['2','1','0'],['1','3','1'],['0','1','2']],'retain_branch':True}
def quadratic(H,v):return sum(H[i][j]*v[i]*v[j] for i in range(3) for j in range(3))
def speed(H,s):return quadratic(H,[(1-1/s**2)/2,(1+1/s**2)/2,Q(1)])
def receive_packet(p):
 if type(p)is not dict or set(p)!=set(fixture()):raise ValueError('exact resolved metric fields')
 if p['receiver']!=fixture()['receiver'] or p['coefficient']!='Q' or p['retain_branch']is not True:raise ValueError('named rational metric and branch required')
 s=rational(p['s']);eps=rational(p['epsilon'])
 if not Q(3,4)<=s<=Q(5,4) or not 0<eps<=8:raise ValueError('positive epsilon and local positive-s interval')
 M=p['metric']
 if type(M)is not list or len(M)!=3 or any(type(row)is not list or len(row)!=3 for row in M):raise ValueError('three by three metric')
 H=[[rational(x) for x in row] for row in M]
 if any(H[i][j]!=H[j][i] for i in range(3) for j in range(3)):raise ValueError('symmetric metric')
 minors=[H[0][0],H[0][0]*H[1][1]-H[0][1]**2,det3(H)]
 if min(minors)<=0:raise ValueError('positive definite metric')
 X,Y=(s+1/s)/2,(s-1/s)/2;delta=2*Y*Y
 assert list(constraints((X,Y,s)))==[0,0,delta]
 g=speed(H,s);dp=s-1/s**3;h0=quadratic(H,[0,1,1])
 assert g>0 and h0>0
 return {'schema':'NativeResolvedRulerMetric-v1','input':deepcopy(p),'configuration':[str(X),str(Y),str(s)],'delta':str(delta),'Sylvester_minors':list(map(str,minors)),
  'signed_branch':(1 if s>1 else -1 if s<1 else 0),'metric_s':str(g),'metric_delta':str(g/dp**2) if dp else None,
  'delta_times_metric_delta':str(delta*g/dp**2) if dp else None,'limit_delta_metric':str(h0/8),
  'reciprocal_branch':str(1/s),'reciprocal_in_service_interval':Q(3,4)<=1/s<=Q(5,4),
  'exchange_pullback_metric_s':str(speed(H,1/s)/s**4),'exchange_isometric_at_point':g==speed(H,1/s)/s**4,
  'finite_branch_length':True,'branch_speed_L2_in_delta':False,'uniform_inverse_at_collision':False,'automatic_promotions':0}

if __name__=='__main__':
 rows=[receive_packet({**fixture(),'s':str(s)}) for s in (Q(9,8),Q(8,9),Q(1),Q(101,100),Q(1001,1000))]
 install('theory321-metric.json',json_data({'schema':'Theory321Metric-v1','cases':rows,'proof':{'path':'theory321-metric.md','sha256':file_sha(ROOT/'theory321-metric.md')},'automatic_promotions':0}))
 print('PASS reconstructed SPD metrics, reciprocal transport and collision residual')
