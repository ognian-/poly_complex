"""Validate new mathematics, explicit binding and append-only integration."""
import gzip,json,os,re,subprocess,time,sys
from collections import Counter
from hashlib import sha256
from copy import deepcopy
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory257_role_kernels import SnapshotSources
from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar
from atlas_delta_adapter import digest_value
from theory267_live_search import CURRENT,catalogue,AtlasObjectBoundSearch,live_implementation_pins
from theory266_live_search import CURRENT as PARENT
from theory267_publication import WORKS
from theory267_search import RULES,engine
from theory267_retrieval import choose

WRAP='/home/ogi-agent/.local/bin/glibc-local-run'
PYTHON='/home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python'
def load(p):return json.loads((ROOT/p).read_text())
def pins(mapping):
    if isinstance(mapping,list):mapping={p['path']:p['sha256'] for p in mapping}
    reader=SnapshotSources()
    for p,h in mapping.items():
        actual=sha256(reader._read(p)).hexdigest() if p.startswith('git:') else file_sha(ROOT/p)
        assert actual==h,(p,h,actual)

def snapshot():
    paths={p.relative_to(ROOT).as_posix() for pat in ('theory267*','apoly/theory267*.py',
      'apoly/test_theory267*.py','tests/test_theory267*.py','adjudication/theory267/**/*',
      'atlas-deltas/theory267/**/*','halo-deltas/theory267/**/*','evidence/Theory267-work-*.json')
      for p in ROOT.glob(pat) if p.is_file()}
    paths|={f'work-{i}.md' for i in range(38720,38720+len(WORKS))}
    paths|={'env-lean/EnvLean/Theory267Support.lean','global-relation-complex-roadmap.md'}
    paths-={'theory267-validation.json','theory267-closure.json'}
    return {p:file_sha(ROOT/p) for p in sorted(paths)}

def retrieval_check():
    cfg=load('theory267-retrieval-freeze.json');pins(cfg['pins'])
    run=json.loads(gzip.decompress((ROOT/'theory267-retrieval-run.json.gz').read_bytes()))
    assert run['freeze_sha256']==file_sha(ROOT/'theory267-retrieval-freeze.json')
    assert run['indexed_records']==251907 and len(run['questions'])==8
    before=after=0;union=set()
    for q in run['questions']:
        assert digest_value(q['pool'])==q['pool_digest']
        chosen,trace=choose(q['pool'],q['anchors'])
        assert [r['id'] for r in chosen]==q['intervention_ids'] and trace==q['trace']
        assert q['baseline_ids']==[r['id'] for r in q['pool'][:4]]
        before+=len(q['baseline_ids']);after+=len(chosen)
        union.update(q['baseline_ids']+q['intervention_ids'])
        for c in q['pool']:assert not c['executable'] and c['automatic_promotions']==0
    assert (before,after,len(union))==(32,23,37)
    review=load('theory267-retrieval-independent-review.json');pins(review['input_pins']);pins(review['source_pins'])
    assert review['all37_registry_projection_fields_and_source_hashes_match'] is True
    return {'queries':8,'baseline_cards':32,'intervention_cards':23,'distinct_reviewed_cards':37,
      'decision':'anchor portfolio not deployed; deterministic summation only','no_performance_claim':True}

