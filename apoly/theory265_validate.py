"""Check the new campaign and its append-only integration, not old proof replay."""
import base64,gzip,json,os,re,subprocess,time,zlib
from hashlib import sha256
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory257_role_kernels import SnapshotSources
from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar
from atlas_delta_adapter import digest_value
from theory265_live_search import CURRENT,catalogue,AtlasObjectBoundSearch
from theory264_live_search import CURRENT as PARENT
from theory265_publication import WORKS
from theory265_search import RULES

def load(p):return json.loads((ROOT/p).read_text())
def pins(mapping):
    if isinstance(mapping,list):mapping={p['path']:p['sha256'] for p in mapping}
    reader=SnapshotSources()
    for p,h in mapping.items():
        actual=sha256(reader._read(p)).hexdigest() if p.startswith('git:') else file_sha(ROOT/p)
        assert actual==h,(p,h,actual)

def snapshot():
    paths={p.relative_to(ROOT).as_posix() for pat in ('theory265*','apoly/theory265*.py',
      'apoly/test_theory265*.py','tests/test_theory265*.py','adjudication/theory265/**/*',
      'atlas-deltas/theory265/**/*','halo-deltas/theory265/**/*','evidence/Theory265-work-*.json')
      for p in ROOT.glob(pat) if p.is_file()}
    paths|={f'work-{i}.md' for i in range(38635,38635+len(WORKS))}
    paths|={'env-lean/EnvLean/Theory265AC.lean','global-relation-complex-roadmap.md'}
    paths-={'theory265-validation.json','theory265-closure.json'}
    return {p:file_sha(ROOT/p) for p in sorted(paths)}

