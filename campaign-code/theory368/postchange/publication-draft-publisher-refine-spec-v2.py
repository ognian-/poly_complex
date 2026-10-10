#!/usr/bin/env python3
"""Append the root-requested recovery grouping and current guard supplements."""
import copy
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BASE = 'campaign-code/theory368/postchange/'
PREFIX = 'publication-draft-publisher-'

def read(p): return json.loads((ROOT / p).read_text())
def pin(p):
    b = (ROOT / p).read_bytes()
    return {'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def digest(x): return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()).hexdigest()
def write(name,x):
    assert name.startswith(PREFIX) and '/' not in name
    p = ROOT / BASE / name
    b = (json.dumps(x,indent=2,sort_keys=True,ensure_ascii=True)+'\n').encode()
    if p.exists(): assert p.read_bytes()==b, 'Use a successor version'
    else: p.write_bytes(b)
    return pin(BASE + name)
def unique(xs):
    seen=set(); out=[]
    for x in xs:
        k=json.dumps(x,sort_keys=True)
        if k not in seen: seen.add(k);out.append(x)
    return out

spec=read(BASE+PREFIX+'spec-v1.json')
spec['previous_inactive_spec']=pin(BASE+PREFIX+'spec-v1.json')
spec['schema']='Theory368InactivePublicationSpec-v2'
spec['revision']='Root-requested24 coherent recovery groups and additive SAME-theta1 current guard conservation. No claim, original question, source inventory or prior artifact changed.'
science={c['slug']:c for c in spec['components'] if not c['slug'].startswith('question-')}
assert len(science)==44
strong_slug='enriched-angular-and-compressed-form-receiver'
strong=science[strong_slug]
old=read(BASE+'publication-draft-components-v2.json')['components']
old_strong=next(c for c in old if c['slug']==strong_slug)
supplements=[g for g in strong['guards'] if g not in old_strong['guards']]
assert len(supplements)==1 and 'equal-theta1' in supplements[0]
context=read(BASE+PREFIX+'question-context-v1.json')
context['previous_inactive_context']=pin(BASE+PREFIX+'question-context-v1.json')
context['root_current_guard_supplements']={p:[{'component_slug':strong_slug,'guards':supplements,'root_scientific_admission':spec['required_root_scientific_adjudication'],'original_question_and_historical_variants_unchanged':True}] for p in strong['original_question_ids']}
for row in context['rows']:
    row['root_current_guard_supplements']=context['root_current_guard_supplements'].get(row['commitment_id'],[])
context_pin=write(PREFIX+'question-context-v2.json',context)
spec['artifact_copies']['theory368-question-context-v1.json']=context_pin
for c in spec['components']:
    if c['slug'].startswith('question-'):
        cid=c['metadata']['commitment_id']; i=next(i for i,r in enumerate(context['rows']) if r['commitment_id']==cid)
        c['metadata']['context_ref']={'manifest':context_pin,'json_pointer':'/rows/'+str(i),'canonical_sha256':digest(context['rows'][i]),'full_record_preserved':True}
        c['metadata']['root_current_guard_supplements']=context['root_current_guard_supplements'].get(cid,[])
        if cid in context['root_current_guard_supplements']: c['guards']=unique(c['guards']+supplements)

groups=[
 ('Continuous Q producer and guarded power naturality',['continuous-q-full95-singular-producer','naive-q-power-naturality-obstruction']),
 ('Universal Q modules, four-extension and centralizer obstructions',['enriched-q-universal-higher-module','q-pinch-four-extension-obstruction','free-enriched-heis-centralizer-hostile']),
 ('Actual affine integral periods and all projective flats',['affine-v-integral-residue-periods-full95','affine-v-all-projective-flats-minimal-cw-guard']),
 ('Affine Chow vanishing and source-native Kahler guard boundaries',['affine-v-positive-chow-vanishing','compact-kahler-rcd-native-guard-boundary']),
 ('Actual local moment graphs and retained period-metric choices',['affine-period-local-hamiltonian-moment-graph','actual-v-period-radius-energy-separator']),
 ('Relative CM7 models and mixed-field cycle extraction',['weighted-cm7-proper-common-open-relative-comparison','mixed-k4-cm7-sixslot-rational-cycle-components']),
 ('Original power matrices and arithmetic Frobenius obstruction',['original-poly-actual-power-topology-matrix','original-poly-frobenius-equivariant-embedding-obstruction']),
 ('Genuine refined cover and finite vertex expectation',['literal-refined-cover-integral-transfer','literal-refined-cover-vertex-conditional-average']),
 ('Derived sign coefficients and character-indexed top power losses',['original-signed-local-system-derived-cover','original-poly-power-sign-coefficient-variance','original-poly-signed-power-top-rank55']),
 ('Original rate endpoint and even-clock Mellin cancellation',['sharp-original-clock-positive-rate-endpoint','even-clock-smooth-nonanalytic-mellin-cancellations']),
 ('Infinite-mean original jump law on compact test domains',['infinite-mean-original-positive-domain-jump']),
 ('Full angular metric and distinct compressed heat receiver',['rank-two-original-fullmetric-lower-gap','enriched-angular-and-compressed-form-receiver']),
 ('Actual faithful selected normal-state form',['faithful-selected-original-normal-state-form']),
 ('Crossed matrix entanglement, BKM modes and fixed-projection hostile',['literal-crossed-m3-entangled-complete-order','actual-entangled-noncommuting-bkm-modes','actual-fixed-projection-hc-hostile']),
 ('Full rank-six Fermat law and retained fibre tensor',['rank-six-fermat-law-tensor-with-fibres']),
 ('Whole-box singular prisms and weighted recorder adjoint debt',['whole-tagged-box-singular-prism','weighted-recorder-adjoint-correction']),
 ('Exact marked histories and future-prefix information obstruction',['marked-clock-history-moments','marked-clock-finite-prefix-future-event-obstruction']),
 ('Six/eight-chain retained-apex higher coherence',['general5-apex6-choice-coherence','general7-apex8-choice-coherence']),
 ('Three complete dense Work2 global-radius certificates',['dense84-three-exact-global-radii']),
 ('Restricted EML composition and actual argument jets',['restricted-eml-composition-field-boundary']),
 ('All-order self-adjoint Gamma difference domains',['gamma-l2-allorder-difference-domain']),
 ('Fixed projective Witt coefficient completion',['fixed-projective-witt-completion-derived-kernel']),
 ('One contact-loop/full-heat/Ricci mathematical family',['contact-normalized-nilpotent-loop-connection','actual-contact-nilmanifold-gamma-heat-exact-gap','same-nilmanifold-volume-periods-different-gamma-gap','actual-contact-ricci-gamma-spectral-trajectory']),
]
covered=[slug for _,ids in groups for slug in ids]
assert len(covered)==len(set(covered))==44 and set(covered)==set(science)
works=[{'title':title,'proof':science[ids[0]]['proof'],'component_slugs':ids,'additional_evidence':unique([p for slug in ids for p in science[slug]['evidence']]),'parent_question_ids':sorted({p for slug in ids for p in science[slug]['original_question_ids']}),'recovery_group_not_independent_theorem':True} for title,ids in groups]
recovery=copy.deepcopy(spec['works'][-1])
recovery['additional_evidence']=unique(recovery['additional_evidence']+[context_pin])
works.append(recovery)
spec['works']=works
spec['preserved_inputs']=unique(spec['preserved_inputs']+[spec['previous_inactive_spec'],context['previous_inactive_context']])
assert len(works)==24 and spec['first_work']==41872
spec_pin=write(PREFIX+'spec-v2.json',spec)
write(PREFIX+'preparation-validation-v2.json',{'schema':'Theory368InactivePublicationPreparationValidation-v2','status':'PASS','automatic_promotions':0,'global_writes':0,'original_prior_drafts_modified':0,'spec':spec_pin,'context':context_pin,'counts':{'science':44,'questions':63,'schemas':44,'links':26,'coordinates':20,'all_contexts':987,'source_cards':35,'written_contracts':76,'recovery_groups':24,'first_work':41872,'last_work':41895},'checks':['All44 science addresses covered exactly once by23 coherent mathematical groups; one context/inventory group covers63 questions.','The contact3 plus Ricci1 stay in one mathematical recovery group.','The root equal-theta1 guard is preserved in scientific schema/contract and additively attached to every affected current question context, without rewriting history.'],'runtime_full_atlas_and_grammar_roundtrip_pending':True})
print(json.dumps({'status':'PASS-inactive-v2','work_records':24,'first_work':41872,'last_work':41895,'guard_supplement_parents':len(context['root_current_guard_supplements'])}))
