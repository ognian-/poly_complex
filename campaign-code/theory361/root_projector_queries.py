"""Actual bounded candidate visibility pass; no new mathematical admission."""
from pathlib import Path
from hashlib import sha256
import gzip
import json
import sys

R=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(R/'apoly'))
from theory361_live_search_current import AtlasObjectBoundSearch

O=R/'campaign-code/theory361/projector-current-queries'
assert not O.exists(), 'Preserve prior run; use a fresh path for changed inputs'
O.mkdir()
def read(p):return json.loads((R/p).read_text())
def pin(p):
 q=R/p;b=q.read_bytes();return dict(path=p,sha256=sha256(b).hexdigest(),bytes=len(b))
def write(name,value):
 p=O/name;assert not p.exists();p.write_text(json.dumps(value,indent=2,sort_keys=True)+'\n')

prospective='campaign-code/theory361/cm-projector-probe/prospective-current-query-receipt-v1.json'
questions=read(prospective)['questions']
assert len(questions)==3 and not read(prospective)['executed']
config_path='theory361-search-projector-candidate.json'
config=read(config_path)
assert (R/'search-current.json').read_bytes()==(R/'theory361-search-current-v2.json').read_bytes()
assert (R/'search-manual.md').read_bytes()==(R/'theory361-search-manual-v2.md').read_bytes()
write('freeze.json',dict(schema='Theory361RootProjectorCurrentQueryFreeze-v1',
 question_origin=pin(prospective),questions=questions,config=pin(config_path),
 actual_default=pin('theory361-search-current-v2.json'),manual=pin('theory361-search-manual-v2.md'),
 runner=pin('campaign-code/theory361/root_projector_queries.py'),
 data={k:pin(v)for k,v in config['data'].items()},
 reviewed_candidate=pin('theory361-projector-successor-candidate.json'),
 current_backend=config['backend'],checker_budget=0,automatic_promotions=0,
 authority='Actual current361 optional candidate view; prospective362 packet remains historically unexecuted. No first-origin or mathematical promotion.'))
live=AtlasObjectBoundSearch(given=(),use_catalogue=False,config=config['data'])
receipts=[]
try:
 live.verify()
 for q in questions:
  result=live.source.query(q['query'],limit=4)
  assert result['question']==q['query'] and result['automatic_promotions']==0
  assert result['literature_candidates']['native_checker_calls']==0
  assert result['current_manual_receiver_bindings']['native_checker_calls']==0
  p=O/(q['id']+'.json.gz')
  p.write_bytes(gzip.compress(json.dumps(dict(question=q,result=result),sort_keys=True).encode(),mtime=0))
  receipts.append(dict(id=q['id'],question=q['query'],expected_guards=q['expected_guards'],
   parent_ids=q['suggested_parent_ids'],raw=pin(str(p.relative_to(R))),
   native_checker_calls=0,automatic_promotions=0,
   authority='Bounded guarded source/metadata/candidate retrieval only; no construction or claim promotion'))
  print('PASS current projector query '+q['id'],flush=True)
 live.verify()
finally:live.close()
write('receipt.json',dict(schema='Theory361RootProjectorCurrentQueries-v1',status='PASS',
 freeze=pin(str((O/'freeze.json').relative_to(R))),queries=receipts,
 current_configuration=pin(config_path),native_checker_calls=0,automatic_promotions=0,
 no_new_native_port=True,mathematical_promotions=0,
 no_path_boundary='Current361 optionalview, exact query strings, top4 perarm, zero constructors, no imported literal native inputs. Changed guards/producers/receivers reopen. All CP1–CP9 remain for root admission in full successor.'))
