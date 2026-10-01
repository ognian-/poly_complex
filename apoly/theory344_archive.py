"""Lossless source-storage adapter; never replace evidence with a digest."""
import argparse,gzip,json,subprocess
from hashlib import sha256
from theory257_adjudication import ROOT,file_sha,install,json_data
SOURCE='theory344-native-probes.json'
ARCHIVE='validation-captures/theory344/native-probes.json.gz'
MANIFEST='theory344-probe-source-archive.json'

def archive():
    raw=(ROOT/SOURCE).read_bytes();v=json.loads((ROOT/'theory344-validation.json').read_text())
    expected=next(p['sha256']for p in v['source_pins']if p['path']==SOURCE)
    assert sha256(raw).hexdigest()==expected
    o=json.loads(raw);assert len(o['events'])==13 and len(o['hostiles'])==8 and o['automatic_promotions']==0
    packed=gzip.compress(raw,compresslevel=9,mtime=0);install(ARCHIVE,packed)
    assert gzip.decompress((ROOT/ARCHIVE).read_bytes())==raw
    install(MANIFEST,json_data(dict(schema='Theory344LosslessProbeSourceArchive-v1',
        source=dict(path=SOURCE,sha256=expected,bytes=len(raw)),
        archive=dict(path=ARCHIVE,sha256=file_sha(ROOT/ARCHIVE),bytes=len(packed)),
        validation=dict(path='theory344-validation.json',sha256=file_sha(ROOT/'theory344-validation.json')),
        restore_command='python apoly/theory344_archive.py restore',cached_source_not_committed=True,
        mathematical_data_unchanged=True,automatic_promotions=0)))
    print('PASS exact native-probe archive',len(raw),len(packed),flush=True)

def decoded():
    m=json.loads((ROOT/MANIFEST).read_text());assert m['source']['path']==SOURCE and m['archive']['path']==ARCHIVE
    assert file_sha(ROOT/ARCHIVE)==m['archive']['sha256']
    raw=gzip.decompress((ROOT/ARCHIVE).read_bytes())
    assert len(raw)==m['source']['bytes']and sha256(raw).hexdigest()==m['source']['sha256'];return raw

def restore():install(SOURCE,decoded());print('PASS restored exact native-probe source',flush=True)

def committed():
    v=json.loads((ROOT/'theory344-validation.json').read_text());m=json.loads((ROOT/MANIFEST).read_text());direct=0
    for p in v['source_pins']:
        if p['path']==SOURCE:
            packed=subprocess.check_output(['git','show','HEAD:'+ARCHIVE],cwd=ROOT)
            assert sha256(packed).hexdigest()==m['archive']['sha256'];raw=gzip.decompress(packed)
        else:
            raw=subprocess.check_output(['git','show','HEAD:'+p['path']],cwd=ROOT);direct+=1
        assert sha256(raw).hexdigest()==p['sha256'],p['path']
    for p in (MANIFEST,ARCHIVE,'theory344-validation.json'):
        assert subprocess.check_output(['git','show','HEAD:'+p],cwd=ROOT)==(ROOT/p).read_bytes()
    print('PASS all committed validated inputs',direct,'direct;1 lossless archive',flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=('archive','restore','committed'))
    globals()[p.parse_args().action]()
