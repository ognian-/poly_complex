"""Hostile changes must invalidate invocation-local evidence caches."""
import hashlib
import json
import tempfile
from pathlib import Path
import validate_commitments_v2 as v


def ref(path, raw):
    return dict(path=path, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


rows = []
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    (root/'a').write_bytes(b'good')
    r = ref('a', b'good')
    v.cached(root, r); v.cached(root, r)
    rows.append('unchanged local evidence reuses successful check')
    (root/'a').write_bytes(b'evil')
    try: v.cached(root, r)
    except ValueError: rows.append('same-size changed local bytes rejected')
    else: raise AssertionError('changed local accepted')
    (root/'a').write_bytes(b'good')
    registry = root/v.module.EVIDENCE_ADDRESS_QUALIFICATIONS
    registry.parent.mkdir(parents=True)
    external = ref('../never-read-external', b'good')
    q = dict(schema='ResearchEvidenceAddressQualifications-v1', adjudicated_by='root',
             automatic_promotions=0, entries=[dict(original_evidence_ref=external, repository_witness=r)])
    registry.write_text(json.dumps(q))
    v.cached(root, external); v.cached(root, external)
    rows.append('unchanged qualified evidence reuses registry and witness check')
    registry.write_text(json.dumps(dict(q, entries=[])))
    try: v.cached(root, external)
    except ValueError: rows.append('changed qualification registry rejected')
    else: raise AssertionError('removed qualification accepted')
    registry.write_text(json.dumps(q)); v.cached(root, external)
    (root/'a').write_bytes(b'evil')
    try: v.cached(root, external)
    except ValueError: rows.append('changed qualified witness rejected')
    else: raise AssertionError('changed witness accepted')
    (root/'a').write_bytes(b'good'); (root/'b').write_bytes(b'evil')
    (root/'link').symlink_to('a')
    linkref = ref('link', b'good'); v.cached(root, linkref)
    (root/'link').unlink(); (root/'link').symlink_to('b')
    try: v.cached(root, linkref)
    except ValueError: rows.append('retargeted symlink rejected')
    else: raise AssertionError('retargeted symlink accepted')
print(json.dumps(dict(schema='Theory390CommitmentCacheHostiles-v2', status='PASS', checks=rows,
                      counters=v.counts, official_predicates_unchanged=True, automatic_promotions=0), indent=2))
