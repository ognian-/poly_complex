"""Resource-qualified followup; original failed invocation remains append-only."""
import json
from datetime import datetime, timezone
from pathlib import Path
from freeze_and_probe import ROOT,OUT,CONFIG,pin,save,run

p=json.loads((OUT/'control-input-freeze-v1.json').read_text())
save('single-thread-environment-freeze-v1.json',dict(
    schema='Theory389BlindGeometryEnvironmentRefinement-v1',
    timestamp_utc=datetime.now(timezone.utc).isoformat(),automatic_promotions=0,
    reason='Initial CM11 positive control encountered OpenBLAS memory allocation failure; no mathematical conclusion.',
    changed_environment=dict(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1'),
    same_address_space_cap_bytes=1610612736,
    same_wall_cap_seconds=45,
    input_freeze=pin(str((OUT/'control-input-freeze-v1.json').relative_to(ROOT))),
    runner=pin(str((OUT/'freeze_and_probe.py').relative_to(ROOT))),
    implementation=pin(str(Path(__file__).relative_to(ROOT)))))
for x in p['cases']:
    assert pin(x['input']['path'])==x['input']
    r=run(x['label']+'-singlethread',['env','OPENBLAS_NUM_THREADS=1','OMP_NUM_THREADS=1',
        'python3','apoly/checked_source_service_qualified.py','--config',CONFIG,
        'execute',x['service'],'--input',x['input']['path']])
    assert r['returncode']==x['expected_returncode'],(x['label'],r['returncode'])
for label,query in [('reviewed-hodge-words','Hodge algebraic cycle'),
                    ('reviewed-kahler-words','Kahler response quilt')]:
    run(label,['python3','apoly/reviewed_frontier_qualified.py','--config',CONFIG,
        'query',query,'--limit','2'])
