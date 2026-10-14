"""Validate local arithmetic receipts, exact coverage, and frozen input refs."""
from pathlib import Path
import json,gzip,hashlib,py_compile,datetime
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def read(p):
    p=Path(p);p=p if p.is_absolute()else ROOT/p
    return json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz'else p.read_bytes())
def pin(p):
    p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
    return {'path':str(p.relative_to(ROOT)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
p=read('campaign-code/theory406/continuity-prep/analytic-portfolio-v1.json')
records=read(D/'proposed-records-v1.json')['records'];literal=read(D/'literal-results-v1.json.gz')['rows']
disc=read(D/'discovery-consumer-results-v1.json.gz')['rows'];sources=read(D/'source-action-results-v1.json')['rows']
assert sorted(r['ordinal']for r in records)==sorted(p['test_ordinals'])
assert sorted(r['current_array_index']for r in literal)==sorted(p['owned_literal_binding_row_indices'])
assert sorted([r['discovery_question_index'],r['consumer_test_ordinal']]for r in disc)==sorted(p['discovery_question_index_and_consumer_ordinal'])
assert sorted(r['source_consumer_row_index']for r in sources)==sorted(p['source_consumer_row_indices'])
assert all(not r['whole_binding_closed'] and not r['literal_closed'] and r['new_receiver_local_attempts']for r in literal)
assert all(not r['original_question_closed']for r in disc)
assert all(not r['original_source_predicate_closed']for r in sources)
assert all(not r['full_parent_closed']for r in records)
seen={}
for r in records:
    for f in r['evidence']:
        if f['path']not in seen:seen[f['path']]=pin(f['path'])
        assert seen[f['path']]==f
for f in read(D/'source-pins-v1.json'):
    source=Path(f['path']);source=source if source.is_absolute()else ROOT/source
    assert hashlib.sha256(source.read_bytes()).hexdigest()==f['sha256']
for path in D.glob('*.py'):
    compile(path.read_text(),str(path),'exec')
service=read(D/'service-tests-v1.json')
assert len(service['rows'])==6 and sum(r['status']=='checked-instance'for r in service['rows'])==2
af=read(D/'af-repair-output-v1.json');assert sum(r['profile_identities']for r in af['valid'])==13104
npt=read(D/'npt-rotation-output-v1.json');assert npt['improvements']==6 and len(npt['checks'])==12
period=read(D/'period-detail-output-v1.json');assert len(period['checks'])==8 and all(r['narrower']for r in period['checks'])
op=read(D/'original-period-detail-output-v1.json');assert sum(r['integrals']for r in op['checks'])==32
eff=read(D/'effort-v1.json');assert eff['paper_to_execution_fraction']>=1/3
report={'schema':'Theory406AnalyticValidation-v1','status':'PASS','automatic_promotions':0,
    'coverage':{'tests':len(records),'bindings':len(literal),'discovery_consumers':len(disc),'source_consumers':len(sources)},
    'checks':['exact cardinality and IDs','all literal/source/discovery predicates retained open','all new evidence digests','all mirror source digests','all local Python syntax','six public service cases','actual arithmetic receipt counts','protected paper-to-execution effort'],
    'no_mathematical_authority_from_coverage':True,'new_Lean_proofs':0,'native_ports':0,
    'bounded_failures_preserved':['old embedding expectation failure remains historical','fixed Fejer local diffusion obstruction','ordinary Witt derived H1','original L81 source-PF nonstationarity','native program and physical maps remain pending'],
    'replay_credit':0}
(D/'validation-v1.json').write_text(json.dumps(report,indent=2)+'\n')
files=[pin(f)for f in sorted(D.rglob('*'))if f.is_file() and f.name!='seal-v1.json' and '__pycache__'not in str(f)]
(D/'seal-v1.json').write_text(json.dumps({'schema':'Theory406AnalyticSeal-v1','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'files':files,'automatic_promotions':0,'root_adjudication_required':True,'advisory_only':True},indent=2)+'\n')
print(json.dumps(report['coverage']), 'PASS; local packet sealed')
