"""Close a validated campaign without rewriting any earlier evidence."""
import json,re,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def build():
    validation=read('theory296-validation.json');pub=read('theory296-publication.json')
    assert validation['automatic_promotions']==0 and validation['global_benchmark_discharge']==0
    assert len(validation['commands'])==8 and validation['mathematics_test_count']==38
    assert validation['atlas_counts']==pub['global_counts']
    assert validation['configuration_snapshot_matches'] and validation['manual_snapshot_matches']
    commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    files=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
    def selected(p):
        if p=='theory296-closure.json':return False
        if p in ('search-current.json','search-manual.md','global-relation-complex-roadmap.md'):return True
        if any(tag in p for tag in ('theory296','Theory296','t296-')):return True
        m=re.fullmatch(r'work-(\d+)\.md',p)
        return bool(m and 39716<=int(m[1])<=39751)
    pins=[{'path':p,'sha256':file_sha(ROOT/p)} for p in sorted(set(files)) if selected(p) and (ROOT/p).is_file()]
    assert sum(bool(re.fullmatch(r'work-\d+\.md',p['path'])) for p in pins)==36
    assert sum(p['path'].startswith('evidence/Theory296-') for p in pins)==36
    for p in ('theory296.md','theory296-successor-seed.md','theory296-validation.json','theory296-main-integration.md'):
        assert any(row['path']==p for row in pins)
    install('theory296-closure.json',json_data({'schema':'Theory296Closure-v1',
      'baseline_commit':'d4e7d57b680e3e63533b83b3830dd0bb9b1f069a',
      'planning_commit':'99354088a639a02de7818f8ddecbf3fb3e967e0f',
      'mathematics_commit':'a3c45c0d8e0ba40c9ab7276360e65784cb2b6351',
      'validated_publication_commit':commit,'work_range':[39716,39751],'evidence_pins':pins,
      'scope_disposition':[
        {'lane':'relative/effective geometry','outcome':'relative Hilbert/trace existence, actual cyclic6 germ, rank6300 Tate-surface reduction',
         'remaining':'explicit full native graph column, effective equations, other sectors'},
        {'lane':'integral Pham','outcome':'actual generator and normalization; saturated8-span, constructive16-span',
         'remaining':'integral Chow quotient killed by2, not proved zero or nonzero'},
        {'lane':'native completion','outcome':'unique invariant-unit/odd-log factorization; exact commutator defect',
         'remaining':'joint faithful presentation and solid continuous realization'},
        {'lane':'Work2','outcome':'derived target half-period; simplicial product and affine stabilization adapters',
         'remaining':'integral cubical/simplicial product square; native T order1or2'},
        {'lane':'cochains','outcome':'all finite simplex dimensions and compatible restricted coefficient-adic completion',
         'remaining':'geometric receiver; no naive word-product or h=1 extension'},
        {'lane':'circulation/spectral/Mellin','outcome':'integral SDR and filler reconstruction; necessary metric memory; matched finite/Gamma trace',
         'remaining':'directed histories and group/tube binding'},
        {'lane':'search/AC','outcome':'two literal constructors,four sketches,five source queries; direct indexing parity; precise AC no-reopening',
         'remaining':'new source-to-native producers and distinct paid ordinary AC mechanism'}],
      'mathematics_tests':38,'operator_tests':11,'CLI_checks':8,'Lean_kernels':4,
      'recurring_lanes':{'blind_four_client_halo':'fresh before expected frontier and corpus',
        'read_only_corpus':'combined exact-source, adapter and orthogonal-surprise perspectives; mirror unchanged',
        'independent_reviews':'geometry, relative, algebra, search, publication and source-card review',
        'trajectory_policy':'six curated records in five origin families, not independent samples',
        'learned_training':'intentional no-op; readiness/holdouts not met',
        'categorical_Kahler':'unchanged receipt','discrete_Lie':'transferable spectral tools; no native group binding',
        'AC':'intentional no-replay; no distinct paid native trigger'},
      'authority':'main-reviewed proofs, source-scoped premises, exact finite companions and selective formal kernels remain distinct',
      'unchanged_boundaries':['all15 broad benchmark gates open','unrestricted Hodge and AC unsolved',
        'rank6300 is receiver rank, not Hodge rank','no native Work2 torsion promotion',
        'no automatic record binding','279845 historical review census unchanged'],
      'development_receipts_not_current':['theory296-native-probes.json','theory296-native-probes-final.json'],
      'current_native_receipt':'theory296-native-probes-v2.json','automatic_promotions':0,
      'successor':'theory296-successor-seed.md','closure_commit':'the commit containing this file, not self-hashed'}))
    print('PASS closure',len(pins),'files,36 works',flush=True)
if __name__=='__main__':build()
