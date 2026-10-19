"""Exercise actual supplied inputs and hostile service guards; no registry install."""
from pathlib import Path
from hashlib import sha256
import json
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
WRAPPER=HERE/'services/checked_services_v1.py'


def main():
    tests=[]
    for short,sid,positive,changed,hostile in [
        ('k3','t435-k3-family-identities-checked-v1',
         'k3/requests/a2.json','k3/requests/a_four_thirds.json','k3/requests/hostile_transcendental.json'),
        ('octic','t435-octic-CI-residue-checked-v1',
         'octic/ci-original-request-v1.json','octic/ci-changed-request-v1.json','octic/ci-wrong-factorization-request-v1.json')]:
        for label,name,expected in [('positive',positive,0),('changed',changed,0),('wrong-receiver-or-claim',hostile,2)]:
            path=ROOT/'campaign-code/theory435'/name
            result=subprocess.run([sys.executable,'-B',str(WRAPPER),sid,str(path)],cwd=ROOT,capture_output=True,timeout=260)
            value=json.loads(result.stdout)
            assert result.returncode==expected,(sid,label,result.stderr.decode(),value)
            out=HERE/'services'/f'{short}-{label}-output.json';out.write_bytes(result.stdout)
            tests.append(dict(service=sid,control=label,status=value['status'],returncode=result.returncode,
                request_sha256=sha256(path.read_bytes()).hexdigest(),output=str(out.relative_to(ROOT))))
        base=(ROOT/'campaign-code/theory435'/positive).read_bytes()
        decoded=json.loads(base)
        mutations={
            'duplicate':b'{"schema":"wrong",'+base.strip()[1:],
            'nonfinite':b'{"schema":NaN}',
            'extra-promotion':json.dumps(dict(decoded,automatic_promotions=1)).encode(),
        }
        if short=='k3':
            changed_value=dict(decoded,a=[True,1]);mutations['boolean']=json.dumps(changed_value).encode()
        else:
            for label,expression in [('call','abs(1)'),('attribute','a.real'),('large-power','x0^999'),
                                     ('unknown-name','zeta8*x0')]:
                changed_value=dict(decoded,f=[expression,*decoded['f'][1:]])
                mutations[label]=json.dumps(changed_value).encode()
        for label,raw in mutations.items():
            path=HERE/'services'/f'{short}-{label}-request.json';path.write_bytes(raw)
            result=subprocess.run([sys.executable,'-B',str(WRAPPER),sid,str(path)],cwd=ROOT,capture_output=True,timeout=260)
            value=json.loads(result.stdout)
            assert result.returncode==2 and value['status']=='guard-rejected',(sid,label,value)
            tests.append(dict(service=sid,control=label,status=value['status'],returncode=2,reason=value.get('reason')))
    report=dict(schema='Theory435ServiceWrapperValidation-v1',status='PASS',tests=tests,
        root_adjudicated=False, registry_installed=False, native_ports=0,automatic_promotions=0)
    (HERE/'service-validation-v1.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',tests=len(tests),registry_installed=False)))


if __name__=='__main__':main()
