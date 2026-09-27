"""Final Theory294 closure; keep all earlier evidence and development receipts."""
import json,re,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    validation=json.loads((ROOT/'theory294-validation.json').read_text())
    publication=json.loads((ROOT/'theory294-publication.json').read_text())
    assert validation['automatic_promotions']==0 and validation['global_benchmark_discharge']==0
    assert len(validation['commands'])==11
    assert validation['atlas_counts']==publication['global_counts']
    assert validation['configuration_snapshot_matches'] and validation['manual_snapshot_matches']
    commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    files=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
    def selected(p):
        if p=='theory294-closure.json':return False
        if p in ('search-current.json','search-manual.md','global-relation-complex-roadmap.md'):return True
        if any(tag in p for tag in ('theory294','Theory294','t294-')):return True
        match=re.fullmatch(r'work-(\d+)\.md',p)
        return bool(match and 39629<=int(match[1])<=39674)
    pins=[{'path':p,'sha256':file_sha(ROOT/p)} for p in sorted(set(files)) if selected(p) and (ROOT/p).is_file()]
    assert sum(bool(re.fullmatch(r'work-\d+\.md',p['path'])) for p in pins)==46
    assert sum(p['path'].startswith('evidence/Theory294-') for p in pins)==46
    for path in ['theory294.md','theory294-successor-seed.md','theory294-validation.json','theory294-review-root.json']:
        assert any(p['path']==path for p in pins)
    scope=[
      {'plan_items':[1,2],'evidence':['theory294-hodge.md'],'outcome':'exact germ classification, inverse, period-kernel reconstruction and coarse lattice bounds; geometric producer ansatz obstruction',
       'retained':'actual curved-germ cycles, absolute/integral comparison and general Hodge'},
      {'plan_items':[3],'evidence':['theory294-mellin.md'],'outcome':'actual projective Fox-H adapter and independent positive Gamma product',
       'retained':'absolute compact periods and unrelated group/subfactor binding'},
      {'plan_items':[4],'evidence':['theory294-circulation.md'],'outcome':'native relative lift conditions, heat/leakage proofs, invisible filling and torsion separators',
       'retained':'global enriched hom objects and information-preserving higher folds'},
      {'plan_items':[5],'evidence':['theory294-work2.md'],'outcome':'actual higher cubical products and boundary2W',
       'retained':'whether W is nonzero; general native seams'},
      {'plan_items':[6],'evidence':['theory294-solid.md'],'outcome':'left-L independence with native unit association',
       'retained':'whole completion and continuous solid comparison'},
      {'plan_items':[7],'evidence':['theory294-coherence.md'],'outcome':'fifth comparison/inverse/face/bar and sphere gluing',
       'retained':'sixth and all-arity coherent construction'},
      {'plan_items':[8],'evidence':['theory294-ac.md','theory294-native.md'],'outcome':'paid AC no-gain; five services and checked one-pass initialization',
       'retained':'new native macro mechanism, source ranking and record bindings'}]
    install('theory294-closure.json',json_data({'schema':'Theory294Closure-v1',
      'baseline_commit':'096b55280bbcbda2765acd6cb04b03d8f07b446e',
      'planning_commit':subprocess.check_output(['git','rev-parse','5b062602c'],cwd=ROOT,text=True).strip(),
      'mathematics_commit':subprocess.check_output(['git','rev-parse','b498bbf47'],cwd=ROOT,text=True).strip(),
      'validated_publication_commit':commit,'work_range':[39629,39674],
      'evidence_pins':pins,'scope_disposition':scope,
      'mathematics_tests':81,'operator_tests':11,'CLI_checks':11,'Lean_kernels':4,
      'recurring_lanes':{'blind_four_client_halo':'fresh packet frozen before conditioned source intake',
       'read_only_corpus':'exact-source/adapter/surprise roles ran; mirror untouched',
       'orthogonal_reopening':'nilspace native corner-completion route and native coefficient unit relation',
       'independent_reviews':'Hodge/Mellin, circulation/coherence, algebra/Work2, search, publication plus main adjudication',
       'trajectory_policy':'seven origin families plus derived spectral companion; readiness evaluated',
       'learned_training':'intentional no-op: independent holdouts and readiness absent',
       'categorical_Kahler':'compact unchanged receipt',
       'discrete_Lie':'transferable tools, no new native group/building binding',
       'selective_Lean':'four real kernels; no deep geometry formalization claim'},
      'authority':'main-reviewed receiver-local results; written, computational, source and formal scopes kept distinct',
      'unchanged_boundaries':['all15 broad benchmark gates remain open','Hodge and AC conjectures not solved',
        'new curved marked Hodge planes are not newly constructed subvarieties',
        'source proposals are not executable native bindings','historical role review coverage unchanged'],
      'development_evidence_not_current_backend':['theory294-native-probes.json','theory294-native-probes-v2.json',
        'theory294-search-performance.json','theory294-search-performance-v2.json','theory294-spectral.json'],
      'automatic_promotions':0,'successor':'theory294-successor-seed.md',
      'closure_commit':'commit containing this file; not self-hashed'}))
    print({'pinned_files':len(pins),'works':46,'validated_publication_commit':commit})

if __name__=='__main__':build()
