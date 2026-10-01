"""Actual four-dimensional metric homothety, current adapters and shifted wall.

Written form/domain proof is in theory344-pole.md. Exact rational controls are
not Abel eigencomponents, effective cutoff integrals, a trace or a full Fox fit.
"""
from copy import deepcopy
from fractions import Fraction as F
import theory341_pole as native
import theory343_pole as wall
from theory316_services import literal

BASELINE='0f1ce7377c7e119d811b1a3617b83ff320656bc0'
FOUNDATION='14f680b01682bc7cae1e88d740a04c0c9626b7be'
SCHEMA='Theory344ActualMetricHeatInput-v1'
INPUT_SORT='ActualMetricHeatTransportInput'
OUTPUT_SORT='NativeMetricCurrentAndSchurTransport'
MODES=('metric-domain','native-current','shifted-wall','Mellin-tilt')
CONVENTIONS=('fixed-marked-functionals','fixed-covariant-two-forms')


def affine_eigenvalue(lam,c):
    if lam<1 or c<=0:raise ValueError('mass-one eigenvalue and positive metric scale')
    return 1+(lam-1)/c**2


def atoms(b,q,eigenvalues):
    out={}
    for i in range(len(b)):
        for j in range(i+1,len(b)):
            lam=eigenvalues[i]+eigenvalues[j]
            weight=native.metric.norm(b[i]*q[j]-q[i]*b[j])
            if weight:out[lam]=out.get(lam,F(0))+weight
    return out


def finite_controls(c, convention):
    G=native.Gaussian
    b,q=[G(1),G(0,1),G(2)],[G(0,1),G(2),G(1,-1)]
    lambdas=list(map(F,[1,2,4]))
    if convention==CONVENTIONS[0]:
        bc=[v/c**2 for v in b]
        qc=[y+(1-c**-2)*x for x,y in zip(b,q)]
        scale=c**-4
    else:bc,qc,scale=b,q,F(1)
    changed=[affine_eigenvalue(v,c) for v in lambdas]
    old,new=atoms(b,q,lambdas),atoms(bc,qc,changed)
    expected={v/c**2+2*(1-c**-2):scale*w for v,w in old.items()}
    if new!=expected or min(changed)<1:raise ArithmeticError('actual mass-one affine spectral transport')
    weights=[F(3,4),F(2,3),F(1,2)]
    gram=native.finite_Gram(b,q,weights);gramc=native.finite_Gram(bc,qc,weights)
    if gramc['determinant']!=scale*gram['determinant'] or gramc['Schur']!=gram['Schur']:
        raise ArithmeticError('current-adapter determinant and Schur law')
    return dict(eigenvalues=list(map(str,lambdas)),new_eigenvalues=list(map(str,changed)),
        old_atoms={str(k):str(v) for k,v in old.items()},new_atoms={str(k):str(v) for k,v in new.items()},
        exterior_scale=str(scale),normalized_same_time_Gram_determinant=str(gramc['determinant']),
        fixed_weight_Schur=str(gramc['Schur']),mass_one_retained=True,
        controls_are_actual_Abel_eigencomponents=False)


def fixture(mode='metric-domain'):
    if type(mode) is not str or mode not in MODES:raise ValueError('literal metric transport mode')
    parent=native.fixture()
    return dict(schema=SCHEMA,input_sort=INPUT_SORT,baseline=BASELINE,foundation=FOUNDATION,
        mode=mode,parameter=deepcopy(parent['parameter']),boundary='relative',expansion_order=4,
        scale='2',epsilon=['1/5','0'],diagonal_order='1/2',model_time='1/100',model_b0='2',model_q0='3',
        force_convention=CONVENTIONS[0],
        chart='actual-Omega=(-L,L)^4;Y=(Re-zeta,Im-zeta,Re-tau,Im-tau);identity-marking',
        degrees='F_R:1;F_H,B,Q:2;ambient-real-dimension:4',
        metric='g_c=c^2*g;M_q(c)=c^(4-2q)*M_q;positive-constant-c',
        operator='one-fixed-beta-product-domain;A_c=1+c^-2*Delta_beta,2;mass-one-not-scaled',
        current_rule='fixed-marked-functionals:B_c=c^-2*B,Q_c=Q+(1-c^-2)*B;covariant-forms:B_c=B,Q_c=Q',
        uniform_window=['1/4','4'],
        family='B_epsilon,c=epsilon*B_c+Q_c;second=B_c;fixed-functional-wall:1-c^2;fixed-covariant-wall:0',
        model_scope='exact-rational-leading-diagnostic;not-effective-cutoff-or-full-heat',
        authority='written-form-domain-current-adapter-and-uniform-remainder-proof;exact-companions',
        realization='actual-constant-homothety;no-six-dimensional-chart-cast;no-trace-FK-or-cycle-producer',
        automatic_promotions=0)


