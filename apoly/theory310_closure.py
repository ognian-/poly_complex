"""Close only after reviewed publication and validation are committed."""
import json,re,subprocess
from theory257_adjudication import ROOT,file_sha,install,json_data
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def close():
    v=read('theory310-validation.json');pub=read('theory310-publication.json')
    for p in [v[k] for k in ('publication','mathematics_tests','sage_tests','formal','policy','blind_receipt')]+v['commands']+v['independent_reviews']:
        assert p==pin(p['path']),p
    tests=read('theory310-tests.json')
    assert (tests['tests'],tests['passed'],tests['skipped'])==(31,28,3)
    assert read('theory310-sage-tests.json')['test_count']==4
    formal=read('theory310-formal.json');assert formal['compile']['exit_code']==0 and 'sorryAx' not in formal['compile']['stdout']
    assert len(v['commands'])==9 and len(v['independent_reviews'])==4
    assert 'Verdict: **accepted' in (ROOT/'theory310-review-publication.md').read_text()
    assert (pub['work_addresses'],pub['grammar_added'],pub['coordinates_added'])==(25,12,8)
    for tag,wanted in [('genus3','constructed'),('minimum','constructed'),('ports','constructed'),('normalization','constructed'),('hostile-genus3-type-only','no-certificate')]:
        envelope=read('theory310-cli-'+tag+'.json')['result']
        assert envelope['backend']=='theory310_live_search_current' and envelope['automatic_promotions']==0
        assert envelope['result']['result']['status']==wanted
    coordinate=read('theory310-cli-coordinates.json')['result']['result']
    assert coordinate['matched_before_cap']==1 and coordinate['matches'][0]['declaration']['id']=='coord-t310-nonfermat-growth'
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    assert subprocess.check_output(['git','show',head+':theory310-validation.json'],cwd=ROOT)==(ROOT/'theory310-validation.json').read_bytes()
    names=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
    def selected(p):
        if p=='theory310-closure.json' or '__pycache__' in p:return False
        if p in ('search-current.json','search-manual.md','global-relation-complex-roadmap.md'):return True
        if any(x in p for x in ('theory310','Theory310','t310-')):return True
        m=re.fullmatch(r'work-(\d+)\.md',p);return bool(m and 40154<=int(m[1])<=40178)
    pins=[pin(p) for p in sorted(set(names)) if selected(p) and (ROOT/p).is_file()]
    assert sum(bool(re.fullmatch(r'work-\d+\.md',p['path'])) for p in pins)==25
    install('theory310-closure.json',json_data({'schema':'Theory310Closure-v1',
      'baseline_commit':read('theory310-baseline.json')['commit'],'planning_commit':'5e1a9cc78',
      'mathematics_commit':'cd7de281d','validated_publication_commit':head,'work_range':[40154,40178],
      'evidence_pins':pins,'publication':pub,'Python_tests':{'passed':28,'Sage_only_skipped':3},
      'Sage_tests':4,'Lean_kernels':2,'CLI_checks':9,
      'recurring_lanes':{'blind':'fresh four-client inventory and guards',
       'corpus':'post-blind read-only exact-source, adapter and orthogonal reopening',
       'review':'cross-lane geometry and lattice reviews; source and publication audits',
       'trajectory':'four dependent origin families; readiness evaluated and closed',
       'training':'intentional no-op, no independent holdouts',
       'categorical_Kahler_discrete_Lie_condensed_perfectoid':'no changed native broad gates',
       'AC':'no changed legal-move input; no-op'},
      'discoveries':{'new_nonFermat_cycle_directions':304,'cycle_sector_rank':336,
       'covered_algebraicity_projector_rank':10507,'remaining_projector_rank_not_Hodge_count':4200,
       'nonframe_minimum':6,'minimum_orbit_size':12,'K7_gluing_order':1536,'K7_gluing_exponent':48,
       'necessary_sufficient_new_ports':4,'normalized_even_boundary_Tate_corners':2},
      'remaining':['128 type-only native directions lack a reviewed producer','variable curve complement',
       'other nonframe and nonattaining minima; global zero-tail minimum','changed-metric and nonunimodular gluing',
       'explicit Prym pivots, odd corner and native octic comparison','all15 broad benchmark gates'],
      'authority':'written proofs, exact calculations, source nilpotence and selective generic Lean kernels distinguished',
      'successor':'theory310-successor-seed.md','authorized_continuation_position':'one requested campaign; no automatic successor',
      'all_required_bounded_work_complete':True,'automatic_promotions':0}))
    print('PASS Theory310 closure',len(pins),'pins')
if __name__=='__main__':close()
