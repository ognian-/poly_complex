"""Proportional checks of this campaign's evidence and operational integration."""
import gzip,json,os,re,subprocess,sys
from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory263_live_search import CURRENT,catalogue

def load(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def readrows(p):return [json.loads(x) for x in gzip.decompress((ROOT/p).read_bytes()).splitlines()]

def evidence_snapshot():
    patterns=['theory263*','apoly/theory263*.py','tests/test_theory263*.py',
      'adjudication/theory263/**/*','atlas-deltas/theory263/**/*','halo-deltas/theory263/**/*']
    paths={p.relative_to(ROOT).as_posix() for pattern in patterns for p in ROOT.glob(pattern) if p.is_file()}
    paths|={f'work-{n}.md' for n in range(38531,38579)}
    paths|={'env-lean/EnvLean/Resolvent263.lean','global-relation-complex-roadmap.md'}
    paths-={'theory263-validation.json','theory263-formal-kernel.json','theory263-closure.json'}
    return {p:file_sha(ROOT/p) for p in sorted(paths)}

def build():
    snapshot=evidence_snapshot()
    checks=[]
    def check(name,truth):
        if not truth:raise ValueError(name)
        checks.append({'check':name,'passed':True})
    baseline=load('theory263-baseline.json')
    for p,h in baseline['pins'].items():check('baseline dependency '+p,file_sha(ROOT/p)==h)
    check('baseline ancestry',subprocess.run(['git','merge-base','--is-ancestor',
      'c8c47569e3a0f4c495f30f99e07b3e9d25bd68f9','HEAD'],cwd=ROOT).returncode==0)
    for p,h in load('theory263-search-freeze.json')['pins'].items():check('strategy '+p,file_sha(ROOT/p)==h)
    for name in ('corpus-integration','search-adjudication','policy-readiness','source-search-adjudication'):
        check(name+' no automatic promotion',load('theory263-'+name+'.json')['automatic_promotions']==0)
    for p,h in load('theory263-corpus-integration.json')['pins'].items():check('corpus integration '+p,file_sha(ROOT/p)==h)
    leaf=load('theory263-leaf-information.json')
    for group in ('source_pins','code_pins','argument_pins'):
        for p,h in leaf[group].items():check('leaf information '+p,file_sha(ROOT/p)==h)
    coverage=load('adjudication/theory263/coverage-v1.json')
    old=readrows('adjudication/theory262/operational-records-v1.jsonl.gz')
    new=readrows('adjudication/theory263/new-reviewed-records-v1.jsonl.gz')
    union=readrows(CURRENT['registry'])
    check('disjoint count and prefix',len(old)==139959 and len(new)==27987 and len(union)==167946
      and len({r['id'] for r in union})==len(union) and union[:len(old)]==old and union[len(old):]==new)
    check('coverage scope',coverage['historical_population']==279845 and coverage['remaining']==111899
      and coverage['mathematical_claims_verified']==coverage['generic_bindings_added']==coverage['automatic_promotions']==0)
    check('registry pin',file_sha(ROOT/CURRENT['registry'])==coverage['combined_registry']['sha256'])
    check('three binding rejections',sum(r['source_binding_rejected'] for r in new)==3)
    check('no bulk theorem or binding promotion',all(not r['mathematical_claim_verified'] and not r['executable']
      and not r['native_binding_verified'] and r['automatic_promotions']==0 for r in new))
    byid={r['id']:r for r in new}
    for rid,text in [('coord-t235-base-change','free-k-rank'),('coord-t197-small-diagonal-invariant-chow','non-CM'),
      ('T130-OPEN-01','ConstructChainSemiregularityMatrix')]:
        check('searchable specific interpretation '+rid,text.casefold() in byid[rid]['operative_claim'].casefold())
    check('TL companion retained',any(r['path']=='theory201-tl3-bar-delta0.json' for r in byid['coord-t201-tl-bar']['evidence']))
    check('generic residual extra locator retained',len(byid['T130-OPEN-01']['evidence'])>4)
    am=load(CURRENT['atlas']);atlas=fast_materialize(CURRENT['atlas'])
    check('atlas reconstructed',digest_value(atlas)==am['target_semantic_digest'])
    for c,d in am['deltas'].items():
        check('atlas bytes '+c,file_sha(ROOT/d['path'])==d['file_sha256'])
        check('atlas collection '+c,len(atlas[c])==am['collections'][c]['target_length'] and
          digest_value(atlas[c])==am['collections'][c]['target_collection_digest'])
    gm=load(CURRENT['grammar']);grammar=reconstruct_grammar(CURRENT['grammar'])
    check('grammar reconstructed',len(grammar)==gm['target_length'] and digest_value(grammar)==gm['target_digest'])
    added=grammar[-4:]
    check('four real guarded nonautomatic ports',gm['delta_length']==4 and all(not g['semantic_executable']
      and g['executor'] is None and g['arity']==len(g['input_sorts'])==1 and g['manual_native_api'] for g in added))
    cm=load(CURRENT['coordinates'])
    check('eight coordinates516total',cm['new_count']==8 and cm['target_count']==516)
    check('coordinate bytes',file_sha(ROOT/cm['jsonl'])==cm['jsonl_sha256'])
    for r in cm['records']:
        check('coordinate numeric hash '+r['id'],digest_value(r['values'])==r['raw_value_hash'])
    check('20 named objects',len(catalogue())==20)
    halo=load('theory263-conditioned-halo.json')
    check('fourclients15open',len(halo['clients'])==4 and sum(len(c['obligations']) for c in halo['clients'])==15
      and all(o['status']=='open' for c in halo['clients'] for o in c['obligations']))
    live=load('theory263-live-smoke.json')
    check('actual live feedback',live['constructed']==4 and live['scoped_obstructed']==1 and live['tamper_rejected']
      and live['different_goal_rejected'] and live['unbound_geometry_stays_source_only'])
    search=load('theory263-search-adjudication.json')
    check('14 scoped decisions',len(search['decisions'])==14 and all(c['passed'] for d in search['decisions'] for c in d['checks']))
    contrast=load('theory263-source-search-runs.json')
    check('frozen12question source contrast',len(contrast['differences'])==12 and contrast['changed_questions']==7)
    for n in range(38531,38579):check('Work'+str(n),(ROOT/f'work-{n}.md').is_file())
    for p in ('theory263.md','theory263-live-feedback.md','theory263-leaf-information.md','theory263-leaf-information.json'):
        check('final argument '+p,(ROOT/p).is_file())
    env={**os.environ,'PYTHONPATH':str(ROOT/'apoly')};cmd=[sys.executable,'-m','unittest','discover','-s','tests','-p','test_theory263_*.py']
    r=subprocess.run(cmd,cwd=ROOT,env=env,text=True,capture_output=True)
    check('new exact/hostile tests',r.returncode==0)
    match=re.search(r'Ran (\d+) tests?',r.stderr)
    commands=[{'command':cmd,'exit_code':r.returncode,'test_count':int(match[1]) if match else None,'stdout':r.stdout,'stderr':r.stderr}]
    lean=['./lean-env.sh','lake','env','lean','EnvLean/Resolvent263.lean']
    lr=subprocess.run(lean,cwd=ROOT,text=True,capture_output=True)
    check('Lean noncommutative kernels',lr.returncode==0)
    lp='env-lean/EnvLean/Resolvent263.lean';names=re.findall(r'^theorem (\w+)',(ROOT/lp).read_text(),re.M)
    check('six formal kernels',len(names)==6)
    install('theory263-formal-kernel.json',json_data({'schema':'Theory263FormalKernel-v1','source':pin(lp),
      'command':lean,'exit_code':lr.returncode,'stdout':lr.stdout,'stderr':lr.stderr,'theorems':names,
      'authority':'Lean ring statements only; not analytic completeness, HPL or Chow geometry'}))
    check('whitespace',subprocess.run(['git','diff','--check'],cwd=ROOT).returncode==0)
    check('tested snapshot unchanged',evidence_snapshot()==snapshot)
    result={'schema':'Theory263Validation-v1','passed':True,'checks':checks,'commands':commands,
      'tested_snapshot':snapshot,
      'formal':pin('theory263-formal-kernel.json'),'publication':pin('theory263-publication.json'),
      'automatic_promotions':0,'scope':'new campaign claims, changed integration and necessary source inputs; no blanket historical theorem replay'}
    install('theory263-validation.json',json_data(result))
    print({'passed_checks':len(checks),'new_tests':commands[0]['test_count'],'Lean_kernels':len(names)})

if __name__=='__main__':build()
