"""Independent identity audit: no imports from producer/assembly code."""
import gzip, hashlib, json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BASE = ROOT / 'campaign-code/theory418'
OUT = Path(__file__).resolve().parent
read_cache = {}

def load(path):
    p = Path(path)
    if not p.is_absolute(): p = ROOT / p
    p = p.resolve()
    if str(p) not in read_cache:
        b = p.read_bytes()
        read_cache[str(p)] = json.loads(gzip.decompress(b) if p.suffix == '.gz' else b)
    return read_cache[str(p)]

def pin(path):
    p = Path(path)
    if not p.is_absolute(): p = ROOT / p
    b = p.read_bytes()
    return {'path': str(p.resolve().relative_to(ROOT)), 'bytes': len(b), 'sha256': hashlib.sha256(b).hexdigest()}

def rows(path): return load(BASE / path)['rows']

portfolio = load(BASE / 'root/execution-test-portfolio-v1.json')['tests']
inventory = load(BASE / 'root/opening/inventory-v1.json')
opening_refs = inventory['complete_inputs']
binding = load(opening_refs['complete_binding_handoff']['path'])['rows']
routing = load(opening_refs['complete_receiver_routing']['path'])['rows']
contexts = load(opening_refs['complete_context_inventory']['path'])

expected_disc = {(x['discovery_id'], t['ordinal']) for t in portfolio for x in t['inherited_discovery_consumer_followups']}
expected_disc |= {(x['id'], t['ordinal']) for t in portfolio for x in t['additional_discovery_questions']}
expected_source = {(str(x['source_id']), t['ordinal']) for t in portfolio for x in t['source_specific_consumer_followups']}
expected_discussion = {(x['persistent_question_id'], n) for x in load(BASE/'root/discussion-supplement-v1.json')['commitments'] for n in x['consumer_test_ordinals']}

sources = {
 'runtime': 'runtime/source-consumer-passes-v1.json',
 'analytic': 'analytic/source-action-results-v1.json',
 'geometry': 'geometry/source-consumer-passes-v1.json',
 'integral': 'integral/source-consumer-passes-v1.json',
 'root-marking': 'root/marking/source-consumer-probes-v1.json',
 'root-octic': 'root/octic/source-consumer-probes-v1.json',
}
discoveries = {
 'runtime': 'runtime/discovery-consumer-passes-v1.json',
 'analytic': 'analytic/discovery-consumer-results-v1.json.gz',
 'geometry': 'geometry/discovery-consumer-passes-v1.json',
 'integral': 'integral/discovery-consumer-probes-v1.json.gz',
 'root-marking': 'root/marking/discovery-consumer-probes-v1.json',
 'root-octic': 'root/octic/discovery-consumer-probes-v1.json',
}
discussions = {
 'runtime': 'runtime/discussion-consumer-passes-v1.json',
 'analytic': 'analytic/discussion-consumer-results-v1.json',
 'geometry': 'geometry/discussion-consumer-passes-v1.json',
 'root-marking': 'root/marking/discussion-consumer-results-v1.json',
 'root-octic': 'root/octic/discussion-consumer-results-v1.json',
}
literal_paths = {
 'runtime': 'runtime/runtime-literal-coverage-v1.json',
 'analytic': 'analytic/literal-results-v1.json.gz',
 'geometry': 'geometry/complete-literal-passes-v1.json',
 'integral': 'integral/literal-facet-handoff-v1.json.gz',
 'root-marking': 'root/marking/consumer-handoff-v1.json',
 'root-octic': 'root/octic/consumer-handoff-v1.json',
}
record_paths = {role: role+'/proposed-records-v1.json' for role in ('analytic','geometry','integral')}
record_paths.update({'root-marking':'root/marking/proposed-records-v1.json','root-octic':'root/octic/proposed-records-v1.json'})
record_paths['runtime']='runtime/proposed-records-v1.json'

def collect(paths, key):
    indexed=defaultdict(list); counts={}; missing=[]
    for role,p in paths.items():
        if not (BASE/p).exists(): missing.append(p); continue
        rr=rows(p); counts[role]=len(rr)
        for i,r in enumerate(rr): indexed[key(r)].append({'path':p,'row':i,'role':role})
    return indexed, counts, missing

def diff(expected, actual):
    return {'expected':len(expected),'actual_unique':len(actual),'missing':sorted(expected-set(actual),key=str),'unexpected':sorted(set(actual)-expected,key=str)}

