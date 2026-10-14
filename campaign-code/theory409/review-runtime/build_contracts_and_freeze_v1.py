from pathlib import Path
from hashlib import sha256
import json,datetime
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((ROOT/p).read_text())
def dump(n,x): (D/n).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
source=read('campaign-code/theory409/root/marking/service-candidate-v1.json');full={k:source[k]for k in ['id','name','capability','environment','arguments','input_schema','output_schema','max_input_bytes','timeout_seconds','dependencies','evidence','guards','native_source_port','automatic_promotions']};full['implementation']=pin(D/'integral_hodge40_service_v2.py');full['dependencies'] += [pin('campaign-code/theory409/root/marking/integral_hodge40_service_v1.py')];full['evidence'] += [pin(D/'read-consistency-review-v1.json')];full['guards']+=['Versioned v2 uses only exact verified byte buffers for its computation; this is not an atomic live multi-file snapshot or generic manifest cache.'];full['native_composable']=False
contracts=[full]
config=[('mellin','t409-original-complex-Mellin','Original complex Mellin Arb enclosure','sage','Theory409ComplexMellinRequest-v1','Theory409ComplexMellinOutput-v1',4096,180,'analytic/service-candidate-v1.json','analytic/primary-proofs-v1.md', ['Original k1,r2 clock, positive-time logarithm branch, canonical rational strings only.','0<u<=12;1<=order<=8;1e-10<=error<=.01;-u/2<Re(w)<order+1/2;|Im(w)|<=5; excluded real half-integer poles.','Moment interpretation only when -u/2<Re(w)<1/2; continuation is a distinct output.','Arb numerical enclosure depends on separately reviewed analytic two-tail derivation; checker success does not prove the analytic theorem.']),('allpair','t409-allpair-literal-seven-rule','All bounded posterior and next-coarse pairs on literal seven-rule tape','python','Theory409AllPairMachineRequest-v1','Theory409AllPairSevenRuleResponse-v1',16384,300,'integral-history/allpair-service-candidate-v1.json','integral-history/derivations-v1.md',['Actual retained81-count history, exact exhaustive disjoint partition, counts0..1e6 genuine integers with positive total;1..8 valid history labels and positive observed likelihood.','All81 posterior,all next-coarse,history rational pairs normalized on the bounded literal source tape; original inputs retained.','Finite control and numeric radix branches do not supply unbounded arithmetic DAG, original physical forcing/clock or native atlas composition.']),('conditional','t409-conditional-kernel-literal-seven-rule','Actual bounded conditional projection-DPP Schur kernel seven-rule tape','python','Theory409ConditionalDPPMachineRequest-v1','Theory409ConditionalDPPSevenRuleResponse-v1',16384,45,'integral-history/conditional-kernel-service-candidate-v1.json','integral-history/derivations-v1.md',['Exactly partition_index0..3; sorted unique genuine integer vertices0..80; at most one conditioned vertex per actual block.','Four pinned actual81-vertex partitions only; general DPP kernels and original Markov fine-history identification remain separate.','Seven-rule recorder, actual numeric branch geometry and native Source composition remain distinct.'])]
for family,sid,name,env,ins,outs,size,timeout,cand,proof,guards in config:
 deps=read(str((D/(family+'-dependencies-v1.json')).relative_to(ROOT)))['dependencies']
 contracts.append(dict(id=sid,name=name,capability='checked-instance',environment=env,implementation=pin(D/(family+'_service_v1.py')),arguments=['--input','{input}'],input_schema=ins,output_schema=outs,max_input_bytes=size,timeout_seconds=timeout,dependencies=[pin(D/'strict_adapter_v1.py'),pin(D/(family+'-dependencies-v1.json')),*deps],evidence=[pin('campaign-code/theory409/'+cand),pin('campaign-code/theory409/'+proof)],guards=guards+['Strict detached adapter checks duplicate/nonfinite/deep/oversize input and normalizes refusal status. Transitive dependencies are pinned before and checked after execution; a general atomic snapshot and ABA-mutation exclusion are not supplied.','Independent mathematical review and manual root admission required; automatic_promotions=0.'],native_source_port=False,native_composable=False,automatic_promotions=0))
dump('candidate-service-contract-proposals-v1.json',dict(schema='Theory409CandidateServiceContractProposals-v1',root_adjudicated=False,root_admission_pending=True,mathematics_changed=False,automatic_promotions=0,authority='Advisory exact registration proposals; no admission performed.',services=contracts))
# Freeze prospective runtime requests before this suite executes. Source examples are conditioned; fresh holds are constructed here.
inputdir=D/'inputs';inputdir.mkdir(exist_ok=True)
bases={
 'integral40':['campaign-code/theory409/root/marking/basis-39-request-v1.json','campaign-code/theory409/root/marking/changed-signed-full-request-v1.json','campaign-code/theory409/root/marking/nonHodge-request-v1.json'],
 'mellin':['campaign-code/theory409/analytic/mellin-positive-input-v1.json','campaign-code/theory409/analytic/mellin-changed-input-v1.json','campaign-code/theory409/analytic/mellin-hostile-moment-input-v1.json'],
 'allpair':['campaign-code/theory409/integral-history/recorder-positive-input-v1.json','campaign-code/theory409/integral-history/allpair-cli-changed-input-v1.json','campaign-code/theory409/integral-history/allpair-negative-input-v1.json'],
 'conditional':['campaign-code/theory409/integral-history/conditional-positive-input-v1.json','campaign-code/theory409/integral-history/conditional-changed-input-v1.json','campaign-code/theory409/integral-history/conditional-singular-input-v1.json']}
