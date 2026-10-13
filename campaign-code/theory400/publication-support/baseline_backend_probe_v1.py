"""Current frozen399 backend against new400 receiver questions; advisory only."""
from runtime_support_v1 import *
from concurrent.futures import ThreadPoolExecutor,as_completed

def freeze():
 cap=json.loads((R/'campaign-code/theory400/prep/predecessor-capture-v1.json').read_bytes());cfg=json.loads(core.read_pin(cap['current_search']));base=['./campaign-code/theory361/run-python.sh',cfg['entrypoint'],'--config',cap['current_search']['path']]
 questions={
 'hodge-cycle-filter':'K3 perfect kernel ch3 Ext2 marked Hodge algebraic cycle',
 'categorical-transport':'whole inverse Gram Hamiltonian moment Lagrangian normal response',
 'arithmetic-cup':'Work2 arithmetic coherent cellular action cup product group correspondence',
 'completed-frobenius':'uniform tail completed cone Frobenius Verschiebung shift solid comparison',
 'memory-minimality':'Work2 Schur projection memory minimal realization controllability',
 'af-block-spectrum':'Cantor Haar AF block heat Mellin inverse square spectral tail'}
 tasks=[dict(id=k,question=q,command=base+['query',q,'--reviewed-only','--limit','3'])for k,q in questions.items()]
 tasks.extend([dict(id='current-info',command=base+['info']),dict(id='supporting-engine-counts',command=['./campaign-code/theory361/run-python.sh','-c',"import sys,json;sys.path.insert(0,'apoly');from theory389_interval_native import engine;e=engine([]);print(json.dumps({'rules':len(e._rules),'interfaces':len(e._interfaces)}))"])])
 save('backend/frozen-suite-v1.json',dict(schema='Theory400ConditionedBackendSuite-v1',tasks=tasks,pins=[cap['current_search'],cap['current_manual'],pin(__file__),pin(cfg['entrypoint']),pin('apoly/policy_bound_search_393.py'),pin('apoly/theory389_interval_native.py')],automatic_promotions=0,scope='Actual frozen399 atlas and grammar, queried toward newly supplied400 targets. Unpublished400 results are not searched or promoted.',native_checker_calls=0))
def run():
 suite=read('backend/frozen-suite-v1.json')
 for ref in suite['pins']:core.read_pin(ref)
 def one(t):
  p=subprocess.run(t['command'],cwd=R,capture_output=True,text=True,timeout=90)
  out=json.loads(p.stdout)if p.stdout else None
  ref=save('backend/outputs/'+t['id']+'.json',dict(command=t['command'],exit_code=p.returncode,output=out,stderr=p.stderr));need(p.returncode==0,t['id']+': '+p.stderr);return dict(id=t['id'],receipt=ref)
 results=[]
 with ThreadPoolExecutor(max_workers=2)as pool:
  for fut in as_completed([pool.submit(one,t)for t in suite['tasks']]):
   r=fut.result();results.append(r);print(r['id'],'PASS',flush=True)
 for ref in suite['pins']:core.read_pin(ref)
 save('backend/results-v1.json',dict(schema='Theory400ConditionedBackendResults-v1',status='PASS',suite=pin(D/'backend/frozen-suite-v1.json'),results=sorted(results,key=lambda r:r['id']),automatic_promotions=0,native_checker_calls=0,receiver_scope=suite['scope']))
if __name__=='__main__':{'freeze':freeze,'run':run}[sys.argv[1]]()
