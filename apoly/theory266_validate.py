"""Validate new scoped claims and current integration, not historical proof replay."""
import base64,gzip,json,os,re,subprocess,time
from collections import Counter
from hashlib import sha256
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory257_role_kernels import SnapshotSources
from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar
from atlas_delta_adapter import digest_value
from theory266_live_search import CURRENT,catalogue,AtlasObjectBoundSearch,live_implementation_pins
from theory265_live_search import CURRENT as PARENT
from theory266_publication import WORKS
from theory266_search import RULES

def load(p):return json.loads((ROOT/p).read_text())
def pins(mapping):
    if isinstance(mapping,list):mapping={p['path']:p['sha256'] for p in mapping}
    reader=SnapshotSources()
    for p,h in mapping.items():
        actual=sha256(reader._read(p)).hexdigest() if p.startswith('git:') else file_sha(ROOT/p)
        assert actual==h,(p,h,actual)

def snapshot():
    paths={p.relative_to(ROOT).as_posix() for pat in ('theory266*','apoly/theory266*.py',
      'apoly/test_theory266*.py','tests/test_theory266*.py','adjudication/theory266/**/*',
      'atlas-deltas/theory266/**/*','halo-deltas/theory266/**/*','evidence/Theory266-work-*.json')
      for p in ROOT.glob(pat) if p.is_file()}
    paths|={f'work-{i}.md' for i in range(38680,38680+len(WORKS))}
    paths|={'env-lean/EnvLean/Theory266Transport.lean','global-relation-complex-roadmap.md'}
    paths-={'theory266-validation.json','theory266-closure.json'}
    return {p:file_sha(ROOT/p) for p in sorted(paths)}

def retrieval_check():
    envelope=load('theory266-retrieval-run.json')
    raw=gzip.decompress(base64.b64decode(envelope['payload_gzip_base64']))
    assert len(raw)==envelope['uncompressed_bytes'] and sha256(raw).hexdigest()==envelope['uncompressed_sha256']
    run=json.loads(raw);pins(run['pins']);assert run['indexed_records']==223920
    review=load('theory266-retrieval-manual-review.json');ev=load('theory266-retrieval-evaluation.json');pins(ev['pins'])
    counters={a:Counter() for a in ('baseline','intervention')};unique=0;changed=0;cards=0
    for q in run['questions']:
        pool=q['same_candidate_pool'];cards+=len(pool);byid={r['id']:r for r in pool}
        assert len(pool)==64 and len(byid)==64
        assert digest_value(pool)==q['candidate_pool_sha256']
        assert q['baseline']['selected_ids'][:2]==q['intervention']['selected_ids'][:2]
        changed+=q['baseline']['selected_ids']!=q['intervention']['selected_ids']
        labels={r['id']:r for r in review['reviews'][q['id']]}
        union=set(q['baseline']['selected_ids']+q['intervention']['selected_ids'])
        assert set(labels)==union;unique+=len(union)
        for a in counters:
            ids=q[a]['selected_ids'];assert len(ids)==len(set(ids))==4 and set(ids)<=set(byid)
            counters[a].update(labels[i]['outcome'] for i in ids)
        for c in pool:
            assert not c['executable'] and c['automatic_promotions']==0
            pins([c['source']])
    assert cards==768 and changed==9 and unique==60
    for arm,c in counters.items():assert dict(c)==ev['totals'][arm]['outcome_counts']
    assert ev['totals']['baseline']['useful_cards']==13 and ev['totals']['intervention']['useful_cards']==14
    return {'cards':cards,'reviewed_question_card_pairs':unique,'changed_portfolios':changed,
      'useful_cards':[13,14],'scope':'within-run source usefulness; no default policy change or mathematical promotion'}

