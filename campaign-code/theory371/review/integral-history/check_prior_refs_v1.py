"""Audit current literal prior bindings, without replaying prior mathematics."""
import json, hashlib
from pathlib import Path
from collections import defaultdict
R=Path(__file__).resolve().parents[4]
O=Path(__file__).resolve().parent
rows=json.loads((R/'campaign-code/theory371/root/assignment-integral-history-v1.json').read_text())['incidences']
groups=defaultdict(list)
for row in rows:groups[row['prior_receiver']['manifest']['path']].append(row)
groups_receipt=[];pointer_receipt=[];existing_hashes=0;new_hashes=0
for path,rs in groups.items():
    b=(R/path).read_bytes();digest=hashlib.sha256(b).hexdigest();x=json.loads(b)
    for row in rs:
        r=row['prior_receiver'];assert len(b)==r['manifest']['bytes'] and digest==r['manifest']['sha256']
        v=x
        for k in r['json_pointer'].split('/')[1:]:
            k=k.replace('~1','/').replace('~0','~');v=v[int(k)]if isinstance(v,list)else v[k]
        cb=json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
        cd=hashlib.sha256(cb).hexdigest()
        if 'canonical_sha256'in r:
            assert cd==r['canonical_sha256'];existing_hashes+=1
        else:
            assert v['facet_id']==row['facet_id']
            parent_index=int(r['json_pointer'].split('/')[2])
            assert x['questions'][parent_index]['commitment_id']==row['commitment_id']
            new_hashes+=1
        pointer_receipt.append(dict(commitment_id=row['commitment_id'],facet_id=row['facet_id'],
            manifest=path,json_pointer=r['json_pointer'],canonical_sha256=cd,
            compared_to_existing_hash='canonical_sha256'in r))
    groups_receipt.append(dict(path=path,bytes=len(b),sha256=digest,verified_literal_pointers=len(rs)))
    del x,b
assert len(pointer_receipt)==536 and (existing_hashes,new_hashes)==(472,64)
out=dict(schema='Theory371IntegralHistoryFreshLiteralPriorPointerReview-v1',status='PASS',
    bindings=536,verified_distinct_prior_pointers=536,existing_canonical_hashes_verified=472,
    newly_pinned_current_scope_pointers=64,manifest_groups=groups_receipt,pointer_checks=pointer_receipt,
    purpose='Current required literal binding audit; not historical mathematical campaign replay.',automatic_promotions=0)
(O/'prior-reference-integrity-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',verified_pointers=536,existing_hashes=472,new_scope_hashes=64)))
