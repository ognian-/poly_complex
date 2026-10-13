from pathlib import Path
import json,hashlib,ast
from fractions import Fraction
D=Path(__file__).parent;ROOT=D.parents[2]
def read(p):return json.loads(Path(p).read_text())
A=read(ROOT/'campaign-code/theory394/root/assignment-analytic-v1.json');tests=read(D/'per-test-results-v1.json')['records'];bindings=read(D/'binding-local-followups-v1.json')['rows'];sources=read(D/'source-actions-v1.json')
assert sorted(t['ordinal']for t in tests)==sorted(t['ordinal']for t in A['tests'])
assert len(tests)==21 and all(t['changed_pass']and not t['whole_parent_closed']and t['automatic_promotions']==0 for t in tests)
assert set((r['commitment_id'],r['facet_id'])for r in bindings)==set(map(tuple,A['binding_pairs']))
assert len(bindings)==950 and all(not r['whole_binding_closed']for r in bindings)
prior=read(ROOT/'campaign-code/theory393/analytic/binding-handoff-v1.json')['rows'];by={r['binding_index']:r for r in prior}
for r in bindings:
 old=by[r['binding_index']]
 for k in ['original_question','original_completion_test','original_parent_question','original_parent_completion_test','literal_guards','literal_guards_sha256','all_context_indices']:assert r[k]==old[k],(r['binding_index'],k)
assert sorted(r['source_action_ordinal']for r in sources['rows'])==sorted(A['literal_source_action_ordinals'])
assert sorted(r['id']for r in sources['supplemental_rows'])==sorted(A['supplemental_source_ids'])
# Every pinned mathematical/source dependency muststillbeactual andunchanged.
pins={}
def walk(x):
 if isinstance(x,dict):
  if all(k in x for k in['path','sha256','bytes']):pins[(x['path'],x['sha256'])]=x
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for p in D.glob('*.json'):
 if p.name in ['seal-v1.json','advisory-packet-v1.json','validation-v1.json']:continue
 walk(read(p))
for (_,digest),p in pins.items():
 path=ROOT/p['path'];assert path.exists(),path
 assert path.stat().st_size==p['bytes'] and hashlib.sha256(path.read_bytes()).hexdigest()==digest,path
for p in D.glob('*.py'):ast.parse(p.read_text())
eff=read(D/'effort-v1.json');assert eff['paper_implementation_fraction']>=.4
strict=read(D/'trace-strict-validation-v1.json');assert len(strict['hostile'])==8 and all(r['status']=='rejected'for r in strict['hostile'])
for row in read(D/'trace-output-v1.json')['rows']+[strict['positive']]:
 for k in ['real_interval','imag_interval']:
  lo,hi=map(Fraction,row[k]);assert hi-lo<Fraction(1,2**row['requested_absolute_bits'])
obj=read(D/'compact-objective-output-v1.json');assert obj['global_infimum_not_attained_at_finite_positive_parameters'];assert obj['all_compactified_minimizers_on_infinite_support_stratum']
assert Fraction(obj['other_boundary_strata'][1]['upper_bound'])<Fraction(obj['other_boundary_strata'][0]['lower_bound'])
ray=read(D/'angular-output-v1.json');signs={r['t']:r.get('radial_sign')for r in ray['rows']};assert signs[ray['stationary_ray_bracket'][0]]==-1 and signs[ray['stationary_ray_bracket'][1]]==1
assert all(r['rules_out_improvement_below19865032over10e7']for r in read(D/'entangled-output-v1.json')['boxes'])
bak=read(D/'baker-consumer-output-v1.json');assert sum(Fraction(r['mass'])for r in bak['entire_first4_joint'])==1
assert Fraction(bak['mutual_information'][0])>0
out={'schema':'Theory394AnalyticValidation-v1','tests':len(tests),'bindings':len(bindings),'facets':len(read(D/'facet-results-v1.json')['facets']),'parents':len(read(D/'parent-results-v1.json')['parents']),'literal_sources':len(sources['rows']),'supplements':len(sources['supplemental_rows']),'unique_pins_verified':len(pins),'strict_hostiles':8,'requested_trace_widths_verified':5,'full_original_predicates_unchanged':True,'paper_implementation_fraction':eff['paper_implementation_fraction'],'all_checks_passed':True,'root_review_still_required':True,'automatic_promotions':0}
(D/'validation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
