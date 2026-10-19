"""Independent supplied-input runtime checks; no mathematical promotion."""
from pathlib import Path
from hashlib import sha256
import json
import subprocess

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
WRAPPER = ROOT / 'campaign-code/theory436/publication/services/checked_services_v1.py'

def pin(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())

def main():
    requests = HERE / 'requests-v1'
    outputs = HERE / 'outputs-v1'
    requests.mkdir(exist_ok=True)
    outputs.mkdir(exist_ok=True)
    k3 = dict(schema='Theory436K3QuotientRequest-v1', a='-7/3', mode='nonisogenous-discriminator',
              supplied_map=dict(y_scale='-1'), automatic_promotions=0)
    octic = json.loads((ROOT / 'campaign-code/theory436/octic/positive-request-v1.json').read_text())
    octic.update(class_part='full', phases=[[0,2,3,4,5,6],[0,7,6,5,4,3],[0,1,3,5,7,2]])
    curved = dict(schema='Theory436CentralOcticProjectorRequest-v1',
        receiver='Theory418-central-graph-minus-cones-on-signed-Fermat-octic',
        m=3, n=2, left_phase=7, include_volume_character=True)
    cases = [
        ('k3-new', 'k3-quotient-model', k3, True),
        ('octic-new', 'octic-phase-orbit', octic, True),
        ('curved-new', 'curved-central-projector', curved, True),
        ('k3-boolean-authority', 'k3-quotient-model', dict(k3,automatic_promotions=False), False),
        ('k3-negative-scale', 'k3-quotient-model', dict(k3,supplied_map=dict(x_scale='-1')), False),
        ('k3-missing-mode', 'k3-quotient-model', {k:v for k,v in k3.items() if k!='mode'}, False),
        ('k3-unknown-map-key', 'k3-quotient-model', dict(k3,supplied_map=dict(promote=0)), False),
        ('octic-repeated-phase', 'octic-phase-orbit', dict(octic,phases=[octic['phases'][0]]*2), False),
        ('octic-noncanonical-phase', 'octic-phase-orbit', dict(octic,phases=[[1,2,3,4,5,6]]), False),
        ('octic-overlength-phase', 'octic-phase-orbit', dict(octic,phases=[[0,2,3,4,5,6,7]]), False),
        ('curved-zero-norm', 'curved-central-projector', dict(curved,m=0,n=0), False),
        ('curved-bool-volume', 'curved-central-projector', dict(curved,include_volume_character=1), False),
        ('curved-large-norm', 'curved-central-projector', dict(curved,n=17), False),
        ('curved-authority-field', 'curved-central-projector', dict(curved,automatic_promotions=0), False),
        ('duplicate-nested-key', 'k3-quotient-model', json.dumps(k3).replace('"y_scale": "-1"', '"y_scale":"1","y_scale":"-1"'), False),
        ('nonfinite-number', 'curved-central-projector', json.dumps(curved).replace('"m": 3','"m": NaN'), False),
        ('null-root', 'curved-central-projector', 'null', False),
    ]
    rows = []
    for name, suffix, request, accepted in cases:
        path = requests / (name+'.json')
        raw = request if isinstance(request,str) else json.dumps(request,sort_keys=True)
        path.write_text(raw+'\n')
        service = 't436-'+suffix+'-checked-v1'
        proc = subprocess.run(['python3','-B',str(WRAPPER),service,str(path)],cwd=ROOT,
            capture_output=True,text=True,timeout=260)
        result = json.loads(proc.stdout)
        assert proc.returncode == (0 if accepted else 2), (name,proc.returncode,result,proc.stderr)
        assert result['status'] == ('checked' if accepted else 'guard-rejected'),(name,result)
        assert type(result['automatic_promotions']) is int and result['automatic_promotions']==0
        if accepted:
            assert result['native_composable'] is False and result['native_source_port'] is False
            assert result['atlas_mutations']==0 and result['child_output']['accepted'] is True
        out = outputs/(name+'.json')
        out.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
        rows.append(dict(name=name,service=service,expected_accepted=accepted,
            returncode=proc.returncode,request=pin(path),response=pin(out)))
    curved_out=json.loads((outputs/'curved-new.json').read_text())['child_output']
    assert curved_out['CM_degree']==17 and curved_out['eXi_square']==34816
    assert curved_out['actual_moving_k1_branch'] is False
    k3_out=json.loads((outputs/'k3-new.json').read_text())['child_output']
    assert k3_out['rational_nonintegral_j_certificate'] is True
    out=dict(schema='Theory436IndependentWrapperReview-v1',status='PASS',
        implementation=pin(WRAPPER), reviewer_script=pin(Path(__file__)),
        changed_valid_inputs=3, hostile_rejections=len(cases)-3, cases=rows,
        geometric_mathematics_reviewed=False,public_configuration_review_pending=True,
        automatic_promotions=0)
    (HERE/'wrapper-review-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status='PASS',cases=len(rows),changed_valid=3)))

if __name__=='__main__': main()
