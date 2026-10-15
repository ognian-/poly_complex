from sage.all import RealBallField
from pathlib import Path
from fractions import Fraction
import importlib.util, json, subprocess, sys, hashlib

D=Path(__file__).parent; P=Path('campaign-code/theory415/integral-history')
def load(name):
    spec=importlib.util.spec_from_file_location(name,P/(name+'.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
rec=load('binary_multiplication_recorder_v1');gem=load('continuous_gem_interval_v1')
rows=[]
def cli(name,label,request,expected,raw=None):
    f=D/(label+'-request-v1.json');f.write_text(json.dumps(request) if raw is None else raw)
    z=subprocess.run(['/usr/bin/python3',str(P/(name+'.py')),'--input',str(f)],capture_output=True,text=True)
    out=json.loads(z.stdout);assert out['status']==expected,(label,out,z.stderr)
    assert z.returncode=={'PASS':0,'BUDGET_EXHAUSTED':3,'NEEDS_MORE_BITS':3,'GUARD_REJECTED':2}[expected]
    (D/(label+'-response-v1.json')).write_text(json.dumps(out,indent=2)+'\n')
    rows.append({'label':label,'status':expected,'exit_code':z.returncode,'request':str(f),'response':str(D/(label+'-response-v1.json'))})
    return out
request={'schema':'Theory415BinaryMultiplicationRecorderRequest-v1','left':37,'right':19,'recorder_step_budget':20000000}
products=[]
for a,b in [(37,19),(32768,3),(65535,0),(65535,65535)]:
    out=cli('binary_multiplication_recorder_v1',f'recorder-{a}-{b}',dict(request,left=a,right=b),'PASS')
    assert out['value']==a*b
    assert all(out['rule_counts'][i]==out['source_steps'] for i in [0,1,3,4,6])
    assert sum(out['rule_counts'])==out['recorder_steps']
    assert sum(m['recorder_cost'] for m in out['source_macro_history'])==out['recorder_steps']
    products.append({'a':a,'b':b,'value':out['value'],'source_steps':out['source_steps'],'recorder_steps':out['recorder_steps']})
partial=cli('binary_multiplication_recorder_v1','recorder-budget-13',dict(request,recorder_step_budget=13),'BUDGET_EXHAUSTED')
assert partial['recorder_steps']<=13 and partial['continuation_accepted'] is False and 'value' not in partial
for label,bad in [('bool',dict(request,left=True)),('negative',dict(request,right=-1)),('overrange',dict(request,left=65536)),('extra',dict(request,continuation={})),('zerobudget',dict(request,recorder_step_budget=0))]:
    cli('binary_multiplication_recorder_v1','recorder-'+label,bad,'GUARD_REJECTED')
cli('binary_multiplication_recorder_v1','recorder-duplicate',{},'GUARD_REJECTED',raw='{"schema":"Theory415BinaryMultiplicationRecorderRequest-v1","left":3,"left":4,"right":5,"recorder_step_budget":1000}')

# Independent single-local-step implementation of the source table's literal
# seven rules. It does not call the production recorder, macro or inverse code.
a,b=37,19;aa=bin(a)[2:][::-1];bb=bin(b)[2:][::-1];N=len(aa)+len(bb)+1
tape={0:('L','E',0),N+1:('R','E',0)}
for j in range(N):tape[j+1]=(f'{aa[j] if j<len(aa) else 0}{bb[j] if j<len(bb) else 2}00','P' if j+1==2 else 'E',0)
control=('S','start');head=0;steps=0;counts=[0]*7
while control!=('S','halt'):
    tag,q=control; c,hist,mark=tape.get(head,('_','E',0))
    if tag=='S':
        assert hist!='P' and mark==0
        nq,write,mv=rec.transition(q,c);new=('A',(q,c));out=(write,hist,0);rule=1
    elif tag=='A':
        assert hist!='P' and mark==0
        new=('R',q);out=(c,hist,1);mv=1;rule=2
    elif tag=='R' and hist!='P':
        assert mark==0;new=control;out=(c,hist,0);mv=1;rule=3
    elif tag=='R':
        assert mark==0;nq,_,_=rec.transition(*q);new=('F',nq);out=(c,q,0);mv=1;rule=4
    elif tag=='F':
        assert hist=='E' and mark==0;new=('L',q);out=(c,'P',0);mv=-1;rule=5
    elif tag=='L' and mark==0:
        assert hist!='P';new=control;out=(c,hist,0);mv=-1;rule=6
    elif tag=='L':
        assert hist!='P' and mark==1;new=('S',q);out=(c,hist,0);mv=0;rule=7
    else:raise AssertionError('no source rule')
    tape[head]=out;control=new;head+=mv;steps+=1;counts[rule-1]+=1
    assert steps<2000000
first=json.load(open(D/'recorder-37-19-response-v1.json'))
assert steps==first['recorder_steps'] and counts==first['rule_counts']
assert [tape[i][0] for i in range(N+2)]==first['full_tape_after']

RBF=RealBallField(256);gemcases=[]
for n in [3,4]:
    # New 32-bit boxes, including three/four atoms not used by the primary CLI.
    nums=[Fraction(31+i*3,100) for i in range(2*n+1)]
    bits=[format(int(x*2**32),'032b') for x in nums]
    req={'schema':'Theory415ContinuousGEMIntervalRequest-v1','uniform_bit_prefixes':bits,'precision_bits':4}
    out=cli('continuous_gem_interval_v1','gem-n'+str(n),req,'PASS')
    lo,hi=map(Fraction,out['interval']);m=out['consumed_bits_per_source']
    for j in range(1,24):
        # Deterministic distinct interior rational point for each coordinate.
        U=[Fraction(int(b[:m],2),2**m)+Fraction((j*(i+2))%29+1,31*2**m) for i,b in enumerate(bits)]
        ub=[RBF(x.numerator)/RBF(x.denominator) for x in U]
        gg=-(1-ub[0]).log();tail=RBF(1);val=RBF(0)
        for k in range(n):
            V=ub[1+2*k];X=-ub[2+2*k].log();val+=tail*V*RBF(3)/(4*X*X);tail*=1-V
        val*=gg
        assert val.lower()>(RBF(lo.numerator)/RBF(lo.denominator)).upper()
        assert val.upper()<(RBF(hi.numerator)/RBF(hi.denominator)).lower()
    assert hi-lo<=Fraction(1,16)
    gemcases.append({'n':n,'consumed_bits':m,'independent_Arb_interior_points':23,'width':str(hi-lo)})
base={'schema':'Theory415ContinuousGEMIntervalRequest-v1','uniform_bit_prefixes':['101010101010']*3,'precision_bits':4}
for label,bad in [('bool',dict(base,precision_bits=True)),('bits',dict(base,uniform_bit_prefixes=['0x1']*3)),('even',dict(base,uniform_bit_prefixes=['1010']*4)),('over64',dict(base,uniform_bit_prefixes=['01'*33]*3)),('extra',dict(base,alpha=2))]:
    cli('continuous_gem_interval_v1','gem-'+label,bad,'GUARD_REJECTED')
cli('continuous_gem_interval_v1','gem-boundary',dict(base,uniform_bit_prefixes=['1111']*3),'NEEDS_MORE_BITS')
cli('continuous_gem_interval_v1','gem-short',dict(base,uniform_bit_prefixes=['10']*3),'NEEDS_MORE_BITS')
cli('continuous_gem_interval_v1','gem-duplicate',{},'GUARD_REJECTED',raw='{"schema":"Theory415ContinuousGEMIntervalRequest-v1","uniform_bit_prefixes":["1010","1010","1010"],"precision_bits":2,"precision_bits":3}')
out={'schema':'Theory415IntegralIndependentServiceReview-v1','status':'PASS','cli_cases':rows,'recorder_products':products,'independent_literal_seven_rule_execution':{'source_operands':[a,b],'recorder_steps':steps,'rule_counts':counts,'same_complete_work_tape':True,'all_source_table_guards_checked':True},'GEM_changed_cases':gemcases,'guarded_scope':'Actual finite recorder and finite alpha1 observer only; no physical clock, infinite tail, native admission or arbitrary alpha.','automatic_promotions':0}
(D/'independent-services-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(rows),'CLI cases; independent seven-rule execution;',sum(x['independent_Arb_interior_points'] for x in gemcases),'certified GEM interior points')