def receive_packet(packet):
    literal(packet)
    if type(packet) is not dict:raise ValueError('literal actual metric packet')
    expected=fixture(packet.get('mode'))
    variable={'parameter','boundary','expansion_order','scale','epsilon','diagonal_order','model_time','model_b0','model_q0','force_convention'}
    if set(packet)!=set(expected) or any(type(packet[k]) is not type(v) or packet[k]!=v for k,v in expected.items() if k not in variable):
        raise ValueError('changed actual chart/degree/operator/mass/uniform/authority guard')
    convention=packet['force_convention']
    if type(convention) is not str or convention not in CONVENTIONS:raise ValueError('explicit current convention required')
    c=wall.rat(packet['scale'],positive=True)
    if not F(1,4)<=c<=4:raise ValueError('compact positive metric window;no collapsing limit')
    eps=packet['epsilon']
    if type(eps) is not list or len(eps)!=2:raise ValueError('literal complex rational epsilon')
    re,im=map(wall.rat,eps)
    r=wall.rat(packet['diagonal_order'],nonnegative=True)
    if r>4:raise ValueError('bounded diagonal order')
    t,b0,q0=wall.rat(packet['model_time'],positive=True),wall.rat(packet['model_b0'],positive=True),wall.rat(packet['model_q0'],positive=True)
    if t>F(1,16):raise ValueError('one common model interval with t/c²<=1')
    p=native.fixture()
    for key in ('parameter','boundary','expansion_order'):p[key]=deepcopy(packet[key])
    old=native.receive_packet(p)['analysis']['result']
    fixed=convention==CONVENTIONS[0]
    a_re,a_im=(1+(re-1)/c**2,im/c**2) if fixed else (re,im)
    a2=a_re*a_re+a_im*a_im
    determinant_scale=c**-4 if fixed else F(1)
    value=determinant_scale*wall.leading_model(t/c**2,a2,b0,q0)
    delta2=(re+c**2-1)**2+im**2 if fixed else re*re+im*im
    formula=c**6*b0*q0*t**-3/(b0*delta2+q0*c**2*t) if fixed else c**8*b0*q0*t**-3/(b0*c**2*delta2+q0*t)
    if value!=formula:raise ArithmeticError('shifted native wall identity')
    controls=finite_controls(c,convention)
    result=dict(output_sort=OUTPUT_SORT,mode=packet['mode'],scale=str(c),force_convention=convention,
        actual_full_response_sha256=old['full_response_recipe']['canonical_json_sha256'],
        form_density_scales={str(q):str(c**(4-2*q)) for q in range(5)},
        actual_form_domain_comparison='same closed beta product form/domain;delta_c=c^-2*delta;Lap_c=c^-2*Lap;A_c=1+c^-2*(A-1)',
        heat_clock=str(t/c**2),Gram_mass_factor='m_c(t)=exp[-(1-c^-2)t]',
        native_B_scale=str(c**-2) if fixed else '1',
        Q_added_B=str(1-c**-2) if fixed else '0',
        Q_normal_order=3 if fixed and c!=1 else 2,
        determinant_scale=str(determinant_scale),
        ordinary_Schur='Sigma_c(t)=m_c(t)*Sigma(t/c²)',
        native_wall_center=str(1-c**2) if fixed else '0',
        effective_old_epsilon=[str(a_re),str(a_im)],
        shifted_Schur='Sigma_epsilon,c(t)=det_scale*m_c(t)*Sigma_a(t/c²)',
        fixed_epsilon_heat_threshold=3 if a2 else 4,
        diagonal_about_shifted_wall=wall.phase(r),
        model={'without_mass_factor':str(value),'effective_crossover_u':str(b0*c**2*a2/(q0*t)),
               'actual_full_Schur_evaluated':False,'actual_cutoff_constants':False},
        uniformity='c in[1/4,4];one fixed beta and current convention;O(sqrt(t)) relative bound;no collapsing c->0',
        Mellin='M_epsilon,c(s)=det_scale*c^(2s)*Gamma(s)^-1*integral_0^infty tau^(s-1)*exp[-(c²-1)tau]*Sigma_a(tau)dtau',
        Mellin_initial_half_plane='Re(s)>3' if a2 else 'Re(s)>4',
        Fox_kernel_scope='1/(1+u);Gamma(w)Gamma(1-w);leading-only;0<Re(w)<1;u>0',
        full_Fox_or_fixed_Schur_spectral_measure=False,
        exterior_measure='mu_c=det_scale*(lambda->c^-2*lambda+2*(1-c^-2))_*mu;forcing-not-trace',
        finite_controls=controls,inherited_six_chart_native_cast_rejected=True,
        same_object_cycle_or_tracial_producer=False,automatic_promotions=0)
    return dict(accepted=True,analysis=dict(input=deepcopy(packet),result=result),automatic_promotions=0)


analyze=execute=receive_packet


def certificate():
    return dict(schema='Theory344MetricHeatEvidence-v1',modes={m:receive_packet(fixture(m))['analysis']['result'] for m in MODES},automatic_promotions=0)
