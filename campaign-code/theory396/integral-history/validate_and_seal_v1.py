"""Validate the advisory handoff; no claim is promoted by this checker."""
from pathlib import Path
import ast, gzip, hashlib, json
D=Path(__file__).parent
def read(p):
    return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
def pin(p):
    p=Path(p); b=p.read_bytes()
    return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,x):
    (D/n).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
A=read('campaign-code/theory396/root/assignment-integral-history-v1.json')
T=read(D/'per-test-results-v1.json')['tests']
P=read(D/'facet-producer-guard-passes-v1.json')['profiles']
B=read(D/'complete-binding-handoff-v1.json.gz')['rows']
S=read(D/'literal-source-coverage-v1.json')['source_actions']
U=read(D/'supplemental-source-coverage-v1.json')['sources']
N=read(D/'successor-proposals-v1.json')['tests']
E=read(D/'effort-accounting-v1.json')
assert len(T)==24 and {x['ordinal']for x in T}=={x['ordinal']for x in A['tests']}
assert len(P)==259 and len(B)==750
assert sorted((x['commitment_id'],x['facet_id'])for x in B)==sorted(map(tuple,A['binding_pairs']))
assert {x['facet_id']for x in B}=={x['facet_id']for x in P}
assert len(S)==22 and {x['source_action_ordinal']for x in S}==set(A['literal_source_action_ordinals'])
assert len(U)==3 and {x['id']for x in U}==set(A['supplemental_source_ids'])
assert len(N)==24 and {x['predecessor']for x in N}=={x['id']for x in T}
for r in T:
    assert not r['original_parent_closed'] and not r['root_adopted']
    assert r['statement'] and r['remaining_operand'] and r['next_exact_test'] and r['evidence']
for r in B:
    assert not r['original_predicate_satisfied'] and not r['original_parent_closed']
    index=int(r['current_changed_facet_pass']['json_pointer'].rsplit('/',1)[1])
    assert P[index]['facet_id']==r['facet_id']
    assert r['literal_completion_test'] and r['original_parent_completion_test']
    assert r['evidence'] and r['receiver_specific_guards'] and r['next_exact_test']
assert E['substantive_work_units']==sum(r['substantive_units']for r in E['rows'])
assert E['paper_to_execution_units']==sum(r['paper_execution_units']for r in E['rows'])
assert 4*E['paper_to_execution_units']>=E['substantive_work_units']
assert E['cross_lane_execution_credit']==0
cache={}; checked=set(); failures=[]
def visit(x):
    if isinstance(x,dict):
        if 'automatic_promotions' in x: assert x['automatic_promotions']==0
        if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str) and len(x['sha256'])==64:
            key=(x['path'],x['sha256'])
            if key not in checked:
                p=Path(x['path'])
                if not p.is_file(): failures.append(dict(path=str(p),reason='missing pinned file'))
                else:
                    if str(p)not in cache:cache[str(p)]=pin(p)
                    q=cache[str(p)]
                    if q['sha256']!=x['sha256']:failures.append(dict(path=str(p),reason='digest mismatch',expected=x['sha256'],actual=q['sha256']))
                    if 'bytes'in x and q['bytes']!=x['bytes']:failures.append(dict(path=str(p),reason='size mismatch'))
                checked.add(key)
        for y in x.values():visit(y)
    elif isinstance(x,list):
        for y in x:visit(y)
jsonfiles=[]
for p in sorted(D.iterdir()):
    if p.name in ['seal-v1.json','validation-v1.json']:continue
    if p.name.endswith(('.json','.json.gz')):visit(read(p));jsonfiles.append(p.name)
codes=[]
for p in sorted(D.glob('*.py')):
    ast.parse(p.read_text(),filename=str(p));codes.append(p.name)
windows=read(D/'fresh-source-read-windows-v1.json')
actions={str(x['source_action'])for x in windows}
assert {str(x)for x in A['literal_source_action_ordinals']}<=actions
assert not failures, failures
report=dict(schema='Theory396IntegralValidation-v1',tests=24,binding_rows=750,unique_facets=259,literal_sources=22,supplements=3,successor_tests=24,pins_checked=len(checked),json_files_parsed=len(jsonfiles),python_files_parsed=len(codes),paper_execution_units=E['paper_to_execution_units'],substantive_units=E['substantive_work_units'],paper_fraction=E['paper_to_execution_units']/E['substantive_work_units'],all_original_predicates_preserved=True,original_parent_closures=0,automatic_promotions=0,root_adoption_required=True,scope='Publication coverage, provenance, authority and syntax checks. Mathematical computations and hostile controls are recorded separately; binding count is not an experiment count.')
write('validation-v1.json',report)
files=[pin(p)for p in sorted(D.iterdir())if p.is_file()and p.name!='seal-v1.json']
write('seal-v1.json',dict(schema='Theory396IntegralAdvisorySeal-v1',advisory_packet=pin(D/'advisory-packet-v1.json'),validation=pin(D/'validation-v1.json'),files=files,external_evidence_pins_checked=len(checked),automatic_promotions=0,original_parent_closures=0,root_adoption_required=True))
print(json.dumps(report,sort_keys=True))
