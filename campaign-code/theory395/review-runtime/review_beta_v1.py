from common_v1 import *
from fractions import Fraction as F
import copy
import subprocess
import sys
import time
sys.path.insert(0,str(R/'apoly'))
import checked_source_service as dispatch
import checked_source_service_qualified as qualified

proposal=read('campaign-code/theory395/analytic/strict-service-proposal-v1.json')
assert pin(proposal['script']['path'])==proposal['script']
contract=dict(id='t395-beta-ratio-exact-checker',name='Independent common-rate Gamma ratio exact moments',capability='checked-instance',
    input_schema='Theory395BetaRatioRequest-v1',output_schema='Theory395BetaRatioWitness-v1',
    implementation=pin(D/'beta_ratio_file_v1.py'),environment='python',arguments=['--input','{input}'],max_input_bytes=4096,timeout_seconds=30,
    dependencies=[proposal['script']],evidence=[pin('campaign-code/theory395/analytic/strict-service-proposal-v1.json'),pin('campaign-code/theory395/review-analytic/qualifications-v1.json'),pin('campaign-code/theory395/review-analytic/law-independent-v1.json')],
    guards=['Abstract independent Gamma(a,rate), Gamma(b,rate) primitives with a single common positive rate; labels do not verify physical independence.',
      'Exact positive rational shape strings with 0<a,b<=100; integer monomial power 0..32.',
      'The same A+B denominator and total are retained; no original physical primitive map is supplied.',
      'Unequal rates, dependent primitives, negative or singular powers, and arbitrary test functions are outside this contract.'],
    native_source_port=False,automatic_promotions=0)
save('beta-service-contract-v1.json',contract)
base=dict(schema='Theory395BetaRatioRequest-v1',a='3/8',b='7/12',power=9,primitives=['A','B'],numerator='A',denominator=['A','B'],total=['A','B'])
cases=[]
for name,patch,status in [
 ('beta-positive',{},'checked'),('beta-changed',dict(a='19/23',b='11/17',power=17),'checked'),('beta-zero-power',dict(power=0),'checked'),
 ('beta-negative-power',dict(power=-1),'guard-rejected'),('beta-boolean',dict(power=True),'guard-rejected'),('beta-float',dict(a=0.5),'guard-rejected'),
 ('beta-zero-shape',dict(b='0'),'guard-rejected'),('beta-denominator',dict(denominator=['A','C']),'guard-rejected'),('beta-other-total',dict(total=['A','C']),'guard-rejected'),
 ('beta-unequal-rate',dict(rate_A='1',rate_B='2'),'guard-rejected'),('beta-inferred-map',dict(original_physical_map=True),'guard-rejected')]:
    payload=copy.deepcopy(base);payload.update(patch)
    ref=save('inputs/'+name+'-v1.json',payload)
    cases.append(dict(case=name,input=ref,expected=status))
save('beta-question-freeze-v1.json',dict(schema='Theory395BetaRuntimeQuestionFreeze-v1',contract=pin(D/'beta-service-contract-v1.json'),cases=cases,freeze_before_calls=True,context_informed=True,automatic_promotions=0))
rows=[]
for c in cases:
    start=time.monotonic()
    out,code=dispatch.execute(contract,qualified.strict_input((R/c['input']['path']).read_bytes()))
    assert out['status']==c['expected'],(c,out)
    assert out['automatic_promotions']==0 and out['native_source_port'] is False and out['geometry_or_unsupplied_receiver_inferred'] is False
    if code==0:
        payload=read(c['input']['path']);a,b=F(payload['a']),F(payload['b']);m=F(1)
        for k in range(payload['power']):m*=F(a+k,a+b+k)
        assert F(out['output']['moment'])==m
        assert out['output']['source_hypotheses']['labels_prove_independence'] is False
        assert out['output']['source_hypotheses']['unequal_rates_covered'] is False
    rows.append(dict(case=c['case'],input=c['input'],output=save('outputs/'+c['case']+'-v1.json',out),status=out['status'],exit=code,seconds=time.monotonic()-start))
raws=[('duplicate',json.dumps(base)[:-1]+',"a":"3/8"}'),('nan','{"a":NaN}'),('malformed','{"schema":'),('deep','['*1500+'0'+']'*1500),('oversize',' '*4097)]
rawrows=[]
for name,data in raws:
    fp=D/'inputs'/('beta-'+name+'-raw-v1.json');fp.write_text(data)
    p=subprocess.run([sys.executable,str(D/'beta_ratio_file_v1.py'),'--input',str(fp)],cwd=R,text=True,capture_output=True,timeout=30)
    out=json.loads(p.stdout);assert p.returncode==2 and out['status']=='guard-rejected'
    rawrows.append(dict(case=name,input=pin(fp),output=save('outputs/beta-'+name+'-raw-v1.json',out),exit=p.returncode))
# Independent hostile models: dependence breaks beta moments; unequal rates break its mean.
assert F(1,4)!=F(1,3)
log_lower=sum((F(1,k*2**k)for k in range(1,13)),F(0));log_upper=log_lower+F(1,13*2**12)
assert 2-2*log_upper>F(1,2)
save('beta-source-guard-counterexamples-v1.json',dict(schema='Theory395BetaSourceGuardCounterexamples-v1',
 dependent_primitives=dict(model='A=B~Gamma(1,1)',ratio='1/2',second_moment='1/4',independent_beta_second_moment='1/3'),
 unequal_rates=dict(model='A~Exp(1), B~Exp(2), independent',ratio_density='2/(2-u)^2 on 0<u<1',mean='2-2*log(2)',certified_mean_interval=[str(2-2*log_upper),str(2-2*log_lower)],common_rate_beta_mean='1/2',series='log(2)=sum_{k>=1} 1/(k*2^k); after12 terms remainder <=1/(13*2^12)'),
 conclusion='Neither primitive labels nor marginal Gamma shape alone justify the source-law factorization.',automatic_promotions=0))
save('beta-service-audit-v1.json',dict(schema='Theory395BetaIndependentRuntimeAudit-v1',status='PASS',contract=pin(D/'beta-service-contract-v1.json'),freeze=pin(D/'beta-question-freeze-v1.json'),common_dispatch_calls=len(rows),direct_file_calls=len(rawrows),rows=rows,raw_controls=rawrows,source_guard_counterexamples=pin(D/'beta-source-guard-counterexamples-v1.json'),current_public_admission_pending=True,native_composition=False,automatic_promotions=0))
print('PASS beta: 11 dispatcher cases, 5 strict file controls, 2 independent source-hypothesis counterexamples')
