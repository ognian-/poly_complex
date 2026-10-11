"""Execute reviewed public scripts from a foreign working directory."""
from pathlib import Path
from fractions import Fraction as Q
import hashlib, json, subprocess
P=Path(__file__).resolve().parent
ROOT=P.parents[2]
A=ROOT/'campaign-code/theory381/analytic'
launcher=ROOT/'campaign-code/theory361/run-python.sh'
rows=[]

def execute(name,script,text,expected,exitcode):
    path=P/(name+'-input-v1.json');path.write_text(text)
    completed=subprocess.run([str(launcher),str(P/script),'--input',str(path)],cwd='/tmp',capture_output=True,text=True,timeout=300)
    out=json.loads(completed.stdout)
    assert completed.returncode==exitcode,(name,completed.returncode,completed.stderr,out)
    assert out['status']==expected,(name,out)
    assert out['automatic_promotions']==0
    output=P/(name+'-output-v1.json');output.write_text(json.dumps(out,indent=2)+'\n')
    rows.append({'case':name,'status':out['status'],'exit_code':completed.returncode,'cwd':'/tmp','input':str(path.relative_to(ROOT)),'output':str(output.relative_to(ROOT)),'stderr':completed.stderr})
    return out

for short,script,good in [('bridge','rational_gamma_bridge_v2.py','checked-conditional-coupling'),('stein','original_damped_stein_v2.py','checked-original-law-enclosures')]:
    for variant in ['positive','changed']:
        out=execute(short+'-'+variant,script,(A/(short+'-'+variant+'-input-v1.json')).read_text(),good,0)
        if short=='bridge':
            assert sum(Q(r['mass']) for r in out['masses'])==Q(out['total'])
            assert Q(out['maximum_l1_coupling_error'])<=Q(1,1048576)
    for variant in (['unequal','exponent'] if short=='bridge' else ['undamped','exponent']):
        execute(short+'-'+variant,script,(A/(short+'-'+variant+'-input-v1.json')).read_text(),'guard-rejected',2)
    positive=json.loads((A/(short+'-positive-input-v1.json')).read_text())
    raw=json.dumps(positive)
    duplicate=raw[:-1]+',"schema":'+json.dumps(positive['schema'])+'}'
    execute(short+'-duplicate-key',script,duplicate,'guard-rejected',2)
    field='seed' if short=='bridge' else 'subdivisions'
    value=positive[field];positive[field]=True
    execute(short+'-boolean',script,json.dumps(positive),'guard-rejected',2)
    positive[field]=value
    numeric='total' if short=='bridge' else 'clock'
    positive[numeric]=1.0
    execute(short+'-float',script,json.dumps(positive),'guard-rejected',2)
    execute(short+'-oversize',script,' '*100001,'guard-rejected',2)

stop=execute('bridge-small-total','rational_gamma_bridge_v2.py',(A/'bridge-small-total-input-v1.json').read_text(),'budget-stop',0)
assert stop['masses'] is None and 'lower total' in stop['reason']
rate=execute('bridge-rate-invariant','rational_gamma_bridge_v2.py',(A/'bridge-rate-invariant-input-v1.json').read_text(),'checked-conditional-coupling',0)
original=json.loads((P/'bridge-positive-output-v1.json').read_text())
assert rate['masses']==original['masses']
assert rate['fair_bit_failure_union_bound']==original['fair_bit_failure_union_bound']

result={'schema':'Theory381AnalyticIndependentServiceChecks-v1','status':'PASS','cases':rows,'case_count':len(rows),'cwd_independence_tested':True,'duplicate_keys_rejected':True,'source_hashes_checked_by_wrappers':True,'probability_not_statistically_validated':'The bound is a written ideal-fair-bit coupling theorem; PRNG seeds only reproduce traces.','native_ports':0,'automatic_promotions':0}
(P/'service-checks-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print('PASS',len(rows),'reviewed public CLI executions')
