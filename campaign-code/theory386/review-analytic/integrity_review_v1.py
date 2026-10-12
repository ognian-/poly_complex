"""Independently verify sealed bytes, literal spans and complete coverage joins."""
from pathlib import Path
import json, gzip, hashlib, collections
P=Path(__file__).resolve().parent; ROOT=P.parents[2]; A=P.parent/'analytic'
def pin(p):
 p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
cache={}
def verify(x):
 p=x['path']
 if p not in cache:cache[p]=pin(p)
 assert all(cache[p][k]==x[k] for k in ['bytes','sha256']),p
def load(n):return json.loads((A/n).read_text())
s=load('complete-seal-v1.json')
assert len(s['pins'])==193
for x in s['pins']:verify(x)
deps=load('repository-dependency-closure-v1.json')['pins']
for x in deps:verify(x)
src=load('source-exposure-v1.json');spans=[]
for x in src['primary']:verify(x['pin']);spans.append(dict(x,path=x['pin']['path']))
for x in src['literal_actions']:
 for y in x['fresh_literal_source_spans']:verify(y);spans.append(y)
for y in src['additional_actual_source_spans']:verify(y);spans.append(y)
for x in spans:
 actual='\n'.join((ROOT/x['path']).read_text().splitlines()[x['start_line']-1:x['end_line']])
 assert actual==x['literal_excerpt'],(x['path'],x['start_line'])
b=json.load(gzip.open(A/'actual-binding-probes-v1.json.gz','rt'));f=load('actual-facet-probes-v1.json');p=load('actual-parent-probes-v1.json');g=load('actual-guard-probe-groups-v1.json');q=load('binding-source-qualifications-v1.json')['qualifications'];acts=load('actual-source-action-probes-v1.json')
assert (len(b),len(f),len(p),len(g),len(q),len(acts))==(953,258,17,44,165,12)
assert len({(x['commitment_id'],x['facet_id']) for x in b})==953
assert {x['facet_id'] for x in b}=={x['facet_id'] for x in f}
assert {x['commitment_id'] for x in b}=={x['commitment_id'] for x in p}
assert {x['family_index'] for x in b}==set(range(44))
for x in b:
 assert x['actual_new_receiver_pass']==g[x['family_index']]['actual_new_receiver_derivation']
 assert x['exact_remaining_operand']==g[x['family_index']]['exact_remaining_operand']
 assert x['literal_original_and_all_current_contexts_retained']
 assert x['literal_current_root_residual']
for x in f:
 assert sorted(x['individual_binding_indices'])==sorted(y['inventory_index'] for y in b if y['facet_id']==x['facet_id'])
 assert not x['original_facet_closed']
for x in p:assert not x['whole_parent_closed']
counts=collections.Counter(x['retained_source_action_ordinal'] for x in q)
assert counts=={6:97,39:68}
for x in q:
 assert x['literal_current_residual_preserved'] and x['original_literal_and_family_residuals_retained']
 assert not x['whole_binding_closed']
 assert (x['commitment_id'],x['facet_id']) in {(y['commitment_id'],y['facet_id']) for y in b}
 assert x['historical_qualification']['mandatory_qualification']==x['mandatory_qualification']
assert {x['inventory_ordinal'] for x in acts}=={x['inventory_ordinal'] for x in src['literal_actions']}
for x in acts:assert x['exact_missing_producer'] and not x['source_theorem_automatically_imported']
# Resolve the CURRENT predecessor records, not just a matching template count.
documents={}
for x in b:
 ref=x['current_root_qualified_receiver_ref'];verify(ref['manifest']);path=ref['manifest']['path']
 if path not in documents:documents[path]=json.loads((ROOT/path).read_text())
 row=documents[path]
 for part in ref['json_pointer'].strip('/').split('/'):row=row[int(part)] if isinstance(row,list) else row[part]
 assert x['commitment_id']==row['commitment_id'] and x['facet_id']==row['facet_id']
 # Keep the exact old row as authority; reviewer never silently replaces its text.
out=dict(schema='Theory386AnalyticIndependentIntegrity-v1',primary_seal=pin(A/'complete-seal-v1.json'),primary_files_verified=len(s['pins']),repository_dependency_pins_verified=len(deps),unique_paths_verified=len(cache),actual_source_spans_verified=len(spans),bindings=953,facets=258,parents=17,literal_actions=12,additive_qualifications=165,qualification_counts=dict(counts),application_groups=44,mathematical_families=13,independent_binding_experiments=False,template_reuse='953 joins are44 correlated applications of13 mathematical families. Mathematical admission is family/receiver-local, never953 independent tests.',all_prior_residuals_retained=True,automatic_promotions=0)
(P/'integrity-and-coverage-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
