"""Bounded scope dispositions and campaign closure; no self-hash fiction."""
import json,re,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def dispositions():
    rows=[
      ('integral-discriminant','actual form, extension and complete isotropy count','theory305-quadratic-quotient.md','Integral radical-fiber coset minima and geometric saturation remain open.'),
      ('native-cycle-family','actual four-component reduced wall and integral Chow sum','theory305-family.md','Intersection/membership and independent new class claims require further work.'),
      ('noisy-spectral','certified sample-to-pole/residue/geometry producer','theory305-metric.md','Conditional inclusion; correlated native existence and optimal design remain open.'),
      ('native-localization','actual Laurent/univariate enlargement and persistent obstruction','theory305-native.md','Mixed denominators, full A and solid realization remain unproved.'),
      ('Work2-spectral','actual K7 metric/refinement and eliminated-pencil reconstruction','theory305-refinement.md','No reduced constant isospectrality, integral torsion or whole-atlas acceleration.'),
      ('ordered-Massey','native integral cochain, full ambiguity, period comparison and coboundary','theory305-massey.md','No strict complete DGA transfer or arbitrary higher-operation comparison.'),
      ('selective-wave39','good smooth Prym receiver and nodal support reopening','theory305-corpus-agent.md','Nodal all-base goodness, rational descent and octic correspondence remain open.'),
      ('Fujita-moments','same-carrier separator and bounded-complexity estimate','theory305-discrepancy.md','No general special approximation or nonlinear categorical moment theorem.'),
      ('search','four services,36 source contacts,12 post-proof sketches','theory305-search.md','No autonomous construction, ranking gain or new historical binding.'),
      ('fresh-halo','four blind clients then conditioned source/native integration','theory305-conditioned-halo.md','All15 broad obligations remain open; source-scoped prior discharge retained.'),
      ('trajectory','eight curated ancestry-linked groups evaluated','theory305-policy.md','No independent ESS/holdouts or learned benefit; training/RL intentionally disabled.'),
      ('AC','intentional no-op without a legal-move trigger','theory305-ac.md','No new AC connectivity or nonreachability claim.')]
    install('theory305-obligation-transitions.json',json_data({'schema':'Theory305ScopeDisposition-v1',
      'baseline':pin('theory305-baseline.json'),
      'rows':[{'lane':a,'status':b,'evidence':pin(c),'remaining':d} for a,b,c,d in rows],
      'all_required_bounded_work_complete':True,'standing_benchmark_discharge':0,'automatic_promotions':0}))

def close():
    v=read('theory305-validation.json');pub=read('theory305-publication.json')
    # Close only the exact publication and evidence accepted by validation.
    evidence=[v[k] for k in ('publication','mathematics_tests','formal','policy')]
    evidence.extend(v['commands']);evidence.extend(v['independent_reviews'])
    for item in evidence:
        assert item==pin(item['path']),item['path']
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory305-current-config.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory305-search-manual-snapshot.md').read_bytes()
    assert v['automatic_promotions']==0 and v['global_benchmark_discharge']==0
    assert len(v['commands'])==10 and v['mathematics_test_count']==63 and v['operator_test_count']==11
    assert v['atlas_counts']==pub['global_counts'] and v['manual_snapshot_matches'] and v['configuration_snapshot_matches']
    assert len(v['independent_reviews'])==5 and v['blind_inputs_checked_at_baseline']==13
    dispositions()
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    paths=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
    def selected(p):
        if p=='theory305-closure.json':return False
        if p in ('search-current.json','search-manual.md','global-relation-complex-roadmap.md'):return True
        if any(tag in p for tag in ('theory305','Theory305','t305-')):return True
        match=re.fullmatch(r'work-(\d+)\.md',p)
        return bool(match and 40019<=int(match[1])<=40053)
    pins=[pin(p) for p in sorted(set(paths)) if selected(p) and (ROOT/p).is_file()]
    assert sum(bool(re.fullmatch(r'work-\d+\.md',r['path'])) for r in pins)==35
    assert sum(r['path'].startswith('evidence/Theory305-work-') for r in pins)==35
    for p in ('theory305.md','theory305-successor-seed.md','theory305-obligation-transitions.json'):
        assert any(r['path']==p for r in pins),p
    install('theory305-closure.json',json_data({'schema':'Theory305Closure-v1',
      'baseline_commit':read('theory305-baseline.json')['commit'],
      'planning_commit':'d06dbed85fcc9667b8f393b184ca024e501006c0',
      'mathematics_commit':'739840964','validated_publication_commit':head,
      'work_range':[40019,40053],'evidence_pins':pins,
      'scope_disposition':read('theory305-obligation-transitions.json')['rows'],
      'mathematics_tests':63,'operator_tests':11,'CLI_checks':10,'Lean_kernels':4,'publication':pub,
      'recurring_lanes':{'blind_halo':'fresh4client packet before current mirror access',
        'corpus':'three selected wave39 source contracts plus actual Prym reconstruction; mirror read-only',
        'independent_review':'integral/cycles/Massey/moments, native/metric, interfaces, Prym, publication',
        'trajectory':'eight linked post-outcome groups; not independent samples; readiness evaluated',
        'training':'intentional no-op without independent holdouts/equal-checker learned benefit',
        'AC':'no native legal-move trigger; no historical replay',
        'worker_capacity':'initial error resolved on retry; no required lane omitted'},
      'unchanged_boundaries':['general Hodge unproved','full octic integral NS generation and8-saturation unproved',
        'native noisy existence unproved','no all-A section obstruction or solid receiver cast',
        'Prym singular-base goodness and rational/octic comparison unpaid',
        'no fractional point-set cells','historical source-role coverage279845 unchanged','no new source-record bindings'],
      'authority':'written local arguments, independently reconstructed finite form, source premises and four Lean kernels distinguished',
      'successor':'theory305-successor-seed.md','automatic_promotions':0,
      'closure_commit':'commit containing this file; no self hash'}))
    print('PASS Theory305 closure',len(pins),'pinned files,35 works')

if __name__=='__main__':close()
