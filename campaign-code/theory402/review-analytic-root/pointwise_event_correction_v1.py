"""Append-only correction: exact <= / > forward event in finite-machine terms.

The old prefix convention remains valid almost everywhere for the diffuse law.
This receipt supplies the two missing exact terminal-state predicates.
"""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
import json

D=Path(__file__).parent
ROOT=D.resolve().parents[2]
source=ROOT/'campaign-code/theory402/root/source_machine_comparator_v1.py'
ns={'__file__':str(D/'pointwise_event_correction_v1.py')}
text=source.read_text()
exec(compile(text[:text.index('rows=[]')],'retained-original-finite-machine-comparator','exec'),ns)
states,symbols=ns['states'],ns['symbols']
base_transition=ns['transition']

def transition(q,a,accept):
    if q in {'lt','eq','gt'}:
        return None if q in accept else ('reject',a,0)
    return base_transition(q,a)

def run(a,b,accept):
    if type(a) is not int or type(b) is not int or min(a,b)<0:
        raise ValueError('nonnegative unary integers required')
    if not accept or not set(accept)<={'lt','eq','gt'}:
        raise ValueError('declared nonempty terminal predicate required')
    word='1'*a+'#'+'1'*b
    tape=dict(enumerate(word));head=0;q='left';steps=0
    digest=sha256()
    while True:
        read=tape.get(head,'_');step=transition(q,read,accept)
        digest.update(f'{q},{head},{read},{step};'.encode())
        if step is None:break
        if q=='reject':
            assert step==('reject',read,0)
            break
        q,write,move=step;tape[head]=write;head+=move;steps+=1
        assert steps<10*(a+b+2)**2
    recovered=''.join('1' if tape.get(i,'_') in {'X','Y'} else tape.get(i,'_') for i in range(len(word)))
    assert recovered==word
    expected=('lt' if a<b else 'eq' if a==b else 'gt') in accept
    assert (step is None)==expected
    return dict(a=a,b=b,accept=sorted(accept),halted=step is None,
      final_observed_state=q,steps=steps,absorbing_nonhalting_reject=q=='reject',
      input_recoverable=True,trace_sha256=digest.hexdigest())

def decide_uniforms(u1,u3):
    if not isinstance(u1,Q) or not isinstance(u3,Q) or not 0<=u1<=1 or not 0<=u3<=1:
        raise ValueError('exact uniform-coordinate rationals in [0,1] required')
    first=run(9*u1.numerator,4*u1.denominator,{'lt','eq'})
    third=run(9*u3.numerator,4*u3.denominator,{'gt'})
    event=first['halted'] and third['halted']
    assert event==(u1<=Q(4,9) and u3>Q(4,9))
    return dict(uniforms=[str(u1),str(u3)],first_le=first,third_gt=third,event=event)

def observe_source(t1,t3):
    if not isinstance(t1,Q) or not isinstance(t3,Q) or not 0<t1<1 or not 0<t3<1:
        raise ValueError('exact interior original source coordinates required')
    u1=10*t1**3-15*t1**4+6*t1**5
    decision=decide_uniforms(u1,t3)
    prefix=[int(9*u1),int(9*t3)]
    decision.update(source_coordinates=[str(t1),str(t3)],
      retained_nine_cell_prefixes=prefix,
      retained_uniform_tails=[str(9*u1-prefix[0]),str(9*t3-prefix[1])],
      direct_integer_signs=[9*u1.numerator-4*u1.denominator,
                            9*t3.numerator-4*t3.denominator],
      legacy_prefix_event=prefix[0]<4 and prefix[1]>=4)
    return decision

equal_controls=[decide_uniforms(Q(4,9),Q(5,9)),
                decide_uniforms(Q(1,3),Q(4,9)),
                decide_uniforms(Q(4,9),Q(4,9))]
assert [x['event']for x in equal_controls]==[True,False,False]
actual=[observe_source(Q(1,3),Q(4,9)),observe_source(Q(1,3),Q(5,9)),
        observe_source(Q(1,2),Q(7,9))]
assert [x['event']for x in actual]==[False,True,False]
assert actual[0]['legacy_prefix_event'] and not actual[0]['event']
checks=[]
for a,b in [(0,0),(0,7),(9,0),(7,7),(8,7),(7,8),(31,44),(57,13)]:
    for accept in [{'lt','eq'},{'gt'}]:checks.append(run(a,b,accept))

def pin(p):
    raw=(ROOT/p).read_bytes()
    return dict(path=p,bytes=len(raw),sha256=sha256(raw).hexdigest())
out=dict(schema='Theory402ExactForwardEventBoundaryCorrection-v1',
    automatic_promotions=0,authority='Written all-input finite-machine proof and exact changed computations; not a Lean or original native compiler claim',
    correction_of=[pin('campaign-code/theory402/analytic/forward-history-output-v1.json'),
                   pin('campaign-code/theory402/root/source-machine-comparator-output-v1.json')],
    finite_machine_source=pin('../openai/math/lean/ComparatorChallenges/BalancedThreeStack.lean'),
    states=states,symbols=symbols,initial='left',blank='_',
    first_le_transition_table={q:{a:transition(q,a,{'lt','eq'})for a in symbols}for q in states},
    third_gt_transition_table={q:{a:transition(q,a,{'gt'})for a in symbols}for q in states},
    exact_event='F(t1)<=4/9 and t3>4/9, F(t)=10t^3-15t^4+6t^5',
    exact_integer_event='9*num(F)-4*den(F)<=0 and 9*num(t3)-4*den(t3)>0; all denominators are positive',
    equality_controls=equal_controls,actual_source_coordinate_cases=actual,
    changed_machine_cases=checks,
    all_input_proof='The underlying comparator matches one unary symbol from each side per pass and retains every mark. It reaches exactly lt, eq, or gt. Only the terminal transition rows change: the first machine halts on lt and eq, the third on gt; every other terminal outcome enters an absorbing nonhalting reject state. Thus both predicates are pointwise exact for every finite supplied unary pair.',
    legacy_scope='The old prefix code used F<4/9 and t3>=4/9. Its symmetric difference from the corrected event lies in {F=4/9} union {t3=4/9}, a null set under the retained product density. Its finite examples, probability20/81, and almost-sure prefix/tail independence remain valid.',
    first_equality_coordinate_guard='F is strictly increasing on (0,1) from0 to1, so a unique real source coordinate realizes F=4/9. Its rational uniform name is tested directly; no rational inverse source coordinate is claimed.',
    compiler_guards=['Rational polynomial evaluation and unary input formation are supplied externally here; their original instruction lowering remains pending.',
      'The source fluid theorem contains sorry. Only its finite-machine definition is used; no formal fluid realization is claimed.',
      'A halting predicate is distinct from a uniformly halting yes/no decider. The finite comparator itself halts with a comparison state; rejected predicate inputs have a proved absorbing loop.',
      'Physical initialization, prescribed force, independent diffuse sampling and the original9/81 clocks remain separate.'],
    native_ports=0,whole_parent_closed=False)
p=D/'pointwise-event-correction-output-v1.json';assert not p.exists()
p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS corrected <= / > machines,3 equality controls,3 original source inputs,16 changed predicate cases')
