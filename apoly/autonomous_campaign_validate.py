"""Execute bounded campaign tests and CLI, then pin append-only closure.

This validates actual receipts and publication mechanics, not deeper claims
beyond the main-reviewed written arguments and supplied local checkers.
"""
import argparse
import importlib
import json
import re
import subprocess
import sys
from time import perf_counter
from theory257_adjudication import ROOT, file_sha, install, json_data
from theory329_validation_run import run_command, passed_command

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def need(c,m):
    if not c:raise ValueError(m)

def validate(n):
    tag=f'theory{n}';spec=read(tag+'-publication-spec.json');pub=read(tag+'-publication.json')
    cfg=read(tag+'-current-config.json');paths=set()
    for pattern in (tag+'*.md',tag+'*.json',tag+'*.jsonl'):
        paths.update(str(p.relative_to(ROOT)) for p in ROOT.glob(pattern))
    paths.update(str(p.relative_to(ROOT)) for p in (ROOT/'apoly').glob(tag+'*.py'))
    paths.update(str(p.relative_to(ROOT)) for p in (ROOT/'tests').glob('test_'+tag+'*.py'))
    paths.update(str(p.relative_to(ROOT)) for p in (ROOT/'search-examples').glob(f't{n}-*.json'))
    paths.update(('search-current.json','search-manual.md','global-relation-complex-roadmap.md',
       'apoly/autonomous_campaign_publication.py','apoly/autonomous_campaign_review.py',
       'apoly/autonomous_campaign_validate.py',f'env-lean/EnvLean/Theory{n}Core.lean'))
    before=[pin(p) for p in sorted(paths)];start=perf_counter()
    need(cfg==read('search-current.json'),'current configuration drift')
    need((ROOT/(tag+'-search-manual-snapshot.md')).read_bytes()==(ROOT/'search-manual.md').read_bytes(),'manual drift')
    runs=[];tests=0
    for p in sorted((ROOT/'tests').glob('test_'+tag+'*.py')):
        r=run_command(p.name,[sys.executable,'-m','unittest','discover','-s',str(p.parent),'-p',p.name,'-v'])
        passed_command(r);m=re.search(r'Ran (\d+) tests?\b',r['output'])
        need(m and r['output'].rstrip().endswith('OK'),'test result/inventory missing')
        r['observed_tests']=int(m[1]);tests+=int(m[1]);runs.append(r)
    formal=f'env-lean/EnvLean/Theory{n}Core.lean';src=(ROOT/formal).read_text()
    kernels=re.findall(r'^theorem\s+(\w+)',src,re.MULTILINE)
    need(kernels and not re.search(r'\bsorry\b|Prop\s*:=\s*True',src),'formal authority')
    lean=run_command('selective-Lean',[str(ROOT/'lean-env.sh'),'lake','env','lean',f'EnvLean/Theory{n}Core.lean'])
    passed_command(lean);need('sorryAx' not in lean['output'],'sorry axiom')
    reported=re.findall(rf"(?:'|\b)Theory{n}\.(\w+)(?:'|\b) (?:depends on axioms:|does not depend on any axioms)",lean['output'])
    need(reported==kernels,'formal report inventory')
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from atlas_delta_adapter import digest_value
    old=fast_materialize(pub['parent']['atlas']);new=fast_materialize(pub['current']['atlas'])
    for col in ('nodes','edges','higher_cells','proof_routes','residual_signatures'):
        need(new[col][:len(old[col])]==old[col],'changed atlas prefix '+col)
        need(len(new[col])-len(old[col])==pub['new_counts'][col],'atlas delta count '+col)
    og=reconstruct_grammar(pub['parent']['grammar']);ng=reconstruct_grammar(pub['current']['grammar'])
    need(ng[:len(og)]==og and len(ng)-len(og)==pub['grammar_added'],'grammar prefix/count')
    cm=read(pub['current']['coordinates'])
    for c in cm['records']:
        core={k:v for k,v in c.items() if k!='semantic_hash'}
        need(digest_value(core)==c['semantic_hash'],'coordinate semantic hash')
        need(digest_value(c['values'])==c['raw_value_hash'],'coordinate value hash')
    cli=[]
    entry=str(ROOT/cfg['entrypoint']);config=str(ROOT/(tag+'-current-config.json'))
    modes=[('info',['info']),('query',['query',spec['title'],'--limit','2']),
       ('grammar',['grammar','--output-sort',spec['components'][0]['output_sort'],'--limit','2']),
       ('coordinates',['coordinates','--id',f'coord-t{n}-'+spec['coordinates'][0]['slug'],'--limit','2']),
       ('chart',['chart','--request',str(ROOT/'search-examples/t324-chart.json')])]
    native=read(tag+'-native-probes.json')
    for e in native['events']+native['hostiles']:
        pref=str(ROOT/e['prefix']);budget='0' if e['label'].endswith('zero-budget') else '1'
        modes.append(('native-'+e['label'],['native','--request',pref+'-request.json',
          '--given',pref+'-inputs.json','--execute','--goal',pref+'-goal.json',
          '--reviewer',f'Theory{n} main','--evidence','reviewed literal receiver; exact local proof with retained debt',
          '--checker-budget',budget]))
    for name,args in modes:
        r=run_command(name,[sys.executable,entry,'--config',config]+args);passed_command(r)
        obj=json.loads(r['stdout']);need(obj['data']==cfg['data'] and obj['backend']==cfg['backend'],'CLI routing')
        need(obj['automatic_promotions']==0 and obj['atlas_mutated'] is False,'CLI authority')
        if name.startswith('native-'):
            e=next(x for x in native['events']+native['hostiles'] if name=='native-'+x['label'])
            need(obj['result']['result']['status']==e['probe']['status'],'native outcome drift')
            if e['probe']['status']=='constructed':need(obj['result']['result']['result']==e['probe']['result'],'native value drift')
        r['response']=obj;cli.append(r)
    need(all(file_sha(ROOT/p['path'])==p['sha256'] for p in before),'source changed during validation')
    m=importlib.import_module(tag+'_interfaces');m.pins()
    from theory323_cache import ManagedAtlasCache
    cache=ManagedAtlasCache()
    with cache._locked():entries,size=cache._inventory()
    need(not str(cache.root).startswith('/tmp/') and size<=cache.max_bytes and len(entries)<=cache.max_snapshots,'cache cap')
    result={'schema':f'Theory{n}Validation-v1','status':'passed','wall_seconds':perf_counter()-start,
       'publication':pin(tag+'-publication.json'),'tests':runs,'Python_tests':tests,
       'formal_kernels':kernels,'formal_run':lean,'actual_CLI_recipes':len(cli),'CLI':cli,
       'cache':{'root':str(cache.root),'bytes':size,'snapshots':len(entries)},
       'source_pins':before,'automatic_promotions':0,
       'authority':'executed finite checks, main written proofs, source guards and selective kernels remain distinct'}
    install(tag+'-validation.json',json_data(result));print('PASS executed validation',n,tests,'tests',len(cli),'CLI',flush=True)

