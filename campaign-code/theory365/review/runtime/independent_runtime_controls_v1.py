"""Changed-operand and hostile review of staged365; no Source/native engine."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys
from threading import RLock

import sympy as S

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
PREP = ROOT / 'campaign-code/theory365/runtime-prep'
CLOCK = 'Psi(s)=1/2 integral_0^infinity exp(-x) log(1+3s/(4x^2)) dx'
common = dict(coefficient='Q', clock=CLOCK, source_card_cast=False)
results = []


def scalar(x): return str(S.Rational(x))
def matrix(m): return [[scalar(x) for x in row] for row in m.tolist()]
def record(name, condition):
    if not condition: raise AssertionError(name)
    results.append(dict(name=name, passed=True))


# Expected goals exist before loading the implementation. Symbolic derivatives
# and SymPy matrix inversion differ from the authored rational elimination.
v = S.symbols('v0:3'); x = S.symbols('x0:3'); g = S.Rational(2, 3)
values = [S.Rational(1, 4), S.Rational(2, 5), S.Rational(3, 7), 2, 3, 5]
subst = dict(zip(v+x, values))
tail = S.Integer(1); scale = S.Integer(0)
for i in range(3):
    scale += S.Rational(3, 4)*v[i]*tail/x[i]**2
    tail *= 1-v[i]
gradient = [S.diff(scale, t).subs(subst) for t in v+x]
m = scale.subs(subst)
J = S.eye(7); J[0, :] = S.Matrix([[m]+[g*d for d in gradient]])
M = J.T*J
sampling = dict(input_sort='MarkedSamplingArithmeticInput365', packet=dict(
    **common, kind='positive-marked-GEM-map', alpha='3/2', g='2/3',
    v=[scalar(a) for a in values[:3]], x=[scalar(a) for a in values[3:]],
    state='independent Gamma(alpha,1); Beta(1,alpha) sticks; Exp(1) marks',
    orientation='positive', variance='coordinate pushforward'), expected_goal=dict(
    output_sort='MarkedGEMMapMetricArithmetic365', alpha='3/2', dimension=7,
    marks=[scalar(a) for a in values], scale=scalar(m), z=scalar(g*m),
    residual_stick_mass=scalar(tail.subs(subst)), gradient=[scalar(a) for a in gradient],
    jacobian=matrix(J), jacobian_determinant=scalar(J.det()), metric=matrix(M),
    inverse_metric=matrix(M.inv()), metric_determinant=scalar(M.det())))
r = S.Rational(2, 19)
phase = [S.Rational(3, 5)+S.I*S.Rational(4, 5),
         -S.Rational(5, 13)+S.I*S.Rational(12, 13),
         S.Rational(8, 17)-S.I*S.Rational(15, 17)]
h = 1+r*sum(phase); c = [S.expand_complex(r*z/h) for z in phase]
H = S.eye(3) + S.Matrix([S.re(z) for z in c])*S.Matrix([[S.re(z) for z in c]])
H += S.Matrix([S.im(z) for z in c])*S.Matrix([[S.im(z) for z in c]])
phase_wire = [[scalar(S.re(z)), scalar(S.im(z))] for z in phase]
metric = dict(input_sort='OriginalGraphLocalMetricArithmeticInput365', packet=dict(
    **common, kind='original-graph-local-metric', epsilon_cubed=scalar(r), phase=phase_wire,
    phase_convention='exp(6*pi*i*theta); Arg in (-pi,pi]', theta_lift=[2,0,1], cover_sheet=2),
    expected_goal=dict(output_sort='OriginalGraphLocalMetricArithmetic365', epsilon_cubed=scalar(r),
    phase=phase_wire, theta_lift=[2,0,1], cover_sheet=2,
    h=[scalar(S.re(h)), scalar(S.im(h))], c=[[scalar(S.re(z)),scalar(S.im(z))] for z in c],
    H=matrix(H), inverse_H=matrix(H.inv()), metric_factor='4*pi^2',
    positive_volume_squared=scalar(H.det()), normalized_global_volume='requires actual integral Z'))
q=S.Rational(3,5); C2=3*r*r/(1-3*r)**2; D=1+C2/2
variational = dict(input_sort='OriginalClockVariationalArgumentsInput365', packet=dict(
    **common, kind='original-clock-smooth-variational-ceiling', epsilon_cubed=scalar(r), q=scalar(q),
    rate_convention='I_Psi>=c*D_E; decay exp(-c*u)',
    deck_marking='affine z1,z2,z3,z4 independent phase rotations'), expected_goal=dict(
    output_sort='OriginalClockVariationalArguments365', epsilon_cubed=scalar(r), q=scalar(q),
    C_squared=scalar(C2), volume_upper=scalar(D), clock_arguments=[scalar(1+3*q),scalar(9*D)],
    entropy_prefactor=2, deck_marking='affine z1,z2,z3,z4 independent phase rotations',
    trial_functions=['cos(2*pi*theta1)','cos(6*pi*theta1)-actual_dm_mean'],
    interpretation='written proof needed; no optimal/eigenpair claim'))

sys.path.insert(0,str(ROOT/'apoly')); sys.path.insert(0,str(PREP/'apoly'))
import theory365_ports as ports
import theory365_services as services
import theory365_search_extension as extension
import theory365_live_search_current as backend

families = [('marked_sampling',sampling),('graph_metric',metric),('variational_arguments',variational)]
for family,envelope in families:
    before=deepcopy(envelope); out=ports.receive(family,envelope)
    record(family+' changed operands exact goal',out['arithmetic']==envelope['expected_goal'])
    record(family+' strict authority',out['authority']=='exact finite arithmetic only'
        and type(out['automatic_promotions']) is int and out['automatic_promotions']==0
        and out['analytic_proofs_executed'] is False and out['original_poly_cast'] is False)
    out['arithmetic']['output_sort']='caller altered returned copy'
    record(family+' caller isolation',envelope==before
        and ports.receive(family,envelope)['arithmetic']==before['expected_goal'])


def reject(name,family,base,mutate):
    value=deepcopy(base); mutate(value)
    try: ports.receive(family,value)
    except ValueError as exc: results.append(dict(name=name,passed=True,error=str(exc)))
    else: raise AssertionError('hostile accepted: '+name)


for family,base in families:
    reject(family+' omitted independent goal',family,base,lambda a:a.pop('expected_goal'))
    reject(family+' wrong declared output',family,base,lambda a:a['expected_goal'].__setitem__('output_sort','SourceCard'))
    reject(family+' extra envelope field',family,base,lambda a:a.__setitem__('automatic_adapter',False))
    reject(family+' incorrect exact expected goal',family,base,lambda a:a['expected_goal'].__setitem__('invented',1))
    for bad in [True,0,1,'false',None]:
        reject(family+' source cast '+repr(bad),family,base,
               lambda a,bad=bad:a['packet'].__setitem__('source_card_cast',bad))
    for bad in [True,1.0,None,(),S.Rational(1,2)]:
        reject(family+' nonliteral operand '+repr(bad),family,base,
               lambda a,bad=bad:a['packet'].__setitem__('epsilon_cubed' if family!='marked_sampling' else 'alpha',bad))
    reject(family+' coefficient change',family,base,lambda a:a['packet'].__setitem__('coefficient','R'))
    reject(family+' clock change',family,base,lambda a:a['packet'].__setitem__('clock','sqrt(s)'))

reject('sampling65 retained marks','marked_sampling',sampling,
       lambda a:a['packet'].update(v=['1/2']*65,x=['1']*65))
reject('sampling zero marks','marked_sampling',sampling,lambda a:a['packet'].update(v=[],x=[]))
reject('sampling mismatched dimensions','marked_sampling',sampling,lambda a:a['packet'].__setitem__('x',['1']))
reject('sampling orientation','marked_sampling',sampling,lambda a:a['packet'].__setitem__('orientation','signed'))
reject('sampling false state','marked_sampling',sampling,lambda a:a['packet'].__setitem__('state','dependent marks'))
for bad in ['0','1','-1/4']:
    reject('sampling stick boundary '+bad,'marked_sampling',sampling,lambda a,bad=bad:a['packet']['v'].__setitem__(0,bad))
for bad in ['0','-1']:
    reject('sampling nonpositive mark '+bad,'marked_sampling',sampling,lambda a,bad=bad:a['packet']['x'].__setitem__(0,bad))
for bad in [True,3,-1,'1']:
    reject('graph cover address '+repr(bad),'graph_metric',metric,lambda a,bad=bad:a['packet'].__setitem__('cover_sheet',bad))
    reject('graph angular address '+repr(bad),'graph_metric',metric,lambda a,bad=bad:a['packet']['theta_lift'].__setitem__(0,bad))
reject('graph phase nonunit','graph_metric',metric,lambda a:a['packet']['phase'].__setitem__(0,['1','1']))
reject('graph wrong argument branch','graph_metric',metric,lambda a:a['packet'].__setitem__('phase_convention','Arg in [0,2*pi)'))
for bad in ['0','1/3','-1/19']:
    for family,base in [('graph_metric',metric),('variational_arguments',variational)]:
        reject(family+' metric domain '+bad,family,base,lambda a,bad=bad:a['packet'].__setitem__('epsilon_cubed',bad))
reject('variational projective marking','variational_arguments',variational,
       lambda a:a['packet'].__setitem__('deck_marking','projective three independent phase rotations'))
reject('variational reversed rate','variational_arguments',variational,
       lambda a:a['packet'].__setitem__('rate_convention','decay exp(c*u)'))
reject('variational q zero','variational_arguments',variational,lambda a:a['packet'].__setitem__('q','0'))
reject('variational expected prefactor bool','variational_arguments',variational,
       lambda a:a['expected_goal'].__setitem__('entropy_prefactor',True))

original=ports._AUTHOR.graph_metric
try:
    ports._AUTHOR.graph_metric=lambda *_:None
    try: ports.verify_author()
    except ValueError: record('authored callable rebinding rejects',True)
    else: raise AssertionError('changed authored callable accepted')
finally: ports._AUTHOR.graph_metric=original
ports.verify_author()
try: ports._AUTHORED_CALLABLES['graph_metric']=original
except TypeError: record('authored callable map immutable',True)
else: raise AssertionError('callable map mutable')
for name,fn in [('service PENDING',services.verify),('extension PENDING',backend.verify_revision)]:
    try: fn()
    except ValueError as exc: record(name+' fails before activation',True)
    else: raise AssertionError(name+' accepted')

# This is a deliberately incomplete object for testing the fail-stop method.
# It does not initialize a Source, call __init__, or claim live-engine validation.
bare=object.__new__(backend.AtlasObjectBoundSearch)
bare._verification_lock=RLock(); bare._failed=False; bare._initializing=False
bare._strict_source_extension=False; bare._snapshot=None
for attempt in range(2):
    try: bare.verify()
    except backend.SnapshotRejected as exc:
        record('missing snapshot fail-stop '+str(attempt+1),bare._failed is True)
    else: raise AssertionError('uninitialized instance verified')

old=ROOT/'apoly/continuation_search_extension.py'
record('old zero-port helper unchanged',sha256(old.read_bytes()).hexdigest()==
       '18e9e770c31a1f92ca8ebbba1478acf3637f75dd64bbe6a430eb4a72d2f3cd3f')
receipt=dict(schema='Theory365IndependentStagedRuntimeControls-v1',automatic_promotions=0,
    passed=len(results),controls=results,Source_backend_instances=0,native_engine_instances=0,
    actual_live_runtime_validation=False,global_mutations=0,
    independent_goal_method='SymPy symbolic derivatives and matrix inversion; new rational operands; expected goals built before implementation import',
    limits=['Staged implementation only; actual423/435 installation and Source/CLI runtime require root activation.',
            'Bare failed object tests only fail-stop method; no live constructor seal was exercised.'])
(HERE/'independent-runtime-controls-receipt-v1.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(passed=len(results),Source_backend_instances=0,native_engine_instances=0),sort_keys=True))
