"""Freeze closure only after validated publication is committed."""
import json
import re
import subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def close():
    v=read('theory313-validation.json')
    for field in ('publication','mathematics_tests','formal','policy','runtime',
                  'reviewed_source_contacts','blind','halo_interpretation','metadata_correction',
                  'active_halo_receipt','active_trajectories'):
        r=v[field];assert pin(r['path'])==r,field
    for r in v['commands']+v['independent_reviews']:assert pin(r['path'])==r
    t=read('theory313-tests.json');counts=[]
    for run in t['runs']:
        assert run['exit_code']==0 and run['output'].rstrip().endswith('OK')
        counts.append(int(re.search(r'Ran (\d+) tests?',run['output']).group(1)))
    assert counts==[36,11],counts
    f=read('theory313-formal.json');assert f['exit_code']==0 and 'sorryAx' not in f['output']
    p=read('theory313-publication.json')
    assert (p['work_addresses'],p['grammar_added'],p['coordinates_added'])==(24,11,10)
    assert len(v['commands'])==7 and len(v['independent_reviews'])==4
    correction=read('theory313-policy-correction.json')
    assert correction['active_policy_receipt']==v['policy']
    policy=read(v['policy']['path'])
    assert policy['origin_family_count']==4 and policy['raw_episodes']==18 and not policy['training_enabled']
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    assert subprocess.check_output(['git','show',head+':theory313-validation.json'],cwd=ROOT)==(ROOT/'theory313-validation.json').read_bytes()
    names=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
    def selected(p):
        if not p or p=='theory313-closure.json' or '__pycache__' in p:return False
        if p in ('search-current.json','search-manual.md','global-relation-complex-roadmap.md'):return True
        if any(s in p for s in ('theory313','Theory313','t313-')):return True
        m=re.fullmatch(r'work-(\d+)\.md',p)
        return bool(m and 40224<=int(m[1])<=40247)
    pins=[pin(p) for p in sorted(set(names)) if selected(p) and (ROOT/p).is_file()]
    assert sum(bool(re.fullmatch(r'work-\d+\.md',r['path'])) for r in pins)==24
    install('theory313-closure.json',json_data({
      'schema':'Theory313Closure-v1','baseline_commit':'7c3180e319b03915b24ea2b0dbb0f32ff07733f0',
      'planning_commit':'e1749ffce','mathematics_commit':'31ba8c3a9',
      'validated_publication_commit':head,'work_range':[40224,40247],
      'evidence_pins':pins,'publication':p,'Python_tests':{'campaign':36,'common_operator':11,'failures':0,'skips':0},
      'Lean_kernels':5,'CLI_checks':7,'native_positives':5,'native_hostiles':13,
      'active_policy_receipt':v['policy'],'active_trajectories':v['active_trajectories'],
      'active_halo_receipt':v['active_halo_receipt'],'metadata_correction':v['metadata_correction'],
      'discoveries':{'special_nonTate_cycle_rank':2,'nonTate_receiver_rank':8,'native_Gram':[[4096,0],[0,4096]],
        'separate_CM_zero_Tate_cycle_rank':32,'uniform_covered_rank_unchanged':10635,
        'uniform_complement_not_Hodge_count':4072,'full_binary_moduli':[255,117,372],
        'integral_cap_graph_fvector':[36,288,832,960,384],
        'coupled_visible_modes':3,'integral_minimum':25,'continuous_minimum':'50/19'},
      'recurring_lanes':{'blind_halo':'fresh all4clients, before source exposure; CM-zero reopening adjudicated',
        'corpus_and_orthogonal':'pinned read-only Kimura and Bolbachan; local integral caps and rational tame-symbol shadow',
        'independent_review':'Hodge/metric, Hom, geometry, operational publication',
        'search':'24 source contacts and a pre-implementation frozen graph-to-cap question, now executed unchanged',
        'trajectory':'18 episodes,4 origins after explicit metadata correction; no training or learned holdout claims',
        'other_benchmarks':'categorical Kahler/discrete-Lie/condensed-perfectoid unchanged; AC no new trigger',
        'deferred':'norm10/Prym followups, higher Hom arities, non-product boundary and generic Hodge producer'},
      'authority':'written proofs, exact checks, independent reconstruction, source premises and selective Lean remain distinct',
      'remaining':['actual isogeny enlargement of special nonTate receiver','admissible non-product chain and mixed boundary',
                   'nonlinear arity4/5 lower moduli','parameter-dependent integer spectral response','all15 broad obligations'],
      'successor':'theory313-successor-seed.md','authorized_continuation_position':'one requested campaign; no automatic successor',
      'all_required_bounded_work_complete':True,'automatic_promotions':0}))
    print('PASS Theory313 closure',len(pins),'pins',flush=True)

if __name__=='__main__':close()
