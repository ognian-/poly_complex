"""Single successor-goal recovery, extra source guards and semantic closure.

Serializes root decisions; does not prove, promote, train, or replay mathematics.
Unlike the historical five-campaign helper, this records one successor to354.
"""
from pathlib import Path
from hashlib import sha256
import argparse
import json
import subprocess

R = Path(__file__).resolve().parents[2]
T = 'theory355'

def read(p):
    return json.loads((R / p).read_text())

def pin(p):
    return {'path': p, 'sha256': sha256((R / p).read_bytes()).hexdigest()}

def check(row):
    assert pin(row['path'])['sha256'] == row['sha256'], row['path']

def write(p, v):
    assert not (R / p).exists(), 'refuse frozen record rewrite: ' + p
    (R / p).write_text(json.dumps(v, sort_keys=True, indent=2) + '\n')

def git(*args):
    return subprocess.check_output(['git', *args], cwd=R, text=True).strip()

def roadmap():
    old = subprocess.check_output(['git', 'show', read(T+'-baseline.json')['commit'] +
                                   ':global-relation-complex-roadmap.md'], cwd=R)
    p = R / 'global-relation-complex-roadmap.md'
    assert p.read_bytes() == old, 'roadmap must retain exact baseline prefix'
    p.write_bytes(old + b'\n' + '''
## Theory355: relative cycles, retained resolutions and complete finite entropy

The named family x0x1+x2^2-s*x3^2 has actual split Segre maps, flat ruling
closures, integral monodromy and sphere periods. The invariant/anti-invariant
sum has index2 although both rank-one sublattices are primitive. On the cone,
CH1=Cl=Z ell and image(Pic)=2Z ell; the central hyperplane has multiplicity2.
The shrinking sphere is Lagrangian for the specified descended smooth-fiber
Kahler form. A local kernel-line small resolution has central O_P1(-2), cycles
F,E+F,E+2F; deck does not lift to that retained choice, by two actual paths.
Neither a global semistable model nor an integral singular-chain thimble follows.

For the actual M81 Gamma clock the literal translation expectation gives
D(rho||E rho), support-correct production and c*=81q4 with certified rational
lower bound45619/1179648. D(T_u rho||E rho)<=exp(-c*u)D(rho||E rho), EP>=c*D,
and the sharp capacity is log81. The written proof extends to every finite
M81 tensor M_n with the same constants, including an exact entangled n2 witness;
native allocation remains M81. Uniform Doeblin subtraction is maximal in that
class, without an optimal entropy-constant or infinite/diffuse claim.

Fresh blind4client15gate sentinels, exact selected source/standard-premise
reading, independent math/runtime reconstruction, conditioned halo and typed
trajectory evaluation ran. All15standing hard gates remain open; no automatic
promotion, training, formal kernel proof or held-out advantage is claimed.
Current searchable entries, recipes and snapshots are in the Theory355 closure.

The strongest successor is a global choice-resolved relative model with actual
cycle/thimble/correspondence representatives, preserving deck and coefficient
guards; pair it with optimal relative/complete entropy tests and a literal
ancillary/tensorization interface. Diffuse domains and categorical/Floer descent
remain separate obligations. See next-campaign-after-theory355.md.
'''.encode())
    print('Append-only Theory355 roadmap recorded')

