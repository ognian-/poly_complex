"""Actual current-config CLI checks, independent of publisher and wrapper harness."""
from pathlib import Path
from hashlib import sha256
import argparse,concurrent.futures,copy,json,subprocess,time
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
parser=argparse.ArgumentParser();parser.add_argument('--config',default='theory427-search-current-v1.json');parser.add_argument('--manual',default='theory427-search-manual-v1.md');parser.add_argument('--version',type=int,default=1);args=parser.parse_args()
CFG=args.config;MAN=args.manual;V=str(args.version)
def read(p):return json.loads((R/p).read_text())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def call(name,cmd,code=0):
 t=time.monotonic();p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=300)
 op=D/('public-responses-v'+V)/(name+'.stdout');ep=op.with_suffix('.stderr');op.parent.mkdir(exist_ok=True);op.write_text(p.stdout);ep.write_text(p.stderr)
 assert p.returncode==code,(name,p.returncode,p.stderr[:300],p.stdout[:300]);value=json.loads(p.stdout if p.stdout.strip() else p.stderr)
 return dict(name=name,command=cmd,returncode=p.returncode,seconds=round(time.monotonic()-t,3),stdout=pin(op),stderr=pin(ep),automatic_promotions=0),value
cfgpin=pin(CFG);manpin=pin(MAN)
cfg=read(CFG);old=read('theory426-search-current-v1.json');registry=read(cfg['checked_source_services']['manifest']['path']);oldregistry=read(old['checked_source_services']['manifest']['path']);new=registry['services'][325:]
assert len(oldregistry['services'])==325 and registry['services'][:325]==oldregistry['services'] and len(registry['services'])==340 and len(new)==15
assert cfg['data']==old['data'] and cfg['runtime_revision']==old['runtime_revision'] and cfg['entrypoint']==old['entrypoint']
assert cfg['reviewed_frontier']['entrypoint']=='apoly/reviewed_frontier_qualified_427.py'
base=['python3','-B','apoly/checked_source_service_qualified.py','--config',CFG]
checks=[];r,v=call('service-discovery',base+['list','--query','t427']);checks.append(r);assert {x['id']for x in v['matches']}=={x['id']for x in new}
jobs=[]
for s in new:
 key=s['arguments'][0];request=read(s['changed']['path']);p=D/('public-requests-v'+V)/(key+'-wrong-receiver.json');p.parent.mkdir(exist_ok=True);request['receiver']='reviewer-missing-original-receiver';p.write_text(json.dumps(request)+'\n')
 jobs += [(key+'-positive',s['id'],s['positive']['path'],0),(key+'-changed',s['id'],s['changed']['path'],0),(key+'-wrong-receiver',s['id'],str(p.relative_to(R)),2)]
# Branches where a successful wrapper exit must not strengthen mathematical authority.
jobs += [('c49-inverse','t427-expanded-c49-observer-checked-v1','campaign-code/theory427/root/service-requests/c49_expanded_observer-changed-inverse-request-v1.json',0),('gamma-useful-prefix-partial','t427-gamma-prefix-cost-checked-v1','campaign-code/theory427/runtime/unified-requests-v2/gamma-prefix-cost-refine.json',0)]
def execute(job):
 name,sid,request,code=job;r,v=call(name,base+['execute',sid,'--input',request],code)
 assert v['automatic_promotions']==0 and v.get('atlas_mutated')is False
 if code:
  assert v['status']=='guard-rejected' and v['output']['status']=='guard-rejected'
 else:
  assert v['status']in ['checked','checked-partial'] and v['output']['native_composable']is False
  if name in ['c49-inverse','c49-conditional-composition-positive','c49-conditional-composition-changed']:
   assert v['output']['conditional']is True and v['output']['existence_certified']is False
  if name=='gamma-useful-prefix-partial':assert v['status']=='checked-partial' and v['output']['useful_partial']is True and not v['output']['mathematical_obstruction_claimed']
 r.update(dispatcher_status=v['status'],nested_status=v['output']['status'],conditional=v['output'].get('conditional'),existence_certified=v['output'].get('existence_certified'));return r
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:checks.extend(pool.map(execute,jobs))
front=['python3','-B','apoly/reviewed_frontier_qualified_427.py','--config',CFG]
r,v=call('reviewed-info',front+['info']);checks.append(r)
for ident in ['t427-root-expanded-prym-observer','t427-root-projected-octic-equations','t427-geometry-conductor-resolution','t427-integral-work2']:
 r,v=call('query-'+ident,front+['query',ident,'--limit','1']);assert v['matches'][0]['id']==ident;checks.append(r)
combined=['python3','-B','apoly/current_atlas_search_qualified_427.py','--config',CFG]
r,v=call('combined-reviewed-query',combined+['query','t427-root-expanded-prym-observer','--reviewed-only','--limit','1']);checks.append(r);assert v['result']['reviewed_frontier']['matches'][0]['id']=='t427-root-expanded-prym-observer'
r,v=call('combined-info',['bash','campaign-code/theory361/run-python.sh','apoly/current_atlas_search_qualified_427.py','--config',CFG,'info']);checks.append(r)
r,v=call('historical-source-guard',['bash','campaign-code/theory361/run-python.sh','apoly/current_atlas_search_qualified_427.py','--config',CFG,'query','Prym period marking','--limit','1'],2);checks.append(r);assert 'AGENTS' in v.get('reason','')
r,v=call('corpus-recipe',['python3','-B','apoly/corpus_card_search.py','Prym period marking','--library','literature/october-2026-high-value','--limit','2']);checks.append(r)
assert pin(CFG)==cfgpin and pin(MAN)==manpin
out=dict(schema='Theory427IndependentPublicExecutionReview-v1',status='PASS-WITH-EXPLICIT-GUARDS',current_configuration=cfgpin,current_manual=manpin,inherited_service_rows_exact=325,new_service_rows=15,current_service_rows=340,native_configuration_unchanged=True,public_cli_calls=len(checks),service_calls=len(jobs),checks=checks,scope='Current published written discovery, checked-service dispatch and corpus/manual recipes. Historical Source owner refusal is required. Native recipe has a separate root-owned receipt. Mathematical source/receiver authority stays with the named reviews.',automatic_promotions=0)
(D/('public-execution-review-v'+V+'.json')).write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k!='checks'}))
