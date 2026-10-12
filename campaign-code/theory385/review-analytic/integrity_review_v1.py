from pathlib import Path
import json,hashlib,gzip,collections
P=Path(__file__).resolve().parent;ROOT=P.parents[2];A=ROOT/'campaign-code/theory385/analytic'
def pin(path):
 p=ROOT/path;b=p.read_bytes();return dict(path=path,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
cache={}
def verify(x):
 p=x['path']
 if p not in cache:cache[p]=pin(p)
 assert all(cache[p][k]==x[k] for k in ['bytes','sha256']),p
seal=pin(str((A/'complete-seal-v1.json').relative_to(ROOT)))
assert seal['sha256']=='acde6792dc95ffa10456f835075958a2cd2dca86ae297646076b78c74b2a8de0'
s=json.loads((A/'complete-seal-v1.json').read_text())
for x in s['pins']:verify(x)
deps=json.loads((A/'repository-dependency-closure-v1.json').read_text())['pins']
for x in deps:verify(x)
src=json.loads((A/'source-exposure-v1.json').read_text());spans=[]
for x in src['primary']:
 verify(x['pin']);spans.append(dict(x,path=x['pin']['path']))
for x in src['literal_actions']:
 for y in x['fresh_literal_source_spans']:verify(y);spans.append(y)
for y in src['additional_actual_source_spans']:verify(y);spans.append(y)
for x in spans:
 actual='\n'.join((ROOT/x['path']).read_text().splitlines()[x['start_line']-1:x['end_line']])
 assert actual==x['literal_excerpt'],(x['path'],x['start_line'])
bindings=json.load(gzip.open(A/'actual-binding-probes-v1.json.gz','rt'))
facets=json.loads((A/'actual-facet-probes-v1.json').read_text());parents=json.loads((A/'actual-parent-probes-v1.json').read_text());groups=json.loads((A/'actual-guard-probe-groups-v1.json').read_text());qual=json.loads((A/'binding-source-qualifications-v1.json').read_text())['qualifications']
assert len(bindings)==953 and len(facets)==258 and len(parents)==17 and len(groups)==44 and len(qual)==165
assert len({(x['commitment_id'],x['facet_id']) for x in bindings})==953
assert {x['facet_id'] for x in bindings}=={x['facet_id'] for x in facets}
assert {x['commitment_id'] for x in bindings}=={x['commitment_id'] for x in parents}
assert set(x['family_index'] for x in bindings)==set(range(44))
for x in bindings:
 assert x['actual_new_receiver_pass']==groups[x['family_index']]['actual_new_receiver_derivation']
 assert x['literal_original_and_all_current_contexts_retained']
counts=collections.Counter(x['retained_source_action_ordinal'] for x in qual)
assert counts=={6:97,39:68}
out=dict(schema='Theory385AnalyticIndependentIntegrity-v1',primary_seal=seal,primary_files_verified=len(s['pins']),repository_dependency_pins_verified=len(deps),unique_paths_verified=len(cache),actual_source_spans_verified=len(spans),bindings=953,facets=258,parents=17,literal_actions=12,additive_qualifications=165,qualification_counts=dict(counts),application_groups=44,mathematical_families=10,independent_binding_experiments=False,template_reuse='All953 binding receiver-pass strings equal their group template. These are44 correlated applications of10 mathematical families, not953 independent tests. Literal source gaps require direct supplements.',automatic_promotions=0)
(P/'integrity-and-coverage-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k not in ['template_reuse','primary_seal']}))
