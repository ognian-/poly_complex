from pathlib import Path
from hashlib import sha256
import json,gzip,copy
D=Path(__file__).resolve().parent;ROOT=D.parents[2];T=D/'trajectory'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;return json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz'else p.read_bytes())
def dump(n,x):
 p=D/n;p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(p)
def digest(x):return sha256(json.dumps(x,sort_keys=True,separators=(',',':')).encode()).hexdigest()
cs={s['family']:s for s in read(D/'candidate-service-contract-proposals-v2.json')['services']};index=read(T/'canonical-trajectories-v2.json.gz');traceby={}
for r in index['records']:
 tr=read(r['trace']['path']);s=cs.get(r['family']);old=copy.deepcopy(tr);partial=tr['terminal_class']=='useful-partial'
 target='native-tail-unsupplied'if partial else s['output_schema']if s else'OriginalNativeBenchmarkProducerMissing'
 tr['target_interface']=target;tr['service_output_interface']=s['output_schema']if s else None;tr['state_before']['target_interface']=target
 tr['state_before']['residual_ast']=dict(kind='requested-detached-check',text='Execute the exact guarded contract if visible and within budget; retain the original native tail if requested.'if s else'No original native benchmark producer is supplied in this finite visible service slice.')
 tr['state_before_sha256']=digest(tr['state_before']);tr['state_after']['target_interface']=target;tr['state_after_sha256']=digest(tr['state_after'])
 tr['metadata_only_revision']=True;tr['retrospective_metadata_repair']=dict(target_was_request_label=True,now_actual_output_sort=True,pre_state_residual_was_terminal_narrative=True,now_predeclared_obligation=True,policy_features_unchanged=['exact supplied service ID','request schema'],arithmetic_execution_and_selection_unchanged=True,not_a_prospective_target_feature_claim=True,previous=r['trace'])
 new=dump('trajectory/traces/'+r['policy']+'-'+r['case']+'-v3.json',tr);r['trace']=new;traceby[r['policy'],r['case']]=new
index.update(previous_revision=pin(T/'canonical-trajectories-v2.json.gz'),retrospective_metadata_only_revision=True);p=T/'canonical-trajectories-v3.json.gz';p.write_bytes(gzip.compress((json.dumps(index,sort_keys=True,separators=(',',':'))+'\n').encode(),mtime=0))
ev=read(T/'evaluation-v2.json');ev.update(previous_revision=pin(T/'evaluation-v2.json'),canonical_trajectories=pin(p),retrospective_metadata_only_revision=True,arithmetic_and_runtime_outputs_unchanged=True)
for policy,v in ev['policy_results'].items():
 for o in v['outcomes']:o['trace']=traceby[policy,o['case']]
dump('trajectory/evaluation-v3.json',ev)
meta=dump('trajectory/metadata-qualification-v1.json',dict(schema='Theory412TrajectoryMetadataQualification-v1',automatic_promotions=0,status='PASS-QUALIFIED',previous=pin(T/'evaluation-v2.json'),operative=pin(T/'evaluation-v3.json'),scope='v1/v2target_interface was a request label, not the actual result sort; v3names each declared contract output_schema, preserves missing native tails and names intermediate outputs. Pre-state residuals now state the predeclared execution obligation rather than terminal narrative. This is retrospective descriptive metadata only: exact-ID/request-schema selection, visibility, allocations, commands, outputs, primitive counts and terminal classes are unchanged. Corrected target/residual metadata are excluded from prospective policy-feature and generalization claims.',arithmetic_execution_or_selection_changed=False))
card=read(T/'model-card-v1.json');card.update(previous_revision=pin(T/'model-card-v1.json'),evaluation=pin(T/'evaluation-v3.json'),trace_index=pin(T/'canonical-trajectories-v3.json.gz'),metadata_qualification=meta,action_step_count_definition='50complete symbolic contract scans plus24actual detached calls. Recorded primitive currencies remain separate.');dump('trajectory/model-card-v2.json',card)
scope=read(T/'scope-qualification-v1.json');scope.update(previous_revision=pin(T/'scope-qualification-v1.json'),evaluation=pin(T/'evaluation-v3.json'),metadata_qualification=meta);dump('trajectory/scope-qualification-v2.json',scope)
q=read(T/'publication-qualification-v1.json');q.update(previous_revision=pin(T/'publication-qualification-v1.json'),raw_evaluation=pin(T/'evaluation-v3.json'),scope_qualification=pin(T/'scope-qualification-v2.json'),metadata_qualification=meta,evaluation_and_traces_unchanged_meaning='Actual commands, arithmetic, output hashes, selection, budget and terminal claims unchanged; target and state-description metadata repaired retrospectively.');dump('trajectory/publication-qualification-v2.json',q)
review=read(D/'review-v1.json');review.update(previous_revision=pin(D/'review-v1.json'),runtime_results=pin(T/'evaluation-v3.json'),metadata_qualification=meta,digest_label_qualification=pin(D/'digest-control-label-qualification-v1.json'));dump('review-v2.json',review)
roles={k:pin(D/p)for k,p in dict(runtime='review-v2.json',reviewed_contracts='candidate-service-contract-proposals-v2.json',native='native-api-review-v1.json',evaluation='trajectory/evaluation-v3.json',qualification='trajectory/publication-qualification-v2.json',scope='trajectory/scope-qualification-v2.json',model_card='trajectory/model-card-v2.json',canonical='trajectory/canonical-trajectories-v3.json.gz').items()}
a=read(D/'advisory-packet-v2.json');a.update(previous_revision=pin(D/'advisory-packet-v2.json'),roles=roles,trajectory_metadata_qualification=meta);dump('advisory-packet-v3.json',a)
m=read(D/'publication-role-map-v2.json');m.update(previous_revision=pin(D/'publication-role-map-v2.json'),advisory=pin(D/'advisory-packet-v3.json'),roles=roles);dump('publication-role-map-v3.json',m)
print('Metadata corrected without new execution')
