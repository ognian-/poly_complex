"""Lossless archival of one large validated probe source; no evidence rewrite."""
import argparse
import gzip
import json
import subprocess
from hashlib import sha256
from theory257_adjudication import ROOT, file_sha, install, json_data

SOURCE = 'theory342-native-probes.json'
ARCHIVE = 'validation-captures/theory342/native-probes.json.gz'
MANIFEST = 'theory342-probe-source-archive.json'


def archive():
    raw = (ROOT/SOURCE).read_bytes()
    validation = json.loads((ROOT/'theory342-validation.json').read_text())
    expected = next(r['sha256'] for r in validation['source_pins'] if r['path'] == SOURCE)
    assert sha256(raw).hexdigest() == expected
    value = json.loads(raw)
    assert len(value['events']) == 10 and len(value['hostiles']) == 6
    assert value['automatic_promotions'] == 0
    packed = gzip.compress(raw, compresslevel=9, mtime=0)
    install(ARCHIVE, packed)
    assert gzip.decompress((ROOT/ARCHIVE).read_bytes()) == raw
    manifest = dict(schema='Theory342LosslessProbeSourceArchive-v1',
                    source=dict(path=SOURCE, sha256=expected, bytes=len(raw)),
                    archive=dict(path=ARCHIVE, sha256=file_sha(ROOT/ARCHIVE), bytes=len(packed)),
                    validation=dict(path='theory342-validation.json', sha256=file_sha(ROOT/'theory342-validation.json')),
                    restore_command='python apoly/theory342_archive.py restore',
                    cached_source_not_committed=True, mathematical_data_unchanged=True,
                    automatic_promotions=0, authority='lossless storage only; not mathematical promotion')
    install(MANIFEST, json_data(manifest))
    print('PASS lossless probe archive', len(raw), len(packed), flush=True)


def decoded():
    manifest = json.loads((ROOT/MANIFEST).read_text())
    assert manifest['source']['path'] == SOURCE and manifest['archive']['path'] == ARCHIVE
    assert file_sha(ROOT/ARCHIVE) == manifest['archive']['sha256']
    raw = gzip.decompress((ROOT/ARCHIVE).read_bytes())
    assert len(raw) == manifest['source']['bytes'] and sha256(raw).hexdigest() == manifest['source']['sha256']
    return raw


def restore():
    install(SOURCE, decoded())
    print('PASS restored exact validated probe source', flush=True)


def committed():
    """Check all validated inputs as Git blobs or this explicit exact archive."""
    validation = json.loads((ROOT/'theory342-validation.json').read_text())
    manifest = json.loads((ROOT/MANIFEST).read_text())
    direct, archived = 0, 0
    for row in validation['source_pins']:
        if row['path'] == SOURCE:
            packed = subprocess.check_output(['git','show','HEAD:'+ARCHIVE], cwd=ROOT)
            assert sha256(packed).hexdigest() == manifest['archive']['sha256']
            raw = gzip.decompress(packed)
            archived += 1
        else:
            raw = subprocess.check_output(['git','show','HEAD:'+row['path']], cwd=ROOT)
            direct += 1
        assert sha256(raw).hexdigest() == row['sha256'], row['path']
    for path in (MANIFEST, ARCHIVE, 'theory342-validation.json'):
        assert subprocess.check_output(['git','show','HEAD:'+path], cwd=ROOT) == (ROOT/path).read_bytes(), path
    print('PASS all committed validated inputs', direct, 'direct', archived, 'lossless archive', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=('archive','restore','committed'))
    {'archive':archive, 'restore':restore, 'committed':committed}[parser.parse_args().action]()
