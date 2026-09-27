"""Fresh recurring receipts with actual outcomes and no learned promotion."""
from copy import deepcopy
from pathlib import Path
from atlas_delta_adapter import digest_value
from theory257_adjudication import ROOT,install,json_data,file_sha
import json,subprocess
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    sources=['../poly-assist/sources/arxiv/2007.13786/source/gauss.tex',
             '../poly-assist/sources/arxiv/2609.21356/source/dsr_defect.tex',
             '../poly-assist/sources/arxiv/2509.03700v2/source/clemens-schmid.tex',
             '../poly-assist/sources/arxiv/2609.24491v1/source/arxiv-2-step_ideals-commuting_matrices.tex']
    install('theory289-corpus.json',json_data({'schema':'Theory289Corpus-v1',
      'source':pin('theory289-corpus.md'),'exact_source_role':pin('theory289-search-source.md'),
      'hodge_role':pin('theory289-hodge.md'),'prefrontier':pin('theory289-blind-halo.md'),
      'fresh_roles':True,'blind_before_literature':True,'mirror_read_only':True,
      'source_files':[pin(p) for p in sources],
      'web_sources':['https://dlmf.nist.gov/5.7.E3','https://dlmf.nist.gov/5.4.E4','https://dlmf.nist.gov/5.12.E1'],
      'scope':'selected source passages; no whole-paper certification','automatic_promotions':0}))
    old_path='theory288-conditioned-halo.json';parent_path='halo-deltas/theory288/manifest.json'
    old,parent=read(old_path),read(parent_path)
    changes={
      'classical-hodge':('Actual complex plane has zero F2 intersection; flat annihilator and restricted quotient lattice computed.',
        'Full canonical extension, Hodge envelope and broader conjecture remain.',['hodge']),
      'condensed-perfectoid':('Full native noncentral conormal classified; old commutator survives; central order-three lift obstructed.',
        'Solid/perfectoid realization, higher Tor and higher ideal powers remain.',['solid']),
      'discrete-lie':('All words including short through unknown constant scalar frame and unknown scale; full-support anchor.',
        'Phase gauge, group-valued frame and higher rigidity remain.',['spectral']),
      'categorical-kahler':('unchanged','All inherited native geometric and response obligations remain.',[])}
    clients=deepcopy(old['clients'])
    for row in clients:
        cid=row['client_id'];spec=read('benchmark-clients/'+cid+'-v31.json')
        assert row['obligations']==spec['hard_obligations']
        change,debt,lanes=changes[cid]
        row.update(delta=change,receiver_residual_after=debt,residual_before=deepcopy(spec['normalized_residuals']),
          residual_after=change,standing_residual_ASTs=deepcopy(spec['normalized_residuals']),
          standing_residual_after=deepcopy(spec['normalized_residuals']),
          frontier_evidence=[pin('theory289-'+s+'.md') for s in lanes],
          route_change_scope='specified receiver only; no benchmark completion',
          route_change_class='unchanged' if not lanes else 'proved scoped advance or obstruction',
          conditioned_deep_attack=bool(lanes),standing_obligation_ASTs_unchanged=True,
          hard_gate_status='unchanged-open',authority='main-reviewed written proof')
        if not lanes:row['unchanged_receipt']={'obligations':digest_value(spec['hard_obligations']),
          'residuals':digest_value(spec['normalized_residuals']),'new_native_matching_output':False}
    install('theory289-conditioned-halo.json',json_data({'schema':'Theory289ConditionedHalo-v1',
      'parent':pin(old_path),'baseline':pin('theory289-baseline.json'),'source':pin('theory289-conditioned-halo.md'),
      'prefrontier':pin('theory289-blind-halo.md'),'fresh_blind_claim':True,'execution_exception':None,
      'clients':clients,'corpus':pin('theory289-corpus.json'),'all_fifteen_hard_gates_remain_open':True,
      'hard_obligations_discharged':0,'inherited_scoped_exchange_discharge':old['inherited_scoped_exchange_discharge'],
      'new_scoped_discharge':'full noncentral conormal; actual complex Hodge exclusion',
      'automatic_promotions':0}))
    spec=read('theory289-publication-spec.json');families=['hodge','solid','spectral','AC','mellin','search'];trajectories=[]
    for family in families:
        comp=next(c for c in spec['components'] if c[0]==family)
        actions=[name for name,path in spec['works'] if path==comp[2]]
        steps=[]
        for i,action in enumerate(actions):
            state={'receiver':comp[1],'completed_prefix':actions[:i+1],'residual':comp[5],'native_source_binding':False}
            steps.append({'action':action,'state':state,'state_hash':digest_value(state),'depends_on':[] if i==0 else [i-1],'checker_calls':None})
        trajectories.append({'family':family,'campaign':'Theory289','steps':steps,'proof':pin(comp[2]),'receipt':pin(comp[3]),
          'origin':'manual proofs and source mechanisms; actual search events separately pinned',
          'terminal':'online-only gain fails strict prefix charging at64; no inherited hard solve' if family=='AC' else 'scoped construction or obstruction',
          'curated_after_outcomes':True,'historical_execution_log':False,'automatic_promotions':0})
    install('theory289-policy.json',json_data({'schema':'Theory289Policy-v1','source':pin('theory289-policy.md'),
      'baseline':pin('theory289-baseline.json'),'trajectories':trajectories,'families':6,
      'native_service_grouped_with':{'unequal-gamma-contour-exact':'mellin','square-zero-extension-exact':'search'},
      'inherited_policy_correction':pin('theory286-policy-correction.json'),
      'companions_not_independent':True,'effective_independent_sample_size':None,
      'training_enabled':False,'weights_written':False,'temporal_holdout':False,'whole_lineage_holdout':False,
      'learned_hostile_abstention':None,'equal_checker_learned_gain':None,'readiness':'closed',
      'return_conditioning_enabled':False,'reinforcement_learning_enabled':False,
      'leakage_audit':'Outcome-curated; mask verdicts and identities and exclude entire same-family companions.',
      'actual_supplied_probe_events':2,'frozen_workload_calls':36,'feedback_calls':3,'native_source_bindings':0,
      'search_feedback':pin('theory289-search-experiment.json'),'native_probes':pin('theory289-native-probes.json'),
      'automatic_promotions':0}))
    cards=parent['conditioned_obligation_cards'];assert len(cards)==15 and all(c['status']=='open' for c in cards)
    for row in clients:
        for obligation in row['obligations']:
            assert any(c['id']==obligation['id'] and all(c[k]==obligation[k] for k in ('expected_type','discharge_test','status')) for c in cards)
    install('halo-deltas/theory289/manifest.json',json_data({'schema':'Theory289HaloManifest-v1',
      'parent_manifest':pin(parent_path),'conditioned_receipt':pin('theory289-conditioned-halo.json'),
      'packets':[pin(p) for p in ['theory289-blind-halo.md','theory289-corpus.json','theory289-policy.json']],
      'conditioned_obligation_cards':cards,'parent_obligation_count':15,'target_obligation_count':15,
      'delta_obligation_count':0,'standing_residual_ASTs_unchanged':True,'all_cards_open':True,
      'parent_obligation_digest':digest_value(cards),'target_obligation_digest':digest_value(cards),'automatic_promotions':0}))
    cmd=['./lean-env.sh','lake','env','lean','EnvLean/Theory289Core.lean']
    proc=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True)
    assert proc.returncode==0 and 'sorryAx' not in proc.stdout,proc.stdout+proc.stderr
    install('theory289-formal.json',json_data({'schema':'Theory289Formal-v1','source':pin('env-lean/EnvLean/Theory289Core.lean'),
      'command':cmd,'exit_code':proc.returncode,'stdout':proc.stdout,'stderr':proc.stderr,
      'theorems':['opposite_period_injective','twisted_assoc','algebra_section_criterion','noncentral_scalar_witness'],
      'deep_geometric_or_analytic_formalization':False,'automatic_promotions':0}))
    config={'schema':'AtlasSearchCurrent-v1','backend':'theory289_live_search_current',
      'data':{'atlas':'atlas-deltas/theory289/atlas/manifest.json','grammar':'atlas-deltas/theory289/grammar-manifest.json',
      'coordinates':'theory289-coordinate-delta.json','registry':'adjudication/theory267/operational-records-v1.jsonl.gz'},
      'manual':'search-manual.md','status':'current after Theory289 publication and validation','automatic_promotions':0}
    install('theory289-current-config.json',json_data(config))
    install('theory289-search-manual-snapshot.md',(ROOT/'search-manual.md').read_bytes())
    print('PASS fresh corpus, four halo clients, six grouped families, four Lean kernels')
if __name__=='__main__':build()

