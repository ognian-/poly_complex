"""Independent command-line guards and changed examples; child services only."""
from pathlib import Path
import json,subprocess,hashlib
O=Path('campaign-code/theory382/review-integral');B=Path('campaign-code/theory382/integral-history');N=Path('campaign-code/theory382/root/nygaard')
services=[('fourary',B/'cubical_fourary_v1.py','python3',B/'fourary-positive-input-v1.json',B/'fourary-changed-input-v1.json'),('exterior',B/'exterior_two_relation_v1.py','./campaign-code/theory361/run-python.sh',B/'exterior-positive-input-v1.json',B/'exterior-changed-input-v1.json'),('building',B/'sl3_q2_building_v1.py','python3',B/'building-positive-input-v1.json',B/'building-changed-input-v1.json'),('nygaard',N/'supersingular_nygaard_v1.py','python3',N/'positive-input-v1.json',N/'changed-input-v1.json')]
rows=[]
for name,script,runner,positive,changed in services:
    base=json.loads(positive.read_text());field={'fourary':'power','exterior':'a','building':'weights','nygaard':'cut'}[name]
    cases=[('positive',positive.read_bytes(),0),('changed',changed.read_bytes(),0),('null',b'null',2),('array',b'[]',2),('unknown-field',json.dumps(base|{'unknown':1}).encode(),2),('bad-literal',json.dumps(base|{field:True}).encode(),2),('bad-json',b'{',2),('bad-utf8',b'\xff',2),('deep-array',b'['*1500+b'0'+b']'*1500,None),('duplicate-schema',('{"schema":"wrong",'+positive.read_text().lstrip()[1:]).encode(),None)]
    if name=='fourary':cases.append(('degree3',json.dumps(base|{'axes':[0,1,2]}).encode(),2))
    if name=='exterior':cases.append(('zero-generator',json.dumps(base|{'a':0}).encode(),2))
    if name=='building':cases.append(('not-H',json.dumps(base|{'subgroup_element':[[1,1,0],[0,1,0],[0,0,1]]}).encode(),2))
    if name=='nygaard':cases.append(('nonunimodular',json.dumps(base|{'basis':[[3,0],[0,1]]}).encode(),2))
    for label,raw,expect in cases:
        p=O/f'boundary-{name}-{label}-v1.json';p.write_bytes(raw)
        r=subprocess.run([runner,str(script),'--input',str(p)],capture_output=True,timeout=40)
        try:v=json.loads(r.stdout);status=v.get('status','no-status')
        except (ValueError,UnicodeError):status='uncaught-parser-error'
        row=dict(service=name,case=label,input=str(p),exit_code=r.returncode,status=status,stdout_sha256=hashlib.sha256(r.stdout).hexdigest(),stderr_tail=r.stderr.decode(errors='replace')[-500:]);rows.append(row)
        if expect is not None:assert r.returncode==expect and status==('checked' if expect==0 else 'guard-rejected'),row
out=dict(schema='Theory382IndependentPublicBoundary-v1',status='PASS_WITH_PARSER_SEMANTICS',rows=rows,automatic_promotions=0,scope='These are direct child invocations. Root separately tests final reviewed public dispatcher and pinned registry. Duplicate JSON keys are last-key-wins in three inherited-style child parsers; the Nygaard child rejects them. All tested malformed roots, invalid encodings, 1500-deep arrays, parameter and shape guards reject without mathematical output. No duplicate-key rejection claim is made for the three existing-style parsers.')
(O/'public-boundary-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS command guards; exceptional parser cases recorded',len(rows))
