"""Main-owned recurring-lane dispositions and selective formal receipts."""
import json,subprocess
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
from atlas_delta_adapter import digest_value
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    old=read('theory308-conditioned-halo.json');parent=read('halo-deltas/theory308/manifest.json')
    clients=deepcopy(old['clients'])
    for row in clients:
        spec=read('benchmark-clients/'+row['client_id']+'-v31.json')
        active=row['client_id']=='classical-hodge'
        delta='Native nonlinear sharp selection and boundary curve retract cycle production; no general cycle spanning.' if active else 'No changed native input; standing receiver unchanged.'
        row.update(delta=delta,residual_before=deepcopy(spec['normalized_residuals']),residual_after=delta,
          receiver_residual_after='All broad gates remain open.',standing_residual_ASTs=deepcopy(spec['normalized_residuals']),
          standing_residual_after=deepcopy(spec['normalized_residuals']),
          frontier_evidence=[pin(p) for p in (['theory309-prym.md','theory309-integral.md'] if active else ['theory309-conditioned-halo.md'])],
          route_change_scope='named receivers only' if active else 'no change',conditioned_deep_attack=active,
          route_change_class='scoped advance' if active else 'unchanged',
          typed_trigger_outcome='named Chow and norm receiver only, not global spanning' if active else 'no changed typed native benchmark output supplied',
          standing_obligation_ASTs_unchanged=True,hard_gate_status='unchanged-open')
        if 'scoped_discharge' in row:
            row['inherited_scoped_discharge']=True
            row['scoped_discharge_origin_campaign']='Theory271'
    install('theory309-conditioned-halo.json',json_data({'schema':'Theory309ConditionedHalo-v1','parent':pin('theory308-conditioned-halo.json'),
      'source':pin('theory309-conditioned-halo.md'),'prefrontier':pin('theory309-blind-agent.json'),'clients':clients,
      'corpus':pin('theory309-corpus-agent.json'),'fresh_blind_claim':True,'all_fifteen_hard_gates_remain_open':True,
      'inherited_scoped_exchange_discharge':old['inherited_scoped_exchange_discharge'],'hard_obligations_discharged':0,'automatic_promotions':0}))
    cards=deepcopy(parent['conditioned_obligation_cards']);assert len(cards)==15
    install('halo-deltas/theory309/manifest.json',json_data({'schema':'Theory309HaloManifest-v1',
      'parent_manifest':pin('halo-deltas/theory308/manifest.json'),'conditioned_receipt':pin('theory309-conditioned-halo.json'),
      'packets':[pin('theory309-blind-agent.json'),pin('theory309-corpus-agent.json')],
      'conditioned_obligation_cards':cards,'parent_obligation_count':15,'target_obligation_count':15,'delta_obligation_count':0,
      'standing_residual_ASTs_unchanged':True,'all_cards_open':True,'parent_obligation_digest':digest_value(cards),
      'target_obligation_digest':digest_value(cards),'automatic_promotions':0}))
    groups=[('boundary-curve-retraction','prym'),('nonlinear-sharp-selection','integral'),('unimodular-spectral-separator','metric')]
    install('theory309-policy.json',json_data({'schema':'Theory309Policy-v1','source':pin('theory309-policy.md'),
      'families':[{'origin':a,'proof':pin('theory309-'+b+'.md'),'post_outcome':True} for a,b in groups],
      'origin_family_count':3,'effective_independent_sample_size':None,'training_enabled':False,'weights_written':False,
      'readiness':'closed','temporal_holdout':False,'whole_lineage_holdout':False,'learned_hostile_abstention':None,
      'equal_checker_learned_gain':None,'reinforcement_learning_enabled':False,'return_conditioning_enabled':False,
      'leakage_audit':'dependent companions and shared ancestry, post-outcome authored',
      'actual_proposal_probe_feedback':pin('theory309-native-probes.json'),'source_contacts':pin('theory309-contact-agent.json'),
      'automatic_promotions':0}))
    source='env-lean/EnvLean/Theory309Core.lean'
    cmd=[str(ROOT/'lean-env.sh'),'lake','env','lean','EnvLean/Theory309Core.lean']
    r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True)
    assert r.returncode==0 and 'sorryAx' not in r.stdout+r.stderr,(r.stdout,r.stderr)
    install('theory309-formal.json',json_data({'schema':'Theory309Formal-v1','source':pin(source),
      'compile':{'command':cmd,'exit_code':r.returncode,'stdout':r.stdout,'stderr':r.stderr},
      'scope':'generic noncommutative factor-retraction identities only; not Chow geometry, lattice enumeration or CW realization',
      'automatic_promotions':0}))
    src='../poly-assist/sources/arxiv/2609.31604v1/source/main.tex'
    assert file_sha(ROOT/src)=='24b4cc69754b913bd8d21679d640fd46b58e2a5d15abcc725835b3ea38c49df8'
    install('theory309-prym.json',json_data({'schema':'Theory309PrymProof-v1','proof':pin('theory309-prym.md'),
      'source':pin(src),'independent_source_review':pin('theory309-corpus-agent.json'),
      'premises':['exact stack square','Chow translation','Fourier inversion','Theory308 rational preimages'],
      'conclusions':['D_i=u_i v_i actual Chow factorization','corrected source idempotents','ordinary curve retracts with twists0,-1,-2','scoped even boundary Hodge classes have algebraic cycles'],
      'authority':'main proved receiver-local corollary of named source premises; not formally verified geometry',
      'broad_Hodge_discharge':False,'automatic_promotions':0}))
    print('PASS recurring lanes and selective formal proof',flush=True)
if __name__=='__main__':build()
