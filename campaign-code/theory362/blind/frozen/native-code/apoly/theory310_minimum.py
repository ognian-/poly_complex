"""A twelve-class proof-backed native receiver, not a general minimum oracle."""
import json
from hashlib import sha256
from theory257_adjudication import ROOT,file_sha

def certificate(value):
    if type(value) is not dict or set(value)!={'coefficient','receiver','parity_hex'}:
        raise ValueError('exact minimum-six receiver fields required')
    if value['coefficient']!='Z' or value['receiver']!='actual-octic-nonframe-minimum-six':
        raise ValueError('wrong native coefficient or receiver')
    if type(value['parity_hex']) is not str:
        raise ValueError('literal registered full parity address required')
    raw=(ROOT/'theory310-residual.json').read_bytes()
    if sha256(raw).hexdigest()!='4aadb85ff0d18b7aac63cf232d7d0117f69d1fd5a10240775ad05c70c8305c80':
        raise ValueError('changed native residual packet')
    packet=json.loads(raw)
    for p in [packet['producer']]+packet['inputs']:
        if file_sha(ROOT/p['path'])!=p['sha256']:raise ValueError('stale native residual dependency')
    data=packet['minimum_six'];e=data['exact_enumeration']
    if not e['complete'] or not e['negative_answer_certified'] or e['vectors_twice']:
        raise ValueError('complete lower-norm exclusion required')
    matches=[row for row in data['orbit'] if row['full_parity_hex']==value['parity_hex']]
    if len(matches)!=1:raise ValueError('address outside the certified orbit; no minimum claim')
    return {'status':'constructed','receiver':value['receiver'],'coefficient':'Z',**matches[0],
            'proof':'theory310-residual.md','scope':'only this native nonframe twelve-class orbit',
            'automatic_promotions':0}
