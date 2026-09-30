"""Current typed source audit with separately verified inline oracle digests.

The immutable v2 mistook output_sha256's inline JSON output for a filename.
This adapter verifies command/output/script bytes before considering file pins.
It preserves existing current/historical scope boundaries and writes a new
audit version, never rewriting previous checker evidence.
"""
import argparse, importlib, json
from hashlib import sha256
from pathlib import Path
from theory257_adjudication import ROOT, file_sha, install, json_data


def check(n):
    tag = f'theory{n}'
    spec = json.loads((ROOT / (tag + '-publication-spec.json')).read_text())
    files, passages, opaque, inline = {}, [], [], []

    def verify(path, digest):
        assert file_sha(ROOT / path) == digest, ('changed actual source', path)
        files[path] = digest

    def is_file(p):
        if not isinstance(p, str) or '\n' in p or len(p) > 1024:
            return False
        try:
            return (ROOT / p).is_file()
        except OSError:
            return False

    def walk(v, source=None):
        if isinstance(v, list):
            for x in v:
                walk(x, source)
            return
        if not isinstance(v, dict):
            return
        local = next((v[k] for k in ('file', 'tex', 'tex_path', 'source_file')
                      if is_file(v.get(k))), source)
        if isinstance(v.get('source'), dict):
            ss = v['source']
            local = ss.get('file', ss.get('tex', ss.get('tex_path', local)))
        if isinstance(v.get('path'), str) and isinstance(v.get('sha256'), str):
            verify(v['path'], v['sha256'])
        for k, d in v.items():
            if not (k.endswith('_sha256') and isinstance(d, str) and len(d) == 64):
                continue
            base = k[:-7]
            if base in ('command', 'output', 'script') and isinstance(v.get(base), str):
                assert sha256(v[base].encode()).hexdigest() == d, ('inline digest', k)
                inline.append(dict(field=k, sha256=d))
                continue
            p = v.get(base, v.get(base + '_path'))
            if p is None and k == 'archive_sha256' and local:
                p = str(Path(local).parent.parent / 'source.tar')
            if is_file(p):
                verify(p, d)
            else:
                opaque.append(k)
        for k in ('file_sha256_pins', 'file_pins'):
            if isinstance(v.get(k), dict):
                for p, d in v[k].items():
                    verify(p, d)
        for p in v.get('passages', []):
            if isinstance(p, dict) and 'sha256' in p and 'lines' in p:
                src = p.get('file', p.get('path', local))
                assert src is not None, ('unresolved passage', p)
                lo, hi = p['lines']
                lines = (ROOT / src).read_text().splitlines(keepends=True)
                d = sha256(''.join(lines[lo - 1:hi]).encode()).hexdigest()
                assert d == p['sha256'], ('changed passage', src, lo, hi)
                passages.append(dict(path=src, lines=[lo, hi], sha256=d))
        for k, z in v.items():
            if k not in ('passages', 'file_sha256_pins', 'file_pins', 'target'):
                walk(z, local)

    for p in spec['corpus_packets']:
        verify(p, file_sha(ROOT / p))
        walk(json.loads((ROOT / p).read_text()))
    peer = tag + '-independent-review.json'
    verify(peer, file_sha(ROOT / peer))
    review = json.loads((ROOT / peer).read_text())
    current = dict(review.get('file_sha256_pins', {}))
    for r in review.get('followup_review_receipts', []):
        current.update(r.get('file_sha256_pins', {}))
    for p, d in current.items():
        verify(p, d)
    walk({k: v for k, v in review.items()
          if k not in ('file_sha256_pins', 'followup_review_receipts')})
    assert passages and any(p.startswith('../poly-assist/') for p in files)
    certificates = []
    for c in spec['components']:
        p = f'{tag}-{c["slug"]}.json'
        assert json.loads((ROOT / p).read_text()) == importlib.import_module(c['module']).certificate()
        certificates.append(p)
    coords = json.loads((ROOT / (tag + '-coordinate-delta.json')).read_text())['records']
    for c in coords:
        verify(c['provenance']['path'], c['provenance']['sha256'])
    out = dict(schema=f'Theory{n}ActualEvidenceAudit-v3', status='passed',
               checker=dict(path='apoly/autonomous_sequence_evidence_v4.py',
                            sha256=file_sha(ROOT / 'apoly/autonomous_sequence_evidence_v4.py')),
               files_checked=[dict(path=p, sha256=d) for p, d in sorted(files.items())],
               passages_checked=passages, inline_utf8_digests_verified=inline,
               certificates_equal_current_outputs=certificates,
               coordinate_evidence_pins_checked=len(coords), current_peer_pins_checked=current,
               unpaired_metadata_hash_fields=sorted(set(opaque)),
               unpaired_hashes_not_claimed_as_verified_source_pins=True,
               reader_target_context_pins_historical_not_claimed_current=True,
               historical_peer_pins_preserved=True,
               authority='exact byte/value audit plus separately documented root reading;not theorem proof',
               automatic_promotions=0)
    install(tag + '-evidence-source-audit-v3.json', json_data(out))
    print('PASS typed file/passage/inline evidence', n, len(files), len(passages), len(inline), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('theory', type=int)
    check(parser.parse_args().theory)
