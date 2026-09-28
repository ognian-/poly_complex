"""Freeze campaign scope dispositions and reviewed closure without old rewrites."""
import json,re,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def dispositions():
    rows=[
      ('relative-cycle-projector','completed bounded theorem','theory304-hodge.md','Singular-fiber classification and cross-family comparisons remain future geometry.'),
      ('integral-cycle-inputs','full-rank actual lattice constructed','theory304-integral-lattice.md','2-primary8-saturation, ambient integral NS equality and absolute periods remain open.'),
      ('quotient-supported-refinement','proved and executable','theory304-quotient.md','Actual large chain client, integral torsion and metric preservation not inferred.'),
      ('sampled-metric','exact extraction and compact unequal design completed','theory304-metric.md','Noisy sample-to-root boxes and uncertainty-optimal experiments remain open.'),
      ('native-coefficients','faithful curved receiver and moved-lift obstruction completed','theory304-native.md','Whole A, full-I spanning, arbitrary inverses and solid realization remain open.'),
      ('higher-operations','full literal Massey and complex-circle pilot completed','theory304-massey.md','Ordered simplicial/sign comparison and BG higher-operation adapter remain open.'),
      ('wave39-source-ingestion','all8 corrected methods retained','theory304-corpus-agent.md','No blanket source proof revalidation or automatic Prym/Cartier/benchmark transport.'),
      ('Fujita-source-native','new actual volume/canonical separator proved','theory304-source-receivers.md','No refutation of special approximation existence; categorical moment comparison unpaid.'),
      ('search','48 contacts adjudicated,4 services and16 charts published','theory304-search.md','No autonomous discovery, ranking-gain estimate, historical input binding or training readiness.'),
      ('blind-halo','fresh blind4clients and conditioned updates ran','theory304-conditioned-halo.md','All15 broad gates remain open.'),
      ('policy','six grouped post-outcome traces evaluated','theory304-policy.md','Independent holdouts and measured learned benefit absent; training/RL intentionally off.'),
      ('AC','intentional no-op without native trigger','theory304-ac.md','No legal-move expansion, replay, connectivity or nonreachability claim.')]
    install('theory304-obligation-transitions.json',json_data({'schema':'Theory304ScopeDisposition-v1',
      'baseline':pin('theory304-baseline.json'),'rows':[{'lane':a,'status':b,'evidence':pin(c),'remaining':d} for a,b,c,d in rows],
      'all_required_bounded_work_complete':True,'standing_benchmark_discharge':0,'automatic_promotions':0}))

def close():
    v=read('theory304-validation.json');pub=read('theory304-publication.json')
    assert v['automatic_promotions']==0 and v['global_benchmark_discharge']==0
    assert len(v['commands'])==10 and v['mathematics_test_count']==55
    assert v['atlas_counts']==pub['global_counts'] and v['manual_snapshot_matches'] and v['configuration_snapshot_matches']
    review=read('theory304-review-search.json')
    assert all(review['publication'].get(k) is True for k in ('default_configuration_checked','publisher_checked','manual_checked'))
    dispositions()
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    paths=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
    def selected(p):
        if p=='theory304-closure.json':return False
        if p in ('search-current.json','search-manual.md','global-relation-complex-roadmap.md'):return True
        if any(tag in p for tag in ('theory304','Theory304','t304-')):return True
        m=re.fullmatch(r'work-(\d+)\.md',p)
        return bool(m and 39979<=int(m[1])<=40018)
    pins=[pin(p) for p in sorted(set(paths)) if selected(p) and (ROOT/p).is_file()]
    assert sum(bool(re.fullmatch(r'work-\d+\.md',r['path'])) for r in pins)==40
    assert sum(r['path'].startswith('evidence/Theory304-work-') for r in pins)==40
    for p in ('theory304.md','theory304-successor-seed.md','theory304-obligation-transitions.json'):
        assert any(r['path']==p for r in pins),p
    install('theory304-closure.json',json_data({'schema':'Theory304Closure-v1',
      'baseline_commit':read('theory304-baseline.json')['commit'],
      **read('theory304-phase-pins.json'),'validated_publication_commit':head,
      'work_range':[39979,40018],'evidence_pins':pins,'scope_disposition':read('theory304-obligation-transitions.json')['rows'],
      'mathematics_tests':55,'operator_tests':11,'CLI_checks':10,'Lean_kernels':4,'publication':pub,
      'recurring_lanes':{'blind_halo':'fresh4clients before corpus,15broad gates remain open',
        'corpus':'all8 corrected wave39 sources read-only plus older primary inequality',
        'independent_review':'metric,geometry/native-lattice,native Ore,quotient and search/operational publication',
        'trajectory':'six post-outcome groups,not independent training examples',
        'training':'intentional no-op; independent holdouts/equal-checker learned benefit absent',
        'AC':'no legal-move trigger; no replay'},
      'unchanged_boundaries':['general Hodge unproved','full octic integral NS generation and8-saturation unproved',
        'noisy spectral inverse unproved','no all-A coefficient-section obstruction','no solid/derived receiver cast',
        'no fractional point-set cells','historical source-role coverage279845 unchanged','no new source-record bindings'],
      'authority':'written local mathematics,explicit source premises,exact computations and4 selective formal kernels distinguished',
      'successor':'theory304-successor-seed.md','automatic_promotions':0,
      'closure_commit':'commit containing this file; no self hash'}))
    print('PASS closure',len(pins),'files,40work records')

if __name__=='__main__':close()
