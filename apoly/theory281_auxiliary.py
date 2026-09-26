"""Main append-only halo and grouped trajectory export; no learned training."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
from atlas_delta_adapter import digest_value

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

FAMILIES=[
 ('hodge','ActualCompactChamber','CompactDualCurrentBasis',
  ['close addressed chamber chain','project rationally','integrate actual residue forms','locate same-cycle corners'],
  ['same actual X and e','compact support and complex orientation','do not pull back nontransverse currents'],
  ['two integer corner intersections','projective cycle passage']),
 ('solid','NativeCompletedScalarAction','NativeFractionFieldAction',
  ['construct derived complete torsion cofiber','build integral associate','kill actual finite-cell cone','localize coherently','test scalar jet units'],
  ['actual native unit map','exact realization and stable limits','subfield not full End'],
  ['full End and centrality','specified perfectoid geometry']),
 ('spectral','ActualDihedralGroupBoundary','NativeHeatMellinGammaPacket',
  ['form reflection projection','compute normalized regular trace','compare finite quotients','derive heat exponent','apply kernel-subtracted Mellin transform'],
  ['integer a>=1','reduced determinant omits kernel','exact Mellin strip retained'],
  ['nonamenable or building receiver','general determinant approximation']),
 ('AC','PaidNativeCertificates','CapFeasibleParetoArchive',
  ['reserve full prefix replay','retain resource-incomparable paths','select under caps','measure fresh generic and hostile panels'],
  ['same literal source and target','every native atom paid','budget skips remain unknown'],
  ['deeper coordinates','difficult AC cases']),
 ('mellin','UniformTwoParameterGammaIntegral','ActualConfluentGermAndWallCorrection',
  ['build Newton divided differences','match actual residues','continue through collision','retain oriented contour forcing'],
  ['fixed separating contour','parameter collision not automatically holonomy','actual germ not merely ODE'],
  ['pinching contour families','higher packet collisions']),
 ('search','FrozenSourceQuestionAndRoleAnnotations','AdjudicatedReadingFeedback',
  ['freeze matched source-kind arms','read fixed reservations','separate supplied native probes'],
  ['role library only scoped','no source casting','manual constructor origin'],
  ['unseen native producers','independent retrieval gains'])]

def build():
    old=read('theory280-conditioned-halo.json');blind=read('theory281-blind-halo.json')
    clients=deepcopy(old['clients']);delta={
      'classical-hodge':('explicit compact dual representatives; actual corner intersection still open','hodge'),
      'condensed-perfectoid':('native scalar fraction field and jet inverse criterion; geometric receiver still open','solid'),
      'discrete-lie':('actual dihedral group-ring spectral/Mellin receiver; no higher-rank rigidity','spectral'),
      'categorical-kahler':('unchanged',None)}
    for c in clients:
        spec=read('benchmark-clients/'+c['client_id']+'-v31.json')
        b=next(x for x in blind['clients'] if x['client_id']==c['client_id'])
        assert c['obligations']==b['obligations']==spec['hard_obligations']
        text,slug=delta[c['client_id']]
        c.update(delta=text,residual_before=spec['normalized_residuals'],standing_residual_ASTs=spec['normalized_residuals'],
          residual_after=text,frontier_evidence=[] if slug is None else [pin('theory281-'+slug+'.md'),pin('theory281-'+slug+'-review.json')],
          route_change_class='unchanged' if slug is None else 'scoped receiver advance',standing_obligation_ASTs_unchanged=True)
    halo={'schema':'Theory281ConditionedHalo-v1','clients':clients,'source':pin('theory281-conditioned-halo.md'),
      'parent':pin('theory280-conditioned-halo.json'),'blind':pin('theory281-blind-halo.json'),
      'corpus':pin('theory281-corpus.json'),'all_fifteen_hard_gates_remain_open':True,
      'hard_obligations_discharged':0,'inherited_scoped_exchange_discharge':old['inherited_scoped_exchange_discharge'],
      'automatic_promotions':0}
    rows=[]
    for slug,source,target,actions,guards,debt in FAMILIES:
        proof='theory281-'+('ac-proof' if slug=='AC' else slug)+'.md'
        review='theory281-'+('ac' if slug=='AC' else slug)+'-review.json'
        steps=[]
        for i,action in enumerate(actions):
            state={'source_type':source,'target_type':target,'prefix':actions[:i+1],'guards':guards,'residuals':debt}
            steps.append({'action':action,'depends_on':[] if i==0 else [i-1],'state':state,'state_hash':digest_value(state)})
        rows.append({'family':slug,'steps':steps,'proof':pin(proof),'review':pin(review),
          'origin':'manual/source-informed construction' if slug!='search' else 'frontier-conditioned source experiment',
          'terminal':'useful-partial','curated_after_outcomes':True,'historical_execution_log':False,
          'automatic_promotions':0})
    probes=read('theory281-search-probes.json');assert len(probes['events'])==5
    policy={'schema':'Theory281Policy-v1','source':pin('theory281-policy.md'),'baseline':pin('theory281-baseline.json'),
      'trajectories':rows,'families':6,'canonical_records':6,'action_steps':sum(len(r['steps']) for r in rows),
      'effective_independent_sample_size':None,'independence':'not established; companions and arms grouped by mathematical family',
      'search_design':pin('theory281-search-design.json'),'search_review':pin('theory281-search-review.json'),
      'native_probes':pin('theory281-search-probes.json'),'checker_calls':sum(e['checker_calls'] for e in probes['events']),
      'training_enabled':False,'weights_written':False,'temporal_holdout':False,'whole_lineage_holdout':False,
      'learned_hostile_abstention':None,'equal_checker_learned_gain':None,
      'leakage_audit':'curated after outcomes; mask terminal, identity and same-family companions before future training',
      'readiness':'closed','automatic_promotions':0}
    install('theory281-conditioned-halo.json',json_data(halo));install('theory281-policy.json',json_data(policy))
    keys=('id','expected_type','discharge_test','status')
    cards=sorted([dict(client_id=c['client_id'],**{k:o[k] for k in keys}) for c in clients for o in c['obligations']],key=lambda x:x['id'])
    parent=read('halo-deltas/theory280/manifest.json')
    assert cards==parent['conditioned_obligation_cards'] and len(cards)==15 and all(c['status']=='open' for c in cards)
    install('halo-deltas/theory281/manifest.json',json_data({'schema':'Theory281HaloManifest-v1',
      'parent_manifest':pin('halo-deltas/theory280/manifest.json'),'conditioned_receipt':pin('theory281-conditioned-halo.json'),
      'packets':[pin('theory281-blind-halo.json'),pin('theory281-corpus.json'),pin('theory281-policy.json')],
      'conditioned_obligation_cards':cards,'parent_obligation_count':15,'target_obligation_count':15,
      'delta_obligation_count':0,'standing_residual_ASTs_unchanged':True,'all_cards_open':True,
      'parent_obligation_digest':digest_value(cards),'target_obligation_digest':digest_value(cards),
      'automatic_promotions':0}))
    print({'families':6,'actions':policy['action_steps'],'hard_obligations':15})

if __name__=='__main__':build()
