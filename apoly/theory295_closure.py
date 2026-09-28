"""Close reviewed Theory295; retain developmental publications without merging them."""
import json,re,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    read=lambda p:json.loads((ROOT/p).read_text())
    validation=read('theory295-validation.json');publication=read('theory295-publication-v2.json')
    assert validation['automatic_promotions']==0 and validation['global_benchmark_discharge']==0
    assert len(validation['commands'])==8
    assert validation['atlas_counts']==publication['global_counts']
    assert validation['configuration_snapshot_matches'] and validation['manual_snapshot_matches']
    commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    files=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
    def selected(p):
        if p=='theory295-closure.json':return False
        if p in ('search-current.json','search-manual.md','global-relation-complex-roadmap.md'):return True
        if any(tag in p for tag in ('theory295','Theory295','t295-')):return True
        m=re.fullmatch(r'work-(\d+)\.md',p)
        return bool(m and 39675<=int(m[1])<=39715)
    pins=[{'path':p,'sha256':file_sha(ROOT/p)} for p in sorted(set(files)) if selected(p) and (ROOT/p).is_file()]
    assert sum(bool(re.fullmatch(r'work-\d+\.md',p['path'])) for p in pins)==41
    assert sum(p['path'].startswith('evidence/Theory295-') for p in pins)==41
    for p in ['theory295.md','theory295-successor-seed.md','theory295-validation.json','theory295-review-root.json',
              'theory295-main-integration-addendum.md','theory295-publication-erratum.md']:
        assert any(row['path']==p for row in pins)
    scope=[
      {'plan_items':[1],'evidence':['theory295-correspondence.md','theory295-hodge.md','theory295-periods.md'],
       'outcome':'full24 pointwise rational algebraicity; full native Hilbert and pure rational CI separators; absolute compact periods',
       'retained':'relative flat cycles, explicit divisor equations, integral lattice and outside-sector/global Hodge'},
      {'plan_items':[2],'evidence':['theory295-solid.md','theory295-work2.md'],
       'outcome':'native involution/anti-part/ordered powers; integral retraction to specific field torsion cycle',
       'retained':'joint completion; whether field T vanishes or has exact order2'},
      {'plan_items':[3],'evidence':['theory295-circulation.md'],
       'outcome':'lossless finite chain/metric/lattice envelope and hidden-mode separator',
       'retained':'compression, directed higher filling and native group receiver'},
      {'plan_items':[4],'evidence':['theory295-coherence.md'],
       'outcome':'all-polynomial contraction and all-finite-arity direct-sum bar isomorphism; exact naive completion obstruction',
       'retained':'higher simplex dimensions, other completions and geometric partial-cochain adapters'},
      {'plan_items':[5],'evidence':['theory295-mellin.md'],
       'outcome':'compact-uniform two-pole collision formula and remainder',
       'retained':'explicit uniform constant and group/tube identification'},
      {'plan_items':[6],'evidence':['theory295-search.md','theory295-ac.md'],
       'outcome':'four source reviews/four proof sketches/two services; end-to-end cold timing; different paid AC no-gain',
       'retained':'automatic record binding, cold materialization optimization, new paid native AC mechanism'}]
    install('theory295-closure.json',json_data({'schema':'Theory295Closure-v1',
      'baseline_commit':'c4996fefc4a6a92a3be6655652651d16dc997d08',
      'planning_commit':subprocess.check_output(['git','rev-parse','e514de377'],cwd=ROOT,text=True).strip(),
      'mathematics_commit':subprocess.check_output(['git','rev-parse','68dc97a05'],cwd=ROOT,text=True).strip(),
      'validated_publication_commit':commit,'work_range':[39675,39715],
      'evidence_pins':pins,'scope_disposition':scope,'mathematics_tests':43,
      'operator_tests':11,'CLI_checks':8,'Lean_kernels':4,
      'recurring_lanes':{'blind_four_client_halo':'fresh packet before frontier/corpus exposure',
       'read_only_corpus':'exact-source, adapter and surprise perspectives in one fresh reader; mirror untouched',
       'orthogonal_reopening':'all-length bar/augmentation and integral Gysin source boundaries',
       'independent_reviews':'geometric/math, coherence, Work2/periods, native/search, publication and main adjudication',
       'trajectory_policy':'nine trajectory records grouped into seven origin families; no independent statistical count',
       'learned_training':'intentional no-op; readiness/holdouts absent, outcome-curated data',
       'categorical_Kahler':'unchanged receipt',
       'discrete_Lie':'transferable tools without native group/building binding',
       'selective_Lean':'four reusable kernels only'},
      'authority':'main-reviewed written proofs with distinct source/computational/formal authority',
      'unchanged_boundaries':['all15 broad benchmark gates open','unrestricted Hodge and AC not solved',
       'pointwise full24 e-algebraicity is not a relative family or all flat classes Hodge',
       'source contacts are not executable bindings','historical review coverage unchanged'],
      'development_evidence_not_current':['atlas-deltas/theory295/','theory295-coordinate-delta.json',
        'theory295-current-config.json','theory295-search-manual-snapshot.md',
        'theory295-native-probes.json','theory295-native-probes-v2.json'],
      'current_publication':'theory295-publication-v2.json','automatic_promotions':0,
      'successor':'theory295-successor-seed.md','closure_commit':'commit containing this file; not self-hashed'}))
    print({'pinned_files':len(pins),'works':41,'validated_publication_commit':commit})

if __name__=='__main__':build()