def close(n):
    tag=f'theory{n}';v=read(tag+'-validation.json')
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    need(subprocess.check_output(['git','show',head+':'+tag+'-validation.json'],cwd=ROOT)==(ROOT/(tag+'-validation.json')).read_bytes(),'commit validation before closure')
    need(v['status']=='passed' and v['automatic_promotions']==0,'validation boundary')
    for r in v['source_pins']:need(file_sha(ROOT/r['path'])==r['sha256'],'changed validated input '+r['path'])
    spec=read(tag+'-publication-spec.json')
    need((ROOT/(tag+'-successor-seed.md')).is_file(),'missing result-driven successor')
    result={'schema':f'Theory{n}Closure-v1','validated_commit':head,
      'baseline':pin(tag+'-baseline.json'),'validation':pin(tag+'-validation.json'),
      'synthesis':pin(tag+'.md'),'successor':pin(tag+'-successor-seed.md'),
      'main_review':pin(tag+'-main-integration.md'),'work_range':[spec['first_work'],spec['first_work']+len(spec['works'])-1],
      'bounded_requested_scope_complete':True,'standing_hard_gates_open':15,'automatic_promotions':0,
      'recurrent_lanes':{'blind_halo':'fresh frozen four-client packet',
        'conditioned_halo':'scoped delta or compact no-change, no global discharge',
        'corpus':'post-blind read-only pinned mechanism intake',
        'orthogonal_review':'receiver-local peer and main skeptical adjudication',
        'trajectory':'grouped deterministic evaluation; training no-op/readiness closed',
        'search':'prospective contacts and bounded post-proof execution separated',
        'selective_formal':'stable algebraic kernels only'}}
    install(tag+'-closure.json',json_data(result));print('PASS closure',n,head,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('theory',type=int);p.add_argument('action',choices=('validate','close'))
    a=p.parse_args();globals()[a.action](a.theory)
