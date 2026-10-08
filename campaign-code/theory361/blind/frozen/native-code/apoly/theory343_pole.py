"""Joint Schur wall and a Fox/Mellin scaling model; not actual spectral fit."""
from copy import deepcopy
from fractions import Fraction as F
import theory342_pole as parent
from theory316_services import literal

BASELINE='384ff2f444a2b35aecf5aff5aaba4991aaaea181'
SCHEMA='Theory343JointSchurInput-v1'
INPUT_SORT='JointSchurWallInput'
OUTPUT_SORT='NativeJointSchurWall'
MODES=('joint-wall','diagonal-scaling','Mellin-kernel')

def rat(v,positive=False,nonnegative=False):
    if type(v) is not str or len(v)>64:
        raise ValueError('literal bounded rational string required')
    try:z=F(v)
    except (ValueError,ZeroDivisionError):raise ValueError('rational string required') from None
    if abs(z.numerator)>10**9 or z.denominator>10**9 or (positive and z<=0) or (nonnegative and z<0):
        raise ValueError('bounded rational sign/size guard')
    return z

def leading_model(t,eps2,b0,q0):
    if t<=0 or eps2<0 or b0<=0 or q0<=0:
        raise ValueError('positive heat/model leading constants and squared modulus required')
    denominator=b0*eps2+q0*t
    return b0*q0*t**-3/denominator

def phase(r):
    if r<0:raise ValueError('nonnegative diagonal scaling order')
    exponent=3+2*r if r<F(1,2) else F(4)
    return {'diagonal_heat_exponent':str(exponent),'diagonal_integral_threshold':str(exponent),
            'regime':'normal3-dominated' if r<F(1,2) else 'crossover' if r==F(1,2) else 'normal2-dominated',
            'fixed_force_positive_Mellin_family':False}

def moment_polynomial(k,z):
    """I_k/b0 = polynomial + log_coefficient*log((1+z)/z), k>=4,z>0."""
    if type(k) is not int or not 4<=k<=12 or z<=0:raise ValueError('bounded admitted model moment')
    polynomial,log_coefficient=F(0),F(1)
    for s in range(4,k):
        polynomial=F(1,s-3)-z*polynomial
        log_coefficient=-z*log_coefficient
    return {'rational_part':str(polynomial),'log_coefficient':str(log_coefficient),
            'log_argument':str((1+z)/z),'model_not_actual_full_heat_integral':True}

def fixture(mode='joint-wall'):
    if type(mode) is not str or mode not in MODES:raise ValueError('literal joint Schur mode')
    return dict(schema=SCHEMA,input_sort=INPUT_SORT,baseline=BASELINE,foundation='f15b1c50c',
        mode=mode,parameter=deepcopy(parent.fixture('force-basis')['parameter']),boundary='relative',expansion_order=4,
        epsilon=['1/5','0'],scaling_order='1/2',
        model_time='1/100',model_b0='2',model_q0='3',model_moment=5,
        family='B_epsilon=epsilon*B+Q;Q_epsilon=B;determinant=-1',
        heat_hypotheses='actual-fixed-Abel-domain;EB=b0*t^-4*(1+O(sqrt(t)));EQ=q0*t^-3*(1+O(sqrt(t)));CBQ=O(t^-3)',
        model_scope='positive-rational-diagnostic-constants-not-effective-Abel-cutoff-integrals',
        uniform_rule='uniform-in-epsilon-relative-error;cross-term-controlled-by-weighted-AMGM',
        Fox_rule='1/(1+u)=H_1,1^1,1(u|(0,1);(0,1));Gamma(w)Gamma(1-w);0<Re(w)<1',
        realization='same-actual-operator-force-family;scaling-model-distinguished-from-exact-spectrum',
        authority='written-uniform-heat-argument;exact-rational-model-companions',automatic_promotions=0)

