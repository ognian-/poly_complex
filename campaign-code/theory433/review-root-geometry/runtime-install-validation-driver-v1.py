from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import json,subprocess,time,copy
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def canonical(v):return json.dumps(v,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
oldpath=ROOT/'theory432-search-current-v2.json';old=json.loads(oldpath.read_text());new=copy.deepcopy(old)
mapping={'apoly/reviewed_frontier_qualified_428.py':'apoly/reviewed_frontier_qualified_433.py','apoly/current_atlas_search_qualified_428.py':'apoly/current_atlas_search_qualified_433.py'}
s=new['reviewed_frontier'];s['entrypoint']=mapping[s['entrypoint']];s['combined_entrypoint']=mapping[s['combined_entrypoint']];s['combined_operator']=pin(ROOT/s['combined_entrypoint'])
s['operator_dependencies']=[pin(ROOT/mapping[x['path']])if x['path']in mapping else x for x in s['operator_dependencies']]
# Prove that no atlas, qualification, receiver or service data changed.
a=copy.deepcopy(old);b=copy.deepcopy(new)
for obj in [a,b]:
 for key in ['entrypoint','combined_entrypoint','combined_operator','operator_dependencies']:obj['reviewed_frontier'].pop(key)
assert a==b
config=D/'runtime-install-validation-config-v1.json';config.write_text(json.dumps(new,indent=2,sort_keys=True)+'\n')
base=['python3','-B','apoly/reviewed_frontier_qualified_433.py','--config',str(config.relative_to(ROOT))]
ident='t427-root-expanded-prym-observer';ident432='t432-root-Pham-marked-integral-cycle-constructor'
jobs=[('get-current432',base+['get',ident432]),('get-inherited427-current432',base+['get',ident]),('old-query-inherited427-current432',['python3','-B','apoly/reviewed_frontier_qualified_428.py','--config','theory432-search-current-v2.json','query',ident,'--limit','1'])]
def run(job):
 name,cmd=job;start=time.perf_counter();r=subprocess.run(cmd,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.PIPE);elapsed=time.perf_counter()-start
 stdout=D/(f'runtime-install-validation-{name}-v1.stdout');stderr=D/(f'runtime-install-validation-{name}-v1.stderr');stdout.write_bytes(r.stdout);stderr.write_bytes(r.stderr)
 result=dict(name=name,command=cmd,returncode=r.returncode,elapsed_seconds=elapsed,stdout=pin(stdout),stderr=pin(stderr));print(name,r.returncode,round(elapsed,3),flush=True);return result
with ThreadPoolExecutor(max_workers=3)as pool:rows=list(pool.map(run,jobs))
assert all(r['returncode']==0 for r in rows)
answers=[json.loads((ROOT/r['stdout']['path']).read_text())for r in rows]
assert all(v['found']is True for v in answers[:2]);assert answers[0]['record']['id']==ident432 and answers[1]['record']['id']==ident
comparison=json.loads((ROOT/'campaign-code/theory433/runtime/latency-comparison-v1.json').read_text());digest=sha256(canonical(answers[0]['record'])).hexdigest();assert digest==comparison['identical_record_view_digests'][0]
assert answers[1]['record']==answers[2]['matches'][0]['record']
rows.extend(run(job)for job in [('get-unknown',base+['get','no-such-record-address-433-review-install']),('get-missing-argument',base+['get'])])
unknown=json.loads((ROOT/rows[3]['stdout']['path']).read_text());assert rows[3]['returncode']==0 and unknown['found']is False and unknown['record']is None and unknown['absence_bound']
assert unknown['native_checker_calls']==unknown['Source_instances']==unknown['automatic_promotions']==unknown['atlas_mutations']==0
assert rows[4]['returncode']==2 and 'identifier'in (ROOT/rows[4]['stderr']['path']).read_text()
installed=json.loads((ROOT/'campaign-code/theory433/root/runtime-installation-v1.json').read_text())
for row in installed['files']:
 for ref in [row['source'],row['installed']]:
  assert pin(ROOT/ref['path'])==ref
assert sha256(oldpath.read_bytes()).hexdigest()=='f4e194adf56032b993979e1c471110b9b2f74fd25b3b8c50650840582eccb9e7'
out=dict(schema='Theory433InstalledCLIGetValidation-v1',status='PASS-INSTALLED-PUBLIC-GET',configuration=pin(config),source_configuration=pin(oldpath),only_runtime_routing_and_operator_pins_changed=True,installed_files=[r['installed']for r in installed['files']],installation_receipt=pin(ROOT/'campaign-code/theory433/root/runtime-installation-v1.json'),expected_current432_receipt=pin(ROOT/'campaign-code/theory433/runtime/latency-comparison-v1.json'),current432_full_record_sha256=digest,inherited427_current432_full_record_sha256=sha256(canonical(answers[1]['record'])).hexdigest(),full_qualified_view_equal=True,comparison_guard='The inherited427 record is compared against the old428 frontend on identical432 qualification data, not against an obsolete427-qualified projection.',literal_absence_bounded=True,missing_argument_rejected=True,commands=rows,timing_scope='Concurrent smoke calls, not a latency benchmark. Cold owner/dependency cost remains pending.',source_execution_credit=0,automatic_promotions=0,root_adjudicated=False)
(D/'runtime-install-validation-cli-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS installed public get validation',flush=True)
