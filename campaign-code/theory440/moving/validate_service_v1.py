from pathlib import Path
import hashlib
import json
import subprocess
import sys
H=Path(__file__).resolve().parent
ROOT=H.parents[2]
def pin(p):
    b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
good={'positive','changed','fractional','zero'}|{'component-'+str(j) for j in range(8)}
records=[]
for request in sorted((H/'requests').glob('*.json')):
    name=request.stem
    run=subprocess.run([sys.executable,'-B',str(H/'marked_inverse_checker_v1.py'),'--input',str(request)],capture_output=True,text=True)
    out=H/('service-'+name+'-output-v1.json');out.write_text(run.stdout)
    value=json.loads(run.stdout)
    assert run.returncode==(0 if name in good else 2),(name,run.stderr,value)
    assert value['accepted'] is (name in good)
    if name in good:
        assert value['final_Tate_coefficients_zero']==1024
        assert sum(x['count'] for x in value['exceptional_surface_H2_blocks'])==80
        assert value['graph_norm']==64 and value['integral_cycle_constructed'] is False
        if name=='positive':assert value['marked_target_ABCD']==['8','0','8','-8']
        if name=='fractional':assert value['original_ambient_integral'] is False and value['source_pullback_nonintegrality_claimed'] is False
    records.append(dict(case=name,status='PASS' if name in good else 'REJECTED',exit_code=run.returncode,request=pin(request),output=pin(out)))
result=dict(schema='Theory440MarkedInverseValidation-v1',status='PASS',valid=len(good),
    hostile=len(records)-len(good),independent_review=False,tests=records,automatic_promotions=0)
(H/'service-validation-v1.json').write_text(json.dumps(result,indent=2)+'\n')
proposal=dict(schema='Theory440MovingServiceProposal-v1',service_id='t440-moving-marked-inverse-checked-v1',
    command=['python3','-B','campaign-code/theory440/moving/marked_inverse_checker_v1.py','--input','INPUT_JSON'],
    request_schema='Theory440MarkedInverseRequest-v1',domain='Retained smooth marked Hodge plane and its eight actual coordinate translates; bounded exact rational target coefficients',
    positive=pin(H/'requests/positive.json'),changed=pin(H/'requests/changed.json'),
    validation=pin(H/'service-validation-v1.json'),dependencies=pin(H/'service-dependencies-v1.json'),
    authority='Separately callable finite marked instance; independent mathematical and runtime review plus root admission required. No native composition.',
    native=False,automatic_promotions=0)
(H/'service-proposal-v1.json').write_text(json.dumps(proposal,indent=2)+'\n')
print(json.dumps(dict(status='PASS',valid=result['valid'],hostile=result['hostile'])))
