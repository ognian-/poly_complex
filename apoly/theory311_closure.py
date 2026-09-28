"""Close after reviewed mathematical and publication phase commits."""
import json,re,subprocess
from theory257_adjudication import ROOT,file_sha,install,json_data
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def close():
    v=read('theory311-validation.json');pub=read('theory311-publication.json')
    for p in [v[k] for k in ('publication','mathematics_tests','sage_tests','formal','policy','blind_receipt')]+v['commands']+v['independent_reviews']:
        assert p==pin(p['path']),p
    tests=read('theory311-tests-v2.json')
    assert (tests['tests'],tests['passed'],tests['skipped'])==(31,29,2)
    metric=read('theory311-metric-validation.json');assert metric['direct_sage']['tests_passed']==10
    formal=read('theory311-formal.json');assert formal['compile']['exit_code']==0 and 'sorryAx' not in formal['compile']['stdout']
    assert len(v['commands'])==9 and len(v['independent_reviews'])==6
    assert 'Verdict: **accepted' in (ROOT/'theory311-review-publication.md').read_text()
    assert (pub['work_addresses'],pub['grammar_added'],pub['coordinates_added'])==(25,12,10)
    for tag,wanted in [('diagonal','constructed'),('minimum','constructed'),('ports','constructed'),('boundary','constructed'),('hostile-odd-elliptic-channel','no-certificate')]:
        envelope=read('theory311-cli-'+tag+'.json')['result']
        assert envelope['backend']=='theory311_live_search_current' and envelope['automatic_promotions']==0
        assert envelope['result']['result']['status']==wanted
    coordinate=read('theory311-cli-coordinates.json')['result']['result']
    assert coordinate['matched_before_cap']==1 and coordinate['matches'][0]['declaration']['id']=='coord-t311-diagonal-growth'
    probes=read('theory311-native-probes-v2.json')
    assert len(probes['events'])==4 and len(probes['hostile_events'])==9 and probes['source_record_bindings']==0
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    assert subprocess.check_output(['git','show',head+':theory311-validation.json'],cwd=ROOT)==(ROOT/'theory311-validation.json').read_bytes()
    names=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
    def selected(p):
        if p=='theory311-closure.json' or '__pycache__' in p:return False
        if p in ('search-current.json','search-manual.md','global-relation-complex-roadmap.md'):return True
        if any(x in p for x in ('theory311','Theory311','t311-','t311v2-')):return True
        m=re.fullmatch(r'work-(\d+)\.md',p);return bool(m and 40179<=int(m[1])<=40203)
    pins=[pin(p) for p in sorted(set(names)) if selected(p) and (ROOT/p).is_file()]
    assert sum(bool(re.fullmatch(r'work-\d+\.md',p['path'])) for p in pins)==25
    install('theory311-closure.json',json_data({'schema':'Theory311Closure-v1',
      'baseline_commit':read('theory311-baseline.json')['commit'],'planning_commit':'211ba5d80',
      'mathematics_commit':'94bbe0add','validated_publication_commit':head,'work_range':[40179,40203],
      'evidence_pins':pins,'publication':pub,'Python_tests':{'passed':29,'Sage_only_skipped':2},
      'Sage_metric_tests':10,'Lean_kernels':2,'CLI_checks':9,
      'recurring_lanes':{'blind':'fresh four-client inventory before source gate',
       'corpus':'post-blind pinned read-only mirror, official primary anchors and historical marking hostile',
       'review':'cross-lane geometry, lattice, metric, Prym, services and publication',
       'trajectory':'four dependent origin families and fixed same-lineage port experiment; readiness evaluated closed',
       'training':'intentional no-op; no independent temporal or whole-lineage holdout',
       'categorical_Kahler_discrete_Lie_condensed_perfectoid':'unchanged broad receivers',
       'AC':'no changed legal-move input; no-op'},
      'discoveries':{'new_all_smooth_fibre_constant_directions':128,'constant_sector_rank':464,
       'covered_algebraicity_projector_rank':10635,'remaining_projector_rank_not_Hodge_count':4072,
       'varying_block_rank':4,'varying_rational_Hodge_off_on_isogeny':[0,2],
       'special_cycles_not_added_to_uniform_count':2,
       'new_minimum_classes':84,'new_minimum_six_eight_classes':[36,48],'cumulative_zero_tail_classes':96,
       'metric_splits':[[11,10],[18,3],[19,3]],'ambient_discriminant_correction':'Hperp/H = D(Lambda)',
       'Prym_pivot':'1/2','odd_Prym_elliptic_j':2048,'odd_Prym_nonCM':True},
      'remaining':['varying-factor native cycle correspondences and parameter isogeny loci',
       '4072 projector complement is not a Hodge dimension; general Hodge unchanged',
       'three norm10 seed exclusions and global residual classification',
       'staged integral port-complete composition with ambient discriminant memory',
       'Prym comparison to varying factors, explicit Fourier equations and integral descent',
       'all15 broad standing benchmark obligations'],
      'authority':'written proofs, source premises, exact calculations, independent reconstruction and two selective generic Lean kernels kept distinct',
      'successor':'theory311-successor-seed.md','authorized_continuation_position':'one requested campaign; no automatic successor',
      'all_required_bounded_work_complete':True,'automatic_promotions':0}))
    print('PASS Theory311 closure',len(pins),'pins')
if __name__=='__main__':close()
