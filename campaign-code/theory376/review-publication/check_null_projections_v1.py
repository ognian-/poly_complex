"""Locate literal null guard/test projections without mistaking them for no debt."""
import json
from audit_support_v1 import *

inventory = read(PREFIX+'continuity-prep/generated/operative-inventory-v1.json')
contexts = read(inventory['context_occurrences']['path'])['contexts']
found=[]
def descend(value, path=''):
    if isinstance(value,dict):
        for k,v in value.items():
            p=path+'/'+k.replace('~','~0').replace('/','~1')
            if v is None and ('guard' in k.lower() or 'completion_test' in k.lower()):yield p
            yield from descend(v,p)
    elif isinstance(value,list):
        for i,v in enumerate(value):yield from descend(v,path+'/'+str(i))
for i,r in enumerate(contexts):
    value=address(r,inventory['documents'])
    paths=list(descend(value))
    if paths:found.append(dict(context_index=i,full_context_ref=direct(r,inventory['documents']),
                               literal_null_guard_or_test_paths=paths,
                               all_original_contexts_and_parent_completion_remain_controlling=True))
receipt=save('literal-null-projection-scan-v1.json',dict(
    schema='Theory376LiteralNullProjectionScan-v1',status='PASS',contexts_scanned=len(contexts),
    occurrences=found,erased_guards=0,closed_parent_tests=0,automatic_promotions=0,
    authority='Literal JSON null projection detection only. Full context and original parent completion remain controlling; null is never interpreted as discharge.',
    semantic_json_strings_parsed=False,root_adjudicated=False))
print(json.dumps(dict(status='PASS',receipt=receipt,context_rows_with_nulls=len(found),
                     null_fields=sum(len(r['literal_null_guard_or_test_paths']) for r in found))))
