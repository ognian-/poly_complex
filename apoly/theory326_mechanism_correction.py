"""Append-only repair of stale contract identifiers; mathematics is unchanged."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT, install, json_data, file_sha

def pin(path):
    return {'path':path,'sha256':file_sha(ROOT/path)}

def build():
    original='theory326-mechanism-contracts.json'
    corrected='theory326-mechanism-contracts-v2.json'
    old=json.loads((ROOT/original).read_text())
    new=deepcopy(old)
    changes=[]
    for row in new['contracts']:
        assert row['id'].startswith('T325-mechanism-')
        previous=row['id']
        row['id']='T326-mechanism-'+previous.removeprefix('T325-mechanism-')
        changes.append({'old':previous,'new':row['id']})
    assert len(changes)==22
    install(corrected,json_data(new))
    install('theory326-mechanism-correction.json',json_data({
        'schema':'Theory326MechanismIdentifierCorrection-v1',
        'previous':pin(original),'current':pin(corrected),'changes':changes,
        'scope':'Only stale Theory325 contract ID prefix corrected; declarations, proofs, guards, sources and native runtime unchanged.',
        'discovery':'Independent publication review before closure',
        'automatic_promotions':0}))
    print('PASS append-only mechanism ID correction',len(changes))

if __name__=='__main__':build()