def run():
    start=time.monotonic();tested=snapshot();executions=[]
    env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONPATH':str(ROOT/'apoly')}
    # Already inside the SETUP glibc wrapper; nested unshare is prohibited.
    commands=[[sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_theory267*.py','-v'],
      [sys.executable,'-m','unittest','test_theory267_ac','test_theory267_solid','-v']]
    for cmd in commands:
        t=time.monotonic();p=subprocess.run(cmd,cwd=ROOT,env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        executions.append({'command':cmd,'exit_code':p.returncode,'elapsed_seconds':time.monotonic()-t,'output':p.stdout})
        print(cmd[-3:],p.returncode,flush=True);assert p.returncode==0,p.stdout
    lean=load('theory267-lean-build.json');pins(lean['pins'])
    assert lean['exit_code']==0 and 'sorryAx' not in lean['output']
    executions.append(lean)
    units=sum(int(re.search(r'Ran (\d+) tests?',r['output']).group(1)) for r in executions[:2])
    for path,key in [('theory267-ac-v3.json','pins'),('theory267-bulk-adjudication.json','input_pins'),
      ('theory267-corpus.json','mirrored_source_pins')]:pins(load(path)[key])
    search=load('theory267-search-v3.json');pins(search['implementation_pins']);pins(search['freeze_pins'])
    assert search['status_counts']=={'constructed':12,'no-certificate':9,'budget-stop':3}
    assert search['primary_checker_calls']==33 and search['feedback']['calls']==3
    assert all(r['rejected'] for r in search['mutations'])
    policy=load('theory267-policy.json');assert policy['source_search_receipt_canonical_digest']==digest_value(search)
    assert len(policy['trajectories'])==26 and policy['trained_models']==0 and not policy['training_readiness']
    for key in ('implementation_pins','freeze_pins','authority_pins'):pins(policy['environment'][key])
    retrieval=retrieval_check();print('new tests and input pins PASS',flush=True)
    atlas=fast_materialize(CURRENT['atlas']);am=load(CURRENT['atlas']);assert digest_value(atlas)==am['target_semantic_digest']
    assert am['parent_manifest']=='atlas-deltas/theory267/atlas/manifest.json'
    assert all(d['record_count']==0 for d in am['deltas'].values()) and len(am['deltas'])==5
    grammar=reconstruct_grammar(CURRENT['grammar']);gm=load(CURRENT['grammar'])
    assert digest_value(grammar)==gm['target_digest'] and len(grammar)==44457
    rules={r.name:r for r in RULES}
    for row in grammar[-7:]:
        api=row['manual_native_api'];r=rules[api['rule']]
        assert api['input_sorts']==list(r.inputs) and api['output_sort']==r.output
        assert row['arity']==len(r.inputs) and row['input_sorts']==list(r.inputs) and row['output_sort']==r.output
        assert not row['semantic_executable'] and row['executor'] is None;pins([row['receipt']])
    nodes={n['id'] for n in atlas['nodes']};edges={e['id'] for e in atlas['edges']}
    assert all(e['source'] in nodes and e['target'] in nodes for e in atlas['edges'] if e['id'].startswith('t267-e-'))
    assert all(set(c['incidence'])<=edges for c in atlas['higher_cells'] if c['id'].startswith('t267-cell-'))
    for p in load('theory267-publication-v3.json')['parent'].values():pins([p])
    oldids=set();newids=set();rejected=Counter()
    with gzip.open(ROOT/PARENT['registry'],'rt') as before,gzip.open(ROOT/CURRENT['registry'],'rt') as after:
        for line in before:
            old=json.loads(line);assert line==next(after);oldids.add(old['id'])
        assert len(oldids)==251907
        for line in after:
            row=json.loads(line);rid=row['id'];assert rid not in oldids and rid not in newids
            assert row['automatic_promotions']==0 and not row['mathematical_claim_verified'] and not row['executable']
            newids.add(rid)
            if 'rejected' in row['disposition']:rejected[row['disposition']]+=1
    assert len(newids)==27938 and rejected=={'rejected-source-binding':6}
    cm=load(CURRENT['coordinates']);assert cm['target_count']==548 and cm['new_count']==9
    assert file_sha(ROOT/cm['jsonl'])==cm['jsonl_sha256']
    for c in cm['records']:
        assert digest_value(c['values'])==c['raw_value_hash']
        p=c['provenance'];pins([{k:p[k] for k in ('path','sha256')},p['argument'],p['adjudication']])
        raw=dict(c);h=raw.pop('semantic_hash');assert digest_value(raw)==h
    supplement=load('theory267-coordinate-bindings.json');pins([supplement['main_argument']])
    for row in supplement['bindings']:
        pins([row['source']]);c=next(c for c in cm['records'] if c['id']==row['id']);assert c['values']==row['values']
    assert len(supplement['bindings'])==2
    for i in range(38720,38720+len(WORKS)):
        r=load(f'evidence/Theory267-work-{i}-v1.json');assert r['work']==i;pins([r['source'],r['main_adjudication']])
    halo=load('theory267-conditioned-halo.json')
    assert sum(len(c['obligations']) for c in halo['clients'])==15
    assert all(o['status']=='open' for c in halo['clients'] for o in c['obligations'])
    assert len(catalogue())==46;print('atlas, grammar and historical registry PASS',flush=True)
    # Historical malformed catalogue is a preserved negative control.
    old=load('theory267-native-objects.json')['objects'][:2]
    for row in old:
        runner=engine([{k:row[k] for k in ('id','type','value')}]);tr=runner.translate('Check support descent '+row['id'])
        result=runner.search(tr['goal'],reviewer='main',evidence='catalogue shape hostile',checker_budget=2)
        assert result['status']=='no-certificate'
    live=AtlasObjectBoundSearch();live_results=[]
    try:
        assert len(live.native._rules)==69 and len(live.native._interfaces)==75
        assert len(live.source.reviewed.rows)==279845
        assert set(live_implementation_pins())<=set(live._pins)
        for q,expected_calls in (
          ('Find lost support t267-support-loss',2),
          ('Check support descent t267-support-descends',1),
          ('Classify polynomial localization t267-nonunit',1),
          ('Classify polynomial localization t267-unit',1),
          ('Find coefficient growth for t267-nonunit with t267-coefficient',2),
          ('Check exact AC mask t267-native-mask',2),
          ('Expose and compile AC t267-native-exposure',1)):
            proposal=live.propose(q);goal=proposal['translation']['goal']
            result=live.run(proposal,goal=goal,reviewer='Theory267 main',evidence='current-atlas full native integration',checker_budget=2)
            assert result['status']=='constructed' and result['checker_calls']==expected_calls,(q,result)
            live_results.append({'question':q,'status':result['status'],'checker_calls':result['checker_calls'],
              'rules':[e['step']['rule'] for e in result['events']],'result':result['result'],
              'receipt_canonical_digest':digest_value(result)})
        forged=deepcopy(proposal);forged['question']='forged'
        try:live.run(forged,goal=goal,reviewer='main',evidence='hostile')
        except ValueError:forgery_rejected=True
        else:raise AssertionError('mutated live envelope accepted')
        for index in (live.source.metadata,live.source.reviewed):
            assert index.rows['coord-t235-transient-cycle']['source_interpretation_warning']['decision']=='rejected-source-interpretation'
        for row in supplement['bindings']:
            assert live.source.metadata.rows[row['id']]['coordinate_binding_supplement']==row
    finally:live.close()
    assert snapshot()==tested,'campaign artifacts changed during validation'
    report={'schema':'Theory267Validation-v1','passed':True,'automatic_promotions':0,'tested_snapshot':tested,
      'commands':executions,'unit_tests':units,'lean_theorems':4,'live_native_results':live_results,
      'live_forgery_rejected':forgery_rejected,'native_catalogue_objects':46,'grammar_length':len(grammar),
      'coordinate_count':548,'source_role_registry':279845,'new_disjoint_roles':27938,
      'source_role_rejections':dict(rejected),'retrieval':retrieval,
      'atlas_digest':digest_value(atlas),'grammar_digest':digest_value(grammar),
      'elapsed_seconds':time.monotonic()-start,'authority':'new bounded constructions and integration; no hard conjecture discharged'}
    install('theory267-validation.json',json_data(report));print('PASS',flush=True)

if __name__=='__main__':run()
