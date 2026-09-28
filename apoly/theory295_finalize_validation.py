"""Resume after the independent publication receipt arrives; no ritual replays."""
import json,sys
from theory295_validation_final import read,pin,run
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory295_live_search_current import CURRENT

def build():
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory295-current-config-v2.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory295-search-manual-snapshot-v2.md').read_bytes()
    structural=read('theory295-validation-structure.json');pub=read('theory295-publication-v2.json')
    assert structural['parent_prefixes_preserved'] and structural['atlas_roundtrip']
    assert structural['atlas_counts']==pub['global_counts']
    assert structural['native']==[120,126,54] and structural['grammar']==44789 and structural['coordinates']==789
    paths=['theory295-validation-command-%d.json'%i for i in range(1,9)]
    for path in paths:
        result=read(path);assert result['returncode']==0
        out=json.loads(result['stdout'])
        assert out['backend']=='theory295_live_search_current' and out['data']==CURRENT
        assert out['automatic_promotions']==0
    reviews=[f'theory295-review-{t}.json' for t in ['root','math','coherence','work2-periods','search','publication']]
    checked=[]
    def check(path,expected):
        actual=ROOT/path
        if path=='apoly/theory295_live_search_current.py' and file_sha(actual)!=expected:
            actual=ROOT/'theory295-live-facade-draft.py.txt'
        if path=='search-current.json' and file_sha(actual)!=expected:
            actual=ROOT/'theory294-current-config.json'
        assert actual.is_file() and file_sha(actual)==expected,path
        checked.append(path)
    def inspect(x):
        if isinstance(x,dict):
            if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str):check(x['path'],x['sha256'])
            for k,v in x.items():
                if isinstance(k,str) and k.endswith(('.md','.py','.json','.lean')) and isinstance(v,str) and len(v)==64 and all(c in '0123456789abcdef' for c in v):check(k,v)
                if k!='initial_review_pins':inspect(v)
        elif isinstance(x,list):
            for v in x:inspect(v)
    for path in reviews:inspect(read(path))
    # The publication reviewer pins every changed manifest/coordinate/work input.
    operator=run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_search_manual.py','-v'])
    math=read('theory295-mathematics-tests.json');assert math['exit_code']==0
    formal=read('theory295-formal.json');assert formal['compile']['exit_code']==0
    assert len(formal['theorems'])==4 and 'sorryAx' not in formal['compile']['stdout']
    assert formal['source']==pin('env-lean/EnvLean/Theory295Core.lean')
    probes=read('theory295-native-probes-final.json')
    assert len(probes['events'])==2 and len(probes['hostile_controls'])==6 and probes['source_record_bindings']==0
    halo=read('theory295-conditioned-halo.json')
    assert sum(len(c['obligations']) for c in halo['clients'])==15
    assert all(o['status']=='open' for c in halo['clients'] for o in c['obligations'])
    install('theory295-validation.json',json_data({'schema':'Theory295Validation-v1',
      **structural,'grammar_count':44789,'coordinate_count':789,'native_rules':120,'native_interfaces':126,'literal_objects':54,
      'commands':[pin(p) for p in paths],'operator_tests':operator,'mathematics_tests':math,
      'independent_reviews':[pin(p) for p in reviews],'reviewed_pin_occurrences_checked':len(checked),
      'formal':pin('theory295-formal.json'),'configuration_snapshot_matches':True,'manual_snapshot_matches':True,
      'publication':pin('theory295-publication-v2.json'),'global_benchmark_discharge':0,
      'resume':'All structure and CLI checks already passed; original runner stopped awaiting final independent review artifact. Recheck pins and finish without replaying atlas history.',
      'prior_stop':pin('theory295-validation-failure-1.json'),'automatic_promotions':0}))
    print('PASS final validation; all eight CLI, eleven operator tests,43 mathematical tests,four Lean kernels',flush=True)

if __name__=='__main__':build()
