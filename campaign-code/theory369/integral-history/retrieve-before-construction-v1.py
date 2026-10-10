from pathlib import Path
from hashlib import sha256
from collections import defaultdict
from types import SimpleNamespace
import json,gzip,sqlite3,runpy,sys,time
sys.dont_write_bytecode=True
ROOT=Path.cwd();OWN=ROOT/'campaign-code/theory369/integral-history'
def canon(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def pin(p):
 p=Path(p);r=p.read_bytes();return dict(path=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),bytes=len(r),sha256=sha256(r).hexdigest())
def write(p,v):
 b=json.dumps(v,indent=2,sort_keys=True,ensure_ascii=False).encode()+b'\n';Path(p).write_bytes(gzip.compress(b,mtime=0) if str(p).endswith('.gz') else b)
s=json.load(open(OWN/'assigned-parent-view-v1.json'));requests=[];seen=set()
for qi,q in enumerate(s['parents']):
 requests.append(dict(id='parent.'+q['commitment_id'],query=q['question'],parent=q['commitment_id'],context_pointer='/parents/'+str(qi),full_context_sha256=sha256(canon(q)).hexdigest()))
 for fi,f in enumerate(q['current_facet_receiver_interpretations']):
  if f['facet_id'] not in seen:
   seen.add(f['facet_id']);requests.append(dict(id='facet.'+f['facet_id'],query=f['facet_id']+' '+str(f.get('explicit_prospective_request') or f.get('current_remaining_operand')),parent=q['commitment_id'],context_pointer=f'/parents/{qi}/current_facet_receiver_interpretations/{fi}',full_context_sha256=sha256(canon(f)).hexdigest()))
 for ai,a in enumerate(q.get('accepted_pending_source_actions_from_theory368',[])):
  ac=a['full_root_retained_source_action']['action'];requests.append(dict(id='sourceaction.'+q['commitment_id']+'.'+str(ai),query=q['question']+' '+str(ac.get('next_action') or ac.get('falsifier_next_actual_test')),parent=q['commitment_id'],context_pointer=f'/parents/{qi}/accepted_pending_source_actions_from_theory368/{ai}',full_context_sha256=sha256(canon(a)).hexdigest()))
write(OWN/'prospective-retrieval-freeze-v1.json',dict(schema='Theory369IntegralHistoryProspectiveMetadataQuestions-v1',automatic_promotions=0,constructors_selected=False,assigned_context=pin(OWN/'assigned-parent-view-v1.json'),requests=requests))
C=runpy.run_path(str(ROOT/'campaign-code/theory368/postchange/current-watch-draft-common-v3.py'));spec=C['definition_spec']();ns=C['activate_public_metadata'](spec)
db=Path('/tmp/poly-complex/theory361-atlas/2c2a490528c9fbb3b63f0e0df55cee1efaadc2051c8404f846942b4d3b4cb184/index.sqlite')
config=json.load(open(ROOT/'search-current.json'))['data'];conn=sqlite3.connect(db.as_uri()+'?mode=ro&immutable=1',uri=True)
g,gh=ns['grammar_chain'](ROOT,config['grammar']);co,ch=ns['coordinate_chain'](ROOT,config['coordinates']);handles={**gh,**ch}
projection=SimpleNamespace(atlas=SimpleNamespace(connection=conn),grammar=g,coordinates=co,handle=lambda identity:handles[identity]);index=ns['DeterministicTextIndex'](ns['metadata_rows'](projection));ns['annotate'](SimpleNamespace(metadata=index,reviewed=SimpleNamespace(rows={})),json.load(open(ROOT/'theory267-coordinate-bindings.json')),json.load(open(ROOT/'theory269-source-clarifications.json')))
families=json.load(open(ROOT/'theory368-metadata-family-map-v1.json'));lookup={i:family for family in families['families'] for i in family['exact_metadata_ids'] if i in index.rows};initial=ns['seal'](index);(OWN/'metadata-queries').mkdir(exist_ok=True);rows=[]
for req in requests:
 result=ns['metadata_query'](index,lookup,req['query'],4);p=OWN/'metadata-queries'/ (req['id']+'.json.gz');write(p,dict(request=req,proposal=result));rows.append(dict(id=req['id'],parent=req['parent'],raw=pin(p),eligible=result['eligible_pool_count'],selected=[r['source_record']['id'] for r in result['family_cap4']],abstained=result['abstained']))
final=ns['seal'](index);conn.close();assert initial==final
write(OWN/'metadata-retrieval-receipt-v1.json',dict(schema='Theory369IntegralHistoryActualMetadataRetrieval-v1',status='PASS',freeze=pin(OWN/'prospective-retrieval-freeze-v1.json'),public_function_spec=spec,index_digest=initial,index_unchanged=True,requests=rows,request_count=len(rows),distinct_facets=len(seen),parents=len(s['parents']),database=pin(db),configuration=pin(ROOT/'search-current.json'),full_Source_calls=0,native_constructor_calls=0,native_checker_calls=0,automatic_promotions=0,mathematical_construction_claimed=False))
print(json.dumps(dict(status='PASS',requests=len(rows),facets=len(seen),parents=len(s['parents']),index_digest=initial)))
