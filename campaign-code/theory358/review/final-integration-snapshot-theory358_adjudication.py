"""Reviewed literal receiver bindings, distinct from source-card suggestions."""
from pathlib import Path
from hashlib import sha256
import json
import re
ROOT=Path(__file__).resolve().parents[1]
MANIFEST='adjudication/theory358/manifest.json'

def records():
    p=ROOT/MANIFEST
    if not p.exists():return [],{}
    manifest=json.loads(p.read_text())
    if type(manifest.get('automatic_promotions')) is not int or manifest['automatic_promotions']!=0:
        raise ValueError('manual binding cannot promote automatically')
    refs=[manifest['records']]+manifest['pins']
    for ref in refs:
        path=(ROOT/ref['path']).resolve()
        if not path.is_relative_to(ROOT) or sha256(path.read_bytes()).hexdigest()!=ref['sha256']:
            raise ValueError('changed reviewed native binding evidence: '+ref['path'])
    rows=[json.loads(s) for s in (ROOT/manifest['records']['path']).read_text().splitlines()]
    if len(rows)!=manifest['record_count'] or len({r['id'] for r in rows})!=len(rows):
        raise ValueError('manual binding record count/identity changed')
    for r in rows:
        if r.get('adjudicated_by')!='root' or type(r.get('automatic_promotions')) is not int or r['automatic_promotions']!=0:
            raise ValueError('unreviewed native binding')
    return rows,manifest

def query(question,*,limit=4):
    if type(question) is not str or type(limit) is not int or not 1<=limit<=16:
        raise ValueError('literal question and bounded limit')
    rows,manifest=records()
    terms=set(re.findall(r'[a-z0-9]+',question.lower()))
    scored=[]
    for row in rows:
        text=' '.join((row['title'],row['receiver'],*row['tags']))
        words=set(re.findall(r'[a-z0-9]+',text.lower()))
        overlap=len(terms&words)
        if overlap:scored.append((overlap,row))
    scored.sort(key=lambda pair:(-pair[0],pair[1]['id']))
    return dict(schema='Theory358ManualReceiverBindings-v1',automatic_promotions=0,
                authority='root-adjudicated named literal constructors; source suggestions remain advisory',
                matches=[dict(r,lexical_overlap=n) for n,r in scored[:limit]],
                manifest=MANIFEST if manifest else None,registry_record_count=len(rows),
                query_executes_constructors=False,native_input_inferred_from_question=False,
                mathematical_no_path_claimed=False)
