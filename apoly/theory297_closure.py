"""Freeze a validated campaign; preserve all development and alternate paths."""
import json,re,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p):return json.loads((ROOT/p).read_text())
def build():
    v=read('theory297-validation.json');pub=read('theory297-publication.json')
    assert v['automatic_promotions']==0 and v['global_benchmark_discharge']==0
    assert len(v['commands'])==9 and v['mathematics_test_count']==37
    assert v['atlas_counts']==pub['global_counts']
    assert v['configuration_snapshot_matches'] and v['manual_snapshot_matches']
    commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    files=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
    def selected(p):
        if p=='theory297-closure.json':return False
        if p in ('search-current.json','search-manual.md','global-relation-complex-roadmap.md'):return True
        if any(tag in p for tag in ('theory297','Theory297','t297-')):return True
        m=re.fullmatch(r'work-(\d+)\.md',p)
        return bool(m and 39752<=int(m[1])<=39793)
    pins=[{'path':p,'sha256':file_sha(ROOT/p)} for p in sorted(set(files)) if selected(p) and (ROOT/p).is_file()]
    assert sum(bool(re.fullmatch(r'work-\d+\.md',p['path'])) for p in pins)==42
    assert sum(p['path'].startswith('evidence/Theory297-') for p in pins)==42
    for p in ('theory297.md','theory297-successor-seed.md','theory297-validation.json','theory297-main-integration.md'):
        assert any(row['path']==p for row in pins),p
    install('theory297-closure.json',json_data({'schema':'Theory297Closure-v1',
      'baseline_commit':'2f35de45688e7b3626891f539dc7034583c61316',
      'planning_commit':'8af7756e847e700f864bbb5680aee0bcebddc5b3',
      'mathematics_commit':subprocess.check_output(['git','rev-parse','d8c7b1df5'],cwd=ROOT,text=True).strip(),
      'validated_publication_commit':commit,'work_range':[39752,39793],'evidence_pins':pins,
      'scope_disposition':[
        {'lane':'effective geometry','outcome':'actual resolved degree64 correspondence and distinct degree3/6 curve graphs',
         'remaining':'native graph-to-ABCD columns and nonzero/spanning calibration'},
        {'lane':'integral cycle image','outcome':'literal signed8ABCD cycles equal the entire named saturated lattice',
         'remaining':'general integral Hodge not claimed; named previous gap closed'},
        {'lane':'projector geometry','outcome':'rank3871 additional rational H22 receiver, total10171; explicit343-plane rational basis',
         'remaining':'non-Tate4536, integral plane saturation and labelled descent'},
        {'lane':'Work2','outcome':'explicit integral normalization and directly detected native order2 T and named retract W',
         'remaining':'general integral product square; raw triangulation fails'},
        {'lane':'joint native completion','outcome':'actual layer1 and layer2 defects; countable independent left-L conormal family',
         'remaining':'spanning, faithful presentation and continuous solid receiver'},
        {'lane':'glued coherence','outcome':'actual compatible polynomial-form receiver and restricted coefficient-adic comparison',
         'remaining':'integral/topology changes and h=1 are not supplied'},
        {'lane':'RDIC/Hamilton','outcome':'real module rank with exact coisometry, symmetry, gap and rational dual; chain/moment separators',
         'remaining':'native multiplication, compatible higher chains and fractional algebra not inferred'},
        {'lane':'circulation/spectral/Mellin','outcome':'actual square/pentagon metric-retained cancellation and Schur response',
         'remaining':'native directed histories and group/tube bindings'},
        {'lane':'search','outcome':'three literal constructors,six source queries,five charts; useful source-assisted Kahler reopening',
         'remaining':'no automatic source-record bindings or autonomous discovery claim'}],
      'mathematics_tests':37,'operator_tests':11,'CLI_checks':9,'Lean_kernels':4,
      'recurring_lanes':{
        'blind_four_client_halo':'fresh packet frozen before expected frontier and read-only corpus',
        'read_only_corpus':'one fresh reader combines source, adapter and surprise roles; mirror untouched',
        'independent_reviews':'geometry,native,operator,search and publication; no voting authority',
        'trajectory_policy':'seven grouped post-outcome proof families plus actual supplied-probe events',
        'learned_training':'intentional no-op; temporal/lineage/equal-budget readiness unestablished',
        'categorical_Kahler':'new operator-valued moment separator; old scalar theorem retained',
        'discrete_Lie':'projection and spectral tools; no native group or rigidity construction',
        'condensed_perfectoid':'native conormal advance; broad continuous comparison unchanged',
        'AC':'intentional no-replay absent a distinct paid native move trigger'},
      'authority':'written proofs, inherited/source premises, exact computations and four formal kernels remain distinct',
      'unchanged_boundaries':['all15 broad benchmark gates open','unrestricted Hodge and AC unsolved',
        'rank10171 is receiver rank, not Hodge rank','no fractional-dimensional division algebra',
        'no automatic record-to-port bindings','279845 historical source-role coverage unchanged'],
      'development_receipts_not_current':['theory297-native-probes.json','theory297-native-probes-final.json','theory297-search.json'],
      'service_erratum':'theory297-service-erratum.md',
      'current_native_receipt':'theory297-native-probes-reviewed.json','automatic_promotions':0,
      'successor':'theory297-successor-seed.md','closure_commit':'the commit containing this file; not self-hashed'}))
    print('PASS closure',len(pins),'files,42 works',flush=True)

if __name__=='__main__':build()
