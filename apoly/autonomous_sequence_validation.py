"""Lossless compact capture adapter around immutable campaign validation.

The full original validation object is gzip-compressed deterministically.
The ordinary closure receipt retains all source pins and summary inventories;
the capture is independently decoded and hash-checked before admission.
No historical validator or evidence file is changed.
"""
import argparse, gzip, json
from hashlib import sha256
import autonomous_campaign_validate as old
from theory257_adjudication import ROOT, install, json_data, file_sha

def capture(n):
    tag=f'theory{n}';original=old.install
    def store(path,raw):
        if path!=tag+'-validation.json':return original(path,raw)
        value=json.loads(raw);cp=f'validation-captures/{tag}/full-validation.json.gz'
        packed=gzip.compress(raw,compresslevel=9,mtime=0)
        original(cp,packed)
        assert gzip.decompress((ROOT/cp).read_bytes())==raw
        summary={k:v for k,v in value.items() if k not in ('tests','formal_run','CLI')}
        def descriptor(r):
            return {k:v for k,v in r.items() if k not in ('output','stdout','stderr','response')}
        summary.update(storage_schema='LosslessCampaignValidationCapture-v1',
          full_capture=dict(path=cp,sha256=file_sha(ROOT/cp),uncompressed_sha256=sha256(raw).hexdigest(),
            uncompressed_bytes=len(raw),compressed_bytes=len(packed)),
          tests=[descriptor(r) for r in value['tests']],formal_run=descriptor(value['formal_run']),
          CLI=[descriptor(r) for r in value['CLI']],
          capture_adapter=dict(path='apoly/autonomous_sequence_validation.py',sha256=file_sha(ROOT/'apoly/autonomous_sequence_validation.py')))
        original(path,json_data(summary))
    old.install=store
    try:old.validate(n)
    finally:old.install=original
    verify(n)

def verify(n):
    r=json.loads((ROOT/f'theory{n}-validation.json').read_text());pin=r['full_capture']
    assert file_sha(ROOT/r['capture_adapter']['path'])==r['capture_adapter']['sha256']
    assert file_sha(ROOT/pin['path'])==pin['sha256']
    raw=gzip.decompress((ROOT/pin['path']).read_bytes())
    assert len(raw)==pin['uncompressed_bytes'] and sha256(raw).hexdigest()==pin['uncompressed_sha256']
    v=json.loads(raw)
    for key in ('status','Python_tests','formal_kernels','actual_CLI_recipes','source_pins','automatic_promotions'):
        assert r[key]==v[key]
    assert len(r['CLI'])==len(v['CLI'])==r['actual_CLI_recipes']
    assert r['automatic_promotions']==0
    print('PASS lossless validation capture',n,pin['compressed_bytes'],flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('theory',type=int);p.add_argument('action',choices=('validate','verify','close'))
    a=p.parse_args()
    if a.action=='validate':capture(a.theory)
    elif a.action=='verify':verify(a.theory)
    else:verify(a.theory);old.close(a.theory)
