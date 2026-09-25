"""Targeted final validation of new claims, interfaces and append-only publication."""
import gzip,json,os,re,subprocess,sys
from hashlib import sha256
from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory262_live_search import CURRENT,catalogue

def load(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    checks=[]
    def check(name,truth):
        assert truth,name
        checks.append({'check':name,'passed':True})
    baseline=load('theory262-baseline.json')
    for p,h in baseline['pins'].items():check('baseline dependency '+p,file_sha(ROOT/p)==h)
    check('baseline remains ancestor',subprocess.run(['git','merge-base','--is-ancestor',baseline['baseline'],'HEAD'],cwd=ROOT).returncode==0)
    for p,h in load('theory262-search-freeze-v2.json')['pins'].items():check('current strategy '+p,file_sha(ROOT/p)==h)
    filtered=load('theory262-filtered-v2.json')
    for k in ('code_pins','source_pins'):
        for p,h in filtered[k].items():check('filtered evidence '+p,file_sha(ROOT/p)==h)
    check('filtered proof pin',filtered['argument_pin']==file_sha(ROOT/'theory262-filtered.md'))
    for source in load('theory262-corpus-review.json')['sources']:
        for prefix in ('archive','tex'):
            if prefix+'_path' in source:
                check('corpus '+source[prefix+'_path'],file_sha(ROOT/source[prefix+'_path'])==source[prefix+'_sha256'])
    coverage=load('adjudication/theory262/coverage-v1.json')
    check('combined registry pin',file_sha(ROOT/CURRENT['registry'])==coverage['combined_registry']['sha256'])
    with gzip.open(ROOT/CURRENT['registry'],'rt') as f:ids=[json.loads(line)['id'] for line in f]
    check('139959 unique reviewed source roles',len(ids)==len(set(ids))==139959)
    delta=[json.loads(s) for s in gzip.decompress((ROOT/'adjudication/theory262/source-role-delta.jsonl.gz').read_bytes()).splitlines()]
    check('24 source reviews not theorem or executable promotion',len(delta)==24 and all(not r['mathematical_claim_verified'] and not r['executable'] and r['automatic_promotions']==0 for r in delta))
    check('source review argument pin',coverage['review_argument_sha256']==file_sha(ROOT/'theory262-source-review.md'))
    am=load(CURRENT['atlas']);atlas=fast_materialize(CURRENT['atlas'])
    check('atlas reconstructed digest',digest_value(atlas)==am['target_semantic_digest'])
    for c,d in am['deltas'].items():
        check('atlas delta '+c,file_sha(ROOT/d['path'])==d['file_sha256'])
        check('atlas collection count '+c,len(atlas[c])==am['collections'][c]['target_length'])
        check('atlas collection digest '+c,digest_value(atlas[c])==am['collections'][c]['target_collection_digest'])
    gm=load(CURRENT['grammar']);grammar=reconstruct_grammar(CURRENT['grammar'])
    check('grammar digest',digest_value(grammar)==gm['target_digest'])
    added=grammar[-17:]
    check('17 new guarded declarations',len(grammar)==gm['target_length'] and all(not g['semantic_executable'] and g['executor'] is None for g in added))
    hist=next(g for g in added if g['name']=='Theory262[historical-semstable]')
    check('historical ID remains provenance, not sort',hist['source_occurrence']=='P44275' and hist['input_sorts']==['T262[HistoricalSemistableModelEvidence]'])
    cm=load(CURRENT['coordinates'])
    check('six new coordinates and508 total',cm['new_count']==6 and cm['target_count']==508)
    check('coordinate bytes',file_sha(ROOT/cm['jsonl'])==cm['jsonl_sha256'])
    r=next(r for r in cm['records'] if r['id']=='coord-t262-three-term')
    check('free ranks over truncated polynomial ring',r['coefficient']=='Q[t]/(t^A), A a positive integer' and r['values']==[1,2,1])
    check('15 named native catalogue objects',len(catalogue())==15)
    halo=load('theory262-conditioned-halo.json')
    check('15 benchmark hard gates remain open',sum(len(c['obligations']) for c in halo['clients'])==15 and all(o['status']=='open' for c in halo['clients'] for o in c['obligations']) and halo['hard_obligations_discharged']==0)
    live=load('theory262-live-smoke.json')
    check('live native/source separation and tamper rejection',live['constructed']==5 and live['tamper_rejected'] and live['different_goal_rejected'] and live['unbound_geometry_stays_source_only'])
    search=load('theory262-search-adjudication.json')
    check('14 exact scoped adjudications',len(search['decisions'])==14 and all(c['passed'] for d in search['decisions'] for c in d['checks']))
    for n in range(38491,38531):check('Work '+str(n),(ROOT/f'work-{n}.md').is_file())
    env={**os.environ,'PYTHONPATH':str(ROOT/'apoly')};commands=[]
    for pattern in ('test_theory262_*.py','test_theory261_search.py'):
        cmd=[sys.executable,'-m','unittest','discover','-s','tests','-p',pattern]
        r=subprocess.run(cmd,cwd=ROOT,env=env,text=True,capture_output=True)
        check('exact tests '+pattern,r.returncode==0)
        match=re.search(r'Ran (\d+) tests?',r.stderr)
        commands.append({'command':cmd,'exit_code':r.returncode,'test_count':int(match[1]) if match else None,'stdout':r.stdout,'stderr':r.stderr})
    cmd=['./lean-env.sh','lake','env','lean','EnvLean/FilteredSPC262.lean']
    r=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True)
    check('Lean additive transport kernel',r.returncode==0)
    path='env-lean/EnvLean/FilteredSPC262.lean';text=(ROOT/path).read_text()
    theorems=re.findall(r'^theorem (\w+)',text,re.M)
    check('eight explicit Lean lemmas',len(theorems)==8)
    formal={'schema':'Theory262FormalKernel-v1','command':cmd,'exit_code':r.returncode,
      'stdout':r.stdout,'stderr':r.stderr,'source':pin(path),'theorems':theorems,
      'authority':'Lean kernel-checked additive transport statements only',
      'nonclaims':['not HPL or analytic completeness','not global Hodge or a geometric cycle proof']}
    install('theory262-formal-kernel.json',json_data(formal))
    receipt={'schema':'Theory262Validation-v1','passed':True,'checks':checks,'commands':commands,
      'formal':pin('theory262-formal-kernel.json'),'current_publication':pin('theory262-publication-v2.json'),
      'automatic_promotions':0,'scope':'new evidence and necessary unchanged dependencies; no ritual historical replay',
      'historical_limit':'pre-history-repair filtered code bytes unavailable; original receipt remains superseded and is not represented as replayable'}
    install('theory262-validation.json',json_data(receipt))
    print({'passed_checks':len(checks),'test_counts':[c['test_count'] for c in commands],'Lean_theorems':len(theorems)})

if __name__=='__main__':build()
