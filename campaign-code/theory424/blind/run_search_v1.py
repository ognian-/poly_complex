"""Frozen blind written-retrieval sentinel; no constructors or promotions."""
import hashlib,json,pathlib,sys,time
ROOT=pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'apoly'))
from reviewed_frontier_qualified import QualifiedReviewedFrontier
OUT=pathlib.Path(__file__).resolve().parent
QUERIES=[
 ('classical-hodge','C49 integral symplectic six turns intersection'),
 ('categorical-kahler','moment arity five nonzero g cellular'),
 ('discrete-lie','nonlocal UCP boundary compact shears'),
 ('condensed-perfectoid','integral semilinear normal coefficient crystalline'),
]
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(name,d):
 (OUT/name).write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
config=json.loads((ROOT/'theory423-search-current-v1.json').read_text())
refs=['AGENTS.md','benchmark-halo-protocol.md','search-manual.md','search-current.json','theory423-search-current-v1.json','benchmark-clients/manifest.json','campaign-code/theory423/root/conditioned-halo-v1.json','campaign-code/theory423/runtime/conditioned-halo-v2.json','apoly/reviewed_frontier_qualified.py']
refs += [f'benchmark-clients/{n}-v31.json' for n,q in QUERIES]
refs += [config[k]['path'] for k in ['current_written_atlas','current_written_grammar']]
refs += [config['reviewed_frontier'][k]['path'] for k in ['manifest','current_receiver_qualifications']]
refs += [v['path'] for v in config['reviewed_frontier'].get('operator_dependencies',[])]
head=(ROOT/'.git/HEAD').read_text().strip();commit=(ROOT/'.git'/head[5:]).read_text().strip()
save('input-freeze-v1.json',dict(schema='Theory424BlindInputFreeze-v1',repository_commit=commit,created_utc=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),automatic_promotions=0,pins=[pin(p) for p in sorted(set(refs))],queries=[dict(client_id=n,query=q,limit=4) for n,q in QUERIES],bounds='Four literal current-qualified written queries, display cap4 each; no native route enumeration; current published423 evidence only.'))
owner=QualifiedReviewedFrontier(config,root=ROOT)
try:
 save('search-info-v1.json',owner.info())
 results=[]
 for n,q in QUERIES:
  t=time.monotonic();result=owner.query(q,4);result['client_id']=n;result['elapsed_seconds']=round(time.monotonic()-t,6)
  save('search-'+n+'-v1.json',result)
  results.append(dict(client=n,ids=[m['id'] for m in result['matches']]))
 owner.verify()
 save('search-source-pins-v1.json',dict(schema='Theory424BlindSearchSourcePins-v1',pins=owner._pins,automatic_promotions=0))
 print(json.dumps(results))
finally:owner.close()
