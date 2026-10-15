"""Fresh wrappers on changed valid requests and parser/receiver controls."""
from common_v1 import *
from concurrent.futures import ThreadPoolExecutor
import subprocess, time

S=read(D/'candidate-service-contract-proposals-v1.json')['services']
F={s['family']:s for s in S}

def invoke(s,request,label):
    checked(request)
    command=([str(ROOT/'campaign-code/theory361/run-python.sh'),'-B'] if s['environment']=='sage' else ['python3','-B'])+[s['implementation']['path'],'--input',request['path']]
    start=time.monotonic()
    p=subprocess.run(command,cwd=ROOT,capture_output=True,timeout=s['timeout_seconds'])
    try:out=json.loads(p.stdout)
    except Exception:raise AssertionError((label,p.returncode,p.stdout[:1000],p.stderr[:1000]))
    assert p.returncode==0 or (p.returncode==2 and out.get('status')=='GUARD_REJECTED'),(label,p.returncode,out,p.stderr[:1000])
    artifact=put('responses/'+label+'-v1.json.gz',dict(command=command,exit_code=p.returncode,output=out,stderr=p.stderr.decode(),wall_seconds=time.monotonic()-start))
    costs={k:out[k] for k in ['initial_validation_source_steps','final_validation_source_steps','total_validation_source_steps',
        'new_source_instructions','source_transition_probes','speculative_budget_probe_count','total_source_transition_calls','additional_recorder_steps','precision_attempts','normalizer_cutoff'] if k in out}
    return dict(exit_code=p.returncode,status=out.get('status'),output_digest=sha256(json.dumps(out,sort_keys=True).encode()).hexdigest(),primitive_costs=costs,response=artifact)

def main():
    suite=read(D/'detached-suite-v1.json')
    tasks=[(F[c['family']],c['input'],'malformed-'+c['id'],2) for c in suite['malformed_cases']]
    for s in S:
        tasks.append((s,s['runtime_changed'],s['family']+'-changed',0))
        tasks.append((s,s['hostile'],s['family']+'-hostile',2))
        if 'bounded_partial' in s:tasks.append((s,s['bounded_partial'],s['family']+'-partial',0))
        if 'nonrelation' in s:tasks.append((s,s['nonrelation'],s['family']+'-nonrelation',0))
    def run(t):
        s,r,label,code=t;out=invoke(s,r,label);assert out['exit_code']==code,(label,out)
        return dict(case=label,family=s['family'],**out)
    with ThreadPoolExecutor(max_workers=4)as pool:
        rows=list(pool.map(run,tasks))
    put('standalone-runtime-audit-v1.json',dict(schema='Theory416DetachedAudit-v1',status='PASS',cases=rows,automatic_promotions=0,
        changed_valid_calls=4,receiver_hostiles=4,parser_hostiles=24,partial_calls=1,nonrelation_calls=1,
        mathematical_authority='Local checker outputs only; native=False throughout. Independent review and root admission remain required.'))
    print('PASS',len(rows),'fresh detached calls')

if __name__=='__main__':main()
