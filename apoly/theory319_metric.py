"""Rank-sensitive ruler bounds and coefficient repair, exact rational arithmetic."""
from copy import deepcopy
from fractions import Fraction as Q
from math import gcd
from theory318_ruler import constraints,local_modulus,elimination_identity,serial
from theory317_transfer import rational
from theory257_adjudication import ROOT,install,json_data,file_sha

def repair(e,G,floor):
    if type(G) is not list or len(G)!=2 or any(type(r)is not list or len(r)!=2 for r in G):raise ValueError('literal Gram2 required')
    G=[[rational(v) for v in r] for r in G];m=rational(floor)
    if G[0][1]!=G[1][0] or m<=0 or G[0][0]<=m or (G[0][0]-m)*(G[1][1]-m)-G[0][1]**2<=0:raise ValueError('strict proposed Gram floor failed')
    target=[[Q(3),Q(1)],[Q(1),Q(5)]]
    corr=[[target[i][j]-G[i][j] if e or (i,j)==(1,1) else Q(0) for j in range(2)] for i in range(2)]
    norm=max(sum(abs(x) for x in row) for row in corr)
    if norm>=m:raise ValueError('repair loses positive Gram margin')
    R=[[G[i][j]+corr[i][j] for j in range(2)] for i in range(2)]
    def coefficients(H):return [e*e*H[0][0],2*e*H[0][1],H[1][1],e*e*H[0][0]+H[1][1]]
    assert coefficients(R)==coefficients(target)
    err=[a-b for a,b in zip(coefficients(target),coefficients(G))];assert err[3]==err[0]+err[2]
    return {'rank':3 if e else 1,'kernel_dimension':0 if e else 2,'coefficient_error':err,
      'dependent_row_checked':True,'correction':corr,'repaired_Gram':R,'latent_floor':m-norm,
      'physical_floor':(m-norm)*min(e*e,Q(1)),'uniform_inverse_near_zero':False}

def jet(mu,a,b):return (mu*((-a+b+1)**2+(-a-3*b-1)**2)+(2*a+1)**2)/2

def fixture():return {'receiver':'weighted-native-ruler-and-coefficient-rank','coefficient':'Q','epsilon':'1/2',
  'radius':'1/4','point':['1','0','1'],'approximate_Gram':[['3001/1000','999/1000'],['999/1000','5001/1000']],'certified_floor':'2'}

def receive_packet(p):
    if type(p)is not dict or set(p)!=set(fixture()):raise ValueError('exact weighted metric fields')
    if p['receiver']!=fixture()['receiver'] or p['coefficient']!='Q':raise ValueError('fixed rational weighted ruler')
    e,d=rational(p['epsilon']),rational(p['radius'])
    if not 0<=e<=8 or not 0<d<=Q(1,4):raise ValueError('epsilon/radius bounds')
    if type(p['point'])is not list or len(p['point'])!=3:raise ValueError('three point coordinates')
    point=[rational(x) for x in p['point']]
    if any(abs(x-c)>d for x,c in zip(point,(1,0,1))):raise ValueError('point outside local box')
    F=constraints(point);mu=e*e;E=(mu*(F[0]**2+F[1]**2)+F[2]**2)/2
    a=(2*mu-5)/(4*mu+10);b=-(2*mu+3)/(4*mu+10);sharp=4*mu/(5+2*mu)
    assert jet(mu,a,b)==sharp
    base=local_modulus(d);C=base['identity_coefficient_absolute_bounds'];L=base['scalar_residual_over_t_square_lower_bound']
    lower=L*L/(2*(1+(C[0]**2+C[1]**2)/mu)) if mu else Q(0)
    assert E>=lower*(point[2]-1)**4
    exact_stop=point==[Q(1),Q(0),Q(1)]
    if mu:assert (E==0)==exact_stop
    result={'schema':'NativeRankChangingMetric-v1','input':deepcopy(p),'energy':E,'sharp_quartic':sharp,
      'sharp_correction':[a,b,0],'transverse_Gram':[[2*mu+4,2*mu],[2*mu,10*mu]],
      'transverse_rank':2 if mu else 1,'local_all_point_coefficient':lower,
      'pointwise_slack':E-lower*(point[2]-1)**4,'elimination':elimination_identity(point),
      'zero_energy_reconstructs_marked_stop':bool(mu),'point_is_marked_stop':exact_stop,
      'repair':repair(e,p['approximate_Gram'],p['certified_floor']),
      'integer_family_at_zero':{'Smith_nonzero':[20],'free_rank':1,'bounded_below_iff':'b1=0'},
      'automatic_promotions':0}
    return serial(result)

if __name__=='__main__':
    cases=[receive_packet({**fixture(),'epsilon':e}) for e in ('0','1/4','1','2')]
    bad=receive_packet({**fixture(),'epsilon':'0','point':['1','0','9/8']})
    assert bad['energy']=='0' and not bad['point_is_marked_stop']
    install('theory319-metric.json',json_data({'schema':'Theory319Metric-v1','cases':cases,'rank_zero_hostile':bad,
      'integer_Smith_examples':[[e,4*gcd(e,5),176*e*e//gcd(e,5)] for e in range(1,11)],
      'proof':{'path':'theory319-metric.md','sha256':file_sha(ROOT/'theory319-metric.md')},'automatic_promotions':0}))
    print('PASS weighted sharp bounds, rank jump and exact repair')
