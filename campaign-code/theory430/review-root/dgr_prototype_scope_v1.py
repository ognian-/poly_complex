"""Independent changed-input scope check of the unregistered root prototype."""
from pathlib import Path
import json, subprocess, hashlib
D = Path(__file__).resolve().parent
repo = D.parents[2]
source = D / 'dgr_sections_review_v1.py'
body = source.read_bytes()
exec(compile(body.decode().split('rows=[]')[0], str(source), 'exec'))
request = dict(schema='Theory430DGRSectionRequest-v1', receiver='DGR-a0-repaired-2L',
               h=-1, g=3, flow='G', pairs=[[0,1],[4,20],[22,23]])
request_path = D / 'dgr-prototype-changed-request-v1.json'
request_path.write_text(json.dumps(request, indent=2)+'\n')
program = repo / 'campaign-code/theory430/root/dgr_section_constructor_v1.py'
completed = subprocess.run(['bash',str(repo/'campaign-code/theory361/run-python.sh'),
                            str(program),str(request_path)],capture_output=True,text=True)
(D/'dgr-prototype-changed-stdout-v1.json').write_text(completed.stdout)
(D/'dgr-prototype-changed-stderr-v1.log').write_text(completed.stderr)
assert completed.returncode == 0
answer=json.loads(completed.stdout)
assert answer['status']=='constructed' and answer['section_rank']==24 and answer['quadratic_rank']==96
sections=prods+[P,psi,W04]
assert [R(v) for v in answer['sections']]==sections
I=R.ideal(H+1,G-3)
checks=[]
for record in answer['answers']:
    i,j=record['pair']
    wronskian=poisson(G,sections[i])*sections[j]-poisson(G,sections[j])*sections[i]
    reconstructed=sum(QQ(t['coefficient'])*sections[t['product'][0]]*sections[t['product'][1]] for t in record['terms'])
    remainder=I.reduce(reconstructed-wronskian)
    assert remainder==0
    checks.append(dict(pair=[i,j],coefficient_terms=len(record['terms']),independent_remainder=str(remainder)))
def pin(path):
    data=path.read_bytes()
    return dict(path=str(path.relative_to(repo)),bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
out=dict(schema='Theory430DGRPrototypeIndependentScope-v1',status='PASS',
    request=request,checks=checks,program_pin=pin(program),source_pin=pin(source),
    independent_reconstruction='Own primary-source polynomial transcription and opposite variable/monomial order; exact quotient checks of three fresh G-flow witnesses at (h,g)=(-1,3).',
    scope=['Prototype is callable but not atlas-registered and adds zero to the 18 registered service count.',
           'Source Laurent membership and smoothness criterion remain external geometric hypotheses; quotient identities are independently checked.',
           'No original marking, all-parameter success, saturated-ideal production or native composition claim.'],
    automatic_promotions=0)
(D/'dgr-prototype-independent-scope-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS three independent G-flow witnesses on fresh fiber (-1,3)',flush=True)
