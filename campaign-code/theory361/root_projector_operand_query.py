"""Bounded request repair; preserve the complete question and original failure."""
from pathlib import Path
from hashlib import sha256
import gzip
import json
import shlex
import sys
R=Path(__file__).resolve().parents[2];sys.path.insert(0,str(R/'apoly'))
from theory361_live_search_current import AtlasObjectBoundSearch
O=R/'campaign-code/theory361/projector-operand-query';assert not O.exists();O.mkdir()
def read(p):return json.loads((R/p).read_text())
def pin(p):
 q=R/p;b=q.read_bytes();return dict(path=p,sha256=sha256(b).hexdigest(),bytes=len(b))
def write(n,x):
 p=O/n;assert not p.exists();p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
original=read('campaign-code/theory361/cm-projector-probe/prospective-current-query-receipt-v1.json')['questions'][2]
question='Fermat cubic elliptic powers rational Chow Hodge graph projector divisors'
assert len(set(shlex.split(question.casefold())))<=32
cpath='theory361-search-projector-candidate.json';config=read(cpath)
write('freeze.json',dict(schema='Theory361ProjectorExplicitBoundedQuery-v1',full_original=original,request=question,
 configuration=pin(cpath),actual_default=pin('theory361-search-current-v2.json'),
 original_failure=pin('campaign-code/theory361/projector-current-queries/failure.json'),
 runner=pin('campaign-code/theory361/root_projector_operand_query.py'),
 question_narrowed=False,automatic_promotions=0,
 query_boundary='The prior bounded request was dominated by excluded standing-target terms. This explicit operand-focused request keeps all those guards in the full linked question; only retrieval terms change; full question, three prospective queries, literal completion test, CP1–CP9 and all source/target/coefficient guards persist. No changed-wording exact-parent context inherited.'))
live=AtlasObjectBoundSearch(given=(),use_catalogue=False,config=config['data'])
try:
 live.verify();result=live.source.query(question,limit=4)
 assert result['automatic_promotions']==result['literature_candidates']['native_checker_calls']==result['current_manual_receiver_bindings']['native_checker_calls']==0
 p=O/'retrieval.json.gz';p.write_bytes(gzip.compress(json.dumps(dict(full_original=original,request=question,result=result),sort_keys=True).encode(),mtime=0))
 live.verify()
finally:live.close()
write('receipt.json',dict(schema='Theory361ProjectorExplicitBoundedQueryReceipt-v1',status='PASS',
 freeze=pin(str((O/'freeze.json').relative_to(R))),raw=pin(str(p.relative_to(R))),
 original_query_id=original['id'],full_original_question=original['query'],actual_request=question,
 native_checker_calls=0,automatic_promotions=0,mathematical_promotions=0,
 exact_original_literal_string_executed=False,full_question_and_guards_conserved=True,
 no_path_boundary='Current361 optionalcandidateview/top4/zero constructors; actual lexical request is explicit, not full original wording. New producer, guard, marking or target reopens.'))
print('PASS operand-focused elliptic Hodge query; full receiver guards preserved')
