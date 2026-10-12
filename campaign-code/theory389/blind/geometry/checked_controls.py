"""Fresh literal controls selected only from the frozen admitted registry."""
import copy
import json
from pathlib import Path
from datetime import datetime, timezone
from freeze_and_probe import ROOT, OUT, CONFIG, save, pin, run

def prepare():
    cm=json.loads((ROOT/'campaign-code/theory388/review-geometry/service-positive-input-v1.json').read_text())
    cm['divisor_rows']=[[int(i==j) for i in range(25)] for j in [0,2]]
    cm['curve_rows']=[[int(i==j) for i in range(25)] for j in [1,3]]
    cases=[('cm11-fresh-integral','t388-cm11-integral-pairing',cm,0)]
    for label, coefficient in [('cm11-hostile-rational','1/2'),('cm11-hostile-bool',True)]:
        d=copy.deepcopy(cm);d['divisor_rows'][0][0]=coefficient
        cases.append((label,'t388-cm11-integral-pairing',d,2))
    d=copy.deepcopy(cm);d['native_composable']=True
    cases.append(('cm11-hostile-native-cast','t388-cm11-integral-pairing',d,2))
    t=json.loads((ROOT/'campaign-code/theory380/geometry/floer-positive-input-v1.json').read_text())
    t['hemisphere_areas']=['5/3'];t['levels']=['1/3']
    cases.append(('kahler-fresh-toric','toric-response-Floer',t,0))
    d=copy.deepcopy(t);d['levels']=[0.5]
    cases.append(('kahler-hostile-float','toric-response-Floer',d,2))
    d=copy.deepcopy(t);d['action']='diagonal-circle'
    cases.append(('kahler-hostile-carrier','toric-response-Floer',d,2))
    inputs=[]
    for label,sid,d,code in cases:
        save(label+'-input-v1.json',d)
        ref=pin(str((OUT/(label+'-input-v1.json')).relative_to(ROOT)))
        inputs.append(dict(label=label,service=sid,input=ref,expected_returncode=code))
    save('control-input-freeze-v1.json',dict(schema='Theory389BlindLiteralControls-v1',
        timestamp_utc=datetime.now(timezone.utc).isoformat(),automatic_promotions=0,
        parent_input_freeze=pin(str((OUT/'input-freeze-v1.json').relative_to(ROOT))),
        implementation=pin(str(Path(__file__).relative_to(ROOT))),cases=inputs,
        choices='Fresh changed literal examples and coefficient/native/carrier hostile controls; no new Theory389 frontier exposed.'))

def execute():
    p=json.loads((OUT/'control-input-freeze-v1.json').read_text())
    for x in p['cases']:
        assert pin(x['input']['path']) == x['input']
        r=run(x['label'],['python3','apoly/checked_source_service_qualified.py',
            '--config',CONFIG,'execute',x['service'],'--input',x['input']['path']])
        assert r['returncode']==x['expected_returncode'],x['label']
    for label,query in [('reviewed-hodge-words','Hodge algebraic cycle'),
                        ('reviewed-kahler-words','Kahler response quilt')]:
        run(label,['python3','apoly/reviewed_frontier_qualified.py','--config',CONFIG,
            'query',query,'--limit','2'])

if __name__=='__main__':
    import sys
    {'prepare':prepare,'execute':execute}[sys.argv[1]]()
