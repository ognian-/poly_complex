"""Read-only mock-boundary review; no native math execution or atlas mutation."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys
from unittest.mock import patch

ROOT=Path('/home/ogi-agent/github/poly_complex')
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT/'apoly'))
import theory356_services as service
import theory356_computation as computation
import theory356_geometry as geometry


def pin(path):
    data=(ROOT/path).read_bytes()
    return dict(path=path,sha256=sha256(data).hexdigest(),bytes=len(data))


def audit():
    controls=[]
    for family, module in [('geometry',geometry),('computation',computation)]:
        packet=module.fixture()
        base=dict(accepted=True,automatic_promotions=0,
                  analysis=dict(result=dict(output_sort=module.OUTPUT_SORT,automatic_promotions=0)))
        caller=getattr(service,family)
        for location in ['envelope','result']:
            for value in [True,False,1,-1,'0',None,'ABSENT']:
                fake=deepcopy(base)
                target=fake if location=='envelope' else fake['analysis']['result']
                if value=='ABSENT':target.pop('automatic_promotions')
                else:target['automatic_promotions']=value
                with patch.object(service,'verify') as verifier,patch.object(service,'invoke',return_value=fake):
                    try:caller(packet)
                    except ValueError as error:
                        controls.append(dict(family=family,location=location,value=value,
                                             rejected=True,error=str(error),mock_verification_calls=verifier.call_count))
                    else:raise AssertionError(f'accepted {family}/{location}/{value!r}')
        for label, fake in [
            ('wrong-output-sort',dict(accepted=True,automatic_promotions=0,
                 analysis=dict(result=dict(output_sort='SourceMetadata',automatic_promotions=0)))),
            ('empty-analysis',dict(accepted=True,automatic_promotions=0,analysis={})),
            ('missing-analysis',dict(accepted=True,automatic_promotions=0)),
            ('rejected-envelope',dict(accepted=False,automatic_promotions=0,
                 analysis=dict(result=dict(output_sort=module.OUTPUT_SORT,automatic_promotions=0)))),
            ('nonliteral-envelope',None),
            ('nonliteral-result',dict(accepted=True,automatic_promotions=0,analysis=dict(result=[])))] :
            with patch.object(service,'verify') as verifier,patch.object(service,'invoke',return_value=fake):
                try:caller(packet)
                except ValueError as error:
                    controls.append(dict(family=family,control=label,rejected=True,error=str(error),
                                         mock_verification_calls=verifier.call_count))
                else:raise AssertionError('accepted '+family+'/'+label)
        with patch.object(service,'verify') as verifier,patch.object(service,'invoke',return_value=deepcopy(base)):
            result=caller(packet)
            assert result==base and verifier.call_count==2
            controls.append(dict(family=family,control='correct-literal-zero-envelope-and-result',
                                 accepted=True,mock_verification_calls=verifier.call_count))
    # Actual pre-activation boundary, no mock and no mathematical receiver.
    preactivation=None
    if service.DEPENDENCY_SHA=='PENDING':
        try:service.verify()
        except ValueError as error:
            assert str(error)=='unreviewed dependency boundary'
            preactivation=dict(rejected=True,error=str(error))
        else:raise AssertionError('PENDING activation accepted')
    return dict(schema='Theory356RuntimeMockBoundaryReview-v1',status='PASS',automatic_promotions=0,
                full_service_execution=False,native_receiver_replayed=False,atlas_mutated=False,
                mathematical_proofs_replayed=False,controls=controls,
                actual_preactivation_guard=preactivation,
                pins=[pin(p) for p in ['apoly/theory356_services.py','apoly/theory356_interfaces.py',
                                      'apoly/theory356_computation.py','apoly/theory356_geometry.py']],
                mock_scope='Only wrapper acceptance checks are executed; invoke and verify are mocked for envelope/result attacks.')

if __name__=='__main__':
    receipt=audit()
    target=Path('/tmp/theory356-runtime-review/boundary-checks.json')
    target.write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'status':receipt['status'],'controls':len(receipt['controls']),
                      'actual_preactivation_guard':receipt['actual_preactivation_guard']}))
