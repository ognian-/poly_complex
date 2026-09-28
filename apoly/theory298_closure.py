"""Freeze reviewed Theory298 without rewriting historical evidence."""
import json,re,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p):return json.loads((ROOT/p).read_text())
def build():
    v=read('theory298-validation.json');pub=read('theory298-publication.json')
    assert v['automatic_promotions']==0 and v['global_benchmark_discharge']==0
    assert len(v['commands'])==9 and v['mathematics_test_count']>=49
    assert v['atlas_counts']==pub['global_counts']
    assert v['configuration_snapshot_matches'] and v['manual_snapshot_matches']
    spec=read('theory298-publication-spec.json');first=39794;last=first+len(spec['works'])-1
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    files=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
    def selected(p):
        if p=='theory298-closure.json':return False
        if p in ('search-current.json','search-manual.md','global-relation-complex-roadmap.md'):return True
        if any(tag in p for tag in ('theory298','Theory298','t298-')):return True
        m=re.fullmatch(r'work-(\d+)\.md',p)
        return bool(m and first<=int(m[1])<=last)
    pins=[{'path':p,'sha256':file_sha(ROOT/p)} for p in sorted(set(files)) if selected(p) and (ROOT/p).is_file()]
    assert sum(bool(re.fullmatch(r'work-\d+\.md',p['path'])) for p in pins)==len(spec['works'])
    assert sum(p['path'].startswith('evidence/Theory298-') for p in pins)==len(spec['works'])
    for p in ('theory298.md','theory298-successor-seed.md','theory298-validation.json','theory298-main-integration.md'):
        assert any(row['path']==p for row in pins),p
    install('theory298-closure.json',json_data({'schema':'Theory298Closure-v1',
      'baseline_commit':read('theory298-baseline.json')['commit'],
      'planning_commit':subprocess.check_output(['git','rev-parse','2f781ac6c'],cwd=ROOT,text=True).strip(),
      'mathematics_commit':subprocess.check_output(['git','rev-parse','695dadd02'],cwd=ROOT,text=True).strip(),
      'validated_publication_commit':head,'work_range':[first,last],'evidence_pins':pins,
      'scope_disposition':[
        {'lane':'marked graph columns','outcome':'actual chosen graph cycles nonzero and spanning on degree3/6 germs','remaining':'numeric ABCD columns still unpaid; no guessed normalization'},
        {'lane':'integral planes','outcome':'saturated rank343 integral cycle image, discriminant2^1623, old producer index2^438; root descent distinguished','remaining':'gluing to other algebraic sectors and singular fibres'},
        {'lane':'nonTate','outcome':'actual rank8 algebraic correspondence, total receiver10179','remaining':'4528 projector rank and broader nonTate mechanisms'},
        {'lane':'RDIC/moments','outcome':'nested projection losses, composed curvature, Hamilton noncentral module, fixed algebra and relative-gauge presentation','remaining':'kernel acyclicity, full gauge enlargement and families'},
        {'lane':'Work2 family','outcome':'explicit integral power homotopy, even fillings, odd order2, direct current proof','remaining':'general integral product square; raw staircase obstructed all powers'},
        {'lane':'conormal','outcome':'actual H[Y] submodule and noncentral right actions','remaining':'whole conormal/rightH closure/higher ideal products and solid topology'},
        {'lane':'geometric completion','outcome':'torus ring, continuous piecewise-smooth contraction, mixed coefficient extension','remaining':'analytic tensor completion and native coefficient continuity'},
        {'lane':'overlapping response','outcome':'actual2triangle spectrum, nested response and addressed isospectral separator','remaining':'general inverse response, directed histories and group/tube clients'},
        {'lane':'search','outcome':'3literal services,8queries/48contacts,8conditional charts,18hostiles','remaining':'no source binding or autonomous discovery claim'}],
      'mathematics_tests':v['mathematics_test_count'],'operator_tests':v['operator_test_count'],
      'CLI_checks':len(v['commands']),'Lean_kernels':4,
      'publication':pub,'recurring_lanes':{
        'blind_halo':'fresh four clients before corpus; all15 broad gates remain open',
        'read_only_corpus':'source, adapter and orthogonal surprise roles combined;3selected primary source passages and exact pilots',
        'independent_reviews':'geometry,native,operator,search,publication; main integration sole authority',
        'trajectory':'seven grouped post-outcome families; no independent-sample inflation',
        'training':'intentional no-op: holdouts and equal-budget readiness unestablished',
        'AC':'no native trigger, no trust replay',
        'discrete_Lie':'tools improved, no new native group/ambient-extension claim'},
      'preferred_trajectory_export':'theory298-policy-disjoint.json',
      'authority':'written receiver-local proofs, inherited/source premises, computation and4formal kernels distinct',
      'unchanged_boundaries':['15broad gates open','unrestricted Hodge andAC unsolved',
        '10179 receiver rank is not Hodge rank','no fractional division algebra','no automatic record bindings',
        '279845 historical reviewed source-role records unchanged'],
      'successor':'theory298-successor-seed.md','automatic_promotions':0,
      'closure_commit':'commit containing this file; no self hash'}))
    print('PASS closure',len(pins),'files',len(spec['works']),'works')

if __name__=='__main__':build()
