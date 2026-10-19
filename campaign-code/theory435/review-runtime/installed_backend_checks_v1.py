#!/usr/bin/env python3
"""Independent installed435 owner checks, preserving authority and evidence guards."""
from pathlib import Path
from hashlib import sha256
import json,sys,time
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
from reviewed_frontier_qualified_435 import QualifiedReviewedFrontier

def pin(path):
 raw=(ROOT/path).read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
start=time.monotonic();configuration='theory435-search-current-v1.json';config=json.loads((ROOT/configuration).read_text())
installation=json.loads((ROOT/'campaign-code/theory435/root/publication-installation-v1.json').read_text())
for p in installation['outputs']:assert pin(p['path'])==p
selected=json.loads((ROOT/'campaign-code/theory435/root/selected-records-v2.json').read_text())['records']
overlay=json.loads((ROOT/'campaign-code/theory435/root/receiver-overlay-v1.json').read_text());quals={q['record_id']:q for q in overlay['qualifications']}
owner=QualifiedReviewedFrontier(config);checks=[]
try:
 info=owner.info();assert info['records']==4333 and not info['native_execution'] and info['automatic_promotions']==0
 for identifier in [r['id'] for r in selected]+['t432-geometry-octic','t434-root-octic-leading-Segre','t400-k3-entrywise-graph-pullback-and-poincare-normalization']:
  out=owner.get(identifier);r=out['record'];q=quals[identifier]
  assert out['found'] and r['statement']==q['current_statement'] and r['guards']==q['current_guards']
  assert r['remaining_operand']==q['current_remaining_operand'] and r['next_exact_test']==q['current_next_exact_test']
  assert r['semantic_executable'] is False and r['native_ports']==0 and r['full_parent_closed'] is False
  assert out['native_checker_calls']==out['atlas_mutations']==out['automatic_promotions']==0
  checks.append(dict(id=identifier,current_statement_and_guards_exact=True,residual_and_next_test_exact=True,full_parent_closed=False,record_sha256=sha256(json.dumps(r,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()))
 queries=[]
 for question in ['K3 Chow projector CM correction','curved octic primitive cylinder','Q_S all15 nonplane linkage','t435-octic-global-self-intersection3072']:
  out=owner.query(question,4)
  assert out['automatic_promotions']==out['atlas_mutations']==out['native_checker_calls']==0
  if question.startswith('t435-'):assert out['matches'][0]['id']==question and out['matches'][0]['exact_address']
  queries.append(dict(query=question,eligible_records=out['eligible_records'],top4=[m['id']for m in out['matches']],ranking=out['ranking'],authority='Literal retrieval only'))
 owner.verify()
finally:owner.close()
result=dict(schema='Theory435IndependentInstalledOwnerReview-v1',status='PASS',configuration=pin(configuration),frontends=[pin('apoly/reviewed_frontier_qualified_435.py'),pin('apoly/current_atlas_search_qualified_435.py')],installation=pin('campaign-code/theory435/root/publication-installation-v1.json'),installed_outputs_checked=len(installation['outputs']),reviewed_records=info['records'],checks=checks,queries=queries,old_qualification_blob=pin('campaign-code/theory434/root/receiver-qualifications-v2.json'),aliases_activated_by_reviewer=False,automatic_promotions=0,elapsed_seconds=round(time.monotonic()-start,3))
(HERE/'installed-owner-review-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:result[k]for k in ['status','installed_outputs_checked','reviewed_records','elapsed_seconds']},indent=2))
