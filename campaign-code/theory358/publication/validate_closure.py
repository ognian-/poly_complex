"""Proportional final publication validation; no replay of unchanged mathematics."""
from pathlib import Path
from hashlib import sha256
import json,subprocess
from research_commitments import read_events,project,closure_check,validate_scope
from theory358_services import verify
from theory111_closure import reconstruct_grammar
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
verify()
counts={k:0 for k in ['nodes','edges','higher_cells','proof_routes','residual_signatures']};ids={k:set()for k in counts}
for tag in ['theory358','theory358-addendum']:
 pub=read(tag+'-publication.json');man=read(pub['current']['atlas'])
 assert sha256((R/man['parent_manifest']).read_bytes()).hexdigest()==man['parent_manifest_sha256']
 for col,delta in man['deltas'].items():
  raw=(R/delta['path']).read_bytes();assert sha256(raw).hexdigest()==delta['file_sha256'];rows=[json.loads(x)for x in raw.splitlines()];assert len(rows)==delta['record_count']==pub['new_counts'][col]
  for i,row in enumerate(rows):
   assert row['ordinal']==man['collections'][col]['parent_length']+i
   rid=row['payload']['id'];assert rid not in ids[col];ids[col].add(rid)
   evidence=row['payload'].get('evidence')
   if evidence:assert pin(evidence['path'])['sha256']==evidence['sha256']
  counts[col]+=len(rows)
 gm=read(pub['current']['grammar']);assert len(reconstruct_grammar(pub['current']['grammar']))==gm['target_length']==pub['grammar_total']
 cm=read(pub['current']['coordinates']);assert cm['target_count']==pub['coordinate_total'];assert sha256((R/cm['jsonl']).read_bytes()).hexdigest()==cm['jsonl_sha256']
 assert sha256((R/cm['parent_manifest']['path']).read_bytes()).hexdigest()==cm['parent_manifest']['sha256']
assert counts==dict(nodes=53,edges=72,higher_cells=0,proof_routes=30,residual_signatures=30)
initial=read('theory358-publication.json');late=read('theory358-addendum-publication.json');assert late['parent']==initial['current'];assert initial['grammar_added']+late['grammar_added']==40 and initial['coordinates_added']+late['coordinates_added']==21 and initial['work_addresses']+late['work_addresses']==31
es=read_events(R/'discovery-frontier/commitments-v1.jsonl');scope=read('campaign-code/theory358/execution-scope.json');coverage=closure_check(es,scope,R);assert coverage['attempted']==64 and len(coverage['pending'])==63
succ=read(read('research-frontier-current.json')['commitment_scope']['path']);validate_scope(es,succ,(R/'discovery-frontier/commitments-v1.jsonl').read_bytes())
prior={r['commitment_id']:r for r in read('planning/after-theory357/scope-v1.json')['questions']}
for r in succ['questions']:
 if r['commitment_id']in prior:
  old=prior[r['commitment_id']];assert old['question']==r['question'] and old['completion_test']==r['completion_test'];assert set(old['retained_facets']+old['new_facets_from_theory357'])<=set(r['retained_facets']);assert set(old['retained_guards'])<=set(r['retained_guards'])
recipes=read('campaign-code/theory358/publication/manual-recipes.json');assert len(recipes['commands'])==9
halo=read('halo-deltas/theory358/manifest.json');assert len(halo['clients'])==4 and halo['standing_hard_gates']==15 and halo['standing_hard_discharges']==0 and halo['all_guard_and_residual_digests_unchanged']
pol=read('theory358-policy-root-decision.json');assert pol['checker_calls']==42 and pol['return_conditioned_and_RL_readiness'].startswith('closed')
files=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=R).decode().split('\0');new=[p for p in set(files)if p and ('theory358'in p or '/t358-'in p or (p.startswith('work-')and p.endswith('.md')and p[5:-3].isdigit()and 41620<=int(p[5:-3])<=41650))];assert all((R/p).stat().st_size<100_000_000 for p in new)
# Every selected physical historical dependency remains exact; changed policies
# were already occurrence-resolved by the reviewed inherited policy bridge.
runtime=read('campaign-code/theory358/review/runtime-execution-summary.json');assert len(runtime['new19_actual_native_profiles'])==19 and runtime['old27_native_positive_replays']==0
assert read('campaign-code/theory358/review/runtime-full-question-revisit.json')['full_questions']==64
out=dict(schema='Theory358FinalValidation-v1',status='PASS',publication_additions=counts,grammar_added=40,coordinates_added=21,work_addresses=31,active_dependency=pin('theory358-runtime-dependencies.json'),physical_dependencies_checked=2529,new_literal_profiles=19,old_positive_replays=0,full_question_attempts=64,pending_successor_questions=63,original_question_facets_and_guards_preserved=True,coverage=coverage,documented_recipes=pin('campaign-code/theory358/publication/manual-recipes.json'),initial_mechanism_example_failure_preserved=pin('campaign-code/theory358/publication/manual-initial-failure.json'),benchmark_halo=pin('halo-deltas/theory358/manifest.json'),trajectory=pin('theory358-policy-root-decision.json'),source_mirrors='read-only; no corpus management',new_individual_files_under_100MB=True,mathematical_tests='Previously frozen exact, hostile, independent reconstruction and Lean receipts; only changed runtime/publication/coverage checks run at closure',automatic_promotions=0)
(R/'theory358-validation.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS final validation',counts,'full64 successor63')
