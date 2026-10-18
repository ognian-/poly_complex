"""Independent structural conservation audit; no mathematical replay or promotion."""
from pathlib import Path
from hashlib import sha256
import gzip,json,sys,time
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
P=ROOT/'campaign-code/theory433/publication-engineering/assembled-v1'
cache={};pins={}
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p
 if p not in cache:
  b=p.read_bytes();pins[str(p)]=pin(p);cache[p]=json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
 return cache[p]
def checked(p):assert pin(p['path'])==p;return read(p['path'])
def resolve(r):
 o=checked(r['manifest'])
 for k in r['json_pointer'].split('/')[1:]:
  k=k.replace('~1','/').replace('~0','~');o=o[int(k)]if isinstance(o,list)else o[k]
 return o
def main():
 began=time.monotonic();scope=read(ROOT/'campaign-code/theory433/opening-engineering/scope-v1.json');old=scope['complete_current_inputs'];checks=[]
 cov=read(P/'complete-receiver-coverage.json.gz')['rows'];bindings=checked(old['complete_binding_handoff'])['rows'];assert len(cov)==len(bindings)==2272
 assert len({r['commitment_id']for r in cov})==63
 for i,(a,b)in enumerate(zip(bindings,cov)):
  assert (a['commitment_id'],a['facet_id'])==(b['commitment_id'],b['facet_id'])
  assert b['historical_binding']['manifest']==old['complete_binding_handoff'] and b['historical_binding']['json_pointer']==f'/rows/{i}'
  assert a['all_context_indices']==b['all_context_indices']
  for key in ['exact_original_question','exact_original_completion']:assert a[key]==b[key]
  assert not b['full_parent_closed'] and not b['facet_closed'] and b['successor_pending']
  assert b['actual_primary_receiver_pass'] in b['all_current_receiver_views']
 active={n for r in cov for n in r['all_context_indices']};assert len(active)==5067
 contextpin=scope['current_context_projection']['original_complete_context_inventory'];context=checked(contextpin)
 checks.append(dict(check='all-2272-bindings-63-parents-and-5067-active-contexts-with-exact-original-predicates',status='PASS'))
 variants=read(P/'literal-variant-adjudications.json')['rows'];prior=checked(old['complete_literal_variants'])['rows'];assert len(variants)==len(prior)==601
 for i,(a,b)in enumerate(zip(prior,variants)):
  assert b['inherited_full_variant']['manifest']==old['complete_literal_variants'] and b['inherited_full_variant']['json_pointer']==f'/rows/{i}'
  assert a['facet_id']==b['facet_id'] and b['exact_original_predicate_unchanged'] and not b['full_original_variant_closed']
 portfolio=read(P/'successor-test-portfolio.json');assert len(portfolio['test_occurrences'])==89 and portfolio['complete_original_context_inventory']==contextpin
 for i,t in enumerate(portfolio['test_occurrences']):assert t['ordinal']==i+1 and t['exact_inherited_test']['manifest']==scope['current_execution_test_portfolio'] and t['exact_inherited_test']['json_pointer']==f'/test_occurrences/{i}'
 checks.append(dict(check='601-variants-89-original-test-references-complete-context-inventory',status='PASS'))
 source=read(P/'source-followups.json');prior=checked(old['source_followups']);assert source['source_actions']==prior['source_actions']and len(source['source_actions'])==46
 assert source['additional_source_followups'][:len(prior['additional_source_followups'])]==prior['additional_source_followups'] and len(source['additional_source_followups'])==225
 rows=read(P/'source-consumer-probes.json')['rows'];before=checked(old['source_consumer_probes'])['rows'];assert len(rows)==2259 and len(before)==2183
 key=lambda r:(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])
 assert len({key(r)for r in rows})==2259
 for i,(a,b)in enumerate(zip(before,rows)):
  assert key(a)==key(b) and b['full_inherited_consumer']['manifest']==old['source_consumer_probes']and b['full_inherited_consumer']['json_pointer']==f'/rows/{i}'
  assert b['all_actual_current_consumer_passes']and not b['full_parent_closed']and b['independent_execution_credit']==0
 checks.append(dict(check='46-literal-225-supplemental-source-prefixes-and-2259-source-consumers',status='PASS'))
 discovery=read(P/'complete-discovery-handoff.json');qs=discovery['questions'];before=checked(old['new_discovery_handoff'])['questions'];assert len(qs)==1625 and len(before)==1580
 assert len({q['id']for q in qs})==1625 and sum(len(q['tests'])for q in qs)==10189
 changes=[]
 for i,(a,b)in enumerate(zip(before,qs)):
  assert a['id']==b['id']and a['tests']==b['tests']
  assert b['historical_discovery']['manifest']==old['new_discovery_handoff']and b['historical_discovery']['json_pointer']==f'/questions/{i}'
  assert not b['full_parent_closed']and not b['automatic_reopening']
  if a.get('question_closed',False)!=b['question_closed']:changes.append(b['id'])
  assert set(b['declared_primary_next_questions_by_consumer'])=={str(n)for n in b['tests']}
 assert changes==['t427-runtime-published427-replay']
 closed=[q for q in qs if q['question_closed']];assert len(closed)==4 and sum(len(q['tests'])for q in closed)==9
 for q in closed:assert q['scoped_completion']and q['reopening_conditions']and q['mandatory_successor_consumers']
 cm15=next(q for q in qs if q['id']=='t432-CM15-fullC49-H1-producer-and-higher-tensor') if any(q['id']=='t432-CM15-fullC49-H1-producer-and-higher-tensor'for q in qs)else None
 assert sum(not q['question_closed']for q in qs)==1621
 checks.append(dict(check='1580-original-plus45-new-questions-10189-consumers-4-exact-completions-9-retained-consumers',status='PASS',only_changed_state=changes))
 report=read(P/'assembly-report.json');assert report['status']=='COMPLETE-ADVISORY-ROOT-ADMISSION-REQUIRED'and report['blockers']==[]
 assert report['counts']['historical_contexts']==5353 and report['counts']['completed_contexts']==286
 for p in pins.values():assert pin(p['path'])==p
 out=dict(schema='Theory433IndependentStructuralContinuityReview-v1',status='PASS',checks=checks,counts=report['counts'],inputs=list(pins.values()),automatic_promotions=0,canonical_mutation=False,mathematical_substantiveness_not_inferred=True,wall_seconds=round(time.monotonic()-began,2))
 target=D/'continuity-v1.json';assert not target.exists();target.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status='PASS',checks=len(checks))))
if __name__=='__main__':main()
