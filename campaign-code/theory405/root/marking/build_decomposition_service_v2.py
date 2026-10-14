from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
import json
import subprocess

D = Path(__file__).parent


def pin(p):
    raw = Path(p).read_bytes()
    return dict(path=str(p), bytes=len(raw), sha256=sha256(raw).hexdigest())


def freeze(p, value):
    assert not p.exists()
    p.write_text(json.dumps(value,sort_keys=True,indent=2)+'\n')


data = json.loads((D/'decomposition-data-v2.json').read_bytes())
template = dict(schema='Theory405OriginalPhamDecompositionRequest-v1',
                receiver='Theory396-ordered-integral-complement-K-positive-Pham', coefficients=[0]*16)
kernel = [int(v) for v in data['algebraic_basis'][0]]
changed = [int(a)+2*int(b) for a,b in zip(data['algebraic_basis'][1],data['algebraic_basis'][2])]
nonzero = [1]+[0]*15
trans = [int(v) for v in data['transcendental_basis'][0]]
cases = [
    ('positive',dict(template,coefficients=kernel),'ALGEBRAIC-KERNEL'),
    ('changed',dict(template,coefficients=changed),'ALGEBRAIC-KERNEL'),
    ('nonzero',dict(template,coefficients=nonzero),'NONZERO-TRANSCENDENTAL-PART'),
    ('mixed',dict(template,coefficients=[a+b for a,b in zip(nonzero,kernel)]),'NONZERO-TRANSCENDENTAL-PART'),
    ('transcendental',dict(template,coefficients=trans),'NONZERO-TRANSCENDENTAL-PART'),
    ('zero',dict(template),'ZERO-INPUT'),
    ('hostile',dict(template,receiver='arbitrary-isometric-E8'),'rejected'),
    ('bool',dict(template,coefficients=[True]+[0]*15),'rejected'),
    ('float',dict(template,coefficients=[1.0]+[0]*15),'rejected'),
    ('length',dict(template,coefficients=[0]*15),'rejected'),
    ('overflow',dict(template,coefficients=[1000001]+[0]*15),'rejected'),
    ('unknown',dict(template,claim='full-Hodge-conjecture'),'rejected'),
]
rows=[]
responses={}
for name,request,status in cases:
    inp=D/f'decomposition-{name}-input-v2.json'
    freeze(inp,request)
    proc=subprocess.run(['python3','-B',str(D/'decomposition_service_v2.py'),'--input',str(inp)],capture_output=True,text=True)
    response=json.loads(proc.stdout)
    assert response['status']==status
    assert proc.returncode==(2 if status=='rejected' else 0)
    if status!='rejected':
        a=list(map(F,response['algebraic_part_original16']))
        t=list(map(F,response['transcendental_part_original16']))
        assert [x+y for x,y in zip(a,t)]==request['coefficients']
        assert not response['polynomial_ideals_returned']
    output=D/f'decomposition-{name}-output-v2.json'
    freeze(output,response)
    responses[name]=response
    rows.append(dict(case=name,input=pin(inp),output=pin(output),exit_code=proc.returncode,expected=status,status='PASS'))
assert responses['mixed']['transcendental_part_original16']==responses['nonzero']['transcendental_part_original16']
assert all(F(v)==0 for v in responses['transcendental']['algebraic_part_original16'])
dup=D/'decomposition-duplicate-input-v2.json'
dup.write_text('{"schema":"bad","schema":"again"}\n')
proc=subprocess.run(['python3','-B',str(D/'decomposition_service_v2.py'),'--input',str(dup)],capture_output=True,text=True)
assert proc.returncode==2 and json.loads(proc.stdout)['reason']=='duplicate JSON key'
output=D/'decomposition-duplicate-output-v2.json'
freeze(output,json.loads(proc.stdout))
rows.append(dict(case='duplicate',input=pin(dup),output=pin(output),exit_code=2,status='PASS'))
validation=D/'decomposition-service-validation-v2.json'
freeze(validation,dict(schema='Theory405OriginalDecompositionServiceValidation-v1',automatic_promotions=0,status='PASS',cases=rows,case_count=len(rows),geometric_proof_independently_reviewed=True, independent_review=pin(Path('campaign-code/theory405/review-analytic/correspondence-reconstruction-v1.json'))))
candidate=dict(schema='Theory405RootMarkingServiceCandidate-v1',automatic_promotions=0,
    service_id='t405-original-pham-decomposition',name='Exact original Pham algebraic kernel and transcendental decomposition',
    entrypoint=pin(D/'decomposition_service_v2.py'),dependencies=[pin(D/'decomposition-data-v2.json')],
    request_schema='Theory405OriginalPhamDecompositionRequest-v1',response_schema='Theory405OriginalPhamDecompositionResponse-v2',
    receiver=template['receiver'],
    mathematical_binding='Bounded integer16-vector in actual originalK maps to exact rational algebraic/transcendental components and12/4basis coordinates; kernel membership is equivalent to a divisor Hodge class on this fixed rho18 K3 and the same C-kernel. Also returns the actual integral C-image in the explicit elliptic Betti basis.',
    positive=pin(D/'decomposition-positive-input-v2.json'),changed=pin(D/'decomposition-changed-input-v2.json'),hostile=pin(D/'decomposition-hostile-input-v2.json'),
    tests=pin(validation),proof=pin(D/'correspondence-derivations-v1.md'), previous_proof=pin(D/'derivations-v1.md'),
    guards=['Fixed actual original positivePham marking; exact16boundedintegers, absolutevalue≤1000000.',
            'Full primitivekernel12 andT4 inK; rationalprojectordenominator4 retained.',
            'Actualsymmetry and independently existingintegralaction justify certifiedintegerisolation; not numericalzero-to-Hodge promotion.',
            'No ordered divisor-equation matrix, polynomial ideals, full compact gluing or family marking returned; actual C elliptic Betti4x16 is supplied in the explicit target cycle marking.',
            'Computational exact and intervalreceipts plus writtengeometricproof; no newLean or nativeconstructor.'],native_composable=False)
freeze(D/'service-candidate-v2.json',candidate)
assert responses['nonzero']['correspondence_image_elliptic_Betti']==['1','-4','-1','-2']
assert responses['mixed']['correspondence_image_elliptic_Betti']==responses['nonzero']['correspondence_image_elliptic_Betti']
print(json.dumps(dict(status='PASS',cases=len(rows),service_id=candidate['service_id'])))
