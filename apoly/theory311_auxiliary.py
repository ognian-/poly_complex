"""Main-owned recurring-lane dispositions and selective formal receipts."""
import json,subprocess
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
from atlas_delta_adapter import digest_value
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    old=read('theory310-conditioned-halo.json');parent=read('halo-deltas/theory310/manifest.json')
    clients=deepcopy(old['clients'])
    for row in clients:
        spec=read('benchmark-clients/'+row['client_id']+'-v31.json')
        active=row['client_id']=='classical-hodge'
        delta='Native constant sector gains128 actual directions; varying rank4 diagnostic and normalized odd boundary; no general cycle spanning.' if active else 'No changed native input; standing receiver unchanged.'
        row.update(delta=delta,residual_before=deepcopy(spec['normalized_residuals']),residual_after=delta,
          receiver_residual_after='All broad gates remain open.',standing_residual_ASTs=deepcopy(spec['normalized_residuals']),
          standing_residual_after=deepcopy(spec['normalized_residuals']),
          frontier_evidence=[pin(p) for p in (['theory311-prym.md','theory311-hodge.md','theory311-residual.md'] if active else ['theory311-conditioned-halo.md'])],
          route_change_scope='named receivers only' if active else 'no change',conditioned_deep_attack=active,
          route_change_class='scoped advance' if active else 'unchanged',
          typed_trigger_outcome='named Chow and norm receiver only, not global spanning' if active else 'no changed typed native benchmark output supplied',
          standing_obligation_ASTs_unchanged=True,hard_gate_status='unchanged-open')
        if 'scoped_discharge' in row:
            row['inherited_scoped_discharge']=True
            row['scoped_discharge_origin_campaign']='Theory271'
    install('theory311-conditioned-halo.json',json_data({'schema':'Theory311ConditionedHalo-v1','parent':pin('theory310-conditioned-halo.json'),
      'source':pin('theory311-conditioned-halo.md'),'prefrontier':pin('theory311-blind-agent.json'),'clients':clients,
      'corpus':pin('theory311-corpus-agent.json'),'fresh_blind_claim':True,'all_fifteen_hard_gates_remain_open':True,
      'inherited_scoped_exchange_discharge':old['inherited_scoped_exchange_discharge'],'hard_obligations_discharged':0,'automatic_promotions':0}))
    cards=deepcopy(parent['conditioned_obligation_cards']);assert len(cards)==15
    install('halo-deltas/theory311/manifest.json',json_data({'schema':'Theory311HaloManifest-v1',
      'parent_manifest':pin('halo-deltas/theory310/manifest.json'),'conditioned_receipt':pin('theory311-conditioned-halo.json'),
      'packets':[pin('theory311-blind-agent.json'),pin('theory311-corpus-agent.json')],
      'conditioned_obligation_cards':cards,'parent_obligation_count':15,'target_obligation_count':15,'delta_obligation_count':0,
      'standing_residual_ASTs_unchanged':True,'all_cards_open':True,'parent_obligation_digest':digest_value(cards),
      'target_obligation_digest':digest_value(cards),'automatic_promotions':0}))
    groups=[('diagonal-and-varying-cycle-producer','hodge'),('native-five-orbit-minima','residual'),('nonunimodular-spectral-gluing','metric'),('actual-curve-pivots-and-odd-corner','prym')]
    install('theory311-policy.json',json_data({'schema':'Theory311Policy-v1','source':pin('theory311-policy.md'),
      'families':[{'origin':a,'proof':pin('theory311-'+b+'.md'),'post_outcome':True} for a,b in groups],
      'origin_family_count':4,'same_lineage_port_pilot':pin('theory311-metric-experiment-design.json'),'effective_independent_sample_size':None,'training_enabled':False,'weights_written':False,
      'readiness':'closed','temporal_holdout':False,'whole_lineage_holdout':False,'learned_hostile_abstention':None,
      'equal_checker_learned_gain':None,'reinforcement_learning_enabled':False,'return_conditioning_enabled':False,
      'leakage_audit':'dependent companions and shared ancestry, post-outcome authored',
      'actual_proposal_probe_feedback':pin('theory311-native-probes-v2.json'),'source_contacts':pin('theory311-contact-agent.json'),
      'automatic_promotions':0}))
    source='env-lean/EnvLean/Theory311Core.lean'
    cmd=[str(ROOT/'lean-env.sh'),'lake','env','lean','EnvLean/Theory311Core.lean']
    r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True)
    assert r.returncode==0 and 'sorryAx' not in r.stdout+r.stderr,(r.stdout,r.stderr)
    install('theory311-formal.json',json_data({'schema':'Theory311Formal-v1','source':pin(source),
      'compile':{'command':cmd,'exit_code':r.returncode,'stdout':r.stdout,'stderr':r.stderr},
      'scope':'generic nested-idempotent difference and nilpotent-difference vanishing in a ring; not Chow geometry or spectral analysis',
      'automatic_promotions':0}))
    print('PASS recurring lanes and selective formal proof',flush=True)
if __name__=='__main__':build()
