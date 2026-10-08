"""Actual finite-flat regular representation with supplied spectral data."""
from copy import deepcopy
from fractions import Fraction as Q
from theory317_transfer import rational
from theory257_adjudication import ROOT, install, json_data, file_sha

def fixture():
    return {'receiver':'finite-flat-coefficient-module','rank':4,'power':1,
            'parameter':'1/2','epsilon':'1/2','trace_weight':'1/3',
            'metric':'coefficient-Euclidean','trace':'alpha-Tr',
            'parameter_measure':'uniform-normalized','retain_multiplicity':True}

def multiply(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

def matrix_power(a,k):
    n=len(a); out=[[Q(i==j) for j in range(n)] for i in range(n)]
    for _ in range(k): out=multiply(out,a)
    return out

def receive_packet(p):
    f=fixture()
    if type(p)is not dict or set(p)!=set(f): raise ValueError('exact finite-flat fields required')
    for key in ('receiver','metric','trace','parameter_measure'):
        if p[key]!=f[key]: raise ValueError('fixed receiver, metric and measure required')
    if p['retain_multiplicity'] is not True: raise ValueError('scheme multiplicity required')
    r,k=p['rank'],p['power']
    if type(r)is not int or type(k)is not int or not 2<=r<=12 or not 1<=k<=r:
        raise ValueError('bounded rank and power')
    t,eps,alpha=(rational(p[x]) for x in ('parameter','epsilon','trace_weight'))
    if abs(t)>2 or not 0<eps<=2 or not 0<alpha<=100: raise ValueError('bounded parameter and positive measures')
    c=[[Q(int(i==j+1)) for j in range(r)] for i in range(r)]; c[0][-1]=t
    ck=matrix_power(c,k); cr=matrix_power(c,r)
    assert cr==[[t*int(i==j) for j in range(r)] for i in range(r)]
    lap=multiply([list(x) for x in zip(*ck)],ck)
    diagonal=[lap[j][j] for j in range(r)]
    assert all(lap[i][j]==0 for i in range(r) for j in range(r) if i!=j)
    assert sorted(diagonal)==sorted([Q(1)]*(r-k)+[t*t]*k)
    masses={}
    for x in diagonal:masses[x]=masses.get(x,Q(0))+alpha
    moments=[alpha*(r-k)+alpha*k*eps**(2*j)/Q(2*j+1) for j in range(5)]
    def encode(a):return [[str(x) for x in row] for row in a]
    return {'schema':'NativeFlatSpectralSpecialization-v1','input':deepcopy(p),
        'companion':encode(c),'power_matrix':encode(ck),'laplacian':encode(lap),
        'relation_Cr_tI':True,'specialization_commutes':True,
        'scheme_length':r,'module_trace_dimension':str(alpha*r),
        'fibre_spectral_measure':[[str(x),str(m)] for x,m in sorted(masses.items())],
        'fibre_kernel_trace':str(alpha*k if t==0 else Q(0)),
        'zero_fibre_kernel_trace':str(alpha*k),'diffuse_kernel_trace':'0',
        'diffuse_moments_0_through_4':[str(x) for x in moments],
        'weak_limit_measure':[['0',str(alpha*k)],['1',str(alpha*(r-k))]],
        'weak_convergence_preserves_kernel':False,
        'positive_spectral_gap':False,'dense_nonclosed_image':True,
        'mellin_strip':'0 < Re(z) < 1/2','zeta_spectral_domain':'Re(z) < 1/2',
        'laplacian_logdet_coefficients':[str(2*alpha*k),str(-2*alpha*k)],
        'logdet_coefficient_basis':['log(epsilon)','constant'],
        'reduced_zero_fibre_determinant':'1','full_zero_fibre_determinant':'0',
        'evaluation_metric_condition_exponent':str(Q(2*(r-1),r)),
        'evaluation_metric_extends_positively_at_zero':False,
        'generated_star_algebra_dimension':r if abs(t)==1 else r*r,
        'universal_nearby_cycle_functor':False,'atom_inferred_without_measure':False,
        'automatic_promotions':0}

if __name__=='__main__':
    rows=[receive_packet({**fixture(),'rank':r,'power':k,'parameter':t})
          for r in range(2,13) for k in range(1,r+1) for t in ('0','1/2','1','-1/2')]
    install('theory322-specialization.json',json_data({'schema':'Theory322Specialization-v1',
        'proof':{'path':'theory322-specialization.md','sha256':file_sha(ROOT/'theory322-specialization.md')},
        'cases':rows,'example':receive_packet(fixture()),'authority':'exact matrix companions to written proofs',
        'automatic_promotions':0}))
    print('PASS',len(rows),'regular-representation cases')
