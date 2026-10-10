"""Read literal action sources without mutating source mirrors or authority."""
from pathlib import Path
from collections import defaultdict
import json,gzip,hashlib,tarfile,datetime

O=Path(__file__).resolve().parent;R=O.parents[2]
I=R/'campaign-code/theory373/integral-history'
def can(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
def load(p):
    p=Path(p);b=p.read_bytes();return json.loads(gzip.decompress(b) if p.name.endswith('.gz') else b)
def pin(p):
    p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)) if p.is_relative_to(R) else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def walk(x):
    if isinstance(x,dict):
        yield x
        for v in x.values():yield from walk(v)
    elif isinstance(x,list):
        for v in x:yield from walk(v)
cache={};failures=[]
def dereference(ref):
    if 'manifest' not in ref or 'json_pointer' not in ref:return None
    manifest=ref['manifest'];p=R/manifest['path']
    if not p.exists():failures.append(dict(ref=ref,error='absent manifest'));return None
    b=p.read_bytes()
    if len(b)!=manifest['bytes'] or hashlib.sha256(b).hexdigest()!=manifest['sha256']:
        failures.append(dict(ref=ref,error='manifest digest drift'));return None
    if str(p) not in cache:cache[str(p)]=load(p)
    x=cache[str(p)]
    for key in ref['json_pointer'].strip('/').split('/'):
        key=key.replace('~1','/').replace('~0','~')
        x=x[int(key)] if isinstance(x,list) else x[key]
    if ref.get('canonical_sha256') and hashlib.sha256(can(x)).hexdigest()!=ref['canonical_sha256']:
        failures.append(dict(ref=ref,error='canonical pointer digest drift'))
    return x
A=load(I/'operative-inventory-v1.json.gz')
before=dict(schema='Theory373IntegralCorrectiveLiteralFreeze-v1',
            utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
            requested_roles='literal exact-source reader; skeptical receiver tester',
            question='For all22 literal source actions, test the actual printed premise and exact missing native operand. Separately test char2 scalar square and Heisenberg lost-order witness.',
            inventory=pin(I/'operative-inventory-v1.json.gz'),
            inherited_seal=pin(I/'advisory-seal-v1.json'),
            grouping='only identical current mathematical questions and full original/current guard tuples; no parent/keyword classification',
            automatic_promotions=0)
(O/'corrective-question-freeze-v1.json').write_text(json.dumps(before,sort_keys=True,indent=2)+'\n')
actions=[];anchors={}
for ordinal,a in enumerate(A['source_actions']):
    literal=a['literal_action']['full_root_retained_source_action']['action']
    expanded=[literal];seen=set()
    for node in list(walk(literal)):
        if 'manifest' in node and 'json_pointer' in node:
            digest=hashlib.sha256(can(node)).hexdigest()
            if digest in seen:continue
            seen.add(digest)
            value=dereference(node)
            if value is not None:expanded.append(value)
    requested=[];mechanisms=[]
    for value in expanded:
        for node in walk(value):
            if node.get('mechanism_id'):mechanisms.append(node)
            for key in ('anchors','source_anchors'):
                for anchor in node.get(key,[]):
                    if not isinstance(anchor,dict) or not anchor.get('path'):continue
                    if not str(anchor['path']).startswith('../poly-assist/'):continue
                    ident=(anchor['path'],anchor.get('archive_member'),anchor.get('start_line'),anchor.get('end_line'),anchor.get('sha256'))
                    if ident not in anchors:
                        p=R/anchor['path']
                        if not p.exists():failures.append(dict(anchor=anchor,error='source absent'));continue
                        b=p.read_bytes();physical=pin(p)
                        if anchor.get('archive_member'):
                            with tarfile.open(p) as t:b=t.extractfile(anchor['archive_member']).read()
                        digest=hashlib.sha256(b).hexdigest()
                        if anchor.get('sha256') and digest!=anchor['sha256']:
                            failures.append(dict(anchor=anchor,error='source digest drift',actual=digest));continue
                        lines=b.decode(errors='replace').splitlines();lo=anchor.get('start_line',1);hi=anchor.get('end_line',len(lines))
                        text='\n'.join(lines[lo-1:hi])
                        anchor_id=hashlib.sha256(can(ident)).hexdigest()
                        anchors[ident]=dict(anchor_id=anchor_id,literal_anchor=anchor,
                            physical_source=physical,source_bytes_sha256=digest,
                            delivered_line_range=[lo,min(hi,len(lines))],text=text)
                    requested.append(anchors[ident]['anchor_id'])
    unique={m['mechanism_id']:m for m in mechanisms}
    actions.append(dict(global_action_ordinal=ordinal,commitment_id=a['commitment_id'],
        full_literal_action=a,literal_source_action=literal,
        resolved_mechanism_records=list(unique.values()),
        source_anchor_ids=sorted(set(requested)),automatic_promotions=0))
packet=dict(schema='Theory373CorrectiveLiteralSourceReads-v1',actions=actions,
            anchors=list(anchors.values()),failures=failures,mirror_mutations=0,
            authority='exact primary-source bytes and printed premises read; imported source correctness remains qualified',
            automatic_promotions=0)
b=can(packet)+b'\n';(O/'corrective-literal-source-reads-v1.json.gz').write_bytes(gzip.compress(b,mtime=0))
for a in actions:
    print('ACTION',a['global_action_ordinal'],a['commitment_id'],'anchors',len(a['source_anchor_ids']))
    for m in a['resolved_mechanism_records']:
        print(json.dumps({k:m.get(k) for k in ('mechanism_id','source_claim','operation','guards','reading_limitations')},ensure_ascii=False))
print('anchors',len(anchors),'failures',json.dumps(failures))
