#!/usr/bin/env python3
"""Frozen blind sentinel runner: no corpus, no frontier, no mutation."""
from pathlib import Path
import concurrent.futures, datetime, hashlib, json, os, subprocess, time
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
BASE='54d3e2ab364a830c81d9dcc673ee02500e8f710e'
def stamp():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def dump(p,x):p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()==BASE
config=json.loads((ROOT/'search-current.json').read_text())
manifest=json.loads((ROOT/'benchmark-clients/manifest.json').read_text())
clients=[json.loads((ROOT/c['path']).read_text()) for c in manifest['clients']]
paths=['AGENTS.md','benchmark-halo-protocol.md','search-current.json','search-manual.md','theory407-search-current-v2.json','benchmark-clients/manifest.json','benchmark-clients/manifest-v31.json',config['entrypoint'],'apoly/theory368_search.py','campaign-code/theory361/run-python.sh',config['source_context_manifest'],config['data_dependency']['path'],config['runtime_revision']['path'],config['runtime_revision']['operational_contract']]
paths+=list(config['data'].values())+[c['path'] for c in manifest['clients']]
for k in ['current_written_atlas','current_written_grammar','current_written_coordinates']:paths.append(config[k]['path'])
for k in ['manifest','current_receiver_qualifications']:paths.append(config['reviewed_frontier'][k]['path'])
for k in ['manifest','admission','dispatcher']:paths.append(config['checked_source_services'][k]['path'])
paths.append(config['native_composition_extension']['admission']['path'])
paths+= [x['path'] for x in config['reviewed_frontier']['operator_dependencies']]
for f in ['search-current.json','search-manual.md']:(OUT/('baseline-'+f)).write_bytes((ROOT/f).read_bytes())
(OUT/'empty-given-v1.json').write_text('[]\n')
dump(OUT/'pins-v1.json',dict(schema='Theory408BlindPins-v1',baseline_commit=BASE,frozen_at=stamp(),files=[pin(p) for p in sorted(set(paths))],source_policy='No corpus or primary-source texts opened. Source visibility is pinned by source_context_manifest, data dependency, reviewed manifest, mandatory qualifications and baseline commit.'))
dump(OUT/'client-specs-v1.json',clients)
launcher=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','--config','theory407-search-current-v2.json']
commands=[dict(id='info',kind='runtime-declaration',argv=launcher+['info'])]
for c in clients:
 for obligation in c['hard_obligations']:
  commands.append(dict(id=obligation['id'].lower(),client=c['client_id'],kind='exact-gate-declaration',expected_type=obligation['expected_type'],argv=launcher+['grammar','--output-sort',obligation['expected_type'],'--limit','4']))
questions={
 'classical-hodge':'rational Hodge algebraic cycle filtered period',
 'categorical-kahler':'off diagonal response native geometric same object',
 'discrete-lie':'equivariant chain measurable boundary building globalization',
 'condensed-perfectoid':'finite free condensed solid tensor limit perfectoid',
 'orthogonal-surprise':'Jones index subfactor principal graph amenability'}
for c,q in questions.items():commands.append(dict(id=c+'-reviewed',client=c,kind='current-reviewed-retrieval',argv=launcher+['query',q,'--reviewed-only','--limit','4']))
commands.append(dict(id='live-policy-gate',kind='native-policy-gate',client='classical-hodge',argv=launcher+['interfaces','--given',str((OUT/'empty-given-v1.json').relative_to(ROOT)),'--output-sort','GlobalAlgebraicCycleRealization','--limit','1']))
suite=dict(schema='Theory408BlindProspectiveSuite-v1',frozen_at=stamp(),baseline_commit=BASE,role='fresh blind sentinel',commands=commands,search_bounds=dict(reviewed_limit=4,grammar_limit=4,policy_gate_limit=1,raw_given_objects=0,catalogue=False,native_execution=False,checker_budget=0,command_timeout_seconds=90,max_workers=3),nonclaims=['Declaration is not a native interface.','A finite reviewed query miss is not impossibility.','No Theory408 frontier or conditioned evidence is visible.','No full-target interface success or exhaustive native route search is claimed.'],forbidden_reads=['next-campaign-after-theory407-v1.md','planning/after-theory407','Theory408 frontier packets','corpus and source suggestions'],automatic_promotions=0)
dump(OUT/'prospective-suite-v1.json',suite)
dump(OUT/'prospective-seal-v1.json',dict(sealed_at=stamp(),suite=pin(str((OUT/'prospective-suite-v1.json').relative_to(ROOT))),pins=pin(str((OUT/'pins-v1.json').relative_to(ROOT))),runner=pin(str(Path(__file__).relative_to(ROOT)))))
print('Prospective suite frozen before search calls',flush=True)
def run(c):
 started=stamp();t=time.monotonic();env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
 try:
  p=subprocess.run(c['argv'],cwd=ROOT,env=env,text=True,capture_output=True,timeout=90)
  stdout,stderr,code,status=p.stdout,p.stderr,p.returncode,'completed'
 except subprocess.TimeoutExpired as e:
  stdout=e.stdout or '';stderr=e.stderr or '';code=None;status='timeout'
  if isinstance(stdout,bytes):stdout=stdout.decode(errors='replace')
  if isinstance(stderr,bytes):stderr=stderr.decode(errors='replace')
 (OUT/(c['id']+'.stdout.json')).write_text(stdout)
 (OUT/(c['id']+'.stderr.txt')).write_text(stderr)
 result=dict(command=c,started_at=started,finished_at=stamp(),wall_seconds=round(time.monotonic()-t,4),returncode=code,status=status,stdout=pin(str((OUT/(c['id']+'.stdout.json')).relative_to(ROOT))),stderr=pin(str((OUT/(c['id']+'.stderr.txt')).relative_to(ROOT))))
 dump(OUT/(c['id']+'.command-v1.json'),result)
 print(c['id'],code,status,flush=True)
 return result
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:results=list(ex.map(run,commands))
dump(OUT/'execution-v1.json',dict(schema='Theory408BlindExecution-v1',prospective_suite=pin(str((OUT/'prospective-suite-v1.json').relative_to(ROOT))),commands=results,automatic_promotions=0))
print('Execution complete',flush=True)
