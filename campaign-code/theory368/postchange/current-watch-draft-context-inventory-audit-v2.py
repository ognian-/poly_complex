"""Read-only pinned context audit and isolated synthetic portfolio projection."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import ast
import json
import sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3]
OWN=Path(__file__).resolve().parent
PORTFOLIO='campaign-code/theory368/scope-design/prospective-portfolio-v2.json'
SCIENCE='campaign-code/theory368/postchange/root-science-adjudication-v2.json'
virtual,cache={},{ }
def canonical(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def digest(v):return sha256(canonical(v)).hexdigest()
def require(c,m):
    if not c:raise ValueError(m)
def pin(p):
    p=Path(p);p=p if p.is_absolute() else ROOT/p;p=str(p.relative_to(ROOT))
    b=canonical(virtual[p]) if p in virtual else (ROOT/p).read_bytes()
    return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
    p=str(p);p=str(Path(p).relative_to(ROOT)) if Path(p).is_absolute() else p
    if p not in cache:cache[p]=virtual[p] if p in virtual else json.loads((ROOT/p).read_text())
    return deepcopy(cache[p])
def verify(r):require(pin(r['path'])=={k:r[k] for k in ('path','bytes','sha256')},'Changed actual pinned bytes '+r['path']);return r
def pinned(r):verify(r);return read(r['path'])
def pointer(v,p):
    for part in p.split('/')[1:]:
        part=part.replace('~1','/').replace('~0','~');v=v[int(part)] if isinstance(v,list) else v[part]
    return v
def record_ref(manifest,p,value):return dict(manifest=manifest,json_pointer=p,canonical_sha256=digest(value),full_record_preserved=True)
def verify_record(r):
    verify(r['manifest']);v=pointer(cache.setdefault(r['manifest']['path'],read(r['manifest']['path'])),r['json_pointer']);require(digest(v)==r['canonical_sha256'],'Changed context canonical value');return v
def virtualref(name,value):
    path=str((OWN/('current-watch-draft-SYNTHETIC-'+name+'.json')).relative_to(ROOT));virtual[path]=value;return pin(path)
def extract(file,name,ns):
    node=next(n for n in ast.parse((OWN/file).read_text()).body if isinstance(n,ast.FunctionDef) and n.name==name)
    exec(compile(ast.Module(body=[node],type_ignores=[]),file+':isolated-pure-function','exec'),ns);return ns[name]

descriptor_pin=pin(OWN/'root-supplement-descriptor-v5.json');descriptor=pinned(descriptor_pin)
questions=descriptor['questions'];science=read(SCIENCE);portfolio=read(PORTFOLIO)
review_pin=virtualref('publication-review-fixture',dict(schema='Theory368SupplementRootAdjudication-v2',adjudicated_by='root',automatic_promotions=0,descriptor=descriptor_pin,accepted_question_ids=[q['id'] for q in questions],accepted_question_digests={q['id']:sha256(json.dumps(q,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()).hexdigest() for q in questions},synthetic_only=True,actual_publication_completed=False))
requests=[]
for qi,q in enumerate(questions):
    qid=q['id'];requests.append(dict(request_id='supplement.'+qid,kind='supplement',identity=qid,query=q['question'],full_prospective_question=q['question'],full_context=record_ref(descriptor_pin,'/questions/'+str(qi),q),target_parent_ids=[b['commitment_id'] for b in q['parent_bindings']],direction_id=qid,parent_binding=False,automatic_promotions=0,native_checker_budget=0,limit_per_arm=4,global_promotion_claimed=False,actual_query_executed=False))
    for bi,b in enumerate(q['parent_bindings']):
        bid=qid+'.'+b['commitment_id'];requests.append(dict(request_id='supplement-binding.'+bid,kind='supplement-binding',identity=bid,query=b['original_question']+' '+b['receiver_interpretation']+' '+b['next_probe'],full_prospective_question=b['original_question'],full_context=record_ref(descriptor_pin,'/questions/'+str(qi)+'/parent_bindings/'+str(bi),b),target_parent_ids=[b['commitment_id']],direction_id=qid,parent_binding=True,automatic_promotions=0,native_checker_budget=0,limit_per_arm=4,global_promotion_claimed=False,actual_query_executed=False))
extra_pin=virtualref('additional-portfolio-fixture',dict(schema='Theory368AdditionalCurrentMetadataPortfolio-v2',adjudicated_by='root',metadata_queries_only=True,automatic_promotions=0,actual_queries_executed=0,root_query_portfolio_reviewed=True,descriptor=descriptor_pin,root_supplement_adjudication=review_pin,request_count=len(requests),direction_count=4,bound_parent_query_count=32,requests=requests,synthetic_only=True))
base=read(str((OWN/'current-watch-draft-inventory-v5.json').relative_to(ROOT)))
science_by_rid={r['request_id']:r['full_context'] for r in base['requests'] if r['kind']=='science'}
bindings={key.removeprefix('facet.'):[science_by_rid[rid] for rid in value] for key,value in base['logical_metadata_query_bindings'].items() if key.startswith('facet.t368-')}
C=dict(read=read,pin=pin,require=require,pinned=pinned,record_ref=record_ref,verify_record=verify_record,PORTFOLIO=PORTFOLIO,SCIENCE=SCIENCE,sha256=sha256,json=json,frozen_context=lambda:({'scientific_bindings':lambda baseline:deepcopy(bindings)},{}))
ns=dict(C=C,read=read,pin=pin,require=require)
inventory=extract('current-watch-draft-prepare-v5.py','inventory',ns)
deck=inventory(extra_pin['path'])
require(deck['requests'][:293]==portfolio['requests'],'Original293 requests changed')
require(deck['requests'][:337]==base['requests'],'Original293/science44 literal queries or full contexts changed')
require(deck['planned_total_request_count']==373 and deck['additional_request_count']==36 and deck['supplement_bound_parent_query_count']==32 and len(deck['supplement_direction_ids'])==4,'Dynamic complete query arithmetic wrong')
require(len(deck['logical_metadata_query_bindings'])==335 and len(deck['additional_metadata_query_bindings'])==36,'Logical aliases lost')
for row in deck['requests']:verify_record(row['full_context'])
#Actual context byte verification is separately performed with NO synthetic
#portfolio/review pin in its root set. Existing real337 plus real36 descriptor
#contexts are enough to collect and rehash all embedded parent/context pins.
actual_deck=deepcopy(deck);actual_deck['additional_metadata_portfolio']=None
actual_deck['requests']=deepcopy(base['requests'])+deepcopy(requests)
ns=dict(Path=Path,deepcopy=deepcopy,pin=pin,pinned=pinned,verify=verify,require=require)
snapshot=extract('current-watch-draft-run-v4.py','context_pin_snapshot',ns)
refs=snapshot(str(OWN/'current-watch-draft-correction-expected-controls-v1.json'),{},dict(root_scientific_adjudication=pin(SCIENCE)),{},actual_deck)
require(not any('SYNTHETIC' in r['path'] for r in refs),'Synthetic pin leaked into actual-context audit')
require(pin(SCIENCE) in refs and descriptor_pin in refs and portfolio['complete_retained_contexts'] in refs and portfolio['authoritative_scope'] in refs,'Required complete context roots omitted')
for q in questions:
    for b in q['parent_bindings']:
        require(b['original_parent']['manifest'] in refs and b['complete_current_parent_context']['manifest'] in refs,'Original/current parent context pin omitted')
require(not [m for m in sys.modules if m.startswith('apoly') or 'live_search' in m],'Source module imported')
receipt=dict(schema='Theory368CurrentWatchReadOnlyContextAndSyntheticInventoryAudit-v1',advisory_only=True,status='PASS',actual_Source_calls=0,actual_metadata_queries=0,actual_owner_instances=0,Source_or_index_modules_imported=0,automatic_promotions=0,isolated_preparer_query_recipe_executed_with_synthetic_unpublished_review=True,no_synthetic_fixture_files_written=True,actual_publication_claimed=False,actual_query_count=0,planned_queries=373,original_literal_requests_exactly_preserved=293,root_scientific_literal_requests_exactly_preserved=44,supplement_directions=4,supplement_parent_bindings=32,base_logical_aliases=335,supplement_aliases=36,all373_current_record_refs_canonically_validated=True,actual_repository_context_pin_count=len(refs),actual_context_bytes_hashed=sum(r['bytes'] for r in refs),actual_context_pin_scope='All embedded repository pins in actual337 full-context containers, Rootv5 four directions and32 binding records; no fabricated actual publication/metadata receipt; original/current parents and registry bytes checked.',actual_context_pins=refs,descriptor=descriptor_pin,root_scientific_adjudication=pin(SCIENCE),selected_preparer=pin(OWN/'current-watch-draft-prepare-v5.py'),selected_runner=pin(OWN/'current-watch-draft-run-v4.py'))
p=OWN/'current-watch-draft-context-inventory-audit-v2.json'
with p.open('xb') as f:f.write(json.dumps(receipt,indent=2,sort_keys=True,ensure_ascii=False).encode()+b'\n')
print(json.dumps(dict(status='PASS',planned_queries=373,context_pins=len(refs),bytes_hashed=receipt['actual_context_bytes_hashed'],actual_queries=0,receipt=pin(p)),sort_keys=True))
