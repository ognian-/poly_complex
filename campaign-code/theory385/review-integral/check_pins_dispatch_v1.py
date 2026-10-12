"""Independent immutable pin audit and small actual-public-dispatcher audit."""
from pathlib import Path
from hashlib import sha256
import json, gzip, subprocess, time

ROOT = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
P = ROOT / 'campaign-code/theory385/integral-history'

def read(p):
    b = Path(p).read_bytes()
    return json.loads(gzip.decompress(b) if str(p).endswith('.gz') else b)

def pin(p):
    p = Path(p); b = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p), bytes=len(b), sha256=sha256(b).hexdigest())

audit = []
for group, rows in [('primary', read(P/'primary-seal-v1.json')['files']),
                    ('dependencies', read(P/'transitive-dependencies-v1.json')['pins'])]:
    for row in rows:
        path = Path(row['path']); path = path if path.is_absolute() else ROOT/path
        got = pin(path)
        assert all(got[k] == row[k] for k in ('bytes','sha256')), (group, row['path'])
        audit.append(dict(group=group, **got))
(D/'pin-audit-v1.json').write_text(json.dumps(dict(status='checked', entries=audit, primary_seal=pin(P/'primary-seal-v1.json'), automatic_promotions=0), indent=2))

cases = {
    'local': dict(schema='X3LocalInput-v1', power=3, character=[-1,-1,1,1]),
    'law': dict(schema='InitializedPrismInput-v1', probability=[3,7], steps=5, frontier=3),
    'jets': dict(schema='MixedJetsInput-v1', initial=1, scale=11),
    'exterior': dict(schema='NonunimodularExteriorInput-v1', a=3,b=8,c=5,q=3),
    'transpose': dict(schema='TransposeFramingInput-v1', modulus=35,ray=-4),
    'sevenary': dict(schema='SevenaryInput-v1', power=2,axes=[1,3]),
}
receipts=[]
for service, request in cases.items():
    for kind, z in [('changed',request), ('hostile-string', dict(request, schema=5))]:
        f=D/f'dispatch-{service}-{kind}-input-v1.json'; f.write_text(json.dumps(z))
        cmd=['python',str(P/'services_v1.py'),'--service',service,'--input',str(f)]
        start=time.monotonic(); r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=195)
        out=json.loads(r.stdout); expected='checked' if kind=='changed' else 'guard-rejected'
        assert out['status']==expected, (service,kind,r.returncode,r.stderr,out)
        assert r.returncode==(0 if kind=='changed' else 2)
        g=D/f'dispatch-{service}-{kind}-output-v1.json';g.write_text(json.dumps(out,indent=2))
        receipts.append(dict(service=service,kind=kind,input=pin(f),output=pin(g),returncode=r.returncode,status=out['status'],elapsed_seconds=round(time.monotonic()-start,3)))
        print(service,kind,out['status'],flush=True)
(D/'public-dispatch-review-v1.json').write_text(json.dumps(dict(status='checked',actual_public_dispatcher=True,checks=len(receipts),receipts=receipts,native_composable=False,automatic_promotions=0),indent=2))
