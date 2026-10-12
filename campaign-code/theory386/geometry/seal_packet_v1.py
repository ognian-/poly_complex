from pathlib import Path
import hashlib,json,gzip,ast
P=Path(__file__).parent
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):(P/n).write_text(json.dumps(x,indent=2))
# Final proof edits must update the candidate proof digest before freezing.
c=json.loads((P/'candidate-records-v1.json').read_text())
for r in c['rows']:r['written_proof']=pin(P/'primary-proofs-v1.md')
save('candidate-records-v1.json',c)
reads=json.loads((P/'literal-source-reads-v1.json').read_text());sources={x['path']:dict(path=x['path'],bytes=x['bytes'],sha256=x['sha256'])for x in reads}
save('source-read-receipts-v1.json',dict(sources=list(sources.values()),exact_ranges_and_excerpts=pin(P/'literal-source-reads-v1.json'),read_only_mirrors=True,primary_web_source=dict(url='https://stacks.math.columbia.edu/tag/03PK',purpose='Prime-to-characteristic Kummer exact sequence; source scoped standard algebraic fact'),automatic_promotions=0))
deps=['campaign-code/theory385/geometry/cm11_blocks_v1.py','apoly/theory348_integral.py','campaign-code/theory385/geometry/k3-actual-curve-marking-v1.json','theory329-scroll-receiver.json','campaign-code/theory361/run-python.sh','campaign-code/theory386/continuity-prep/read_inventory_v1.py','campaign-code/theory386/continuity-prep/adapter-input-v2.json','apoly/reviewed_frontier_search.py','apoly/corpus_card_search.py']
# Literal mathematical imports, distinct from executable module dependencies.
proofinputs=[]
for n in ('campaign-code/theory372/geometry','campaign-code/theory373/geometry','campaign-code/theory374/geometry','campaign-code/theory383/geometry','campaign-code/theory384/geometry','campaign-code/theory385/geometry'):
 d=Path(n)
 for q in d.glob('*'):
  if q.is_file() and any(s in q.name for s in ['CM15-principal3','CM15-explicit-both-switch','CM15-common-arithmetic-Schwartz','primary-proofs-v1.md','k3-actual-curve-marking','source-read-receipts']):proofinputs.append(pin(q))
save('transitive-dependencies-v1.json',dict(executable_external_dependencies=[pin(p)for p in deps],mathematical_inputs=proofinputs,source_dependencies=list(sources.values()),standard_runtime=['Python3 standard library','SageMath via pinned launcher for Sage research scripts'],public_service='marked_ghost_v1.py imports only Python standard library',automatic_promotions=0))
rootextra=['campaign-code/theory386/root/retraction-transport/proof-v1.md','campaign-code/theory386/root/retraction-transport/formal-receipt-v1.json','env-lean/EnvLean/Theory386RetainedRetractions.lean']
save('retained-retraction-input-v1.json',dict(inputs=[pin(q)for q in rootextra],application='Integral Chow conjugacy transports two retained polarization splittings. No canonical choice, effective cycle, variety automorphism, F3 descent or H1 map follows.',formal_authority='Only five abstract ring identities; actual geometric hypotheses are written root proof inputs.',automatic_promotions=0))
# Public guard tests were expanded during the full inventory resolution.
# Refresh their exact pins in the advisory family copies before sealing.
for q in P.glob('*.json'):
 if q.name=='seal-v1.json':continue
 d=json.loads(q.read_text());changed=[False]
 def refresh(x):
  if isinstance(x,dict):
   if isinstance(x.get('path'),str) and x['path'].endswith('geometry/ghost-public-tests-v1.json') and 'sha256' in x:
    x.update(pin(P/'ghost-public-tests-v1.json'));changed[0]=True
   for v in x.values():refresh(v)
  elif isinstance(x,list):
   for v in x:refresh(v)
 refresh(d)
 if changed[0]:q.write_text(json.dumps(d,indent=2))
for p in P.glob('*.py'):ast.parse(p.read_text(),filename=str(p))
for p in P.glob('*.json'):json.loads(p.read_text())
for p in P.glob('*.json.gz'):json.loads(gzip.decompress(p.read_bytes()))
coverage=json.loads((P/'coverage-receipt-v1.json').read_text());assert coverage['bindings']==592 and coverage['facets']==200
rows=json.loads(gzip.decompress((P/'all592-binding-passes-v1.json.gz').read_bytes()))['rows']
assert all(r['all_contexts_consumed'] and not r['comparison_proves_original_receiver_map']for r in rows)
assert len({(r['commitment_id'],r['facet_id'])for r in rows})==592
assert len(c['rows'])==14
assert all((P/'public-services-v1.json').exists()for _ in [0])
files=[pin(p)for p in sorted(P.rglob('*'))if p.is_file() and p.name!='seal-v1.json' and '__pycache__'not in str(p)]
assert all(p['bytes']<100*1024**2 for p in files)
save('seal-v1.json',dict(schema='Theory386GeometrySeal-v1',files=files,coverage=coverage,root_adjudicated=False,automatic_promotions=0,whole_parents_closed=0,maximum_file_bytes=max(p['bytes']for p in files),research_runtime_services=1,source_mirrors_modified=False))
print('SEALED',len(files),'files;',coverage['bindings'],'bindings;14 families;max bytes',max(p['bytes']for p in files))
