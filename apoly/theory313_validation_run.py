"""Run all maintained CLI routes on the actual newly published backend."""
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    # This driver itself runs inside the compatibility mount namespace.
    # Children inherit it; nesting the wrapper would require a forbidden unshare.
    launch=[sys.executable]
    base=[*launch,str(ROOT/'apoly/atlas_search.py'),'--config',str(ROOT/'theory313-current-config.json')]
    def ex(name,suffix): return str(ROOT/f'search-examples/t313-{name}-{suffix}.json')
    cases=[('info',['info']),
           ('query',['query','integral Thom cap nonminimal Hom','--limit','2']),
           ('grammar',['grammar','--output-sort','NativeNonTateCrosswiseRecipe','--limit','2']),
           ('coordinates',['coordinates','--id','coord-t313-boundary-energy','--limit','2']),
           ('chart',['chart','--request',str(ROOT/'search-examples/t313-chart.json')]),
           ('interfaces',['interfaces','--output-sort','NativeNonTateCrosswiseRecipe','--given',ex('nontate','inputs'),'--limit','2']),
           ('native',['native','--request',ex('nontate','request'),'--given',ex('nontate','inputs'),
                      '--execute','--goal',ex('nontate','goal'),'--reviewer','Theory313 main',
                      '--evidence','independently reviewed family recipe with locus guards','--checker-budget','1'])]
    def run(item):
        name,args=item
        r=subprocess.run(base+args,cwd=ROOT,text=True,capture_output=True)
        data={'command':base+args,'exit_code':r.returncode,'stderr':r.stderr}
        if r.stdout:
            try:data['response']=json.loads(r.stdout)
            except json.JSONDecodeError:data['stdout']=r.stdout
        install(f'theory313-cli-{name}-v2.json',json_data(data))
        print(name,r.returncode,flush=True)
        assert r.returncode==0,(name,r.stdout[:1000],r.stderr[-1000:])
        return name
    with ThreadPoolExecutor(max_workers=4) as pool:
        done=list(pool.map(run,cases))
    tests=[]
    for pattern in ('test_theory313*.py','test_search_manual.py'):
        args=[*launch,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p',pattern,'-v']
        r=subprocess.run(args,cwd=ROOT,text=True,capture_output=True)
        tests.append({'command':args,'exit_code':r.returncode,'output':r.stdout+r.stderr})
        assert r.returncode==0,tests[-1]
    install('theory313-tests.json',json_data({'schema':'Theory313Tests-v1','runs':tests,
        'earlier_integration_failure':'two frequency hostile fixtures initially shared an append-only address; distinct second address added; no mathematical failure',
        'automatic_promotions':0}))
    formal()
    print('PASS all seven actual CLI commands, focused tests and selective Lean',flush=True)

def formal():
    r=subprocess.run([str(ROOT/'lean-env.sh'),'lake','env','lean','EnvLean/Theory313Hom.lean'],
                     cwd=ROOT,text=True,capture_output=True)
    assert r.returncode==0,r.stdout+r.stderr
    install('theory313-formal.json',json_data({'schema':'Theory313Formal-v1',
        'command':'./lean-env.sh lake env lean EnvLean/Theory313Hom.lean',
        'exit_code':r.returncode,'output':r.stdout+r.stderr,
        'path':'env-lean/EnvLean/Theory313Hom.lean',
        'sha256':file_sha(ROOT/'env-lean/EnvLean/Theory313Hom.lean'),
        'scope':'five generic Hom kernels, not tensor sign derivation or native geometry'}))
    print('PASS five generic Hom Lean kernels',flush=True)

if __name__=='__main__':
    if sys.argv[1:]==['--formal-only']:formal()
    else:build()