disc,disc_counts,_=collect(discoveries,lambda r:(r['discovery_id'],r['consumer_test_ordinal']))
source,source_counts,_=collect(sources,lambda r:(str(r['source_id']),r['consumer_test_ordinal']))
discussion,discussion_counts,_=collect(discussions,lambda r:(r['persistent_question_id'],r['consumer_test_ordinal']))

literal=defaultdict(list); literal_counts={}; literal_missing=[]; malformed=[]
for role,p in literal_paths.items():
    if not (BASE/p).exists():literal_missing.append(p);continue
    x=load(BASE/p)
    rr=x.get('rows',x.get('literal_bindings',x.get('owned_literal_bindings',[])+x.get('watched_producer_passes',[])))
    if not rr: malformed.append({'path':p,'keys':list(x)})
    literal_counts[role]=len(rr)
    for i,r in enumerate(rr):
        idx=r.get('current_array_index')
        if idx is None: malformed.append({'path':p,'row':i,'keys':list(r)});continue
        literal[idx].append({'path':p,'row':i,'role':role})

records=[]
for role,p in record_paths.items():
    records.extend(load(BASE/p)['records'])
record_counts=Counter(r['ordinal'] for r in records)

life_counts=Counter()
binding_ctx=set(); pending_ctx=set(); completed_ctx=set(); row_lifecycle={}
for i,r in enumerate(binding):
    life=r.get('operative_lifecycle',r.get('status'))
    row_lifecycle[i]=life;life_counts[str(life)]+=1
    cc=r.get('all_context_indices',[])
    binding_ctx.update(cc)
    if r.get('inherited_literal_completed') or life in ('completed-input','completed','input-only'):
        completed_ctx.update(cc)
    else:pending_ctx.update(cc)

operative=load(opening_refs['operative_binding_view']['path'])
completed_pairs={tuple(p) for p in operative['completed_local_pairs']}
pending_pairs={tuple(p) for p in operative['operative_pairs']}
context_rows=contexts['contexts']
completed_ctx={i for i,r in enumerate(context_rows) if (r['commitment_id'],r['facet_id']) in completed_pairs}
context_pending={i for i,r in enumerate(context_rows) if (r['commitment_id'],r['facet_id']) in pending_pairs}
assert completed_ctx.isdisjoint(context_pending)
assert completed_ctx|context_pending==set(range(5353))
assert context_pending==binding_ctx
assert {(r['commitment_id'],r['facet_id']) for r in binding}==pending_pairs

out={
 'schema':'Theory418IndependentIdentityCoverage-v1',
 'advisory_only':True,'automatic_promotions':0,
 'opening_input_pins': [pin(BASE/'root/execution-test-portfolio-v1.json'),pin(BASE/'root/opening/inventory-v1.json')],
 'tests': {'expected':89,'available':len(record_counts),'missing':sorted(set(range(1,90))-set(record_counts)),'duplicated_primary':{str(k):v for k,v in record_counts.items() if v!=1}},
 'discovery':{**diff(expected_disc,disc),'identities':len({x[0] for x in expected_disc}),'lane_rows':disc_counts,'duplicate_receiver_comparisons':sum(len(v)-1 for v in disc.values())},
 'source':{**diff(expected_source,source),'identities':len({x[0] for x in expected_source}),'lane_rows':source_counts,'duplicate_receiver_comparisons':sum(len(v)-1 for v in source.values())},
 'discussion':{**diff(expected_discussion,discussion),'lane_rows':discussion_counts},
 'literal':{'opening_rows':len(binding),'routing_rows':len(routing),'lane_rows':literal_counts,'missing_artifacts':literal_missing,'malformed_rows':malformed,'covered_unique':len(literal),'missing_indices':sorted(set(range(len(binding)))-set(literal)),'unexpected_indices':sorted(set(literal)-set(range(len(binding)))),'binding_context_union':len(binding_ctx),'pending_context_union':len(context_pending),'completed_context_union':len(completed_ctx),'full_context_union':len(context_rows),'completed_input_pairs':len(completed_pairs),'pending_facets':len({p[1] for p in pending_pairs}),'pending_parents':len({p[0] for p in pending_pairs})},
 'expected_counts': inventory['counts'],
 'limits':['Identity conservation is not by itself a substantive mathematical pass. Runtime87, root adjudication and complete unopened419 successor must be audited separately.','Current lane duplicate comparisons count once and do not add execution effort.']
}
(OUT/'identity-coverage-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k in ('tests','discovery','source','discussion','literal')},indent=2))
