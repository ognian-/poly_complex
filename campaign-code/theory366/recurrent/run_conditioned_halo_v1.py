#!/usr/bin/env python3
"""Fresh conditioned signature sentinel after root mathematical admission.

No Source object, corpus lookup, proof replay, new native action, or promotion.
The exact native slice remains bounded by named inputs and installed signatures.
"""
from pathlib import Path
import argparse,copy,datetime,hashlib,json,sys,time
ROOT=Path(__file__).resolve().parents[3];OUT=ROOT/'campaign-code/theory366/recurrent'
sys.path.insert(0,str(ROOT/'apoly'))
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):
 p=ROOT/p;b=p.read_bytes();return {'path':str(p.relative_to(ROOT)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def write(n,d):
 p=OUT/n
 if p.exists():raise FileExistsError(p)
 p.write_text(json.dumps(d,sort_keys=True,indent=2)+'\n');return pin(str(p.relative_to(ROOT)))
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--admission',required=True);p.add_argument('--publication',required=True);p.add_argument('--independent-review',required=True);a=p.parse_args();start=time.time()
 # Paths are supplied by root only after explicit root admission authorization.
 refs={'root_admission':pin(a.admission),'root_publication':pin(a.publication),'independent_review':pin(a.independent_review)}
 blind=read('campaign-code/theory366/blind/advisory-packet-v1.json');old=read('campaign-code/theory366/blind/native-contract-v1.json')
 from theory365_interfaces import engine
 native=engine(given=[])
 rules=[{'name':r.name,'inputs':list(r.inputs),'output':r.output,'contract_id':r.contract_id,'callback':r.fn.__module__+'.'+r.fn.__qualname__} for r in native._rules.values()]
 interfaces=[{'name':s.name,'input_types':list(s.input_types),'output_type':s.output_type,'templates':copy.deepcopy(list(s.templates))} for s in native._interfaces.values()]
 assert rules==old['rules'] and interfaces==old['interfaces'] and sorted(native.registry.raw_types)==old['raw_types']
 assert len(rules)==423 and len(interfaces)==435 and native.registry.snapshot()['objects']=={}
 raw=write('conditioned-native-signature-v1.json',{'schema':'Theory366ConditionedSignatureObservation-v1','root_gate_inputs':refs,'native_engine':'theory365_interfaces.engine(given=[])','native_rule_count':len(rules),'native_interface_count':len(interfaces),'same_complete_rule_signatures_and_callbacks_as_blind':True,'same_complete_interface_templates_as_blind':True,'same_raw_types_as_blind':True,'rules_digest':native._rules_digest,'registry_digest':native.registry.digest,'native_constructor_proof_replays':0,'source_instances':0,'native_checker_calls':0,'automatic_promotions':0,'baseline_contract':pin('campaign-code/theory366/blind/native-contract-v1.json'),'engine_file':pin('apoly/theory365_interfaces.py')})
 changed={
 'classical-hodge':{'inputs':['CM7 proper nodal comparison and regular Hodge frame','actual integral Fermat middle Chow projector retaining point/line choice','literal329 diagonal graph-plane incidence separator','Hermitian F4/F2 descent and bounded gluing restriction','universal genus2 separating boundary monodromy','CM7 absolute full-nearby normalization'], 'typed_trigger':'Actual middle Chow correspondence and new marked degree-one comparison justify the geometry work already performed; no new native standing target appears.','remaining':['actual characteristic-zero standing329 target cycle and membership certificate','physical native integral/filtered comparisons','other-target maps and source hypotheses','universal same-stack cycle independence'],'deep_attack':'Geometry frontier delivered bounded receiver-local attack; further standing-target attack awaits actual cycle/map producer.'},
 'categorical-kahler':{'inputs':['actual global symplectomorphism straightening the closed moment Lagrangian','relative pi2, area/Maslov and minimal index4; common zero potential with stated Floer foundations'],'typed_trigger':'The missing Maslov/common-potential guard is addressed on the actual carrier; this justifies the orthogonal relative-disc attack already performed.','remaining':['actual Floer object and product/Kunneth construction','branes, Novikov/local-system and continuation/quilt choices','native original categorical response/off-diagonal adapter'],'deep_attack':'Actual carrier geometry addressed; no HF rank/count or native categorical reconstruction inferred.'},
 'discrete-lie':{'inputs':['F3 rank-one sign system, index2 covering pull/transfer/gauge, original truncated top81','exact full84 Work2 initial rays and unequal18 vertex families'],'typed_trigger':None,'remaining':['receiver-preserving PropertyT/ICC lattice','boundary/building map with global overlaps and opposition','integral coefficients and actual rigidity field/lattice hypotheses'],'deep_attack':'No new standing building/lattice producer; compact no-change hard-client receipt.'},
 'condensed-perfectoid':{'inputs':['actual positive-dimensional formal P1 first-cut Nygaard specialization','derived P1 cone with negative-degree torsion','Rees strictness defect and localization control'],'typed_trigger':None,'remaining':['higher-cut geometric Nygaard maps','native finite-free condensed comparison','actual infinite perfectoid tower/solid tensor-limit bridge and descent'],'deep_attack':'Finite filtered receiver changes; standing solid/infinite hard-client outputs remain absent.'}}
 clients=[];nobs=0
 for baseline in blind['clients']:
  cid=baseline['client_id'];obs=[]
  for row in baseline['observations']:
   target=row['expected_type'];rs=[r for r in rules if r['output']==target];ins=[s for s in interfaces if s['output_type']==target]
   assert not rs and not ins and row['exact_native_rules']==[] and row['exact_native_interfaces']==[]
   obs.append({'obligation_id':row['obligation_id'],'expected_type':target,'exact_native_rules':rs,'exact_native_interfaces':ins,'residual_before':row['residual'],'residual_after':row['residual'],'native_receiver_change':False,'hard_discharge':False,'reopening_conditions':row['reopening_conditions']});nobs+=1
  client={'schema':'SentinelDelta-v1','client_id':cid,'baseline_spec_version':baseline['spec_version'],'baseline_spec_declared_digest':baseline['spec_declared_digest'],'retained_type_guards':baseline['type_guards'],'blind_packet':pin('campaign-code/theory366/blind/advisory-packet-v1.json'),'conditioned_root_inputs':refs,'signature_observation':raw,'native_rule_interface_receiver_change':False,'changed_source_scoped_or_written_inputs':changed[cid]['inputs'],'typed_deep_trigger_evaluation':changed[cid]['typed_trigger'],'bounded_attack_receipt':changed[cid]['deep_attack'],'hard_obligations':obs,'hard_discharge_count':0,'remaining_receiver_operands':changed[cid]['remaining'],'bounded_conclusion':'No new native certificate in the installed empty-given signature slice; scoped written/source mathematics does not automatically populate raw native outputs. This is neither complete atlas no-path nor mathematical impossibility.','automatic_promotions':0,'authority':'fresh skeptical advisory comparison after root admission'}
  cref=write('conditioned-'+cid+'-receipt-v1.json',client);clients.append({'client_id':cid,'receipt':cref,'native_hard_client_change':False,'source_scoped_chart_change':True})
 assert nobs==19 and len(clients)==4
 packet={'schema':'Theory366ConditionedHaloAdvice-v1','status':'PASS','campaign':'theory366','fresh_role':'skeptical conditioned sentinel','root_gate_inputs':refs,'blind_freeze':pin('campaign-code/theory366/blind/freeze-manifest-v1.json'),'signature':raw,'clients':clients,'all_four_clients_received_sentinel':True,'hard_target_count':15,'global_target_count':4,'native_rule_count':423,'native_interface_count':435,'hard_discharges':0,'source_instances':0,'native_checker_calls':0,'old_proof_replays':0,'automatic_promotions':0,'elapsed_seconds':time.time()-start,'cross_client_guard_boundary':'Degree-one integral CM7, Chow correspondences, F3 sign systems, Floer curvature guards and finite Nygaard modules have different coefficients/categories/native debt. Their unresolved adapters are not anti-unified merely by shared completion or transport language.','non_claims':['No native source-card admission.','No benchmark theorem or impossibility.','No finite receiver automatically casts to a standing geometric/solid/infinite client.','No raw central strata replace the full nearby invariant.']}
 print(write('conditioned-halo-advisory-v1.json',packet))
if __name__=='__main__':main()
