#!/usr/bin/env python3
"""Fresh blind Theory377 benchmark sentinel. Engineering from Theory376 only."""
import concurrent.futures, hashlib, json, pathlib, subprocess, sys, time
from datetime import datetime, timezone
R=pathlib.Path(__file__).resolve().parents[3]
O=pathlib.Path(__file__).resolve().parent
BASE='33ead6a379d00cad9d936cfc4f18e54f53876f8d'
def utc(): return datetime.now(timezone.utc).isoformat()
def pin(p):
 p=str(p); b=(R/p).read_bytes(); return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(p,d):
 with (O/p).open('x') as f: json.dump(d,f,sort_keys=True,indent=2); f.write('\n')
cmd=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search.py','--config','theory376-search-current-v1.json']
questions={
 'classical-hodge':'rational Chow cycle class proper flat full target span filtered period same smooth projective carrier',
 'categorical-kahler':'off diagonal response identity native geometric morphism same carrier natural nonlinear moment comparison',
 'discrete-lie':'equivariant chain map incidence augmentation measurable boundary apartment overlap opposition lattice field rigidity',
 'condensed-perfectoid':'finite free condensed comparison solid base change completed tensor infinite limit effective descent perfectoid tower',
}
def prepare():
 head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip(); assert head==BASE,head
 paths=['AGENTS.md','benchmark-halo-protocol.md','search-manual.md','search-current.json','theory376-search-current-v1.json','theory376-search-manual-v1.md','theory368-search-manual-v3.md','benchmark-clients/manifest.json','benchmark-clients/manifest-v31.json','atlas-deltas/theory376/atlas/manifest.json','atlas-deltas/theory376/grammar-manifest.json','atlas-deltas/theory376/reviewed-frontier-manifest-v1.json','theory376-coordinate-delta.json','atlas-deltas/theory368/atlas/manifest.json','atlas-deltas/theory368/grammar-manifest.json','theory368-coordinate-delta.json','theory368-search-data-dependencies-v1.json','apoly/current_atlas_search.py','apoly/reviewed_frontier_search.py','apoly/theory368_search.py','campaign-code/theory361/run-python.sh','campaign-code/theory358/run-python.sh',str((O/'run_blind_v1.py').relative_to(R))]
 registry=json.loads((R/'benchmark-clients/manifest.json').read_text()); specs=[]; probes=[]
 save('given-empty-v1.json',[])
 for c in registry['clients']:
  d=json.loads((R/c['path']).read_text()); paths.append(c['path'])
  specs.append({k:d[k] for k in ['client_id','spec_version','digest','hard_obligations','normalized_residuals','type_guards','forbidden_relaxations','hostile_controls','initial_interfaces','target_interface']})
  probes.append(dict(id=c['client_id']+'--written',client_id=c['client_id'],mode='reviewed-only',question=questions[c['client_id']],hypothesis='A root-reviewed record might supply a literal guarded benchmark producer or narrow a registered residual.',falsifier='An apparent match changes the receiver, omits a guarded operand, or has no literal output of the hard target sort.',argv=cmd+['query',questions[c['client_id']],'--reviewed-only','--limit','4']))
  for h in d['hard_obligations']:
   probes.append(dict(id=c['client_id']+'--'+h['expected_type'],client_id=c['client_id'],mode='native-interface-visibility-empty-given',question='Does the installed native registry expose a producer of '+h['expected_type']+' with bindings from the empty supplied operand set?',obligation=h,hypothesis='A declared producer may exist, but exact receiver and supplied-input guards still require checking.',falsifier='No typed producer is visible, or no binding exists; this is bounded interface visibility, not mathematical nonexistence.',argv=cmd+['interfaces','--output-sort',h['expected_type'],'--given',str((O/'given-empty-v1.json').relative_to(R)),'--limit','16']))
 probes.append(dict(id='current-info',mode='current-version',argv=cmd+['info']))
 for p in probes: (O/p['id']).mkdir()
 # Reserve all output routes before any current Source owner can initialize.
 pins=[pin(p) for p in paths]
 save('question-manifest-v1.json',dict(schema='Theory377BlindQuestions-v1',frozen_utc=utc(),baseline_commit=head,role='fresh sentinel and skeptical reviewer',blind_exposure='Current operational docs/code and standing benchmark specifications only; Theory376 blind driver read solely for engineering. No next-campaign-after-theory376.md, Theory377 plans, frontier results, or corpus/literature suggestions.',source_pins=pins,clients=specs,probes=probes,bounds=dict(reviewed_queries=4,reviewed_display_limit=4,native_interface_queries=15,native_display_limit=16,native_given=[],catalogue=False,native_execution_requested=False,native_checker_budget=0,timeout_seconds_per_cli=180,concurrent_subprocesses=4),nonclaims=['No native path search or construction is requested; the native check tests only installed typed interface visibility with empty literal inputs.','Reviewed written evidence is not an installed native executor.','No universal nonexistence or hard-gate discharge follows from absent retrieval.','No historical conclusion is imported as a fresh result.'],automatic_promotions=0))
 save('question-proposal-seal-v1.json',dict(schema='Theory377BlindQuestionSeal-v1',sealed_utc=utc(),question_manifest=pin(str((O/'question-manifest-v1.json').relative_to(R))),automatic_promotions=0))
 print(json.dumps(pin(str((O/'question-proposal-seal-v1.json').relative_to(R)))))
def run(p):
 start=utc(); t=time.monotonic()
 try:
  r=subprocess.run(p['argv'],cwd=R,capture_output=True,timeout=180); code=r.returncode; out=r.stdout; err=r.stderr
 except subprocess.TimeoutExpired as e: code=124; out=e.stdout or b''; err=e.stderr or b''
 (O/p['id']/'stdout.json').write_bytes(out); (O/p['id']/'stderr.txt').write_bytes(err)
 result=dict(id=p['id'],start_utc=start,end_utc=utc(),elapsed_seconds=time.monotonic()-t,returncode=code,argv=p['argv'],stdout=pin(str((O/p['id']/'stdout.json').relative_to(R))),stderr=pin(str((O/p['id']/'stderr.txt').relative_to(R))))
 save(p['id']+'/receipt-v1.json',result); return result
if __name__=='__main__':
 if sys.argv[1:] == ['prepare']: prepare()
 elif sys.argv[1:] == ['run']:
  q=json.loads((O/'question-manifest-v1.json').read_text())
  assert all(pin(p['path'])==p for p in q['source_pins'])
  with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool: results=list(pool.map(run,q['probes']))
  after=[pin(p['path']) for p in q['source_pins']]
  save('execution-manifest-v1.json',dict(schema='Theory377BlindActualExecution-v1',completed_utc=utc(),question_manifest=pin(str((O/'question-manifest-v1.json').relative_to(R))),runs=results,pins_after=after,pins_unchanged=after==q['source_pins'],automatic_promotions=0))
  print(json.dumps(dict(runs=len(results),returncodes=[r['returncode'] for r in results],pins_unchanged=after==q['source_pins'])))
 else: raise SystemExit('Use prepare or run')
