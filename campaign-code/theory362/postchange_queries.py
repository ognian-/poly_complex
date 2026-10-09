"""Actual watched public Source passes after reviewed362 activation; no new origin claim."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import importlib,json,gzip,shlex,sys
R=Path(__file__).resolve().parents[2];sys.path.insert(0,str(R/'apoly'))
OUT=R/'campaign-code/theory362/postchange'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def write(p,x):
 q=OUT/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists();q.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
assert (R/'search-current.json').read_bytes()==(R/'theory362-search-current-v1.json').read_bytes()
assert (R/'search-manual.md').read_bytes()==(R/'theory362-search-manual-v1.md').read_bytes()
assert not OUT.exists();OUT.mkdir()
config=read('theory362-search-current-v1.json');scope=read('campaign-code/theory362/execution-scope-v1.json');portfolio=read('campaign-code/theory362/discovery-prep/prospective-portfolio-v1.json')
qs=[];parents={q['commitment_id']:q for q in scope['questions']}
for old in portfolio['requests']:
 q=dict(id=old['request_id'],kind=old['kind'],parents=old['target_parent_ids'],query=old['query'],full_context=old['full_context'],origin='frozenpreconstruction portfolio; this is changed-watch repeat, notnovel origin')
 if old['kind']=='parent':
  cid=old['request_id'].split('.',1)[1];q['query']=parents[cid]['question'];q['exact_original_question']=True
 qs.append(q)
for f in read('theory362-discovery-candidates-v2.json')['facets']:
 terms={
 't362-conic-integral-two-primary-generation':'conic incidence odd prime Betti index normalized cylinder',
 't362-actual-genus4-cm-order-and-parallel-splitting':'genus four quotient Em conductor three rational curve Chow',
 't362-smooth-chiral-original-clock-entropy':'smooth chiral full metric original clock entropy Fisher hostile',
 't362-prospective-query-operand-intent-feedback':'recorder transition checkpoint history',
 't362-commuting-expectation-relative-factorization':'commuting expectations relative factorization AT average channel',
 't362-nested-poisson-higher-density-tensor':'nested Poisson nonlinear density tensor completeness',
 't362-faithful-filtered-heisenberg-forgets-pbw':'faithful filtered Heisenberg augmentation PBW',
 't362-incomplete-beta-gamma-source-corrections':'incomplete beta Gamma eta entire source corrections'}
 qs.append(dict(id='new-facet.'+f['facet_id'],kind='new-facet',parents=f['parents'],query=terms[f['facet_id']],full_context=pin('theory362-discovery-candidates-v2.json'),origin='rootadjudicated changed-input watch; nofirstoriginclaim'))
for q in read('campaign-code/theory362/discovery-prep/operand-followups-v1.json')['requests']:
 qs.append(dict(id='operand.'+q['identity'],kind='operand-followup',parents=q['target_parent_ids'],query=q['query'],full_context=q['full_context'],origin='separatelyfrozen originaloperandvariant; actualpostchange repeat'))
qs.append(dict(id='external.Nagel-version',kind='external-source',parents=[],query='0806.1507v2',full_context=pin('theory362-external-sourcecards-v1.json'),origin='newexternalversionvisibilitytest'))
for q in qs:assert 0<len(set(t.casefold()for t in shlex.split(q['query'])))<=32
write('freeze.json',dict(schema='Theory362WatchedPostchangeFreeze-v1',created_utc=datetime.now(timezone.utc).isoformat(),configuration=pin('theory362-search-current-v1.json'),manual=pin('theory362-search-manual-v1.md'),publication=pin('theory362-publication.json'),adjudication=pin('theory362-commitment-adjudication-v1.json'),scope=pin('campaign-code/theory362/execution-scope-v1.json'),requests=qs,native_checker_budget=0,automatic_promotions=0,first_origin_claimed=False))
live=importlib.import_module(config['backend']).AtlasObjectBoundSearch(given=(),use_catalogue=False,config=config['data']);rows=[]
try:
 live.verify()
 for i,q in enumerate(qs):
  result=live.source.query(q['query'],limit=4)
  assert type(result['automatic_promotions'])is int and result['automatic_promotions']==0
  assert result['current_root_adjudication']=='theory362-commitment-adjudication-v1.json'
  assert result['literature_candidates']['native_checker_calls']==0
  if q.get('exact_original_question'):assert len(result['retained_question_context']['rows'])==1
  if q['kind']=='external-source':assert len(result['reviewed_external_source_candidates']['portfolio'])==4
  for path,digest in live.source.pins.items():assert live._pins.get(path)==digest
  raw=json.dumps(dict(request=q,result=result),sort_keys=True,separators=(',',':')).encode();name=f'queries/{i:03d}.json.gz';(OUT/name).parent.mkdir(exist_ok=True);(OUT/name).write_bytes(gzip.compress(raw,mtime=0))
  rows.append(dict(**q,raw=pin(str((OUT/name).relative_to(R))),native_checker_calls=0,automatic_promotions=0,matched_exact_context=len(result['retained_question_context']['rows']),external_cards=len(result['reviewed_external_source_candidates']['portfolio'])))
  print('PASS postchange '+q['id'],flush=True)
 live.verify()
finally:live.close()
write('receipt.json',dict(schema='Theory362ActualWatchedPostchangeReceipt-v1',status='PASS',freeze=pin('campaign-code/theory362/postchange/freeze.json'),requests=rows,request_count=len(rows),exact_original_parent_count=63,new_local_facet_count=8,external_version_cards=4,actual_backend=config['backend'],native_checker_calls=0,automatic_promotions=0,new_mathematical_discoveries_claimed=False,postchange_pass=True))
