"""Same-domain nonconstant conformal response and exact quaternionic kernels.

Written analytic proofs, exact algebra and numerical samples are different
authorities. The literal receiver never asserts unchanged Fourier modes or a
full variable-metric heat expansion.
"""
from copy import deepcopy
from fractions import Fraction as F
from itertools import permutations
import math
from theory316_services import literal
import theory344_overlap as guard

SCHEMA='Theory345MetricJetInput-v1'
INPUT_SORT=SCHEMA
OUTPUT_SORT='NativeGuardedMetricAndMixedHessian'
MODES=('conformal-form','quaternionic-mixed-Hessian')

def rat(x):
    if type(x) is not str:raise ValueError('literal rational string')
    try:return F(x)
    except (ValueError,ZeroDivisionError):raise ValueError('rational coefficient') from None

def qmul(a,b):
    s,x,y,z=a;t,u,v,w=b
    return (s*t-x*u-y*v-z*w,s*u+x*t+y*w-z*v,
        s*v-x*w+y*t+z*u,s*w+x*v-y*u+z*t)

def conjugate(a):return (a[0],-a[1],-a[2],-a[3])
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def norm2(a):return sum(v*v for v in a)
def determinant(columns):
    return sum((-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))*
        math.prod(columns[j][p[j]] for j in range(4)) for p in permutations(range(4)))

def quaternion_identity(vectors):
    u1,u2,w1,w2=vectors
    columns=[qmul(u1,w1),qmul(u1,w2),qmul(u2,w1),qmul(u2,w2)]
    lhs=determinant(columns)
    rhs=-norm2(cross(qmul(conjugate(u1),u2)[1:],qmul(w2,conjugate(w1))[1:]))
    if lhs!=rhs:raise ArithmeticError('oriented quaternionic mixed determinant')
    return dict(determinant=str(lhs),cross_norm_squared=str(-rhs),
        authority='exact algebraic instance; universal written quaternion proof separate')

def rloop(t,a):
    scalar=1-2*a*math.sin(3*t)
    return tuple(scalar*x for x in (math.cos(t),math.sin(t),a+math.sin(3*t)))

def mixed_samples(a,b):
    vals=[norm2(cross(rloop(2*math.pi*i/24,float(a)),rloop(2*math.pi*j/24,float(b))))
        for i in range(24) for j in range(24)]
    return dict(min_sampled_squared_cross=min(vals),sample_count=len(vals),
        numerical_diagnostic_only=True,universal_nonvanishing_from_samples=False)

def fixture(mode=MODES[0]):
    if mode not in MODES:raise ValueError('named metric mode')
    return dict(schema=SCHEMA,mode=mode,epsilon='1/8',phi_sup='2',
        domain='same-Omega4D;fixed-relative-or-absolute;phi-smooth-compact-interior',
        metric='g_epsilon=exp(2*epsilon*phi)*g;middle-degree2;mass1',
        convention='fixed-marked-functionals;F_Rdegree1,F_Hdegree2',
        lambda_='1/4',nu='1/8',branch='Hopf-rho+xi1>0;positive-real-square-root',
        quaternion_vectors=[['1','0','0','0'],['0','1','0','0'],['1','0','0','0'],['0','0','1','0']],
        authority='written-form-domain-and-global-mixed-Hessian-proof;exact-companions-separate',
        automatic_promotions=0)

def receive_packet(packet):
    literal(packet)
    if type(packet) is not dict:raise ValueError('literal metric input')
    expected=fixture(packet.get('mode'));variables={'epsilon','phi_sup','quaternion_vectors'}
    if set(packet)!=set(expected) or any(not guard.exact_literal(packet[k],v) for k,v in expected.items() if k not in variables):
        raise ValueError('same4D form/domain, quaternionic branch and authority required')
    e,M=rat(packet['epsilon']),rat(packet['phi_sup'])
    if abs(e)>F(1,4) or not 0<M<=4:raise ValueError('bounded conformal window')
    vectors=packet['quaternion_vectors']
    if type(vectors) is not list or len(vectors)!=4 or any(type(v) is not list or len(v)!=4 for v in vectors):raise ValueError('four quaternion columns')
    vectors=[[rat(x) for x in v] for v in vectors]
    if any(abs(x)>16 for v in vectors for x in v):raise ValueError('bounded exact quaternion coefficients')
    result=dict(output_sort=OUTPUT_SORT,mode=packet['mode'],
        conformal_parameter=str(e),phi_sup_bound=str(M),
        analytic_receipt='written conditional theorem parameterization;no supplied phi/current evaluator',
        phi_bound_runtime_verified=False,variable_operator_numerically_constructed=False,
        current_adapter_scope='metric-dual distributions on smooth test forms;no automatic L2 Riesz representative',
        middle_Hilbert_space_unchanged=True,form_domain_unchanged=True,operator_domain_equality_claimed=False,
        form='q_epsilon,2(omega)=integral exp(-2*epsilon*phi)*(|domega|^2+|delta_g omega|^2)',
        sandwich_exponents=[str(-2*abs(e)*M),str(2*abs(e)*M)],
        first_variation='-2*integral phi*(|domega|^2+|delta_g omega|^2)',
        remainder_bound='2*epsilon^2*M^2*exp(2*abs(epsilon)*M)*q_0(omega)',
        remainder_prefactor=str(2*e**2*M**2),
        actual_degree1_Riesz='F_R,e=exp(-2*epsilon*phi)*F_R',
        actual_degree2_Riesz='F_H,e=F_H',
        actual_B='exp(-2*epsilon*phi)*B-2*epsilon*exp(-2*epsilon*phi)*dphi-wedge-F_R',
        actual_Q='Q+(1-exp(-2*epsilon*phi))*B+2*epsilon*exp(-2*epsilon*phi)*dphi-wedge-F_R',
        operator_mass_lower_bound=1,unchanged_Fourier_basis=False,
        heat_or_Schur_asymptotics_computed=False,full_Fox_or_trace_cast=False,
        quaternion_identity=quaternion_identity(vectors),
        mixed_Hessian_recipe='e^(xi)*bar(sigma(4i+2gamma_1/4(s)))*sigma(4i+2gamma_1/8(t))*e^(yi)',
        mixed_determinant='-|r_1/4(s) cross r_1/8(t)|^2',
        global_determinant_upper_bound=str(-F(9,262144)),
        bound_authority='written uniform trig/parallelism estimate, not grid minimum',
        numerical_samples=mixed_samples(F(1,4),F(1,8)),
        supplied_free_seed_maps=False,free_product_F4_constructed=False,
        general_octonion_or_von_Neumann_cast=False,automatic_promotions=0)
    return dict(accepted=True,analysis=dict(input=deepcopy(packet),result=result),automatic_promotions=0)

certificate=lambda:{m:receive_packet(fixture(m))['analysis']['result'] for m in MODES}