cases=[]
for family,c in zip(bases,contracts):
 examples=[read(p)for p in bases[family]]
 # All-pair low-cost new valid requests exercise the changed dependency with a one-block partition.
 if family=='allpair':
  examples[0]={'schema':c['input_schema'],'partition':[list(range(81))],'counts':[1]*81,'history':[0]}
  examples[1]=dict(examples[0],counts=[1+(i%3)for i in range(81)],history=[0])
 held=json.loads(json.dumps(examples[1]))
 if family=='integral40':held['integral134_coordinates']=[-2*x for x in held['integral134_coordinates']]
 elif family=='mellin':held.update(u='3',w_real='1/4',w_imag='1/5',order=2,absolute_error='1/100000')
 elif family=='allpair':held['counts']=[3+(i%2)for i in range(81)]
 else:held.update(partition_index=3,conditioned_vertices=[])
 for kind,obj in zip(['positive','changed','hostile','heldout'],examples+[held]):
  p=inputdir/(family+'-'+kind+'.json');p.write_text(json.dumps(obj,sort_keys=True)+'\n');cases.append(dict(id=family+'-'+kind,family=family,service_id=c['id'],kind=kind,input=pin(p),expected='guard-rejected'if kind=='hostile'else'checked'))
 for kind in ['partial','zero-budget','temporal','whole-lineage']:
  cases.append(dict(id=family+'-'+kind,family=family,service_id=c['id'],kind=kind,input=pin(inputdir/(family+'-heldout.json')),expected='useful-partial'if kind in['partial','zero-budget']else'bounded-abstention'))
 for kind in ['unknown','missing','wrong-schema','bool','duplicate','nonfinite','deep','oversize','wrong-domain']:
  obj=json.loads(json.dumps(examples[0]))
  if kind=='unknown':obj['unknown']=1
  elif kind=='missing':obj.pop(next(k for k in obj if k!='schema'))
  elif kind=='wrong-schema':obj['schema']='wrong-schema'
  elif kind=='bool':
   if family=='integral40':obj['integral134_coordinates'][0]=True
   elif family=='mellin':obj['order']=True
   elif family=='allpair':obj['counts'][0]=True
   else:obj['partition_index']=True
  elif kind=='wrong-domain':
   if family=='integral40':obj['source_marking']='Unspecified moving marking'
   elif family=='mellin':obj['receiver']='selected-incomplete-Gamma-law'
   elif family=='allpair':obj['history']=[]
   else:obj['partition_index']=4
  raw=json.dumps(obj)
  if kind=='duplicate':raw=raw[:-1]+',"schema":'+json.dumps(obj['schema'])+'}'
  elif kind=='nonfinite':raw=raw[:-1]+',"unknown":NaN}'
  elif kind=='deep':raw='['*1800+'0'+']'*1800
  elif kind=='oversize':raw=' '* (c['max_input_bytes']+1)
  p=inputdir/(family+'-'+kind+'.json');p.write_text(raw+'\n')
  cases.append(dict(id=family+'-'+kind,family=family,service_id=c['id'],kind='malformed-'+kind,input=pin(p),expected='guard-rejected'))
for benchmark in ['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid']:
 cases.append(dict(id='benchmark-'+benchmark,family=benchmark,service_id=None,kind='benchmark',expected='bounded-abstention',native_gates_unchanged=True))
suite=dict(schema='Theory409FrozenRuntimeTrajectorySuite-v1',automatic_promotions=0,created_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),before_suite_execution=True,contracts=pin(D/'candidate-service-contract-proposals-v1.json'),configuration=pin(ROOT/'search-current.json'),grammar=read('campaign-code/theory409/root/runtime87/frozen-cases-v1.json')['grammar'],features=['input_schema','service_id'],policies=['typed-forward-full-scan','typed-reverse-full-scan'],checker_budget_per_request=1,partial_budget=0,visible_actions='Four detached candidate families; temporal excludes all409 candidates, whole-lineage excludes requested family.',cases=cases,leakage='Examples and code known; fresh heldout inputs frozen before this suite executes. This is a prospective runtime stress suite conditioned on implemented families, not blind mathematical discovery or learned generalization.',training_effective_sample_size=0,training=False,reinforcement_readiness='NOT-READY')
dump('frozen-suite-v1.json',suite)
print('Frozen',len(cases),'cases and',len(contracts),'proposed services before suite execution')
