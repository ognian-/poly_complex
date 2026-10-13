"""Recovery-layer consistency checker; mathematical authority remains manual."""
from pathlib import Path
import json,hashlib,collections
D=Path(__file__).parent;ROOT=D.parents[2]
def read(p):return json.loads(p.read_text())
a=read(ROOT/'campaign-code/theory396/root/assignment-analytic-v1.json');tests=read(D/'per-test-results-v1.json')['records'];bs=read(D/'binding-handoff-v1.json')['rows'];src=read(D/'source-actions-v1.json');fac=read(D/'facet-results-v1.json')['facets'];ps=read(D/'parent-results-v1.json')['parents']
assert {t['ordinal']for t in tests}=={t['ordinal']for t in a['tests']}and len(tests)==21
assert {(b['commitment_id'],b['facet_id'])for b in bs}==set(map(tuple,a['binding_pairs']))and len(bs)==950
assert {r['source_action_ordinal']for r in src['rows']}==set(a['literal_source_action_ordinals'])
assert {r['id']for r in src['supplemental_rows']}==set(a['supplemental_source_ids'])
old=read(ROOT/'campaign-code/theory395/analytic/binding-handoff-v1.json')['rows'];keys=['original_question','original_completion_test','original_parent_question','original_parent_completion_test','literal_guards','literal_guards_sha256','all_context_indices','literal_input_ref']
for x,y in zip(bs,old):
 assert x['binding_index']==y['binding_index']
 for k in keys:assert x[k]==y[k],(x['binding_index'],k)
 assert not x['whole_binding_closed']and not x['original_literal_guard_executed']and x['next_exact_test']
for t in tests:
 assert not t['whole_parent_closed']and t['automatic_promotions']==0 and t['changed_pass']
 for p in t['evidence']:
  fp=ROOT/p['path'];b=fp.read_bytes();assert len(b)==p['bytes']and hashlib.sha256(b).hexdigest()==p['sha256'],str(fp)
assert len(fac)==257 and len(ps)==17
law=read(D/'four-residue-moment-output-v1.json');assert len(law['parameter_cells'])==800 and law['fifth_residue_disproof']['disjoint']
from fractions import Fraction as Q
prev=None
for cell in law['parameter_cells']:
 lo,hi=map(Q,cell['p1_parameter']);assert lo<hi and(prev is None or lo==prev);prev=hi
 assert Q(cell['contraction'][1])<Q(1,2)
 assert all(Q(r)>0 for r in cell['coordinate_radii'])
assert read(D/'all-atomic-objective-output-v1.json')['finite_positive_support_nonattainment']
assert len(read(D/'entangled-gradient-output-v1.json')['selected'])==2
assert read(D/'native-producer-revisit-v2.json')['checked_native_rows']==324
assert read(D/'native-producer-revisit-v2.json')['checked_conditional_fibres']==36
assert sum(r['exact_words']for r in read(D/'survival-zeta-output-v1.json')['rows'])==28
E=read(D/'effort-v1.json');assert E['paper_implementation_units']==27 and E['substantive_units']==48 and E['paper_implementation_fraction']>=.25
out={'schema':'Theory396AnalyticValidation-v1','all_pass':True,'counts':{'tests':21,'bindings':950,'facets':257,'parents':17,'literal_sources':12,'supplements':7,'interval_parameter_cells':800,'new_survival_words':28,'native_rows_consumed':324},'original_predicates_and_contexts_preserved':True,'evidence_digest_checks':sum(len(t['evidence'])for t in tests),'new_native_bit_supersedes_old_absence':True,'independent_mathematical_review':'Root and fresh skeptical reviewer still required; this check validates artifact coherence, not the prose proofs.','automatic_promotions':0}
(D/'validation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
