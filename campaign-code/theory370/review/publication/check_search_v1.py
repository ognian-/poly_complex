"""Fresh current370 written-library integration, exact retrieval and literal recipes.

Only this advisory directory is written. No Source owner or native constructor
is made by the batch probes; no old Source mathematics is replayed.
"""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import gzip, importlib.util, json, os, re, shlex, subprocess, sys

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
CACHE = {}
CHECKS = []
ERRORS = []
PINS = {}

def canonical(v):
    return json.dumps(v, sort_keys=True, ensure_ascii=False, separators=(',', ':'), allow_nan=False).encode()

def pin(p):
    p = str(p)
    raw = (ROOT/p).read_bytes()
    return dict(path=p, bytes=len(raw), sha256=sha256(raw).hexdigest())

def load(p):
    if p not in CACHE:
        raw = (ROOT/p).read_bytes()
        CACHE[p] = json.loads(gzip.decompress(raw) if p.endswith('.gz') else raw)
    return CACHE[p]

def check(ok, label, **detail):
    CHECKS.append(dict(check=label, status='PASS' if ok else 'FAIL', **detail))
    if not ok:
        ERRORS.append(label)

def visit(v):
    if isinstance(v, dict):
        if {'path', 'bytes', 'sha256'} <= set(v):
            key = (v['path'], v['bytes'], v['sha256'])
            if key not in PINS:
                p = Path(v['path'])
                f = (ROOT/p).resolve()
                ok = not p.is_absolute() and f.is_relative_to(ROOT) and f.is_file()
                ok = ok and pin(v['path']) == {k:v[k] for k in ('path','bytes','sha256')}
                PINS[key] = ok
                if not ok:
                    ERRORS.append('content pin ' + str(v['path']))
        for value in v.values():
            visit(value)
    elif isinstance(v, list):
        for value in v:
            visit(value)

def freeze(name, value, compressed=False):
    raw = canonical(value) + b'\n'
    if compressed:
        raw = gzip.compress(raw, mtime=0)
    path = OUT/name
    if path.exists():
        assert path.read_bytes() == raw, 'append-only review evidence ' + name
    else:
        path.write_bytes(raw)
    return pin(path.relative_to(ROOT))

def ranked(records, question):
    terms = set(re.findall('[a-z0-9]+', question.casefold()))
    result = []
    for row in records:
        exact = question in [row['id'], *row['parents']]
        words = set(re.findall('[a-z0-9]+', canonical(row).decode().casefold()))
        overlap = sorted(terms & words)
        if exact or overlap:
            result.append(dict(id=row['id'], exact_address=exact,
                               score=1000*exact+len(overlap), shared_terms=overlap, record=row))
    return sorted(result, key=lambda r:(-r['score'],r['id']))

