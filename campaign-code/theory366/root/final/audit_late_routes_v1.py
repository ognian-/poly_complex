"""Independent metadata coverage of late accepted routes, not a proof checker."""
from pathlib import Path
import argparse, hashlib, json

ROOT=Path(__file__).resolve().parents[4]
OWN=Path(__file__).resolve().parent
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def canonical(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False)
def walk(v):
 if isinstance(v,dict):
  yield v
  for x in v.values():yield from walk(x)
 elif isinstance(v,list):
  for x in v:yield from walk(x)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--scope',required=True);ap.add_argument('--output',default='late-route-coverage-audit-v1.json');a=ap.parse_args()
 scope=read(a.scope);parents={q['commitment_id']:q for q in scope['questions']};checks=[]
 def check(name,test,details=None):checks.append(dict(check=name,passed=bool(test),details=details))
 wp='campaign-code/theory366/root/final/moment-poly-directed-route-root-v1.json';w=read(wp)
 paths=['campaign-code/theory366/recurrent/current-export-v1/moment-poly-directed-route-advisory-v'+str(i)+'.json'for i in (1,2,3)]
 versions=[read(p)for p in paths];current=versions[-1]
 check('Exact full three advisory variants preserved in root wrapper',w['full_current_advisory_variant']==current and w['full_historical_advisory_variants']==versions[:2])
 check('All seven full current tests retained exactly',len(current['complete_successor_tests'])==7 and w['complete_successor_tests']==current['complete_successor_tests'])
 incidences={p['parent_id']for p in current['full_original_parent_incidences']}
 check('All seven original incidences are existing unchanged parent IDs',len(incidences)==7 and set(w['parents'])==incidences and incidences<=set(parents))
 check('Complete late root wrapper occurs in scope',any(row==w for row in walk(scope)))
 for cid in sorted(incidences):
  q=parents[cid];all_records={canonical(row)for row in walk(q)}
  check(cid+': full root wrapper is locally retained',canonical(w)in all_records)
  for i,test in enumerate(current['complete_successor_tests']):
   check(cid+': full test '+test['test_id']+' survives',canonical(test)in all_records)
   check(cid+': test '+test['test_id']+' is actionable',test['question']in q['next_action']and test['test']in q['next_action'])
  check(cid+': late wrapper is an explicit watched input',wp in q['watch_inputs'])
  check(cid+': complete parent remains partial',q['status']in ('partial','pending','blocked'))
 check('Frozen31/newnative0 boundary is explicit',w['root_adjudication']['admitted_into_frozen_31_facet_publication']is False and w['root_adjudication']['new_facet_ids']==w['root_adjudication']['new_native_ports']==0 and w['root_adjudication']['all_original_broader_parents_remain_partial']is True)
 check('Actual ordinary topology variance and source C4 guards remain',current['exact_receivers']['poly']['cell_counts']['C4']==0 and 'coker(g*)'in current['loss_targets']['correct_variance']and 'injective'in current['loss_targets']['correct_variance']and current['native_ports_added']==0 and current['native_checker_calls']==0)
 for name,ref in current['proof_and_check_pins'].items():
  actual=pin(ref['path']);check('Exact pin '+name,actual['sha256']==ref['sha256']and actual['bytes']==ref['bytes'])
 check('Scope retains exact pending lost-lattice/choice and candidate universal-span guards',current['loss_targets']['explicit_native_integer_basis_for_B']=='pending'and current['loss_targets']['degree3_homology_kernel']['direct_sum_rank']==83 and next(x for x in w['complete_successor_tests']if x['test_id']=='directed-family-producer-span')['authority'].startswith('New candidate question only'))
 ledger=read_ledger= [json.loads(line)for line in(ROOT/'discovery-frontier/commitments-v1.jsonl').read_text().splitlines()]
 for cid in sorted(incidences):
  attempts=[e for e in ledger if e.get('event')=='attempt'and e.get('commitment_id')==cid]
  latest=max(attempts,key=lambda e:e['sequence']);records={canonical(row)for row in walk(latest)}
  check(cid+': complete late route is in actual latest commitment attempt',canonical(w)in records)
  check(cid+': late producer changes have an explicit revisit trigger',wp in latest['revisit_triggers'])
 check('Zero integer promotions throughout complete late route',all(type(row['automatic_promotions'])is int and row['automatic_promotions']==0 for row in walk(w)if'automatic_promotions'in row))
 # Quantile/angular/ranking remain full guarded candidate routes, not admitted native constructions.
 routes=scope.get('new_cross_line_construction_routes_from_theory366',[])
 check('All four full new construction routes retained',len(routes)==4 and any(row==w for row in routes))
 for route in routes:
  for cid in route['parents']:
   q=parents[cid]
   check(cid+': full route question/first-test preserved',route['question']in q['next_action']and route['first_test']in q['next_action']and any(row==route for row in walk(q)))
 ranking=[r for r in routes if r['parents']==['search-prospective-cross-lineage']]
 rp='campaign-code/theory366/recurrent/current-export-v1/metadata-history-crowding-advisory-v1.json'
 if(ROOT/rp).exists():
  advice=read(rp)
  check('Complete actual ranking-crowding advice retained',len(ranking)==1 and ranking[0].get('full_current_advisory_variant')==advice)
  q=parents['search-prospective-cross-lineage'];records={canonical(row)for row in walk(q)}
  for test in advice['persistent_successor_tests']:
   check('Ranking test '+test['test_id']+' complete record/falsifier survives',canonical(test)in records)
   check('Ranking test '+test['test_id']+' is actionable',all(test[k]in q['next_action']for k in ('question','required','completion')))
 receipt=dict(schema='Theory366IndependentLateRouteCoverage-v1',passed=all(x['passed']for x in checks),checks=checks,automatic_promotions=0,advisory_only=True,new_Source_instances=0,new_native_checker_calls=0,proof_replays=0,input_pins=[pin(a.scope),pin(wp),*[pin(p)for p in paths]],scope='Complete variant/test/action/watch conservation and authority boundary; independent ordinary-topology proof is separately pinned.')
 out=OWN/a.output
 with out.open('x')as f:json.dump(receipt,f,sort_keys=True,indent=2);f.write('\n')
 print(json.dumps(dict(passed=receipt['passed'],checks=len(checks),failed=[x['check']for x in checks if not x['passed']])))
if __name__=='__main__':main()