def extra_validation():
    assert read(T+'-validation.json')['status'] == 'PASS'
    source = read(T+'-source-packet.json')
    official = source['official_standard_premises']
    assert len(source['sources']) == 5 and len(official) == 5
    for row in source['sources'] + official:
        for key in ('source', 'metadata', 'archive'):
            if row.get(key): check(row[key])
    supplement = read(T+'-standard-premise-supplement.json')
    check(supplement['source'])
    assert supplement['automatic_promotions'] == 0
    assert (R/(T+'-entropy.json')).read_bytes() == (R/(T+'-entropy-evidence.json')).read_bytes()
    alias = read(T+'-entropy-evidence-alias.json')
    assert alias['byte_equal'] is True and alias['additional_execution'] is False
    math = read(T+'-mathematical-tests.json')
    assert math['status'] == 'PASS' and math['tests'] == 27
    assert read('campaign-code/theory355/geometry-validation.json')['tests'] == 12
    assert read(T+'-entropy-validation.json')['test_count'] == 15
    runtime = read(T+'-runtime-result-guard.json')
    assert runtime['status'].startswith('PASS') and runtime['automatic_promotions'] == 0
    for q in [T+'-independent-review.json', T+'-runtime-review.json',
              T+'-recurrent-lanes-root-binding.json']:
        assert read(q)['automatic_promotions'] == 0
    baseline = read(T+'-baseline.json')['commit']
    changed = set(git('diff', '--name-only', baseline).splitlines())
    changed.update(git('ls-files', '--others', '--exclude-standard').splitlines())
    sizes = sorted((p, (R/p).stat().st_size) for p in changed if p and (R/p).is_file())
    assert sizes and all(s < 100_000_000 for _, s in sizes)
    write(T+'-supplemental-validation.json', {
        'schema':'Theory355SupplementalValidation-v1', 'status':'PASS',
        'automatic_promotions':0, 'paper_sources':5, 'official_standard_premises':5,
        'additional_upstream_setup':pin(T+'-standard-premise-supplement.json'),
        'exact_entropy_alias_no_extra_execution':True, 'current_tests':27,
        'earlier_14_test_receipt':'retained advisory; no current-test or sample multiplication',
        'receiver_result_flag_hostile_audit':pin(T+'-runtime-result-guard.json'),
        'all_campaign_files_under_100MB':True, 'files_checked':len(sizes),
        'largest_campaign_file':max(sizes,key=lambda x:x[1]),
        'complete_finite_amplification':'written theorem for every finite n',
        'native_ancilla_allocation':False, 'infinite_or_diffuse_entropy':False,
        'producer':pin(str(Path(__file__).relative_to(R)))})
    print('PASS successor source/alias/count/flag/whole-campaign size audit')

def checkpoint(math_commit, runtime_commit, message):
    for q in [T+'-validation.json', T+'-supplemental-validation.json']:
        assert read(q)['status'] == 'PASS'
    for h in (math_commit, runtime_commit):
        subprocess.check_call(['git','merge-base','--is-ancestor',h,'HEAD'],cwd=R)
    spec = read(T+'-publication-spec.json')
    write(T+'-checkpoint.json', {
        'schema':'Theory355SingleSuccessorCheckpoint-v1', 'automatic_promotions':0,
        'campaigns_requested':1, 'successor_of':354,
        'status':'scoped successor complete after independent and final validation',
        'baseline_commit':read(T+'-baseline.json')['commit'],
        'phase_commits':[{'phase':'mathematics','commit':math_commit},
                        {'phase':'atlas/runtime/search','commit':runtime_commit}],
        'closure_commit':{'expected_message':message,
            'resolution':['git','log','--diff-filter=A','--format=%H','-1','--',T+'-checkpoint.json'],
            'reason':'self-addressed checkpoint; resolve and inspect actual closure before goal completion'},
        'validation':pin(T+'-validation.json'),
        'supplemental_validation':pin(T+'-supplemental-validation.json'),
        'synthesis':pin(T+'-closure.md'), 'current_search':pin(T+'-search-current.json'),
        'current_manual':pin(T+'-search-manual.md'),
        'successor':pin('next-campaign-after-'+T+'.md'),
        'work_addresses':{'first':spec['first_work'],'last':spec['first_work']+len(spec['works'])-1},
        'standing_clients':4,'standing_open_gates':15,'training_enabled':False})
    print('Single-successor checkpoint prepared; actual commit and clean tree still required')

def final_check():
    cp=read(T+'-checkpoint.json')
    closure=git('log','--diff-filter=A','--format=%H','-1','--',T+'-checkpoint.json')
    assert git('log','-1','--format=%s',closure) == cp['closure_commit']['expected_message']
    assert not git('status','--porcelain=v1','--untracked-files=all'), 'dirty final tree'
    for q in ('validation','supplemental_validation','synthesis','current_search','current_manual','successor'):
        check(cp[q])
    for row in cp['phase_commits']:
        subprocess.check_call(['git','merge-base','--is-ancestor',row['commit'],closure],cwd=R)
    manifest=read(T+'-runtime-dependencies.json')
    for row in manifest['pins']: check(row)
    assert read('search-current.json') == read(T+'-search-current.json')
    assert (R/'search-manual.md').read_bytes() == (R/(T+'-search-manual.md')).read_bytes()
    print('PASS committed single successor, all runtime pins, current search and clean tree:', closure)

if __name__ == '__main__':
    p=argparse.ArgumentParser();p.add_argument('operation',choices=['roadmap','extra-validation','checkpoint','final-check']);p.add_argument('args',nargs='*');a=p.parse_args()
    if a.operation=='roadmap': roadmap()
    elif a.operation=='extra-validation': extra_validation()
    elif a.operation=='checkpoint': checkpoint(*a.args)
    else: final_check()
