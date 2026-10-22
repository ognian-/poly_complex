"""Independent narrow check of the installed final v2 configuration."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import hashlib,json,os,subprocess,sys,time

ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
OUT=HERE/'final-v2-runs-v1'
CONFIG='theory442-search-current-v2.json';MANUAL='theory442-search-manual-v2.md'
def pin(path):
 p=ROOT/path;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(path):return json.loads((ROOT/path).read_text())
def run(item):
 label,argv=item;cfg,manual=pin(CONFIG),pin(MANUAL);start=time.monotonic()
 if '--reuse-existing-outputs' in sys.argv:
  r=read(OUT/(label+'.command.json'))
  assert r['argv']==argv and r['configuration']==cfg and r['manual']==manual and r['exit_code']==r['expected_exit']==0
  assert r['configuration_unchanged'] and r['manual_unchanged'] and pin(r['stdout']['path'])==r['stdout'] and pin(r['stderr']['path'])==r['stderr']
  value=read(r['stdout']['path']);assert value['automatic_promotions']==0
  return r,value
 p=subprocess.run(argv,cwd=ROOT,capture_output=True,text=True,timeout=180,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
 stdout,stderr=OUT/(label+'.stdout.json'),OUT/(label+'.stderr.txt');stdout.write_text(p.stdout);stderr.write_text(p.stderr)
 r=dict(label=label,argv=argv,exit_code=p.returncode,expected_exit=0,seconds=time.monotonic()-start,stdout=pin(stdout),stderr=pin(stderr),configuration=cfg,manual=manual,configuration_unchanged=cfg==pin(CONFIG),manual_unchanged=manual==pin(MANUAL))
 (OUT/(label+'.command.json')).write_text(json.dumps(r,indent=2)+'\n')
 assert p.returncode==0 and r['configuration_unchanged'] and r['manual_unchanged'],r
 value=json.loads(p.stdout);assert value['automatic_promotions']==0
 print(json.dumps({'label':label,'exit':p.returncode}),flush=True)
 return r,value
def main():
 OUT.mkdir(parents=True,exist_ok='--reuse-existing-outputs' in sys.argv)
 cfgpin,manualpin=pin(CONFIG),pin(MANUAL)
 assert cfgpin['sha256']=='a826ffc5188b86b16fec1d3ec2aa9efb080a0e36cfc7124a41576af2bfa33df3'
 assert manualpin['sha256']=='a534e1f1c70b515ce057b38bdcc0d51fd194a70872d431631638c189b532f2d4'
 v1,v2=read('theory442-search-current-v1.json'),read(CONFIG)
 allowed={'schema','documentation_revision','immutable_configuration','immutable_manual','manual','previous_documentation_configuration','current_runtime_validation','current_configuration_verification_pending','status','runtime_overlay_command'}
 changed={k for k in set(v1)|set(v2) if v1.get(k)!=v2.get(k)}
 assert changed==allowed
 assert {k:v for k,v in v1.items() if k not in allowed}=={k:v for k,v in v2.items() if k not in allowed}
 assert v2['previous_documentation_configuration']==pin('theory442-search-current-v1.json')
 assert v2['runtime_overlay_command']==v1['runtime_overlay_command'].replace('theory442-search-current-v1.json',CONFIG)
 assert v2['immutable_configuration']==CONFIG and v2['immutable_manual']==v2['manual']==MANUAL
 stagepath=HERE.parent/'runtime/final-config-v2/stage-manifest.json';stage=read(stagepath)
 assert set(stage['changed_configuration_keys'])==changed and stage['configuration']==cfgpin and stage['manual']==manualpin
 assert all(pin(r['path'])==r for r in stage['input_pins'])
 previous=pin(HERE/'configured-public-review-v1.json');frozenmanifest=pin(HERE/'manifest-v1.json')
 assert v2['current_runtime_validation']==previous and v2['current_configuration_verification_pending'] is False
 assert all(pin(r['path'])==r for r in read(HERE/'manifest-v1.json')['files'])
 aliases=[pin('search-current.json'),pin('search-manual.md')]
 commands=[
  ('exact-get',['python3','apoly/reviewed_frontier_qualified_435.py','--config',CONFIG,'get','t442-k3-marked-prior-art-comparison']),
  ('changed-octic',['python3','apoly/checked_source_service_context_429.py','--config',CONFIG,'execute','t442-octic-period-integrality-checked-v1','--input','campaign-code/theory442/octic/requests/changed-integral.json']),
  ('combined-reviewed-query',['python3','campaign-code/theory440/runtime/split_route_v1.py','run','--config',CONFIG,'--directory','/home/ogi-agent/github/poly_complex-theory439-independent-v2','--','query','Theory442','--reviewed-only','--limit','12'])]
 with ThreadPoolExecutor(max_workers=3) as executor:receipts=list(executor.map(run,commands))
 got={r['label']:out for r,out in receipts}
 assert got['exact-get']==read(HERE/'configured-runs-v1/batch-get.stdout.json')['new_records']['t442-k3-marked-prior-art-comparison']
 service=got['changed-octic'];oldservice=read(HERE/'configured-runs-v1/octic-changed.stdout.json')
 assert service['configuration']=={'path':str(ROOT/CONFIG),'sha256':cfgpin['sha256']}
 assert {k:v for k,v in service.items() if k!='configuration'}=={k:v for k,v in oldservice.items() if k!='configuration'}
 combined=got['combined-reviewed-query'];oldcombined=read(HERE/'configured-runs-v1/combined-reviewed-query.stdout.json')
 assert combined['configuration']==combined['reviewed_configuration']==cfgpin
 assert combined['inherited_configuration']==pin('theory439-search-current-v2.json') and combined['inherited_execution'] is None
 assert combined['review_mode']=='root-admitted' and combined['root_admission_pending'] is False
 assert combined['new_filesystem_view_created'] is False and combined['native_contracts_unchanged']
 assert combined['result']==oldcombined['result']
 assert cfgpin==pin(CONFIG) and manualpin==pin(MANUAL)
 assert previous==pin(HERE/'configured-public-review-v1.json') and frozenmanifest==pin(HERE/'manifest-v1.json')
 assert all(pin(r['path'])==r for r in aliases)
 review=dict(schema='Theory442FinalV2RuntimeReview-v1',status='PASS',automatic_promotions=0,configuration=cfgpin,manual=manualpin,
  configured_v1_review=previous,configured_v1_manifest=frozenmanifest,final_stage=pin(stagepath),changed_configuration_keys=sorted(changed),
  comparison_scope='Every configuration key outside the explicit ten-key documentation/review allowlist is literally identical to tested v1; all frozen v1 review files retain exact bytes.',
  native_source_written_service_inputs_exactly_unchanged=True,actual_v2_commands=[r for r,_ in receipts],
  exact_get_identical=True,changed_service_arithmetic_and_context_identical=True,combined_reviewed_result_identical=True,
  inherited_configuration=pin('theory439-search-current-v2.json'),aliases_before_activation=aliases,aliases_unchanged=True,new_filesystem_view_created=False,
  heavy_nonreviewed_query_not_replayed='Actual v1 full query passed after serialized retry; unchanged runtime and computational inputs justify reuse. Initial guard rejection remains preserved in v1.',
  findings=[],limitations=['This receipt binds final v2 routes before alias activation.','No new native construction, mathematical promotion, exhaustive novelty claim or full-parent closure.'])
 target=HERE/'final-v2-runtime-review-v1.json';assert not target.exists();target.write_text(json.dumps(review,indent=2)+'\n')
 files=[Path(__file__),target,HERE/'manifest-v1.json',stagepath,*sorted(p for p in OUT.iterdir() if p.is_file())]
 m=HERE/'final-runtime-manifest-v1.json';assert not m.exists();m.write_text(json.dumps(dict(schema='Theory442FinalRuntimeReviewManifest-v1',status='PASS',automatic_promotions=0,files=[pin(p)for p in files]),indent=2)+'\n')
 print(json.dumps({'status':'PASS','review':pin(target),'manifest':pin(m)},indent=2))
if __name__=='__main__':main()
