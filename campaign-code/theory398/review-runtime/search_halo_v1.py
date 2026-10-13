"""Actual frozen-backend recipes and conditioned receiver-local benchmark sentinels."""
from runtime_review_v1 import *
from concurrent.futures import ThreadPoolExecutor, as_completed

QUERIES={
 'classical-hodge':'K3 elliptic donor rational Hodge correspondence cycle',
 'categorical-kahler':'off diagonal response actual categorical carrier Fourier kernel',
 'discrete-lie':'integral arithmetic equivariant chain action homotopy building',
 'condensed-perfectoid':'common denominator tail cone kernel cokernel solid tensor',
 'retained-exact':'t397-finite-perturbation-retained-chain'}

def freeze():
    cp,rows,cap,cfg,old=load()
    base=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','--config',cap['current_search']['path']]
    tasks=[dict(id=k,command=base+['query',v,'--reviewed-only','--limit','4']) for k,v in QUERIES.items()]
    tasks += [dict(id='info',command=base+['info']),
        dict(id='corpus-card',command=[sys.executable,'apoly/corpus_card_search.py','Cantor wavelet conditional expectation','--limit','2']),
        dict(id='supporting-engine-counts',command=['./campaign-code/theory361/run-python.sh','-c',
            "import sys,json;sys.path.insert(0,'apoly');from theory389_interval_native import engine;e=engine([]);print(json.dumps({'rules':len(e._rules),'interfaces':len(e._interfaces)}))"])]
    refs=[cap['current_search'],cap['current_manual'],pin(__file__),pin('apoly/current_atlas_search_389.py'),
          pin('apoly/theory368_search.py'),pin('apoly/theory389_interval_native.py'),pin('apoly/corpus_card_search.py'),
          pin('campaign-code/theory398/blind/advisory-packet-v1.json')]
    save('search-frozen-suite-v1.json',dict(schema='Theory398ConditionedSearchSuite-v1',tasks=tasks,
        pins=refs,automatic_promotions=0,native_checker_calls=0,
        limitation='Frozen397 backend plus separately read398 primary and independent-review evidence; this does not claim398 records are already public.',
        native_replay='Unchanged inherited engines receive a digest/count scope review. Only new candidate checkers are executed; no old mathematical replay ritual.'))
    print('FROZEN',len(tasks),'current-backend/count recipes')

def run():
    f=json.loads((D/'search-frozen-suite-v1.json').read_text())
    for p in f['pins']:core.read_pin(p)
    def one(t):
        p=subprocess.run(t['command'],cwd=R,capture_output=True,text=True,timeout=90)
        out=json.loads(p.stdout) if p.stdout else None
        ref=save('search-outputs/'+t['id']+'.json',dict(command=t['command'],exit_code=p.returncode,output=out,stderr=p.stderr))
        assert p.returncode==0,(t['id'],p.stdout,p.stderr)
        if t['id']=='supporting-engine-counts':assert out==dict(rules=25,interfaces=33)
        return dict(id=t['id'],result=ref)
    results=[]
    with ThreadPoolExecutor(max_workers=3) as pool:
        for fut in as_completed([pool.submit(one,t) for t in f['tasks']]):
            r=fut.result();results.append(r);print(r['id'],'PASS',flush=True)
    for p in f['pins']:core.read_pin(p)
    save('search-results-v1.json',dict(schema='Theory398ConditionedBackendResults-v1',status='PASS',
        suite=pin(D/'search-frozen-suite-v1.json'),results=sorted(results,key=lambda x:x['id']),
        automatic_promotions=0,native_checker_calls=0,new_native_rules=0,new_native_interfaces=0,
        qualification=f['limitation']))

if __name__=='__main__':{'freeze':freeze,'run':run}[sys.argv[1]]()
