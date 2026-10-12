from pathlib import Path
import json,gzip,hashlib,ast
D=Path(__file__).resolve().parent
def read(p):return json.load(gzip.open(p,'rt')if str(p).endswith('.gz')else open(p))
assignment=read(Path('campaign-code/theory387/continuity-prep/assignment-integral-history-v1.json'))
apps=read(D/'exact-binding-applications-v1.json.gz');bindings=apps['bindings'];actual={(r['commitment_id'],r['facet_id'])for r in bindings};wanted={(r['commitment_id'],r['facet_id'])for r in assignment['original_binding_assignments']};assert actual==wanted and len(actual)==750
tests=read(D/'exact19-test-applications-v1.json')['tests'];assert {t['ordinal']for t in tests}==set(assignment['test_ordinals_one_based'])and len(tests)==19
sources=read(D/'exact22-source-applications-v1.json')['actions'];assert {a['ordinal']for a in sources}==set(assignment['owned_global_source_action_ordinals'])and len(sources)==22
checked=set()
def verify(pin):
 k=(pin['path'],pin['sha256'])
 if k in checked:return
 p=Path(pin['path']);raw=p.read_bytes();assert len(raw)==pin['bytes'] and hashlib.sha256(raw).hexdigest()==pin['sha256'],pin['path'];checked.add(k)
for b in bindings:
 assert not b['broad_parent_closed']and b['automatic_promotions']==0 and b['new_attempt']['shared_with_same_family']
 for p in b['new_attempt']['evidence']:verify(p)
for t in tests:
 for p in t['evidence']:verify(p)
for s in sources:
 for p in s['evidence']:verify(p)
packet=read(D/'advisory-packet-v1.json')
for p in packet['artifacts']+packet['research_code']:verify(p)
for p in D.glob('*.py'):ast.parse(p.read_text(),filename=str(p))
ranks=read(D/'work2-phase-ranks-v1.json.gz')['points'];assert [r['cochain_exact_affine_rank']for r in ranks]==[19,37,30];assert [r['all85_period_affine_rank']for r in ranks]==[4,5,4]
wall=read(D/'work2-segment-certificate-v1.json.gz');assert all(h['all_interval_comparisons_exact']for h in wall['halves'])
out=dict(schema='Theory387IntegralPacketCheck-v1',status='PASS',literal_bindings=len(actual),unique_facets=len({x[1]for x in actual}),parents=len({x[0]for x in actual}),tests=len(tests),source_actions=len(sources),verified_distinct_pins=len(checked),python_sources_syntax_checked=len(list(D.glob('*.py'))),arithmetic_validation='Each family script already completed its exact assertions; this check verifies coverage, complete artifact integrity and phase-rank/fullinterval receipts. It does not promote semantics or re-run every expensive calculation.',shared_families_are_not_independent_trials=True,automatic_promotions=0)
(D/'packet-check-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
