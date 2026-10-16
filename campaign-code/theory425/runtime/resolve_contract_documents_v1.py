"""Read-only restoration of exact producer documents referenced by a registry.

The published written atlas and historical experiment documents are distinct
stores. A contract pointing into the latter must not silently disappear.
Resolution does not alter a contract, promote its authority, or execute it.
"""
from pathlib import Path
import gzip,hashlib,json
ROOT=Path(__file__).resolve().parents[3]

def resolve(reference,root=ROOT):
    if type(reference)is not dict or set(reference)!={'id','record'}:raise ValueError('Exact contract document reference required')
    rec=reference['record'];manifest=rec['manifest'];p=root/manifest['path'];raw=p.read_bytes()
    if len(raw)!=manifest['bytes'] or hashlib.sha256(raw).hexdigest()!=manifest['sha256']:raise ValueError('Referenced document digest differs')
    obj=json.loads(gzip.decompress(raw)if p.suffix=='.gz'else raw)
    pointer=rec['json_pointer']
    if not isinstance(pointer,str) or not pointer.startswith('/'):raise ValueError('Absolute JSON pointer required')
    try:
        for part in pointer[1:].split('/'):
            part=part.replace('~1','/').replace('~0','~')
            if type(obj)is list:
                if not part.isdigit()or str(int(part))!=part:raise ValueError('Canonical nonnegative array index required')
                obj=obj[int(part)]
            else:obj=obj[part]
    except (IndexError,KeyError,TypeError)as e:raise ValueError('Referenced document pointer missing')from e
    if type(obj)is not dict or obj.get('id')!=reference['id']:raise ValueError('Referenced producer id differs')
    return obj

def restore(documents,registry):
    docs=list(documents);seen={x['id']for x in docs};added=[]
    for card in registry:
        for ref in card['record_refs']:
            if ref['id']in seen:continue
            doc=resolve(ref);docs.append(doc);seen.add(ref['id']);added.append(dict(contract_id=card['id'],reference=ref))
    return docs,added
