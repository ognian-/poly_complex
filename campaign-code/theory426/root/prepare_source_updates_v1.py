"""Root explicit source identity and consumer adjudication, no theorem import."""
from pathlib import Path
import json,hashlib,copy
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent

def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(p):return json.loads((ROOT/p).read_text())
def ref(p,j):return dict(manifest=pin(p),json_pointer=j,full_record_preserved=True)
def put(name,x):(D/name).write_text(json.dumps(x,indent=2)+'\n')
aliases={'2609.15902v1':'2609.15902v1-conditional-entropy','2610.01132':'NC-torus-2610.01132','2610.06136':'2610.06136-fractional-Gamma-kernel','DLMF15.8.1-and-15.10.1':'dlmf-euler-hypergeometric-2026-10-14','Gamma-Dirichlet-0708.3932v2':'james-roynette-yor-0708.3932v2','2610.01460':'cantor-af-2610.01460','2609.30236v1-global':'2609.30236v1','2609.30236v1-cup':'2609.30236v1','2609.30236v1-algorithm':'2609.30236v1','movasati-sertoz-1908.03221v2':'MS1908.03221v2','Ricolfi-MPIM2018-55':'ricolfi-1804.08481-MPIM','DLMF21.6':'dlmf-riemann-theta-21.6'}
put('source-identity-adjudication-v1.json',dict(schema='Theory426RootSourceIdentityAdjudication-v1',aliases=aliases,root_adjudicated=True,adjudicated_by='root',decision='Canonical prior source watch IDs retained for the same work; separate sections of30236 share one identity. Literal46action indices remain unchanged and separate from supplemental watch IDs. These counts are source watch identities/applications, not newly read papers.',all_first_paper_body_credits=0,automatic_promotions=0))
rows=[]
p='campaign-code/theory426/analytic/source-read-receipts-v1.json'
for i,r in enumerate(read(p)['rows']):
 refs=r['new_receiver_records'];ords=set()
 for rr in refs:
  pp=Path(rr['manifest']['path']);pp=pp if pp.is_absolute()else ROOT/pp
  doc=json.loads(pp.read_text());rec=doc['records'][int(rr['json_pointer'].rsplit('/',1)[1])];ords.update(rec['consumed_test_ordinals'])
 if r['id']=='2610.01460':ords.update([10,34,62,74])
 if r['id']=='2609.39805':ords.update([13,41,49])
 rows.append(dict(source_id=aliases.get(r['id'],r['id']),consumer_test_ordinals=sorted(ords),exact_source_application=ref(p,'/rows/'+str(i)),receiver_hypothesis_comparison=r['mechanism'],guards=r['guards'],implementation_authority='Actual new scoped implementation in cited records'if refs else'Written changed-source-hypothesis investigation only; zero implementation credit',automatic_promotions=0))
p='campaign-code/theory426/integral-history/source-to-execution-v1.json'
for i,r in enumerate(read(p)['rows']):
 rows.append(dict(source_id=aliases.get(r['source_id'],r['source_id']),consumer_test_ordinals=r['consumer_test_ordinals'],exact_source_application=ref(p,'/rows/'+str(i)),receiver_hypothesis_comparison=r['new_implementation_and_hypothesis_comparison'],automatic_promotions=0))
grp='campaign-code/theory426/geometry/proposed-records-v1.json';gr={r['id']:r for r in read(grp)['records']}
groups={'2609.30236v1-global':['as3','crystalline-maps'],'2609.30236v1-cup':['as3','crystalline-maps'],'2609.30236v1-algorithm':['as3','crystalline-maps'],'2609.23527v1':['moment'],'2609.34822':['moment'],'Stacks062D':['conductor-resolution'],'Mukai1981':['cm15'],'Ricolfi-MPIM2018-55':['cm15'],'DLMF21.6':['theta']}
p='campaign-code/theory426/geometry/source-execution-manifest-v1.json'
for i,r in enumerate(read(p)['rows']):
 ords=sorted({n for k in groups[r['id']]for n in gr['t426-geometry-'+k]['consumer_test_ordinals']})
 rows.append(dict(source_id=aliases.get(r['id'],r['id']),consumer_test_ordinals=ords,exact_source_application=ref(p,'/rows/'+str(i)),receiver_hypothesis_comparison=r['receiver_hypothesis_comparison'],new_execution=r['new_execution'],automatic_promotions=0))
p='campaign-code/theory426/root/source-use-v1.json'
for i,r in enumerate(read(p)['sources']):
 ords=[83,88,89]if i==0 else[79,88]if i==1 else[77]
 rows.append(dict(source_id=aliases.get(r['id'],r['id']),consumer_test_ordinals=ords,exact_source_application=ref(p,'/sources/'+str(i)),receiver_hypothesis_comparison=r['hypothesis_boundary'],new_execution=r['implemented'],new_paper_read_claimed=False,automatic_promotions=0))
put('source-application-updates-v1.json',dict(schema='Theory426RootExplicitSourceApplicationUpdates-v1',rows=rows,identity_admission=pin(D/'source-identity-adjudication-v1.json'),root_adjudicated=True,adjudicated_by='root',mathematical_authority='Exact source/receiver association only; mathematical admissions and service execution receipts are separate mandatory inputs.',counting_boundary='An application may investigate a missing original interface. It does not execute that source original predicate or earn per-consumer implementation credit.',automatic_promotions=0))
print('Explicit source application rows',len(rows),'canonical identities',len(set(r['source_id']for r in rows)))
