"""Read-only common preflight for root Theory380 publication; no claim promotion."""
from pathlib import Path
from hashlib import sha256
import argparse,json
ROOT=Path(__file__).resolve().parents[3]
D='campaign-code/theory380/'
def read(p):return json.loads((ROOT/p).read_bytes())
def validate(stage='publish'):
    assert stage in ('publish','assemble','continuity')
    paths=[D+'root/'+n for n in ('publication-contract-v1.json','selected-records-input-v1.json','reviewed-mathematics-freeze-v1.json','root-residual-decisions-v1.json','complete-receiver-coverage-v1.json','local-debt-lifecycle-v1.json','residual-handoff-v1.json','coordinate-specs-v1.json','record-assembly-input-v1.json','checked-service-admission-v1.json')]
    paths += ['theory380-baseline.json','atlas-deltas/theory380/checked-source-services-v1.json']
    seen={}
    def check_refs(value):
        if isinstance(value,dict):
            if {'path','bytes','sha256'}<=value.keys():
                p=ROOT/value['path'];assert p.is_file(),str(p)
                if value['path'] not in seen:
                    raw=p.read_bytes();seen[value['path']]=(len(raw),sha256(raw).hexdigest())
                assert seen[value['path']]==(value['bytes'],value['sha256']),value['path']
            for v in value.values():check_refs(v)
        elif isinstance(value,list):
            for v in value:check_refs(v)
    for p in paths:check_refs(read(p))
    for p in [D+'root/mathematical-adjudication-v1.md',D+'root/manual-input-v1.md',D+'review-runtime/review-v1.json',D+'review-runtime/trajectory/evaluation-v1.json',D+'blind/advisory-v1.json',D+'blind/root-adjudication-v1.json',D+'root/continuity-change-reason-v1.txt',D+'root/successor-primary-frontier-v1.txt']:
        assert (ROOT/p).is_file(),p
    c=read(D+'root/publication-contract-v1.json')
    assert c['root_adjudicated'] is True and c['automatic_promotions']==0
    for k in ('record_count','coordinate_count','work_count','new_checked_services'):
        assert type(c[k]) is int and c[k]>=0,k
    assert c['record_count']>0 and c['work_count']>0
    assert c['new_native_rules']==c['new_native_interfaces']==0
    assert len(read(D+'root/selected-records-input-v1.json')['records'])==c['record_count']
    previous=read('atlas-deltas/theory379/checked-source-services-v1.json')['services']
    current=read('atlas-deltas/theory380/checked-source-services-v1.json')['services']
    assert len(previous)==15 and current[:15]==previous
    assert len(current)==15+c['new_checked_services']
    if stage=='publish':
        for alias,parent in [('search-current.json','theory379-search-current-v1.json'),('search-manual.md','theory379-search-manual-v1.md')]:
            assert (ROOT/alias).read_bytes()==(ROOT/parent).read_bytes(),alias
    if stage in ('assemble','continuity'):
        for p in ['theory380-scoped-math-publication-v1.json','atlas-deltas/theory380/reviewed-records-v1.json']:
            check_refs(read(p))
    return dict(status='INPUT-PREFLIGHT-PASS',stage=stage,pinned_paths=len(seen),automatic_promotions=0)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--stage',choices=['publish','assemble','continuity'],default='publish');args=p.parse_args();print(json.dumps(validate(args.stage)))
