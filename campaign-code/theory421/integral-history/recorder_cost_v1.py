from pathlib import Path
import json,runpy
D=Path(__file__).parent;old=runpy.run_path('campaign-code/theory420/integral-history/fair_recorder_v1.py');execute=old['execute']
def cost(K):
 if type(K)is not int or K<1:raise ValueError('positive integral phase count')
 N=K*(K+1)//2;S=N*N+6*N+2+K*(K+1)*(K-1)//3+2*K
 return dict(phases=K,input_bits=N,source_steps=S,recorder_lower=S*S+(11-2*N)*S,recorder_upper=S*S+(13+2*K)*S,minimum_bits_in_first_streams=lambda M:K-M+1)
checks=[]
for r in json.load(open('campaign-code/theory420/integral-history/fair-recorder-v1.json'))['cases']:
 N=r['bits'];K=next(k for k in range(1,10)if k*(k+1)//2==N);c=cost(K);assert c['source_steps']==r['source_steps'];assert c['recorder_lower']<=r['recorder_steps']<=c['recorder_upper'];checks.append(dict(K=K,source_formula_exact=True,recorder_bounds=True))
bits=[int((i*i+2*i+3)%5<2)for i in range(28)];a=execute(bits,1000000);assert a['status']=='BUDGET_EXHAUSTED';b=execute(bits,1000000,a['checkpoint']);assert b['status']=='PASS';c=cost(7);assert b['checkpoint']['source_steps']==c['source_steps'];assert [e['source_index']for e in b['events']]==list(range(28));assert c['recorder_lower']<=b['checkpoint']['recorder_steps']<=c['recorder_upper']
rows=[]
for n in [42,63,112]:
 # Conservative ports: n stick uniforms+n mark uniforms+one G+one selector; qbits on each.
 M=2*n+2;qbits=8;K=M+qbits-1;row=cost(K);row.pop('minimum_bits_in_first_streams');row.update(GEM_terms=n,required_uniform_streams=M,prefix_bits_per_stream=qbits,meaning='Cost to acquire8bits in allnamedstreams; eightbits do not bythemselves certify Gamma/inverse arithmetic.');rows.append(row)
try:cost(True)
except ValueError:hostile=True
else:raise AssertionError
out=dict(schema='Theory421FairRecorderCost-v1',status='PASS',automatic_promotions=0,source='OAI376 finite recorder lemma/count exact2(r0+j−hprime)+4, r0=5',formula='AfterKfullphases N=K(K+1)/2, S=N²+6N+2+K(K+1)(K−1)/3+2K. ExactrecorderC=S²+13S−2sum h_after. Since−K<=h<=N+1, S²+(11−2N)S<=C<=S²+(13+2K)S.',changed_valid=dict(bits=bits,source_steps=b['checkpoint']['source_steps'],recorder_steps=b['checkpoint']['recorder_steps'],segments=2,all28source_indices_retained=True),historical_inputs_as_formula_checks=checks,GEM_tail_costs=rows,hostile_boolean_rejected=hostile,law_guard='Externaliid input is mandatory; algebraic cost and deterministicprefixdo not provephysicaliid. Actual421GEM no finitezeroerrorREJECT theorem and fractional-moment tailbounds consumed.',remaining='Implement bounded-error arithmetic and summable repeated-testing budgets on theseactualports; completephysicaliid/clock/12endpoints andnativeAST lowering remain. The former exacttwo-sidedrawprefix goal is obstructed; newerror-budget wrapper is separate.')
(D/'recorder-cost-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS28bits',b['checkpoint']['source_steps'],b['checkpoint']['recorder_steps'])
