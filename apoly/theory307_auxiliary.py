"""Main-owned recurring-lane dispositions and selective formal receipts."""
import json,subprocess
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
from atlas_delta_adapter import digest_value
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    old=read('theory306-conditioned-halo.json');parent=read('halo-deltas/theory306/manifest.json')
    clients=deepcopy(old['clients'])
    for row in clients:
        spec=read('benchmark-clients/'+row['client_id']+'-v31.json')
        active=row['client_id'] in ('classical-hodge','categorical-kahler')
        delta='Rational named Prym boundary projectors and exact octic norm witnesses; no general cycle spanning.' if active else 'No changed native input; standing receiver unchanged.'
        row.update(delta=delta,residual_before=deepcopy(spec['normalized_residuals']),residual_after=delta,
          receiver_residual_after='All broad gates remain open.',standing_residual_ASTs=deepcopy(spec['normalized_residuals']),
          standing_residual_after=deepcopy(spec['normalized_residuals']),
          frontier_evidence=[pin(p) for p in (['theory307-prym.md','theory307-integral.md'] if active else ['theory307-conditioned-halo.md'])],
          route_change_scope='named receivers only' if active else 'no change',conditioned_deep_attack=active,
          standing_obligation_ASTs_unchanged=True,hard_gate_status='unchanged-open')
    install('theory307-conditioned-halo.json',json_data({'schema':'Theory307ConditionedHalo-v1','parent':pin('theory306-conditioned-halo.json'),
      'source':pin('theory307-conditioned-halo.md'),'prefrontier':pin('theory307-blind-agent.json'),'clients':clients,
      'corpus':pin('theory307-corpus-agent.json'),'fresh_blind_claim':True,'all_fifteen_hard_gates_remain_open':True,
      'inherited_scoped_exchange_discharge':old['inherited_scoped_exchange_discharge'],'hard_obligations_discharged':0,'automatic_promotions':0}))
    cards=deepcopy(parent['conditioned_obligation_cards']);assert len(cards)==15
    install('halo-deltas/theory307/manifest.json',json_data({'schema':'Theory307HaloManifest-v1',
      'parent_manifest':pin('halo-deltas/theory306/manifest.json'),'conditioned_receipt':pin('theory307-conditioned-halo.json'),
      'packets':[pin('theory307-blind-agent.json'),pin('theory307-corpus-agent.json')],
      'conditioned_obligation_cards':cards,'parent_obligation_count':15,'target_obligation_count':15,'delta_obligation_count':0,
      'standing_residual_ASTs_unchanged':True,'all_cards_open':True,'parent_obligation_digest':digest_value(cards),
      'target_obligation_digest':digest_value(cards),'automatic_promotions':0}))
    groups=[('coefficient-descent','prym'),('one-sided-repair','prym'),('norm-code','integral'),('port-composition','metric')]
    install('theory307-policy.json',json_data({'schema':'Theory307Policy-v1','source':pin('theory307-policy.md'),
      'families':[{'origin':a,'proof':pin('theory307-'+b+'.md'),'post_outcome':True} for a,b in groups],
      'origin_family_count':4,'effective_independent_sample_size':None,'training_enabled':False,'weights_written':False,
      'readiness':'closed','temporal_holdout':False,'whole_lineage_holdout':False,'learned_hostile_abstention':None,
      'equal_checker_learned_gain':None,'reinforcement_learning_enabled':False,'return_conditioning_enabled':False,
      'leakage_audit':'dependent companions and shared ancestry, post-outcome authored',
      'actual_proposal_probe_feedback':pin('theory307-native-probes.json'),'source_contacts':pin('theory307-contact-agent.json'),
      'automatic_promotions':0}))
    source='env-lean/EnvLean/Theory307Core.lean'
    cmd=[str(ROOT/'lean-env.sh'),'lake','env','lean','EnvLean/Theory307Core.lean']
    r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True)
    assert r.returncode==0 and 'sorryAx' not in r.stdout+r.stderr,(r.stdout,r.stderr)
    install('theory307-formal.json',json_data({'schema':'Theory307Formal-v1','source':pin(source),
      'compile':{'command':cmd,'exit_code':r.returncode,'stdout':r.stdout,'stderr':r.stderr},
      'scope':'generic noncommutative projector algebra only; not Chow geometry or lattice minima',
      'automatic_promotions':0}))
    print('PASS recurring lanes and selective formal proof',flush=True)
if __name__=='__main__':build()
