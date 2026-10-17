"""Independent read-only structural/authority audit; outputs only in this lane."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import ast, gzip, json, subprocess, sys

ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent
BASE = ROOT / 'campaign-code/theory430'
ENG = BASE / 'publication-engineering'
checks = []
pins = {}
cache = {}

def check(name, condition, detail=None):
    checks.append(dict(name=name, passed=bool(condition), detail=detail))

def pin(path):
    p = Path(path)
    if not p.is_absolute(): p = ROOT / p
    b = p.read_bytes()
    row = dict(path=str(p.relative_to(ROOT)), bytes=len(b), sha256=sha256(b).hexdigest())
    pins[row['path']] = row
    return row

def read(path):
    p = Path(path)
    if not p.is_absolute(): p = ROOT / p
    if p not in cache:
        pin(p)
        b=p.read_bytes()
        cache[p] = json.loads(gzip.decompress(b) if p.suffix == '.gz' else b)
    return cache[p]

def checked(p):
    check('exact-pin:' + p['path'], pin(p['path']) == p)
    return read(p['path'])

def resolve(ref):
    j = checked(ref['manifest'])
    for k in ref['json_pointer'].split('/')[1:]:
        k=k.replace('~1','/').replace('~0','~')
        j=j[int(k)] if isinstance(j,list) else j[k]
    return j

def pair(r): return r['commitment_id'], r['facet_id']

seal=read(ENG/'helper-seal-v1.json')
for p in seal['files']:
    check('helper-seal:' + p['path'], pin(p['path']) == p)
for p in ENG.glob('*.py'):
    ast.parse(p.read_text()); check('syntax:' + p.name, True)

scope=read(BASE/'opening-engineering/scope-v1.json')
old=scope['complete_current_inputs']
report=read(ENG/'assembled-v1/assembly-report.json')
out=report['outputs']
check('rehearsal-not-authority', report['status']=='BLOCKED-MISSING-ROOT-ADMISSIONS' and report['structural_coverage_only'] and report['substantive_root_receiver_review_required'])

oldb=checked(old['complete_binding_handoff'])['rows']
cov=checked(out['complete-receiver-coverage'])['rows']
check('exact-2272-binding-key-order', len(cov)==2272 and list(map(pair,cov))==list(map(pair,oldb)))
check('63-distinct-pending-parents', len({r['commitment_id'] for r in cov})==63)
check('no-binding-or-parent-closure', all(r['facet_closed'] is False and r['full_parent_closed'] is False and r['successor_pending'] is True and r['independent_execution_credit']==0 for r in cov))
check('exact-original-questions-completions', all(a['exact_original_question']==b['exact_original_question'] and a['exact_original_completion']==b['exact_original_completion'] for a,b in zip(cov,oldb)))
check('all-active-contexts-covered', sum(len(r['all_context_indices']) for r in cov)==5067)
check('actual-literal-owner-and-pass-present', all(r['actual_primary_receiver_pass'] in r['all_current_receiver_views'] for r in cov))
variants=checked(out['literal-variant-adjudications'])['rows']
check('601-variant-rows',len(variants)==601)
tests=checked(out['current-test-handoff'])['tests']
check('89-ordered-tests', [r['ordinal'] for r in tests]==list(range(1,90)))
check('all-test-current-producers-and-residuals', all(r['current_qualified_producers'] and r['remaining_operand'] and r['next_exact_test'] and r['whole_parent_closed'] is False for r in tests))
roles=Counter(r['role'] for r in tests)
check('complete-test-role-partition', roles==Counter(root=6,analytic=25,geometry=26,**{'integral-history':32}))
oldsrc=checked(old['source_consumer_probes'])['rows']
src=checked(out['source-consumer-probes'])['rows']
skey=lambda r:(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])
check('1910-inherited-source-consumers', len(src)==1910 and set(map(skey,src))==set(map(skey,oldsrc)))
check('54-discussion-consumers',len(checked(out['discussion-consumer-results'])['rows'])==54)
qs=checked(out['complete-discovery-handoff'])['questions']
oldqs=checked(old['new_discovery_handoff'])['questions']
check('1436-discoveries-retained-plus-one-supplement',len(qs)==1437 and {r['id'] for r in oldqs}<={r['id'] for r in qs})
check('8582-discovery-consumers',sum(len(q['tests']) for q in qs)==8582)
oldstates={q['id']:(q.get('question_closed',False),q['tests']) for q in oldqs}
check('all-inherited-discovery-states-and-consumers-retained',all((q['question_closed'],q['tests'])==oldstates[q['id']] for q in qs if q['id'] in oldstates))
closed=[q for q in qs if q['question_closed']]
check('two-old-local-completions-five-consumers',len(closed)==2 and sum(len(q['tests']) for q in closed)==5 and all(q['full_parent_closed'] is False for q in closed))
su=[q for q in qs if q['id']=='t430-original-doubled-carrier-CM15-direction']
check('CM15-seven-consumers-pending',len(su)==1 and su[0]['tests']==[17,38,60,68,83,88,89] and su[0]['question_closed'] is False)
dr=checked(out['inherited-discovery-consumer-results'])['rows']
supp=[r for r in dr if r['discovery_id']=='t430-original-doubled-carrier-CM15-direction']
check('seven-actual-CM15-consumer-rows',sorted(r['consumer_test_ordinal'] for r in supp)==[17,38,60,68,83,88,89])
for r in supp:
    passes=r.get('all_actual_current_consumer_passes',[])
    check('supplement-actual-pass:'+str(r['consumer_test_ordinal']),bool(passes))
    for p in passes: resolve(p['actual_pass'])
analytic=read(BASE/'analytic/cross-paper-surprise-v1.json')
check('analytic-fourth-role-read',analytic['accepted_parent']=='campaign-code/theory430/root/accepted-prospective-extension-v1.json' and 'CM15' in analytic['actual_receiver_comparison'] and analytic['source_theorem_applied'] is False)

contracts=read(ENG/'service-inputs-v1/candidate-service-contracts.json')['services']
spec=read(ENG/'service-inputs-v1/service-specifications.json')['services']
check('18-exact-distinct-services',len(contracts)==len(spec)==18 and {r['id'] for r in contracts}==set(spec))
check('no-native-or-automatic-service-authority',all(r['native_source_port'] is False and r['native_composable'] is False and r['automatic_promotions']==0 and r['root_adjudicated'] is False for r in contracts))
for r in contracts:
    for p in [r['implementation'],*r['dependencies'],*r['evidence']]:
        check('service-pin:'+r['id']+':'+p['path'],pin(p['path'])==p)
    sr=spec[r['id']]
    check('exact-success-schema-and-status:'+r['id'],sr['success_status'] in ['PASS','constructed'] and bool(sr['child_output_schema']))
    if sr['environment']=='sage':
        check('both-Sage-launchers:'+r['id'], {'campaign-code/theory361/run-python.sh','campaign-code/theory358/run-python.sh'} <= {p['path'] for p in sr['dependencies']})
oldcfg=checked(scope['current_search_configuration'])
ctx=oldcfg['checked_source_services']
check('429-context-dispatcher-present',ctx['entrypoint']=='apoly/checked_source_service_context_429.py' and ctx['admitted_context_in_execute'] is True)
for p in [ctx['dispatcher'],*ctx['context_frontend_dependencies']]: check('context-dispatcher-pin:'+p['path'],pin(p['path'])==p)
publisher=(ENG/'publish_admitted_v1.py').read_text()
check('publisher-preserves-context-object',"cfg['checked_source_services']=copy.deepcopy(baseline['checked_source_services'])" in publisher)
check('publisher-native-baseline-equality-gate',"cfg['data']==baseline['data']and cfg['runtime_revision']==baseline['runtime_revision']and cfg['entrypoint']==baseline['entrypoint']" in publisher)
aliases=read(ENG/'source-inputs-v1/source-identity-adjudication.json')['aliases']
prior=read(ROOT/'campaign-code/theory429/publication-engineering/source-inputs-v1/source-identity-adjudication.json')['aliases']
check('all-inherited-source-aliases-preserved',all(aliases.get(k)==v for k,v in prior.items()))
applications=read(ENG/'source-inputs-v1/source-application-updates.json')['rows']
check('26-source-applications-unadmitted-zero-credit',len(applications)==26 and all(r['new_execution'] is None and r['per_consumer_execution_credit']==0 and r['new_paper_body_credit_from_this_transport']==0 for r in applications))

trajectory=read(BASE/'trajectory/evaluation-v1.json')
check('trajectory-one-family-no-trained-gain',trajectory['effective_mathematical_families']==1 and trajectory['effective_training_samples']==0 and trajectory['ranking_gain_claimed'] is False and trajectory['training_readiness'] is False)
good=[r for r in trajectory['rows'] if r['expected_accept']]
check('equal-checker-budget-four-positives',len(good)==4 and all(r['proposal_checker_calls']==r['symbolic_checker_calls']==2 and r['symbolic_baseline_equal'] is True for r in good))
part=next(r for r in trajectory['rows'] if r['name']=='useful-first-stage-nonprimitive')
po=checked(part['output'])
check('partial-separate-from-refusal',bool(part['useful_partial_construction']) and po['status']=='REFUSED' and 'useful_partial_construction' not in po)
check('temporal-and-lineage-holdout-honesty','not a held-out learned test' in trajectory['leakage_audit'] and 'no positive whole-lineage transfer' in trajectory['whole_lineage_holdout'])
effort=read(ENG/'effort-v1.json')
check('engineering-zero-protected-estimate',effort['protected_paper_to_execution_units']==0 and 'not wall-clock telemetry' in effort['measurement'])
files=[p for p in BASE.rglob('*') if p.is_file() and '__pycache__' not in p.parts]
check('430-all-files-below-decimal100MB',all(p.stat().st_size<100_000_000 for p in files), dict(files=len(files),largest=max((p.stat().st_size,str(p.relative_to(ROOT))) for p in files)))
result=dict(schema='Theory430IndependentPublicationStructuralReview-v1',status='PASS-STRUCTURAL-ONLY' if all(r['passed'] for r in checks) else 'FAIL',checks=len(checks),rows=checks,inputs=list(pins.values()),boundaries=['No mathematical promotion. No canonical installation or mutation.','Final admitted records, source identities, question lifecycle, actual current dispatcher/manual and closure still require a second review.','Strict structural continuity is not a proof that all mathematical receiver passes are substantive.'],automatic_promotions=0)
(OWN/'structural-review-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(dict(status=result['status'],checks=result['checks'],failures=[r for r in checks if not r['passed']],inputs=len(pins))))
