"""Typed evidence audit: current pins and pre-source snapshots are distinct.

Successor to immutable v2. Historical native-freeze fields are not current-file
pins; their reconstructions are checked separately when present.
"""
import argparse,importlib,json
from hashlib import sha256
from pathlib import Path
from theory257_adjudication import ROOT,file_sha,install,json_data

def check(n):
    tag=f'theory{n}';spec=json.loads((ROOT/(tag+'-publication-spec.json')).read_text())
    files={};passages=[];opaque=[];commands=[];historical=[]
    def verify(path,digest):
        assert file_sha(ROOT/path)==digest,('changed actual source',path)
        files[path]=digest
    def walk(v,source=None):
        if isinstance(v,list):
            for x in v:walk(x,source)
            return
        if not isinstance(v,dict):return
        local=next((v[k] for k in ('file','tex','tex_path','source_file') if isinstance(v.get(k),str) and (ROOT/v[k]).is_file()),source)
        if isinstance(v.get('source'),dict):
            ss=v['source'];local=ss.get('file',ss.get('tex',ss.get('tex_path',ss.get('path',local))))
        if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):verify(v['path'],v['sha256'])
        for k,d in v.items():
            if k.endswith('_sha256') and isinstance(d,str) and len(d)==64:
                if k=='command_sha256' and isinstance(v.get('command'),str):
                    assert sha256(v['command'].encode()).hexdigest()==d,'changed reproducible command bytes'
                    commands.append(d)
                    continue
                p=v.get(k[:-7],v.get(k[:-7]+'_path'))
                if p is None and k=='archive_sha256' and local:
                    p=str(Path(local).parent.parent/'source.tar')
                if isinstance(p,str) and (ROOT/p).is_file():verify(p,d)
                else:opaque.append(k)
        for k in ('file_sha256_pins','file_pins'):
            if isinstance(v.get(k),dict):
                for p,d in v[k].items():verify(p,d)
        for p in v.get('passages',[]):
            if isinstance(p,dict) and 'sha256' in p and 'lines' in p:
                passage_source=p.get('file',p.get('path',local))
                assert passage_source is not None,('unresolved passage source',p)
                lo,hi=p['lines'];lines=(ROOT/passage_source).read_text().splitlines(keepends=True)
                d=sha256(''.join(lines[lo-1:hi]).encode()).hexdigest()
                assert d==p['sha256'],('changed primary passage',passage_source,lo,hi)
                passages.append(dict(path=passage_source,lines=[lo,hi],sha256=d))
        for k,z in v.items():
            if k in ('native_freeze','pre_source_native_freeze'):
                historical.append(dict(field=k,metadata=z,claimed_current_file_pin=False))
            elif k not in ('passages','file_sha256_pins','file_pins','target'):walk(z,local)
    for p in spec['corpus_packets']:
        verify(p,file_sha(ROOT/p));walk(json.loads((ROOT/p).read_text()))
    peer=tag+'-independent-review.json'
    assert (ROOT/peer).is_file(),'independent review missing'
    verify(peer,file_sha(ROOT/peer));review=json.loads((ROOT/peer).read_text())
    current=dict(review.get('file_sha256_pins',{}))
    for receipt in review.get('followup_review_receipts',[]):
        current.update(receipt.get('file_sha256_pins',{}))
    for p,d in current.items():verify(p,d)
    walk({k:v for k,v in review.items() if k not in ('file_sha256_pins','followup_review_receipts')})
    assert passages and any(p.startswith('../poly-assist/') for p in files),'no actual corpus checks'
    certificates=[]
    for c in spec['components']:
        module=importlib.import_module(c['module']);p=f'{tag}-{c["slug"]}.json'
        assert json.loads((ROOT/p).read_text())==module.certificate(),('native certificate drift',p)
        certificates.append(p)
    coords=json.loads((ROOT/(tag+'-coordinate-delta.json')).read_text())['records']
    for c in coords:verify(c['provenance']['path'],c['provenance']['sha256'])
    out=dict(schema=f'Theory{n}ActualEvidenceAudit-v1',status='passed',
      checker=dict(path='apoly/autonomous_sequence_evidence_v3.py',sha256=file_sha(ROOT/'apoly/autonomous_sequence_evidence_v3.py')),
      files_checked=[dict(path=p,sha256=d) for p,d in sorted(files.items())],passages_checked=passages,
      certificates_equal_current_outputs=certificates,coordinate_evidence_pins_checked=len(coords),
      unpaired_metadata_hash_fields=sorted(set(opaque)),
      reproducible_command_utf8_digests_verified=commands,
      unpaired_hashes_not_claimed_as_verified_source_pins=True,
      current_peer_pins_checked=current,historical_peer_pins_preserved=True,
      historical_native_snapshot_fields=historical,
      historical_reconstruction=(importlib.import_module(tag+'_history_reconstruction').check() if historical else None),
      reader_target_context_pins_historical_not_claimed_current=True,
      authority='exact byte/value audit plus separately documented root reading;not theorem proof',automatic_promotions=0)
    install(tag+'-evidence-source-audit-v2.json',json_data(out))
    print('PASS actual reader/certificate pins',n,len(files),len(passages),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('theory',type=int);check(p.parse_args().theory)