def run():
    start=time.monotonic();tested=snapshot();executions=[]
    env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONPATH':str(ROOT/'apoly')}
    commands=[['python','-m','unittest','discover','-s','tests','-p','test_theory266*.py','-v'],
      ['python','-m','unittest','test_theory266_ac','test_theory266_solid','-v'],
      ['./lean-env.sh','lake','env','lean','EnvLean/Theory266Transport.lean']]
    for cmd in commands:
        t=time.monotonic();p=subprocess.run(cmd,cwd=ROOT,env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        executions.append({'command':cmd,'exit_code':p.returncode,'elapsed_seconds':time.monotonic()-t,'output':p.stdout})
        print(cmd,p.returncode,flush=True);assert p.returncode==0,p.stdout
    assert 'sorryAx' not in executions[-1]['output']
    units=sum(int(re.search(r'Ran (\d+) tests?',r['output']).group(1)) for r in executions[:2])
    for path,key in [('theory266-ac-v2.json','pins'),('theory266-solid.json','pins'),
      ('theory266-hodge.json','source_pins'),('theory266-bulk-adjudication.json','input_pins'),
      ('theory266-coordinate-erratum.json','source_pins'),('theory266-corpus.json','mirrored_source_pins')]:pins(load(path)[key])
    from theory266_bulk_admission import verify_source_review
    verify_source_review(load('theory266-bulk-source-review.json'))
    search=load('theory266-search-v2.json');e=search['environment']
    for key in ('source_pins','evaluator_pins','question_pins','authority_pins'):pins(e[key])
    assert digest_value(e)==search['environment_digest']
    assert load('theory266-policy-v2.json')['source_search_receipt_canonical_digest']==digest_value(search)
    assert search['status_counts']=={'constructed':10,'no-certificate':11,'budget-stop':2,'unresolved-input':1}
    retrieval=retrieval_check();print('pins and retrieval PASS',flush=True)
    atlas=fast_materialize(CURRENT['atlas']);am=load(CURRENT['atlas'])
    assert digest_value(atlas)==am['target_semantic_digest']
    grammar=reconstruct_grammar(CURRENT['grammar']);gm=load(CURRENT['grammar'])
    assert digest_value(grammar)==gm['target_digest'] and len(grammar)==44450
    rules={r.name:r for r in RULES}
    for row in grammar[-8:]:
        api=row['manual_native_api'];r=rules[api['rule']]
        assert api['kind']=='native-constructor-rule' and api['input_sorts']==list(r.inputs) and api['output_sort']==r.output
        assert row['arity']==len(r.inputs) and row['input_sorts']==list(r.inputs) and row['output_sort']==r.output
        assert not row['semantic_executable'] and row['executor'] is None
        assert row['receipt']['path']=='theory266-search-v2.json';pins([row['receipt']])
    nodes={n['id'] for n in atlas['nodes']};edges={e['id'] for e in atlas['edges']}
    assert all(e['source'] in nodes and e['target'] in nodes for e in atlas['edges'] if e['id'].startswith('t266-e-'))
    assert all(set(c['incidence'])<=edges for c in atlas['higher_cells'] if c['id'].startswith('t266-cell-'))
    for p in load('theory266-publication.json')['parent'].values():pins([p])
    oldids=set();newids=set();rejected=Counter()
    with gzip.open(ROOT/PARENT['registry'],'rt') as before,gzip.open(ROOT/CURRENT['registry'],'rt') as after:
        for line in before:
            old=json.loads(line);assert old==json.loads(next(after));oldids.add(old['id'])
        assert len(oldids)==223920
        for line in after:
            row=json.loads(line);rid=row['id'];assert rid not in oldids and rid not in newids
            assert row['automatic_promotions']==0 and not row['mathematical_claim_verified'] and not row['executable']
            newids.add(rid)
            if 'rejected' in row['disposition']:rejected[row['disposition']]+=1
    assert len(newids)==27987
    assert rejected=={'rejected-source-binding':5,'rejected-source-interpretation':1}
    cm=load(CURRENT['coordinates']);assert cm['target_count']==539 and cm['new_count']==7
    assert file_sha(ROOT/cm['jsonl'])==cm['jsonl_sha256']
    for c in cm['records']:
        assert digest_value(c['values'])==c['raw_value_hash']
        p=c['provenance'];pins([{k:p[k] for k in ('path','sha256')},p['argument'],p['adjudication']])
        raw=dict(c);h=raw.pop('semantic_hash');assert digest_value(raw)==h
    err=atlas['rejected_coordinate_interpretations'][-1]
    assert err['id']=='coord-t235-transient-cycle' and err['same_mathematical_carrier'] is False
    for i in range(38680,38680+len(WORKS)):
        r=load(f'evidence/Theory266-work-{i}-v1.json');assert r['work']==i;pins([r['source'],r['main_adjudication']])
    halo=load('theory266-conditioned-halo.json')
    assert sum(len(c['obligations']) for c in halo['clients'])==15
    assert all(o['status']=='open' for c in halo['clients'] for o in c['obligations'])
    assert len(catalogue())==39;print('publication and registry PASS',flush=True)
    live=AtlasObjectBoundSearch();live_results=[]
    try:
        assert set(live_implementation_pins())<=set(live._pins)
        for p in ('apoly/theory265_live_search.py','apoly/theory260_search.py','apoly/theory258_search.py'):
            assert p in live._pins
        for q in ('Transfer the detector t266-pairing with t266-detector',
                  'Acquire and compile the raw AC presentation t266-raw-AC'):
            proposal=live.propose(q);goal=proposal['translation']['goal']
            result=live.run(proposal,goal=goal,reviewer='Theory266 main',
              evidence='current-atlas final native integration',checker_budget=2)
            assert result['status']=='constructed' and result['checker_calls']==2
            assert len(result['events'])==2
            if 'detector' in q:assert result['result']['detected']==['0','1']
            else:assert result['result']['certificate']['target']==[]
            live_results.append({'question':q,'status':result['status'],'checker_calls':result['checker_calls'],
              'rules':[e['step']['rule'] for e in result['events']],'receipt_canonical_digest':digest_value(result)})
        forged=json.loads(json.dumps(proposal));forged['question']='forged'
        try:live.run(forged,goal=goal,reviewer='main',evidence='hostile')
        except ValueError:forgery_rejected=True
        else:raise AssertionError('mutated live envelope accepted')
        for index in (live.source.metadata,live.source.reviewed):
            assert index.rows['coord-t235-transient-cycle']['source_interpretation_warning']['decision']=='rejected-source-interpretation'
    finally:live.close()
    assert snapshot()==tested,'campaign artifacts changed during validation'
    report={'schema':'Theory266Validation-v1','passed':True,'automatic_promotions':0,'tested_snapshot':tested,
      'commands':executions,'unit_tests':units,'lean_theorems':3,'live_native_results':live_results,
      'live_forgery_rejected':forgery_rejected,'native_catalogue_objects':39,'grammar_length':len(grammar),
      'coordinate_count':539,'source_role_registry':251907,'new_disjoint_roles':27987,
      'source_role_rejections':dict(rejected),'retrieval':retrieval,
      'atlas_digest':digest_value(atlas),'grammar_digest':digest_value(grammar),
      'elapsed_seconds':time.monotonic()-start,'authority':'new bounded constructions and integration; not conjecture proofs'}
    install('theory266-validation.json',json_data(report));print('PASS',flush=True)

if __name__=='__main__':run()
