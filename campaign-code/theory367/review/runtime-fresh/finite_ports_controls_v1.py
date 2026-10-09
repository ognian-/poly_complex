"""Fresh independent finite expected values and guard controls, no Source."""
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'apoly'))
import theory367_ports as ports


def cones(p, d, r, s, A=None):
    rows = []
    for i in range(d + 1):
        a = max(r - i, 0) * s
        m = pow(p, a)
        z = dict(internal_degree=i, external_degree=i, total_degree=2*i,
                 cone_degrees=[2*i-1, 2*i], differential=m, valuation=a,
                 scalar_twist='sigma_*^s below r', raynaud_F='sigma',
                 raynaud_V='p sigma^-1', crystalline_F='p^i sigma')
        if A is None:
            z.update(kernel_order=1, cokernel_order=m, cokernel_length=a)
        else:
            # Independently enumerate the actual finite group, including the
            # derived kernel: do not copy the implementation's gcd formula.
            modulus = pow(p, A)
            kernel = [x for x in range(modulus) if m*x % modulus == 0]
            image = {m*x % modulus for x in range(modulus)}
            z.update(sector_modulus=modulus, kernel_order=len(kernel),
                     cokernel_order=modulus//len(image), kernel_length=min(a,A),
                     cokernel_length=min(a,A), kernel_generator=modulus//len(kernel))
        rows.append(z)
    return dict(schema='Theory367FiniteProjectiveRaynaudCones-v1',
                input=dict(p=p,d=d,r=r,s=s,torsion_exponent=A), rows=rows,
                authority='Exact finite integer/cone arithmetic; actual geometry requires separately supplied reviewed antecedents.',
                automatic_promotions=0)


def cosine(r):
    x = F(r)
    a = 1 - x*x / ((1+3*x)**2+3*x*x)
    b = 1 - x*x / ((1-x)**2+3*x*x)
    return dict(r=str(x),same_scalar_coordinate='cos(2pi theta1)=1 at both points',
                point_A=['0','0','0'],point_B=['0','1/6','1/6'],
                positive_geometric_generator_A=str(a),positive_geometric_generator_B=str(b),
                difference=str(a-b),autonomous_scalar_heat_rejected=True,
                fullmetric_tensors_retained=True,automatic_promotions=0)


def envelope(family, packet, expected):
    return dict(input_sort=ports.PORTS[family][0],packet=packet,expected_goal=expected)


def run():
    positives = []
    hostiles = []
    port_calls = 0
    for p,d,r,s,A in [(3,3,4,2,None),(3,2,2,1,3),(5,1,3,1,2)]:
        packet = dict(p=p,d=d,r=r,s=s,source_card_cast=False)
        if A is not None: packet['torsion_exponent'] = A
        x = envelope('nygaard',packet,cones(p,d,r,s,A))
        actual = ports.nygaard(deepcopy(x)); port_calls += 1
        assert actual['accepted'] is True
        positives.append(dict(name='nygaard-'+str((p,d,r,s,A)),
                              independent_expected=x, complete_expected_equality=True,
                              finite_kernel_enumeration=A is not None))
    clock_packet = dict(operation='cosine_nonlumpability',r='2/17',source_card_cast=False)
    clock_input = envelope('clock',clock_packet,cosine('2/17'))
    actual = ports.clock(deepcopy(clock_input)); port_calls += 1
    assert actual['accepted'] is True
    positives.append(dict(name='new cosine r=2/17',independent_expected=clock_input,
                          complete_expected_equality=True))
    # These full literal independent fixtures were prepared by another author.
    # We exercise them afresh; their provenance is not called new reconstruction.
    for family,file in [('moment_poly','t367-moment-inputs.json'),
                        ('reachability','t367-reachability-inputs.json')]:
        path = ROOT / 'campaign-code/theory367/runtime-prep/examples' / file
        if not path.exists():
            if family == 'moment_poly':
                path = next((ROOT/'campaign-code/theory367/runtime-prep/examples').glob('t367-moment-*-inputs.json'))
            else: raise AssertionError('missing actual full independent fixture')
        x = json.loads(path.read_text())[0]['value']
        actual = getattr(ports,family)(deepcopy(x)); port_calls += 1
        assert actual['accepted'] is True
        positives.append(dict(name='fresh actual '+family,
                              independently_supplied_fixture=dict(path=str(path.relative_to(ROOT)),sha256=sha256(path.read_bytes()).hexdigest()),
                              complete_expected_equality=True,not_new_training_family=True))
        if family == 'reachability': reach_input = x

    def reject(name, family, value, expected_exception=ValueError):
        nonlocal port_calls
        try:
            getattr(ports,family)(value); port_calls += 1
        except expected_exception as error:
            hostiles.append(dict(name=name,rejection_type=type(error).__name__,reason=str(error)))
        else:
            raise AssertionError('hostile admitted: '+name)

    z = deepcopy(clock_input);z['expected_goal']['autonomous_scalar_heat_rejected']=1
    reject('complete expected Bool does not alias integer','clock',z)
    z = deepcopy(clock_input);z['expected_goal'].pop('fullmetric_tensors_retained')
    reject('partial expected result','clock',z)
    z = deepcopy(clock_input);z.pop('expected_goal')
    reject('missing complete expected result','clock',z)
    z = deepcopy(clock_input);z['packet']['source_card_cast']=0
    reject('false does not alias source cast integer0','clock',z)
    z = deepcopy(reach_input);z['packet'].pop('expected_initial')
    reject('missing separately supplied initialized point','reachability',z)
    z = deepcopy(reach_input);z['packet']['expected_initial']=z['packet']['point']
    reject('final point is not initialized supplied input','reachability',z)
    for field,bad in [('work_steps',True),('prefix_cells',0),('microsteps',140001),('rational_bits',8193)]:
        z = deepcopy(reach_input);z['packet']['budgets'][field]=bad
        reject('exact positive cap '+field,'reachability',z)
    for text in ['+1','01','1/00','1/0','1/2/3',' 1','9'*4097,'9'*2468+'/1',1,True,0.25]:
        try: ports.rational(text)
        except ValueError as error: hostiles.append(dict(name='raw parser '+str(text)[:20],reason=str(error)))
        else: raise AssertionError('raw parser hostile admitted')
    z=envelope('nygaard',dict(p=97,d=1,r=24,s=12,source_card_cast=False),{})
    reject('pre-exponentiation native budget is unknown','nygaard',z,ports.FiniteBudgetStop)
    z=envelope('nygaard',dict(p=4,d=1,r=3,s=1,source_card_cast=False),{})
    reject('nonprime coefficients','nygaard',z)
    for name,packet in [
        ('undeclared branch',dict(operation='normal_order_bound',r='1/8',branch='source-recipe',branch_producer='supplied-source-recipe-normal-state',weight_min='1',weight_max='1',selection_scope='global-positive-weight-bounds',source_card_cast=False)),
        ('wrong branch producer',dict(operation='normal_order_bound',r='1/8',branch='anchored',branch_producer='supplied-uniform-normal-state',weight_min='1',weight_max='1',selection_scope='global-positive-weight-bounds',source_card_cast=False)),
        ('event mass is not global weight floor',dict(operation='normal_order_bound',r='1/8',branch='anchored',branch_producer='supplied-anchored-normal-state',weight_min='1/2',weight_max='1',selection_scope='Gamma-event-mass',source_card_cast=False)),
        ('zero weight floor',dict(operation='normal_order_bound',r='1/8',branch='anchored',branch_producer='supplied-anchored-normal-state',weight_min='0',weight_max='1',selection_scope='global-positive-weight-bounds',source_card_cast=False)),
        ('invariant variance guard only',dict(operation='invariant_ceiling',r='1/4',source_card_cast=False)),
    ]: reject(name,'clock',envelope('clock',packet,{}))
    # Cosine at the same high r remains a legitimate independent operation.
    x=envelope('clock',dict(operation='cosine_nonlumpability',r='1/4',source_card_cast=False),cosine('1/4'))
    assert ports.clock(x)['accepted'] is True;port_calls += 1
    positives.append(dict(name='cosine high r separate from trial variance',independent_expected=x,complete_expected_equality=True))

    packet=dict(schema='Theory367FreshFinitePortsReviewControls-v1',status='PASS',
                source_instances_opened=0,predecessor_replays=0,automatic_promotions=0,
                positives=positives,hostiles=hostiles,actual_port_calls=port_calls,
                boundary='Actual activated author ports only. No live AST goal/native engine/Source was instantiated; those checks require separate current-backend controls.')
    (HERE/'finite-ports-controls-v1.json').write_text(json.dumps(packet,sort_keys=True,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',positives=len(positives),hostiles=len(hostiles),source_instances=0)))


if __name__ == '__main__':
    run()
