"""Validate new receivers, append-only publication and exact scope boundaries."""
from collections import Counter
import gzip,json,subprocess,time
from theory257_adjudication import ROOT, file_sha, install, json_data
from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar
from atlas_delta_adapter import digest_value
from theory264_live_search import CURRENT, catalogue, AtlasObjectBoundSearch
from theory263_live_search import CURRENT as PARENT

def load(p):return json.loads((ROOT/p).read_text())
def snapshot():
    paths={p.relative_to(ROOT).as_posix() for pat in ('theory264*','apoly/theory264*.py',
        'apoly/test_theory264*.py','tests/test_theory264*.py','adjudication/theory264/**/*',
        'atlas-deltas/theory264/**/*','halo-deltas/theory264/**/*','evidence/Theory264-work-*.json')
        for p in ROOT.glob(pat) if p.is_file()}
    paths|={f'work-{i}.md' for i in range(38579,38635)}
    paths|={'env-lean/EnvLean/Theory264AC.lean','global-relation-complex-roadmap.md'}
    paths-={'theory264-validation.json','theory264-closure.json'}
    return {p:file_sha(ROOT/p) for p in sorted(paths)}

def run():
    start=time.monotonic(); tested=snapshot(); executions=[]
    commands=[['python','-m','unittest','discover','-s','tests','-p','test_theory264_*.py','-v'],
        ['python','apoly/test_theory264_ac_receiver.py','-v'],
        ['python','apoly/test_theory264_transport.py','-v'],
        ['./lean-env.sh','lake','env','lean','EnvLean/Theory264AC.lean']]
    for command in commands:
        t=time.monotonic();p=subprocess.run(command,cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        executions.append({'command':command,'exit_code':p.returncode,'elapsed_seconds':time.monotonic()-t,'output':p.stdout})
        print(command,p.returncode,flush=True)
        assert p.returncode==0,p.stdout
    assert 'sorryAx' not in executions[-1]['output']
    for path in ('theory264-search-freeze-v2.json','theory264-fisher.json','theory264-plane-cover.json','theory264-transport-v2.json'):
        for p,h in load(path)['pins'].items():assert file_sha(ROOT/p)==h,(path,p)
    atlas=fast_materialize(CURRENT['atlas']); am=load(CURRENT['atlas'])
    assert digest_value(atlas)==am['target_semantic_digest']
    grammar=reconstruct_grammar(CURRENT['grammar']); gm=load(CURRENT['grammar'])
    assert digest_value(grammar)==gm['target_digest'] and len(grammar)==44434
    nodeids={n['id'] for n in atlas['nodes']}
    edges=[json.loads(x)['payload'] for x in (ROOT/am['deltas']['edges']['path']).read_text().splitlines()]
    assert all(e['source'] in nodeids and e['target'] in nodeids for e in edges)
    edgeids={e['id'] for e in atlas['edges']}
    assert all(set(c['incidence'])<=edgeids for c in atlas['higher_cells'] if c['id'].startswith('t264-cell-'))
    for k,p in load('theory264-publication.json')['parent'].items():assert file_sha(ROOT/p['path'])==p['sha256']
    old_ids=set();count=0
    with gzip.open(ROOT/PARENT['registry'],'rt') as before,gzip.open(ROOT/CURRENT['registry'],'rt') as after:
        for a in before:
            old=json.loads(a);new=json.loads(next(after));assert old==new;old_ids.add(old['id']);count+=1
        assert count==167946
        new_ids=set()
        for line in after:
            row=json.loads(line);rid=row['id'];assert rid not in old_ids and rid not in new_ids
            assert row['automatic_promotions']==0 and not row['mathematical_claim_verified'] and not row['executable']
            new_ids.add(rid)
        assert len(new_ids)==27987
    assert load('theory264-coordinate-delta.json')['target_count']==524
    assert len(catalogue())==25
    live=AtlasObjectBoundSearch()
    try:
        request='Fold statistical measure t264-measure by t264-statistic'
        proposal=live.propose(request)
        goal=proposal['translation']['goal']
        result=live.run(proposal,goal=goal,reviewer='Theory264 main',evidence='final bound live integration',checker_budget=1)
        assert result['status']=='constructed' and result['result']['loss_rank']==1
        forged=json.loads(json.dumps(proposal));forged['question']='forged'
        try:live.run(forged,goal=goal,reviewer='main',evidence='hostile')
        except ValueError:forged_rejected=True
        else:raise AssertionError('mutated live envelope accepted')
    finally:live.close()
    assert snapshot()==tested,'campaign artifacts changed during validation'
    report={'schema':'Theory264Validation-v1','passed':True,'automatic_promotions':0,
        'tested_snapshot':tested,'commands':executions,'unit_tests':55,
        'live_native_status':result['status'],'live_forgery_rejected':forged_rejected,
        'native_catalogue_objects':25,'grammar_length':len(grammar),'coordinate_count':524,
        'source_role_registry':195933,'new_disjoint_rows':27987,
        'atlas_digest':digest_value(atlas),'grammar_digest':digest_value(grammar),
        'publication':{'path':'theory264-publication.json','sha256':file_sha(ROOT/'theory264-publication.json')},
        'elapsed_seconds':time.monotonic()-start,'authority':'checks of stated bounded constructions, not conjecture proof'}
    install('theory264-validation.json',json_data(report));print('PASS',flush=True)

if __name__=='__main__':run()