def receive_packet(packet):
    literal(packet)
    if type(packet) is not dict:raise ValueError('literal joint wall packet')
    expected=fixture(packet.get('mode'));variables={'parameter','boundary','expansion_order','epsilon','scaling_order','model_time','model_b0','model_q0','model_moment'}
    if set(packet)!=set(expected) or any(type(packet[k]) is not type(v) or packet[k]!=v for k,v in expected.items() if k not in variables):
        raise ValueError('changed joint-domain/uniform/model/authority guard')
    eps=packet['epsilon']
    if type(eps) is not list or len(eps)!=2:raise ValueError('literal complex rational epsilon')
    re,im=map(rat,eps);eps2=re*re+im*im
    r=rat(packet['scaling_order'],nonnegative=True)
    if r>4:raise ValueError('bounded diagonal scaling order')
    t,b0,q0=rat(packet['model_time'],positive=True),rat(packet['model_b0'],positive=True),rat(packet['model_q0'],positive=True)
    if t>1:raise ValueError('model small-time observation in (0,1]')
    k=packet['model_moment']
    if type(k) is not int or not 4<=k<=12:raise ValueError('bounded integer model moment')
    p=parent.fixture('force-basis')
    for key in ('parameter','boundary','expansion_order'):p[key]=deepcopy(packet[key])
    p['force_basis']=[[deepcopy(eps),['1','0']],[['1','0'],['0','0']]]
    native=parent.receive_packet(p)['analysis']['result']
    value=leading_model(t,eps2,b0,q0)
    u=b0*eps2/(q0*t)
    if t**4*value!=b0/(1+u):raise ArithmeticError('joint scaling collapse')
    # Exact weighted AMGM square underlying uniform control of the cross term.
    if 4*b0*q0*eps2*t>(b0*eps2+q0*t)**2:raise ArithmeticError('weighted AMGM cross bound')
    z=b0*eps2/q0
    moment=moment_polynomial(k,z) if z else {'rational_part':str(F(1,k-4)),'log_coefficient':'0','log_argument':None,'model_not_actual_full_heat_integral':True} if k>4 else {'status':'divergent-at-z-zero-k4'}
    result=dict(output_sort=OUTPUT_SORT,mode=packet['mode'],
        actual_force_recipe_sha256=native['full_response_recipe_sha256'],
        exterior_measure_preserved=True,determinant_scale='1',
        fixed_epsilon_threshold=3 if eps2 else 4,
        uniform_leading='Sigma_epsilon(t)=b0*q0*t^-3/(b0*|epsilon|^2+q0*t)*(1+O(sqrt(t)))',
        uniformity='all epsilon in C;one same heat domain and constants;small-time remainder,not arbitrary metric deformation',
        cross_bound='2|epsilon|*K*t^-3 / [t^-4*(b0|epsilon|²+q0*t)] <= K*sqrt(t)/sqrt(b0*q0)',
        model={'value':str(value),'scaled_t4_value':str(t**4*value),'crossover_u':str(u),'z':str(z),
               'coefficients_are_actual_cutoff_integrals':False},
        diagonal=phase(r),Mellin_kernel={'kernel':'1/(1+u)','gamma_factors':['Gamma(w)','Gamma(1-w)'],
             'strip':'0<Re(w)<1','Fox_parameters':{'p':1,'q':1,'m':1,'n':1,'a':[[0,1]],'b':[[0,1]]},
             'branch':'u>0;real logarithm','contour':'Re(w)=c,0<c<1',
             'actual_full_Schur_is_Fox_H':False},
        model_moment=moment,
        subcritical_parameter_law='I_s(z)~b0*z^(s-4)*Gamma(s-3)*Gamma(4-s),3<s<4,z->0+',
        same_object_Chow_producer=False,global_benchmark_gate_changed=False,automatic_promotions=0)
    return {'accepted':True,'analysis':{'input':deepcopy(packet),'result':result},'automatic_promotions':0}

analyze=execute=receive_packet

def certificate():
    return {'schema':'Theory343JointWallEvidence-v1','modes':{m:receive_packet(fixture(m))['analysis']['result'] for m in MODES},'automatic_promotions':0}
