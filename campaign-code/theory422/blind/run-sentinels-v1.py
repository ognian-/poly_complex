from pathlib import Path
import datetime, hashlib, json, subprocess, sys, time
ROOT=Path('/home/ogi-agent/github/poly_complex')
OUT=ROOT/'campaign-code/theory422/blind'
CONFIG='theory421-search-current-v1.json'
CLIENTS=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid']
def stamp(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def pin(p):
 p=Path(p); p=p if p.is_absolute() else ROOT/p
 b=p.read_bytes(); return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,v):
 p=OUT/n
 with p.open('x') as f: json.dump(v,f,indent=2,sort_keys=True); f.write('\n')
queries=[
 ('classical-hodge','Chow cycle rational same object filtered period comparison'),
 ('categorical-kahler','off diagonal native geometric arrow same object nonlinear moment'),
 ('discrete-lie','equivariant chain building apartment globalization stabilizer'),
 ('condensed-perfectoid','solid completed tensor infinite limit perfectoid descent'),
 ('orthogonal-jones','Jones subfactor Markov trace positivity index')]
config=json.loads((ROOT/CONFIG).read_text())
refs=[pin(p) for p in ['AGENTS.md','benchmark-halo-protocol.md',CONFIG,'theory421-search-manual-v1.md','halo-deltas/theory421/manifest.json','benchmark-clients/manifest.json','apoly/reviewed_frontier_qualified.py']+[f'benchmark-clients/{c}-v31.json' for c in CLIENTS]]
for k in ['current_written_atlas','current_written_grammar']:
 assert pin(config[k]['path'])==config[k]; refs.append(config[k])
refs.append(config['reviewed_frontier']['manifest'])
freeze=dict(schema='Theory422BlindQuestionProbeFreeze-v1',baseline_commit='16e320d3beaa4196c8bc307190e3b9a1938b4c57',frozen_at=stamp(),prefrontier_pins=refs,queries=[dict(probe_id=c,question=q,display_limit=3,command=['python3','-B','apoly/reviewed_frontier_qualified.py','--config',CONFIG,'query',q,'--limit','3']) for c,q in queries],mode='Read-only current-qualified written retrieval; no Source owner, native path search or mathematical execution.',bounds=dict(queries=5,display_per_query=3,native_checker_calls=0,construction_depth=0),hypothesis='Client-level residual producers are not supplied merely by a nearby scoped written record. Exact record-local guards decide any candidate.',falsifier='A retrieved same-receiver construction with every stable discharge test and original guards met falsifies the corresponding open-residual hypothesis; similarity alone does not.',orthogonal_question='Can a finite positive Gram or Markov-trace check serve as an all-depth subfactor/Jones realization? Look for the missing tower/coherence/positivity producer.',corpus_reads=0,automatic_promotions=0,root_adjudicated=False)
write('prospective-probes-v1.json',freeze)
write('exposure-ledger-v1.json',dict(schema='Theory422BlindExposureLedger-v1',created_at=stamp(),allowed_inputs=[r['path'] for r in refs],exposure_notes=['Read the authorized frozen Theory421 manual, including its inherited current-frontier summary and existence of successor paths; did not open any planning/successor file or Theory422 frontier material.','Enumerated public benchmark and atlas path names without opening Theory422 files.','Public baseline atlas records and receiver qualifications are read by the pinned reviewed retrieval owner.','No external corpus, OAI math, or ../poly-assist content read.'],prohibited_reads=[],corpus_reads=0,theory422_expected_conclusions_reads=0,own_files_only=True))
receipts=[]
for c,q in queries:
 cmd=['python3','-B','apoly/reviewed_frontier_qualified.py','--config',CONFIG,'query',q,'--limit','3']
 started=stamp(); tick=time.monotonic()
 proc=subprocess.run(cmd,cwd=ROOT,capture_output=True)
 for ext,b in [('stdout.json',proc.stdout),('stderr.txt',proc.stderr)]:
  with (OUT/f'{c}.{ext}').open('xb') as f:f.write(b)
 row=dict(probe_id=c,command=cmd,cwd=str(ROOT),started_at=started,finished_at=stamp(),elapsed_seconds=round(time.monotonic()-tick,3),exit_code=proc.returncode,stdout=pin(OUT/f'{c}.stdout.json'),stderr=pin(OUT/f'{c}.stderr.txt'),prospective_freeze=pin(OUT/'prospective-probes-v1.json'))
 receipts.append(row)
 print(c,proc.returncode,len(proc.stdout),flush=True)
write('blind-ledger-v1.json',dict(schema='Theory422BlindProbeLedger-v1',baseline_commit=freeze['baseline_commit'],corpus_reads=0,automatic_promotions=0,receipts=receipts,hardlink_view_created=False))
