"""Actual original-question and every carried/newfacet watch after sole activation."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import importlib,json,gzip,shlex,sys
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(R/'apoly'));OUT=R/'campaign-code/theory363/postchange'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def write(p,x):
 q=OUT/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists();q.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
assert (R/'search-current.json').read_bytes()==(R/'theory363-search-current-v2.json').read_bytes();assert (R/'search-manual.md').read_bytes()==(R/'theory363-search-manual-v2.md').read_bytes();assert not OUT.exists() or set(x.name for x in OUT.iterdir()) <= {'queries','execution.log','execution-attempt1.log'};OUT.mkdir(exist_ok=True)
config=read('theory363-search-current-v2.json');scope=read('campaign-code/theory363/execution-scope-v1.json');portfolio=read('campaign-code/theory363/discovery-prep/prospective-portfolio-v3.json');parents={q['commitment_id']:q for q in scope['questions']};qs=[]
for old in portfolio['requests']:
 q=dict(id=old['request_id'],kind=old['kind'],parents=old['target_parent_ids'],query=old['query'],full_context=old['full_context'],origin='Frozenprospectiveoperativequery; actualwatchedchangeddata repeat, nofreshoriginclaim')
 if old['kind']=='parent':q['query']=parents[old['identity']]['question'];q['exact_original_question']=True
 qs.append(q)
terms=['physical Fermat root conic coprime integral compact generation','Kummer mod three five section collar winding affine lift','nilpotent exact hyperplane Chow projector conic elliptic','Work2 balanced mismatch radius full simplex cut vertices','original joint clock complete entropy heat minorization','Nambu nonlinear density second jet precision','selected Gamma original clock Mellin Stein law','regular augmentation Heisenberg PBW Fox exterior coefficient','full neighbor halfline recorder inverse affine tail','HSI polynomial exponential real inverse observer','noncommuting two mode BKM Fisher spectral rate','actual exponential primitive derivative log inverse exp','HSI constant free corrected prime grid polynomial separation']
facets=read('theory363-discovery-candidates-v7.json')['facets'];assert len(facets)==len(terms)==13
for f,t in zip(facets,terms):qs.append(dict(id='new-facet.'+f['facet_id'],kind='new-facet',parents=f['parents'],query=t,full_context=pin('theory363-discovery-candidates-v7.json'),origin='Rootadjudicatednewlocalfacet changed-input watch; nofirstoriginclaim'))
for pid,count in [('Andre-Bourbaki929-2005',2),('1010.3922v1',1)]:qs.append(dict(id='external.'+pid,kind='external-source',parents=[],query=pid,expected_external_cards=count,full_context=pin('theory363-external-sourcecards-v2.json'),origin='Newpinnedexternalvisibilitycheck, no semanticreceiver execution'))
assert len(qs)==148
for q in qs:assert 0<len(set(t.casefold()for t in shlex.split(q['query'])))<=32
indpath='campaign-code/theory363/review/runtime/completed-prefix-v2.json';ind=read(indpath)
assert ind['status']=='COMPLETED_PREFIX_WITH_UNCAPTURED_BRANCHES' and ind['source_query_invocations']==63 and ind['exact_context_direct_successes']==63
assert ind['config']['sha256']==pin('theory363-search-current-v2.json')['sha256']
parents_observed={r['commitment_id']:r for r in ind['rows']if r['kind']=='full exact original question'}
assert set(parents_observed)==set(parents)
adopted={}
for i,q in enumerate(qs):
 if q['kind']=='parent':
  observed=parents_observed[q['id'][7:]];assert observed['question']==q['query'] and observed['context_rows']==1 and observed['status']=='COMPLETED_BRANCH_UNCAPTURED_CONTEXT_EXACT'
 elif q['kind']=='external-source':
  observed=next(r for r in ind['rows']if r['kind']=='actual external version address'and r['question']==q['query']);assert len(observed['external_ids'])==q['expected_external_cards']
 else:continue
 adopted[i]=observed
assert len(adopted)==65
write('freeze.json',dict(schema='Theory363WatchedPostchangeFreeze-v1',created_utc=datetime.now(timezone.utc).isoformat(),configuration=pin('theory363-search-current-v2.json'),manual=pin('theory363-search-manual-v2.md'),publication=pin('theory363-publication.json'),adjudication=pin('theory363-commitment-adjudication-v1.json'),scope=pin('campaign-code/theory363/execution-scope-v1.json'),requests=qs,native_checker_budget=0,automatic_promotions=0,first_origin_claimed=False,execution_partition=dict(new_frozen_root_queries=83,consumed_actual_independent_queries=65,independent_receipt=pin(indpath),independent_script=pin('campaign-code/theory363/review/runtime/postactivation_checks_v2.py'),observed_depth='All63 direct exactcontexts verified and all63 Sourcecalls completed, with returned-context or bounded-guard branches uncaptured; version routing asserted. No full FTS portfolios or fabricated status/digest; no duplicate query.')))
live=importlib.import_module(config['backend']).AtlasObjectBoundSearch(given=(),use_catalogue=False,config=config['data']);rows=[]
try:
 live.verify()
 for i,q in enumerate(qs):
  if i in adopted:
   observed=adopted[i];name=f'queries/{i:03d}.json.gz';(OUT/name).parent.mkdir(exist_ok=True)
   subset=dict(question=q['query'],observed_row=observed,independent_receipt=pin(indpath),independent_script=pin('campaign-code/theory363/review/runtime/postactivation_checks_v2.py'),observation_depth='Pinned assertions and reported tested subset; full source portfolio not captured',native_checker_calls=0,automatic_promotions=0)
   raw=json.dumps(dict(request=q,result=subset,execution_origin='consumed-actual-independent-current-query',full_source_portfolio_captured=False),sort_keys=True,separators=(',',':')).encode();(OUT/name).write_bytes(gzip.compress(raw,mtime=0))
   rows.append(dict(**q,raw=pin(str((OUT/name).relative_to(R))),native_checker_calls=0,automatic_promotions=0,matched_exact_context=None,exact_context_verified=1 if q['kind']=='parent'else 0,source_query_branch_captured=False,external_cards=len(observed.get('external_ids',[])),execution_origin='consumed-actual-independent-current-query',full_source_portfolio_captured=False,actual_independent_receipt=pin(indpath)))
   print('ADOPT actualpostchange '+q['id'],flush=True);continue
  result=live.source.query(q['query'],limit=4);assert type(result['automatic_promotions'])is int and result['automatic_promotions']==0;assert result['current_root_adjudication']=='theory363-commitment-adjudication-v1.json';assert result['literature_candidates']['native_checker_calls']==0
  if q.get('exact_original_question'):assert len(result['retained_question_context']['rows'])==1
  if q['kind']=='external-source':assert len(result['reviewed_external_source_candidates']['portfolio'])==q['expected_external_cards']
  for path,digest in live.source.pins.items():assert live._pins.get(path)==digest
  raw=json.dumps(dict(request=q,result=result,execution_origin='fresh-root-current-query',full_source_portfolio_captured=True),sort_keys=True,separators=(',',':')).encode();name=f'queries/{i:03d}.json.gz';(OUT/name).parent.mkdir(exist_ok=True);(OUT/name).write_bytes(gzip.compress(raw,mtime=0));rows.append(dict(**q,raw=pin(str((OUT/name).relative_to(R))),native_checker_calls=0,automatic_promotions=0,matched_exact_context=len(result['retained_question_context']['rows']),exact_context_verified=len(result['retained_question_context']['rows']),external_cards=len(result['reviewed_external_source_candidates']['portfolio']),execution_origin='fresh-root-current-query',full_source_portfolio_captured=True));print('PASS postchange '+q['id'],flush=True)
 live.verify();statistics=dict(getattr(live,'_snapshot',None).statistics)if getattr(live,'_snapshot',None)else dict(mode='full-sha')
finally:live.close()
write('receipt.json',dict(schema='Theory363ActualWatchedPostchangeReceipt-v1',status='PASS',freeze=pin('campaign-code/theory363/postchange/freeze.json'),requests=rows,request_count=len(rows),fresh_root_query_calls=83,consumed_actual_independent_queries=65,full_source_portfolios=83,checked_observation_subsets=65,exact_original_parent_count=63,new_local_facet_count=13,actual_backend=config['backend'],native_checker_calls=0,automatic_promotions=0,new_mathematical_discoveries_claimed=False,postchange_pass=True,verification_statistics=statistics))
print('PASS all148 actualcurrent queries')
