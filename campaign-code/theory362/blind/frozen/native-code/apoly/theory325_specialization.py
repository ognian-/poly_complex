"""Geometric cyclic-cover metric receiver with exact finite companions."""
from fractions import Fraction as F
from copy import deepcopy
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory323_specialization import mm, trans, scale, plus, encode, rat
from theory324_specialization import determinant, rank

def fixture():
    return {'receiver':'finite-etale-cyclic-Haar-module', 'degree':3,
            'radius':'1', 'base_phase':1, 'coefficient':'Q-to-C',
            'metric':'normalized-geometric-evaluation',
            'trace':'normalized-matrix-Haar', 'measure':'normalized-Haar-circle',
            'basis':'balanced-x-over-r', 'chain_degrees':[0,1]}

def analysis(p):
    f=fixture()
    if type(p) is not dict or set(p)!=set(f):
        raise ValueError('exact declared fields required')
    for k in ('receiver','coefficient','metric','trace','measure','basis','chain_degrees'):
        if p[k]!=f[k] or (k=='chain_degrees' and any(type(x) is not int for x in p[k])):
            raise ValueError('geometric receiver, metric, trace and degrees are fixed')
    n=p['degree']; z=p['base_phase']
    if type(n) is not int or not 1<=n<=12: raise ValueError('degree 1..12')
    if type(z) is not int or z not in (-1,1): raise ValueError('rational circle phase +/-1')
    r=rat(p['radius'])
    if not F(1,2)<=r<=2: raise ValueError('positive compact radial domain [1/2,2]')
    I=[[F(i==j) for j in range(n)] for i in range(n)]
    U=[[F(0) for _ in range(n)] for _ in range(n)]
    C=[[F(0) for _ in range(n)] for _ in range(n)]
    for j in range(n-1): U[j+1][j]=C[j+1][j]=F(1)
    U[0][-1]=F(z); C[0][-1]=r**n*z
    D=[[r**i if i==j else F(0) for j in range(n)] for i in range(n)]
    G=mm(D,D); B=scale(r,U); A=plus(B,scale(-1,I)); L=mm(trans(A),A)
    assert mm(trans(U),U)==I
    assert mm(D,C)==mm(B,D)
    assert mm(mm(trans(C),G),C)==scale(r*r,G)
    finite_det=determinant(L); assert finite_det==(1-r**n*z)**2
    kernel=n-rank(A); assert kernel==int(r==1 and z==1)
    reduced_det=F(n*n) if kernel else finite_det
    delta=F(1,16)
    return {'input':deepcopy(p), 'finite_flat_degree':n, 'etale_at_radius':True,
      'balanced_multiplier':encode(B), 'monomial_multiplier':encode(C),
      'geometric_Gram':encode(G), 'balance_map':encode(D), 'laplacian':encode(L),
      'isometry_and_trace_constructed':True, 'trace_mass':'1',
      'monomial_uniform_metric_bounds':[str(F(1,2**(2*(n-1)))),str(2**(2*(n-1)))],
      'bounds_uniform_in_degree':False, 'balanced_metric_degree_uniform':True,
      'global_root_labels_supplied':False, 'local_root_permutations_retained':True,
      'finite_fibre_kernel_trace':str(F(kernel,n)), 'diffuse_kernel_trace':'0',
      'finite_fibre_determinant':str(finite_det), 'finite_fibre_reduced_determinant':str(reduced_det),
      'diffuse_spectrum_support':[str((r-1)**2),str((r+1)**2)],
      'diffuse_range_closed':r!=1, 'diffuse_trace_measure_independent_of_degree':True,
      'diffuse_logdet_laplacian': '0' if r<=1 else '2*log('+str(r)+')',
      'uniform_tail':{'radius_domain':['1/2','2'],'upper_spectral_bound':'9',
          'formula':'sqrt(delta)*(abs(log(delta))+2)', 'delta':'1/16',
          'bound_at_delta':'(log(16)+2)/4', 'zero_atoms':'0'},
      'heat_formula':'exp(-h*(1+r^2))*I0(2*h*r)',
      'moving_finite_cover_hostile':{'radius':'(1+2^(-n^2))^(1/n)',
          'determinant':'2^(-2*n^2)','normalized_logdet':'-2*n*log(2)',
          'weak_limit':'diffuse r=1','zero_atoms':'0','uniform_log_integrability':False},
      'arbitrary_deck_group_claim':False,'benchmark_discharge':False,
      'authority':'written all-degree geometric/analytic proof; exact bounded finite companion',
      'automatic_promotions':0}

receive_packet=analysis

def build():
    cases=[analysis({**fixture(),'degree':n,'radius':r,'base_phase':z})
           for n in (1,2,3,5,8,12) for r in ('1/2','1','3/2','2') for z in (-1,1)]
    paths=['theory325-specialization.md','apoly/theory325_specialization.py',
           'theory324-specialization.md','apoly/theory200_math.py',
           'theory214-circle-trace-measure.md']
    receipt={'schema':'Theory325GeometricTrace-v1','example':analysis(fixture()),'cases':cases,
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
      'continuum_claims_proved_by_sampling':False,'automatic_promotions':0}
    install('theory325-specialization.json',json_data(receipt))

if __name__=='__main__': build()
