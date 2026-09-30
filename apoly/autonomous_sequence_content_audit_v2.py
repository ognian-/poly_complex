"""Current content audit with separately checked pre-source snapshot history.

Original evidence and validators remain unchanged. The historical freeze
fields are not current-file pins; evidence_v3 separately reconstructs them.
"""
import argparse,gzip,json
import autonomous_campaign_content_audit as old
from autonomous_sequence_validation import verify
from theory257_adjudication import ROOT,file_sha,install,json_data

def audit(n):
    verify(n)
    tag=f'theory{n}';path=tag+'-validation.json'
    summary=json.loads((ROOT/path).read_text())
    full=json.loads(gzip.decompress((ROOT/summary['full_capture']['path']).read_bytes()))
    evidence=json.loads((ROOT/(tag+'-evidence-source-audit-v2.json')).read_text())
    assert evidence['status']=='passed'
    assert file_sha(ROOT/evidence['checker']['path'])==evidence['checker']['sha256']
    for p in evidence['files_checked']:
        assert file_sha(ROOT/p['path'])==p['sha256']
    if evidence.get('historical_native_snapshot_fields'):
        import importlib
        assert importlib.import_module(tag+'_history_reconstruction').check()==evidence['historical_reconstruction']
    corpus=set(json.loads((ROOT/(tag+'-publication-spec.json')).read_text())['corpus_packets'])
    def current_view(v):
        if isinstance(v,list):return [current_view(z) for z in v]
        if not isinstance(v,dict):return v
        return {k:({'historical_field_not_current_pin':k,'separately_reconstructed':True} if k in ('native_freeze','pre_source_native_freeze') else current_view(z)) for k,z in v.items()}
    original=old.read
    old.read=lambda p: full if p==path else current_view(original(p)) if p in corpus else original(p)
    try:old.audit(n)
    finally:old.read=original
    out=json.loads((ROOT/(tag+'-content-audit.json')).read_text())
    out['typed_history_audit']={'path':tag+'-evidence-source-audit-v2.json','sha256':file_sha(ROOT/(tag+'-evidence-source-audit-v2.json'))}
    out['content_adapter']={'path':'apoly/autonomous_sequence_content_audit_v2.py','sha256':file_sha(ROOT/'apoly/autonomous_sequence_content_audit_v2.py')}
    out['historical_snapshot_pins_not_claimed_current']=True
    install(tag+'-content-audit-typed.json',json_data(out))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('theory',type=int);audit(p.parse_args().theory)