def main():
    cfgpath = 'theory370-search-current-v1.json'
    manualpath = 'theory370-search-manual-v1.md'
    cfg = load(cfgpath)
    check((ROOT/'search-current.json').read_bytes() == (ROOT/cfgpath).read_bytes(), 'maintained current exact frozen370 configuration')
    check((ROOT/'search-manual.md').read_bytes() == (ROOT/manualpath).read_bytes(), 'maintained manual exact frozen370 manual')
    visit(cfg)
    previous = load('theory369-search-current-v6.json')
    check(cfg['data']==previous['data'] and cfg['backend']==previous['backend']
          and cfg['runtime_revision']==previous['runtime_revision'], 'Source data backend and native revision unchanged')
    check(cfg['runtime_revision']['native_rules']==427 and cfg['runtime_revision']['native_interfaces']==439
          and cfg['runtime_revision']['new_native_rules']==0 and cfg['runtime_revision']['new_native_interfaces']==0,
          'inherited427 rules439 interfaces no native delta')
    manifest = load(cfg['reviewed_frontier']['manifest']['path'])
    previous_manifest = load(previous['reviewed_frontier']['manifest']['path'])
    check(manifest['libraries'][:-1] == previous_manifest['libraries'], 'cumulative369 exact62 library pin prefix preserved')
    visit(manifest)
    records = []
    for library in manifest['libraries']:
        rows = load(library['records']['path'])['records']
        admission = load(library['admission']['path'])
        visit(rows); visit(admission)
        decisions = {r['id']:r for r in admission['decisions']}
        check(len(rows)==len(decisions)==len(admission['decisions']) and set(decisions)=={r['id'] for r in rows},
              'root admission exact address set '+library['records']['path'])
        check(all(sha256(canonical(r)).hexdigest()==decisions[r['id']]['record_sha256'] for r in rows),
              'independent root admission canonical hashes '+library['records']['path'])
        check(admission['adjudicated_by']=='root' and admission['status']=='ADMITTED-SCOPED-WITH-GUARDS'
              and admission['automatic_promotions']==0, 'root-only guarded admission '+library['records']['path'])
        records.extend(rows)
    prior_records = [r for lib in previous_manifest['libraries'] for r in load(lib['records']['path'])['records']]
    new = load(manifest['libraries'][-1]['records']['path'])['records']
    check(len(prior_records)==62 and records[:62]==prior_records, 'all62 inherited literal records retained')
    check(new==load('campaign-code/theory370/root/selected-records-input-v1.json')['records'], 'published records equal exact root selected input')
    check(len(records)==len({r['id'] for r in records}), 'distinct cumulative admitted addresses')
    check(all(r['automatic_promotions']==0 and r['semantic_executable'] is False and r['native_ports']==0
              and r['native_input_inferred'] is False and r['formal_verification_claimed'] is False
              and r['receiver_scope_binding'] is False and r['full_parent_closed'] is False
              for r in records), 'all cumulative records retain nonnative and broad-parent boundaries')
    check(all(r['guards'] and r['remaining_operand'] and r['original_completion_tests_pending'] for r in records),
          'all cumulative guards operands and original completion tests pending')
    old_controls = load('campaign-code/theory369/review/runtime/hostile-receipt-v4.json')
    detachment = load('campaign-code/theory369/review/runtime/detached-return-receipt-v3.json')
    visit(old_controls['exact_code_snapshots'])
    check(old_controls['status']=='PASS' and old_controls['input_and_detachment_controls']['status']=='PASS'
          and old_controls['input_and_detachment_controls']['query_records_detached']
          and old_controls['input_and_detachment_controls']['info_manifest_and_ids_detached'],
          'corrected reviewed owner permanent poison and detached controls retained')
    check(detachment['status']=='FAIL', 'historical pre-repair detachment failure preserved as failure')
    check(all(pin(r['path'])==r for r in old_controls['exact_code_snapshots']), 'stable code exact control snapshot unchanged')
    retained = [r for r in load('campaign-code/theory369/root/installed-manual-v6/receipt.json')['recipes']
                if r['status']=='RETAINED-UNCHANGED-SOURCE-OBSERVATION']
    check(len(retained)==1, 'one qualified historical combined369 Source observation retained')
    for r in retained:
        visit(r['evidence'])

    # New library/config is the changed dependency justifying this actual probe.
    spec = importlib.util.spec_from_file_location('publication370_reviewed', ROOT/'apoly/reviewed_frontier_search.py')
    service = importlib.util.module_from_spec(spec); spec.loader.exec_module(service)
    owner = service.ReviewedFrontier(cfg)
    exact_results = []
    parent_results = []
    scope = load('campaign-code/theory370/execution-scope-v1.json')
    parents = [q['commitment_id'] for q in scope['questions']]
    check(len(parents)==len(set(parents))==63, 'all63 original parent probe addresses')
    try:
        for record in new:
            q = owner.query(record['id'], 16)
            expected = ranked(records, record['id'])
            check(q['matches']==expected[:16] and q['full_eligible_order']==[r['id'] for r in expected],
                  'actual new exact address full records guards authority and ranking '+record['id'])
            check(q['matches'][0]['id']==record['id'] and q['matches'][0]['exact_address'],
                  'actual exact admitted address first '+record['id'])
            check(q['Source_instances']==q['native_checker_calls']==q['automatic_promotions']==q['atlas_mutations']==0
                  and q['native_input_inferred'] is False and q['receiver_scope_binding'] is False,
                  'actual reviewed-only authority '+record['id'])
            exact_results.append(q)
        for parent in parents:
            q = owner.query(parent,16); expected = ranked(records,parent)
            declared = sorted(r['id'] for r in records if parent in r['parents'])
            check(q['matches']==expected[:16] and q['full_eligible_order']==[r['id'] for r in expected],
                  'actual parent full eligible ranking and detached records '+parent)
            check(set(declared)=={r['id'] for r in expected if r['exact_address']},
                  'exact declared parent references '+parent)
            check(q['Source_instances']==q['native_checker_calls']==q['automatic_promotions']==q['atlas_mutations']==0,
                  'actual parent no promotion/native/Source '+parent)
            parent_results.append(dict(parent=parent, declared_record_ids=declared,
                                       query_result=q, local_result_closes_broad_parent=False))
        fresh = owner.info()
        fresh['ids'].append('invented')
        fresh['manifest']['sha256']='0'*64
        check(owner.info()['ids']==[r['id'] for r in records] and owner.info()['manifest']==cfg['reviewed_frontier']['manifest'],
              'new library info remains detached')
        changed = owner.query(new[0]['id'])
        changed['matches'][0]['record']['guards']=['invented']
        check(owner.query(new[0]['id'])['matches'][0]['record']==new[0], 'new library returned guards remain detached')
    finally:
        owner.close()
    exact_pin = freeze('all-new-exact-address-actual-v1.json.gz', exact_results, True)
    parent_pin = freeze('all63-parent-address-actual-v1.json.gz', parent_results, True)

    commands = [shlex.split(line) for line in (ROOT/manualpath).read_text().splitlines() if line.startswith('./')]
    check(len(commands)==7, 'all7 literal current manual recipes identified')
    recipes=[]
    for i,args in enumerate(commands):
        run = subprocess.run(args,cwd=ROOT,capture_output=True,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),timeout=60)
        stdout_path=OUT/f'literal-recipe-{i}.stdout.json'
        stderr_path=OUT/f'literal-recipe-{i}.stderr.txt'
        for path,raw in [(stdout_path,run.stdout),(stderr_path,run.stderr)]:
            if path.exists():assert path.read_bytes()==raw,'append-only command stdout'
            else:path.write_bytes(raw)
        output=json.loads(run.stdout) if run.returncode==0 else {}
        arm=output.get('result',{}).get('reviewed_frontier',{})
        okay=run.returncode==0 and output['automatic_promotions']==0 and output['atlas_mutated'] is False
        okay=okay and arm.get('records',arm.get('library_records'))==len(records)
        if args[2]=='query':
            expected=ranked(records,args[3]);cap=int(args[args.index('--limit')+1])
            okay=okay and arm['matches']==expected[:cap] and arm['full_eligible_order']==[r['id'] for r in expected]
            okay=okay and arm['Source_instances']==arm['native_checker_calls']==arm['automatic_promotions']==0
        check(okay, 'actual literal manual recipe '+str(i), args=args, returncode=run.returncode)
        recipes.append(dict(args=args, returncode=run.returncode, stdout=pin(stdout_path.relative_to(ROOT)),
                            stderr=pin(stderr_path.relative_to(ROOT)), status='PASS' if okay else 'FAIL'))
    report=dict(schema='Theory370IndependentCurrentSearchIntegration-v1',
        status='BOUNDED-PASS' if not ERRORS else 'FAIL',
        counts=dict(inherited_records=62,new_records=len(new),cumulative_records=len(records),
                    kinds=dict(Counter(r['record_kind'] for r in records)),actual_new_queries=len(exact_results),
                    actual_parent_queries=len(parent_results),literal_recipes=len(recipes),content_pins=len(PINS),checks=len(CHECKS)),
        checks=CHECKS,errors=ERRORS,actual_new_addresses=exact_pin,actual_parent_addresses=parent_pin,
        actual_literal_manual_recipes=recipes,current_config=pin(cfgpath),current_manual=pin(manualpath),
        cumulative_library=cfg['reviewed_frontier']['manifest'],
        retained_owner_controls=pin('campaign-code/theory369/review/runtime/hostile-receipt-v4.json'),
        retained_detachment_controls=pin('campaign-code/theory369/review/runtime/detached-return-receipt-v3.json'),
        retained_qualified_combined_Source_observation=retained,changed_dependency='new root-admitted written library and current config',
        heavy_Source_replayed=False,native_checker_calls=0,Source_instances_by_batch_and_reviewed_queries=0,
        automatic_promotions=0,atlas_mutations=0,
        authority='Independent retrieval/pin/guard/ranking checks only; root mathematical decisions are separate.')
    ref=freeze('search-integration-receipt-v1.json',report)
    print(json.dumps(dict(status=report['status'],counts=report['counts'],errors=ERRORS,receipt=ref),indent=2))

if __name__=='__main__':
    main()