def run():
    start=time.monotonic();tested=snapshot();executions=[]
    env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONPATH':str(ROOT/'apoly')}
    commands=[['python','-m','unittest','discover','-s','tests','-p','test_theory265*.py','-v'],
      ['python','-m','unittest','test_theory265_ac','test_theory265_solid','test_theory265_native_review','-v'],
      ['./lean-env.sh','lake','env','lean','EnvLean/Theory265AC.lean']]
    for cmd in commands:
        t=time.monotonic();p=subprocess.run(cmd,cwd=ROOT,env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        executions.append({'command':cmd,'exit_code':p.returncode,'elapsed_seconds':time.monotonic()-t,'output':p.stdout})
        print(cmd,p.returncode,flush=True);assert p.returncode==0,p.stdout
    assert 'sorryAx' not in executions[-1]['output']
    units=sum(int(re.search(r'Ran (\d+) tests?',r['output']).group(1)) for r in executions[:2])
    for path,key in [('theory265-ac-v3.json','pins'),('theory265-solid.json','pins'),
      ('theory265-hodge.json','source_pins'),('theory265-inputs.json','source_pins'),
      ('theory265-native-review.json','source_pins'),('theory265-independent-review.json','pins'),
      ('theory265-bulk-adjudication.json','input_pins')]:pins(load(path)[key])
    e=load('theory265-search.json')['environment']
    for key in ('source_pins','evaluator_pins','question_pins'):pins(e[key])
    assert load('theory265-policy.json')['source_search_receipt_canonical_digest']==digest_value(load('theory265-search.json'))
    sr=load('theory265-source-search-runs.json');pins(sr['pins'])
    pins(load('theory265-source-search-review.json')['pins'])
    decoded={}
    for arm,values in sr['arms'].items():
        pack=values['lossless_full_query_results']
        raw=zlib.decompress(base64.b64decode(pack['payload']))
        assert sha256(raw).hexdigest()==pack['sha256_uncompressed']
        decoded[arm]=json.loads(raw)
    assert len(decoded['before'])==len(decoded['after'])==12
    for a,b in zip(decoded['before'],decoded['after']):
        assert a['id']==b['id']
        for field in ('metadata','global_coverage','interpretations'):
            assert a['result'][field]==b['result'][field]
        left=a['result']['reviewed_roles']['portfolio'];right=b['result']['reviewed_roles']['portfolio']
        assert len(left)==len(right)==4 and [x['id'] for x in left]==[x['id'] for x in right]
    assert sr['changed_questions']==sr['new_to_cap_occurrences']==sr['native_constructor_invocations']==0
    atlas=fast_materialize(CURRENT['atlas']);am=load(CURRENT['atlas'])
    assert digest_value(atlas)==am['target_semantic_digest']
    grammar=reconstruct_grammar(CURRENT['grammar']);gm=load(CURRENT['grammar'])
    assert digest_value(grammar)==gm['target_digest'] and len(grammar)==44442
    rules={r.name:r for r in RULES}
    for row in grammar[-8:]:
        api=row['manual_native_api'];r=rules[api['rule']]
        assert api['kind']=='native-constructor-rule' and api['input_sorts']==list(r.inputs) and api['output_sort']==r.output
        assert row['input_sorts']==list(r.inputs) and row['output_sort']==r.output
        assert not row['semantic_executable'] and row['executor'] is None
    nodes={n['id'] for n in atlas['nodes']};edges={e['id'] for e in atlas['edges']}
    assert all(e['source'] in nodes and e['target'] in nodes for e in atlas['edges'] if e['id'].startswith('t265-e-'))
    assert all(set(c['incidence'])<=edges for c in atlas['higher_cells'] if c['id'].startswith('t265-cell-'))
    for p in load('theory265-publication.json')['parent'].values():pins([p])
    oldids=set();newids=set()
    with gzip.open(ROOT/PARENT['registry'],'rt') as before,gzip.open(ROOT/CURRENT['registry'],'rt') as after:
        for line in before:
            old=json.loads(line);assert old==json.loads(next(after));oldids.add(old['id'])
        assert len(oldids)==195933
        for line in after:
            row=json.loads(line);rid=row['id'];assert rid not in oldids and rid not in newids
            assert row['automatic_promotions']==0 and not row['mathematical_claim_verified'] and not row['executable']
            newids.add(rid)
    assert len(newids)==27987
    cm=load(CURRENT['coordinates']);assert cm['target_count']==532 and cm['new_count']==8
    assert file_sha(ROOT/cm['jsonl'])==cm['jsonl_sha256']
    for c in cm['records']:
        assert digest_value(c['values'])==c['raw_value_hash']
        p=c['provenance'];pins([{k:p[k] for k in ('path','sha256')},p['argument'],p['adjudication']])
        raw=dict(c);h=raw.pop('semantic_hash');assert digest_value(raw)==h
    for i in range(38635,38635+len(WORKS)):
        r=load(f'evidence/Theory265-work-{i}-v1.json');assert r['work']==i;pins([r['source'],r['main_adjudication']])
    assert len(catalogue())==32
    live=AtlasObjectBoundSearch()
    try:
        q='Construct a lossless statistic for t265-measure along t265-parameter';proposal=live.propose(q)
        goal=proposal['translation']['goal'];result=live.run(proposal,goal=goal,reviewer='Theory265 main',
          evidence='final current-atlas native integration',checker_budget=2)
        assert result['status']=='constructed' and result['result']['lossless'] and result['result']['ambient_loss_rank']==1
        forged=json.loads(json.dumps(proposal));forged['question']='forged'
        try:live.run(forged,goal=goal,reviewer='main',evidence='hostile')
        except ValueError:forgery_rejected=True
        else:raise AssertionError('mutated live envelope accepted')
    finally:live.close()
    assert snapshot()==tested,'campaign artifacts changed during validation'
    report={'schema':'Theory265Validation-v1','passed':True,'automatic_promotions':0,'tested_snapshot':tested,
      'commands':executions,'unit_tests':units,'lean_theorems':5,'live_native_status':result['status'],
      'live_forgery_rejected':forgery_rejected,'native_catalogue_objects':32,'grammar_length':len(grammar),
      'coordinate_count':532,'source_role_registry':223920,'new_disjoint_roles':27987,
      'atlas_digest':digest_value(atlas),'grammar_digest':digest_value(grammar),
      'elapsed_seconds':time.monotonic()-start,'authority':'bounded new claims and integration checks, not conjecture proofs'}
    install('theory265-validation.json',json_data(report));print('PASS',flush=True)

if __name__=='__main__':run()
