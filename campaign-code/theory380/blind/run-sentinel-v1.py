import datetime,hashlib,json,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
BASE=ROOT/'campaign-code/theory380/blind'
def write(name,obj):
 p=BASE/name
 assert not p.exists(), str(p)
 p.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n')
def stamp():return datetime.datetime.now(datetime.timezone.utc).isoformat()
questions=[
 ('classical-hodge','rational Chow cycle class filtered period comparison'),
 ('classical-hodge','algebraic cycle family global span effectivity'),
 ('categorical-kahler','off diagonal response same carrier nonlinear moment'),
 ('categorical-kahler','native geometric morphism categorical Kahler coherence'),
 ('discrete-lie','equivariant chain action building apartment stabilizer'),
 ('discrete-lie','measurable boundary lattice rigidity globalization'),
 ('condensed-perfectoid','finite free comparison chain homotopy Frobenius'),
 ('condensed-perfectoid','solid base change tensor inverse limit perfectoid descent'),
]
write('questions-before-proposals-v1.json',{'schema':'Theory380BlindQuestions-v1','created_utc':stamp(),'origin':'client-spec obligations and existing operator manual only; no campaign scope supplied','queries':[{'id':f'blind-q{i+1}','client':c,'question':q,'limit':4} for i,(c,q) in enumerate(questions)],'automatic_promotions':0})
config=json.loads((BASE/'frozen/search-current.json').read_text())
frontier=json.loads((BASE/'frozen'/config['reviewed_frontier']['manifest']['path']).read_text())
pins={}
for lib in frontier['libraries']:
 for row in json.loads((BASE/'frozen'/lib['records']['path']).read_text())['records']:
  for pin in row['evidence']:
   data=(ROOT/pin['path']).read_bytes()
   assert len(data)==pin['bytes'] and hashlib.sha256(data).hexdigest()==pin['sha256'],pin
   pins[pin['path']]=pin
write('transitive-evidence-pins-v1.json',{'schema':'Theory380BlindEvidencePins-v1','created_utc':stamp(),'purpose':'byte integrity only before retrieval; paper contents not read or interpreted','evidence':list(pins.values()),'automatic_promotions':0})
sys.path.insert(0,str(ROOT/'apoly'))
from reviewed_frontier_search import ReviewedFrontier
owner=ReviewedFrontier(config,root=ROOT)
try:
 for i,(client,q) in enumerate(questions):
  result=owner.query(q,4)
  write(f'query-{i+1}-v1.json',{'client':client,'created_utc':stamp(),'result':result})
  print(json.dumps({'client':client,'query':q,'returned':[x['id'] for x in result['matches']],'eligible':result['eligible_records']}),flush=True)
finally:owner.close()
