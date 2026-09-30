"""Serialize explicit root decisions; mathematical selection is not automated.

The root-authored decisions and complete main review must already exist.
Only certificates, source pins and current-routing envelopes are generated.
"""
import argparse, importlib, json
from theory257_adjudication import ROOT, file_sha, install, json_data

def assemble(n):
    tag=f'theory{n}';p=tag+'-root-decisions.json'
    s=json.loads((ROOT/p).read_text())
    assert s['automatic_promotions']==0 and s['root_authority']=='manual receiver-local adjudication'
    review=tag+'-main-integration.md'
    assert (ROOT/review).is_file()
    for c in s['components']:
        assert (ROOT/c['proof']).is_file()
        mod=importlib.import_module(c['module'])
        install(tag+'-'+c['slug']+'.json',json_data(mod.certificate()))
    s.update(schema=f'Theory{n}PublicationSpec-v1',
      main_review=dict(path=review,sha256=file_sha(ROOT/review)),
      explicit_root_decisions=dict(path=p,sha256=file_sha(ROOT/p)),
      serializer=dict(path='apoly/autonomous_sequence_assemble.py',sha256=file_sha(ROOT/'apoly/autonomous_sequence_assemble.py')))
    install(tag+'-publication-spec.json',json_data(s))
    install(tag+'-current-config.json',json_data(dict(schema='AtlasSearchCurrent-v1',
      backend=tag+'_live_search_current',
      data=dict(atlas=f'atlas-deltas/{tag}/atlas/manifest.json',
        grammar=f'atlas-deltas/{tag}/grammar-manifest.json',coordinates=tag+'-coordinate-delta.json',
        registry='adjudication/theory267/operational-records-v1.jsonl.gz'),
      entrypoint=f'apoly/{tag}_search.py',manual='search-manual.md',automatic_promotions=0,
      status=s['current_status'])))
    print('PASS explicit root decisions serialized',n,len(s['schemas']),len(s['coordinates']),len(s['works']),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('theory',type=int)
    assemble(p.parse_args().theory)
