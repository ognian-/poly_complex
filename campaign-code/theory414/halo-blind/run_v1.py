"""Fresh bounded Theory414 blind sentinel; writes only this packet directory."""
from pathlib import Path
import concurrent.futures, datetime, hashlib, json, os, subprocess, sys, time

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASE = '9056be6c15796728de44d4b54763416ec1ea1f48'
CONFIG = 'theory413-search-current-v1.json'
CLI = ['./campaign-code/theory361/run-python.sh', 'apoly/current_atlas_search_389.py', '--config', CONFIG]
CLIENTS = ['classical-hodge', 'categorical-kahler', 'discrete-lie', 'condensed-perfectoid']

def sha(raw): return hashlib.sha256(raw).hexdigest()
def write(name, value):
    p = OUT / name
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.exists(): raise ValueError('Append-only output exists: '+str(p))
    p.write_text(json.dumps(value, indent=2, sort_keys=True)+'\n')
def baseline(path):
    return subprocess.check_output(['git','show',BASE+':'+path],cwd=ROOT)
def pin(path):
    raw = (ROOT/path).read_bytes()
    expected = baseline(path)
    if raw != expected: raise ValueError('Changed baseline dependency: '+path)
    return dict(path=path,bytes=len(raw),sha256=sha(raw),git_commit=BASE)
def run(label, argv):
    before = time.time()
    result = subprocess.run(argv,cwd=ROOT,capture_output=True,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),timeout=240)
    (OUT/'outputs').mkdir(exist_ok=True)
    paths={}
    for kind,raw in [('stdout',result.stdout),('stderr',result.stderr)]:
        p=OUT/'outputs'/(label+'.'+kind+'.txt')
        if p.exists(): raise ValueError('Output exists')
        p.write_bytes(raw)
        paths[kind]=dict(path=str(p.relative_to(ROOT)),bytes=len(raw),sha256=sha(raw))
    receipt=dict(label=label,argv=argv,cwd=str(ROOT),returncode=result.returncode,elapsed_seconds=round(time.time()-before,4),environment_delta={'PYTHONDONTWRITEBYTECODE':'1'},outputs=paths,automatic_promotions=0)
    write('receipts/'+label+'.json',receipt)
    return dict(label=label,returncode=result.returncode,stdout_bytes=len(result.stdout),stderr=result.stderr.decode()[:500])

def initialize():
    config=json.loads(baseline(CONFIG))
    paths=['AGENTS.md','benchmark-halo-protocol.md','search-manual.md',CONFIG,'search-current.json','theory413-search-manual-v1.md','benchmark-clients/manifest-v31.json',*['benchmark-clients/'+c+'-v31.json' for c in CLIENTS],config['current_written_atlas']['path'],config['current_written_grammar']['path'],config['reviewed_frontier']['manifest']['path']]
    snap=[]
    for path in paths:
        p=pin(path); dest=OUT/'snapshots'/path;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(baseline(path));p['snapshot']=str(dest.relative_to(ROOT));snap.append(p)
    extras=[*config['data'].values(),config['data_dependency']['path'],config['reviewed_frontier']['current_receiver_qualifications']['path'],config['checked_source_services']['manifest']['path'],config['checked_source_services']['admission']['path'],config['native_composition_extension']['admission']['path'],'apoly/current_atlas_search_389.py','apoly/theory368_search.py','apoly/reviewed_frontier_qualified.py','apoly/theory389_interval_native.py','apoly/checked_source_service_qualified.py','campaign-code/theory361/run-python.sh','campaign-code/theory358/run-python.sh']
    write('baseline-pins-v1.json',dict(schema='Theory414BlindBaselinePins-v1',baseline_commit=BASE,captured_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),snapshots=snap,dependencies=[pin(p) for p in extras],automatic_promotions=0))
    questions={
      'classical-hodge':'cycle class filtered period rational Chow',
      'categorical-kahler':'off diagonal response native geometric nonlinear moment',
      'discrete-lie':'equivariant chain map measurable boundary apartment globalization',
      'condensed-perfectoid':'solid completed tensor limit exchange finite free',
      'orthogonal-surprise':'Jones planar Markov trace positivity'}
    specs=[json.loads(baseline('benchmark-clients/'+c+'-v31.json')) for c in CLIENTS]
    write('questions-and-bounds-v1.json',dict(schema='Theory414BlindQuestionPortfolio-v1',questions=questions,selection='Client stress tests, obligation statements and forbidden relaxations; surprise selected from the halo protocol outside the four client targets.',reviewed_query_limit=3,exact_output_declaration_limit=16,native_search_max_steps=3,native_checker_budgets=[2,3],service_example_bound='One changed-input complex A-root monodromy request and one wrong-receiver hostile',corpus_reads=0,source_card_queries=0,source_owner_instantiated=False,standing_gates=[{'client_id':s['client_id'],**o} for s in specs for o in s['hard_obligations']],nonclaims=['No new theorem or benchmark discharge','A missing exact output declaration is not exhaustive typed reachability','A top-k retrieval miss is not global absence','Separately callable service is not native composition'],blind_exposure=['Required current manual includes its final administrative successor-count paragraph; its linked successor scope was not opened and no successor recommendations or campaign priorities were read.']))
    tasks=[('info',CLI+['info'])]
    tasks += [('query-'+c,CLI+['query',q,'--reviewed-only','--limit','3']) for c,q in questions.items()]
    tasks += [('grammar-'+o['id'].lower(),CLI+['grammar','--output-sort',o['expected_type'],'--limit','16']) for s in specs for o in s['hard_obligations']]
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
        for result in ex.map(lambda p:run(*p),tasks): print(json.dumps(result),flush=True)

if __name__=='__main__': initialize()
