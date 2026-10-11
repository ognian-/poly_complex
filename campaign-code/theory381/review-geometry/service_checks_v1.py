"""Review real CLI paths, changed inputs, malformed input and pinned-source rejection."""
from pathlib import Path
import copy, hashlib, importlib.util, json, subprocess, sys
from service_guard_v2 import pinned_frobenius_rows, DependencyRejected
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
GEOM=HERE.parent/'geometry'
rows=[]
runner=ROOT/'campaign-code/theory361/run-python.sh'
for label,kernel,env in [('lattice','cm11_divisor_lattice','sage'),('bar','cm11_bar_cochains','python')]:
    positive=json.loads((GEOM/f'cm11-{label}-positive-input-v1.json').read_text())
    changed=copy.deepcopy(positive)
    if label=='lattice': changed.update(prime=67,coefficient_prime=2)
    else: changed.update(prime=67,modulus=256,i=3,j=9,g=[-13,2,3,5,7,11,-17,19,23,-29],h=[31,-37,41,43,-47,53,59,61,-67,71])
    hostile=copy.deepcopy(changed)
    if label=='lattice': hostile['coefficient_prime']=67
    else: hostile['group_domain']='F_2^10'
    badbool=copy.deepcopy(changed); badbool['prime']=True
    extra=copy.deepcopy(changed); extra['proven_geometric']=True
    data=[('positive',json.dumps(positive),0),('reviewer-changed',json.dumps(changed),0),
      ('hostile',json.dumps(hostile),2),('boolean-prime',json.dumps(badbool),2),
      ('extra-key',json.dumps(extra),2),('null','null',2),('bad-json','{"prime":',2),
      ('duplicate-key',json.dumps(changed)[:-1]+',"prime":67}',2),
      ('input-budget',' '*10001+json.dumps(changed),2)]
    if label=='bar':
        budget=copy.deepcopy(changed);budget['g'][0]=2**20+1
        data.append(('coordinate-budget',json.dumps(budget),2))
        budget=copy.deepcopy(changed);budget['modulus']=512
        data.append(('modulus-budget',json.dumps(budget),2))
    for name,raw,expected in data:
        path=HERE/f'{label}-{name}-review-input-v1.json';path.write_text(raw)
        script=HERE/(kernel+'_v2.py')
        command=([str(runner)] if env=='sage' else ["/usr/bin/python3"])+[str(script),'--input',str(path)]
        # Deliberately execute from a different working directory.
        proc=subprocess.run(command,cwd='/tmp',capture_output=True,text=True,timeout=30)
        assert proc.returncode==expected,(label,name,proc.returncode,proc.stderr)
        output=json.loads(proc.stdout)
        assert output['status']==('PASS' if expected==0 else 'GUARD-REJECTED')
        rows.append({'service':label,'case':name,'command':command,'cwd':'/tmp',
          'returncode':proc.returncode,'status':output['status'],'reason':output.get('reason'),
          'input_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
          'output_sha256':hashlib.sha256(proc.stdout.encode()).hexdigest()})
        if expected==0:
            (HERE/f'{label}-{name}-review-output-v1.json').write_text(proc.stdout)
            # Mathematical outputs agree with sealed v1 on the valid receiver.
            oldcmd=([str(runner)] if env=='sage' else ["/usr/bin/python3"])+[str(GEOM/(kernel+'_v1.py')),'--input',str(path)]
            old=subprocess.run(oldcmd,cwd=ROOT,capture_output=True,text=True,timeout=30)
            assert old.returncode==0 and all(output[k]==v for k,v in json.loads(old.stdout).items())
    # Observe v1's absence of a direct byte-boundary, rather than only inferring it.
    command=([str(runner)] if env=='sage' else ["/usr/bin/python3"])+[str(GEOM/(kernel+'_v1.py')),'--input',str(HERE/f'{label}-input-budget-review-input-v1.json')]
    proc=subprocess.run(command,cwd=ROOT,capture_output=True,text=True,timeout=30)
    assert proc.returncode==0
    rows.append({'service':label,'version':1,'case':'input-budget','status':'PASS','qualification':'v1 direct CLI does not enforce its advertised byte bound; v2 rejects.'})

for name,path,expected in [('source-missing',HERE/'absent-artifact.json','unavailable'),('source-digest',HERE/'bar-null-review-input-v1.json','digest mismatch')]:
    try: pinned_frobenius_rows(path=path)
    except DependencyRejected as exc:
        assert expected in str(exc)
        rows.append({'case':name,'status':'DEPENDENCY-REJECTED','reason':str(exc),'no_author_source_mutated':True})
    else: raise AssertionError('source guard did not reject')
(HERE/'service-checks-v1.json').write_text(json.dumps({'rows':rows,'v2_kernel_matches_sealed_v1_on_positive_and_changed':True,'source_geometric_authority_not_computationally_proved':True,'automatic_promotions':0},indent=2))
print('PASS',len(rows),'CLI/source-boundary review outcomes')
