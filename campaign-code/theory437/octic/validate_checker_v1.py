from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json,subprocess,time,hashlib
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
OUTPUT=HERE/'runtime';OUTPUT.mkdir(exist_ok=True)


def run(p):
    command=['bash','campaign-code/theory361/run-python.sh',
             'campaign-code/theory437/octic/pham_descent_checker_v1.py','--input',str(p.relative_to(ROOT))]
    start=time.monotonic();result=subprocess.run(command,cwd=ROOT,capture_output=True,timeout=60)
    (OUTPUT/(p.stem+'-output.json')).write_bytes(result.stdout)
    (OUTPUT/(p.stem+'-stderr.txt')).write_bytes(result.stderr)
    data=json.loads(result.stdout)
    positive=p.stem in ['positive','changed-valid','nonintegral-separator']
    assert result.returncode==(0 if positive else 2),(p,result.returncode)
    assert data['accepted'] is positive and data['automatic_promotions']==0
    if p.stem=='positive':
        assert data['transfer_coefficients']==['0','0','2','2','0','0','0','0']
        assert data['ambient_integral_under_written_period_theorem'] is True
    if p.stem=='changed-valid':
        assert data['fixed_by_requested_subgroup'] is True
        assert data['transfer_coefficients']==['0','0','2','2','6','6','0','0']
    if p.stem=='nonintegral-separator':
        assert data['ambient_integral_under_written_period_theorem'] is False
        assert data['actual_Pham_pairings']==['1/2']+['0']*7
    return {'request':str(p.relative_to(ROOT)),'command':command,'returncode':result.returncode,
            'elapsed_seconds':round(time.monotonic()-start,3),'expected_acceptance':positive,
            'output':str((OUTPUT/(p.stem+'-output.json')).relative_to(ROOT)),
            'output_sha256':hashlib.sha256(result.stdout).hexdigest(),'passed':True}


if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=2)as pool:
        checks=list(pool.map(run,sorted((HERE/'requests').glob('*.json'))))
    result={'schema':'Theory437OcticCheckerValidation-v1','checks':checks,'passed':True,
            'positive_cases':3,'hostiles':7,'automatic_promotions':0,'native_ports':0}
    (HERE/'validation-v1.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'passed':True,'cases':len(checks),'positive_cases':3,'hostiles':7}))
