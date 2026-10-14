"""Seal the fresh actual-current review without installing the root role."""
from check_public_v1 import *

active()
review=read(D/'review-advisory-v1.json')
need(review['status']=='PASS'and review['automatic_promotions']==0,'Public review incomplete')
refs={}
def walk(value):
    if type(value)is dict:
        if {'path','bytes','sha256'}<=value.keys():
            ref={k:value[k]for k in ('path','bytes','sha256')};refs[(ref['path'],ref['sha256'],ref['bytes'])]=ref
        for x in value.values():walk(x)
    elif type(value)is list:
        for x in value:walk(x)
for name in ('review-advisory-v1.json','interface-check-v1.json','prepared-suite-v1.json','start-v1.json'):
    walk(read(D/name))
for ref in refs.values():need(pin(ref['path'])==ref,'Changed public evidence '+ref['path'])
files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and p.name!='seal-v1.json'and '__pycache__'not in p.parts]
seal=save('seal-v1.json',dict(schema='Theory403PostpublicationRuntimeSeal-v1',status='SEALED-PASS-ADVISORY',automatic_promotions=0,root_adoption_required=True,root_role_installed=False,review=pin(D/'review-advisory-v1.json'),interface_check=pin(D/'interface-check-v1.json'),files=files,files_count=len(files),total_bytes=sum(x['bytes']for x in files),exact_references_verified=len(refs),public_configuration=pin(CFG),public_manual=pin(MANUAL),alias_bytes_equal_published_snapshots=True))
print(json.dumps(dict(status='SEALED-PASS-ADVISORY',seal=seal,review=pin(D/'review-advisory-v1.json'),file_count=len(files)),sort_keys=True))
