"""Actual bounded watched pass for all five new guarded Prym questions."""
from pathlib import Path
from hashlib import sha256
import gzip,json,shlex,sys
R=Path(__file__).resolve().parents[2];sys.path.insert(0,str(R/'apoly'))
from theory361_live_search_current import AtlasObjectBoundSearch
O=R/'campaign-code/theory361/prym-current-queries';assert not O.exists();O.mkdir()
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,sha256=sha256(b).hexdigest(),bytes=len(b))
def write(n,x):
 p=O/n;assert not p.exists();p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
accepted=read('theory361-prym-conic-successor-candidates.json')
queries=[
 'Fermat cubic conic bundle normalized discriminant double covers seven nodes relative Fano incidence genus four',
 'Fermat conic Prym incidence middle projector powers two denominators free Betti Z_(3) compact generation',
 'Conic incidence compact integral marked GL10 index243 saturation affine boundary normal circle correction',
 'Conic normalized genus four cover order three quotient elliptic Q field coefficient4 kernel polarization',
 'Conic discriminant seven node gluing graph retained fold history norm kernel actual current receiver'
]
assert len(queries)==len(accepted['questions'])==5
assert all(len(set(shlex.split(q.casefold())))<=32 for q in queries)
cpath='theory361-search-current-v2.json';c=read(cpath)
assert (R/'search-current.json').read_bytes()==(R/cpath).read_bytes()
write('freeze.json',dict(schema='Theory361RootPrymProspectiveCurrentFreeze-v1',
 accepted_full_questions=accepted,explicit_requests=queries,config=pin(cpath),
 runner=pin('campaign-code/theory361/root_prym_queries.py'),checker_budget=0,automatic_promotions=0,
 external_source_indexed=False,unchanged_current_operational_receiver=True))
live=AtlasObjectBoundSearch(given=(),use_catalogue=False,config=c['data']);rows=[]
try:
 live.verify()
 for full,q in zip(accepted['questions'],queries):
  result=live.source.query(q,limit=4)
  assert result['automatic_promotions']==result['literature_candidates']['native_checker_calls']==result['current_manual_receiver_bindings']['native_checker_calls']==0
  p=O/(full['id']+'.json.gz');p.write_bytes(gzip.compress(json.dumps(dict(full=full,request=q,result=result),sort_keys=True).encode(),mtime=0))
  rows.append(dict(candidate_id=full['id'],full_question=full,actual_request=q,raw=pin(str(p.relative_to(R))),
   native_checker_calls=0,automatic_promotions=0,
   actual_source_boundary='Existing frozen atlas/corpus only. New Prym packet/external source themselves remain queued; matching metadata supplies no source theorem or native constructor.'))
  print('PASS current Prym candidate '+full['id'],flush=True)
 live.verify()
finally:live.close()
write('receipt.json',dict(schema='Theory361RootPrymWatchedCurrentQueries-v1',status='PASS',
 freeze=pin(str((O/'freeze.json').relative_to(R))),queries=rows,full_pending_questions=5,parent_attachments=55,
 native_checker_calls=0,mathematical_promotions=0,automatic_promotions=0,
 external_source_indexed=False,full_literal_tests_and_guards_conserved=True,
 no_path_boundary='Actual current361 admittedview, explicitrequests/top4/zero constructors. Source remains version-addressed advisory without localPDFdigest. Receiver/source/normalizedincidence/operator audits and actual indexactivation remain persistent successor debt.'))
