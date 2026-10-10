#!/usr/bin/env python3
"""Append fresh-reviewed late operands to the immutable populated v3 draft.

Nonauthoritative, child-prefix-only writes. No Source/native/global publication.
Four questions and four local capsules stay fixed; root adjudication stays null.
"""
from pathlib import Path
import copy
import hashlib
import json

ROOT = Path(__file__).resolve().parents[3]
CHILD = Path('campaign-code/theory368/postchange')
def canonical(v): return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=True)
def digest(v): return hashlib.sha256(canonical(v).encode()).hexdigest()
def read(p): return json.loads((ROOT/p).read_text())
def pin(p):
    p=str(p);b=(ROOT/p).read_bytes();return {'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def freeze(name,b):
    assert name.startswith('publication-supplement-');p=ROOT/CHILD/name
    if p.exists():assert p.read_bytes()==b,'Use another immutable version'
    else:
        with p.open('xb') as f:f.write(b)
    return pin(CHILD/name)
def freeze_json(name,v):return freeze(name,(json.dumps(v,indent=2,sort_keys=True)+'\n').encode())
def unique(ps):
    seen=set();out=[]
    for p in ps:
        k=(p['path'],p['sha256'])
        if k not in seen:seen.add(k);out.append(copy.deepcopy(p))
    return out

old_path=CHILD/'publication-supplement-descriptor-draft-v3.json'
old=read(old_path);d=copy.deepcopy(old);d['draft_version']=4;d['previous_populated_draft']=pin(old_path)
signed_path=CHILD/'current-watch-draft-signed-power-review-v1.json';signed=read(signed_path)
assert signed['status']=='PASS-SCOPED-ADVISORY' and signed['genuine_faults_found']==[]
assert signed['root_universal_written_claim_supported'] is True and signed['mathematical_promotions']==0
signed_pin=pin(signed_path);q=d['questions'][1];local=q['scoped_local_result']
local['historical_bounded_statement']=local['statement']
local['statement']='On the literal original grid3 torus three-skeleton with every rank-one integral sign character chi, all positive integers m,n define dimension-preserving chains F_m^chi:C_*(X;chi^m)->C_*(X;chi), with d_chi F_m^chi=F_m^chi d_(chi^m), F_1=id and strict F_m^chi composed with F_n^(chi^m)=F_(mn)^chi. Cochains reverse these arrows. The universal lifted cubical subdivision and exact carries prove the written all-positive claim; the fresh finite reconstruction separately checks54432 chain and174960 typed-composition identities for all16 characters and m,n=1,2,3, including products6/9. The earlier7290/2430 checks remain their narrower historical receipt. The signed3q active-block factorization gives only cellular ranks overQ, not homology/Smith ranks.'
local['additional_evidence']=unique(local['additional_evidence']+[signed_pin,signed['reviewed_input'],
    signed['exact_independent_reconstruction'],signed['independent_reconstruction_code'],signed['prospective_goal']])
q['current_receiver_extension_after_fresh_review']={
    'written_all_positive_claim':signed['written_review'], 'proof':signed['reviewed_input'],
    'fresh_review':signed_pin,'finite_receipt':signed['exact_independent_reconstruction'],
    'finite_bound':'m,n=1,2,3, all16 sign characters; products6/9 included. No all-positive execution claimed.',
    'historical_bounded_packet':d['source_packet'],'root_publication_adjudication':None}
q['guards']['coefficient']='All16 rank-one integral sign characters on the original grid3 three-skeleton, with F_m^chi sourcechi^m and targetchi. Even powers change sign sources. General arbitrary unit-valued character/inverse conventions and division of nonunits are not asserted.'
q['guards']['domain']='Literal original1215-cell receiver, degrees0..3. Written chain/naturality/composition for all positive m,n; fresh computation onlym,n=1,2,3. Source simply-connected finite-rational-type/char0/finite-good-EI/tensor-injectivity or unital-DGCA hypotheses remain unavailable on originalX/Q.'
q['guards']['branch']='All-positive lifted cubical subdivisions retain exact active AND inactive coordinate deck-carry coefficients; no common-character shortcut, inverse/unit determinant assumption, or finite-computation-to-universal cast.'
q['guards']['effectivity']='Written universal subdivision/carry argument with fresh exact finite controls54432/174960, distinct from earlier7290/2430. For m=3q cellular block/rank formulas are overQ only; integral cone/kernel/cokernel/torsion, homology ranks and Smith data remain uncomputed.'
q['typed_inputs']=['OriginalGrid3IntegralCubicalCellsDegrees0to3','RankOneTargetSignCharacter_All16',
    'PulledBackCharacters_chi_m_chi_mn','WrittenLiteralPowerMaps_AllPositive_m_n','FiniteExactControls_m_n_le_3']
local['typed_inputs']=copy.deepcopy(q['typed_inputs']);local['guards']=copy.deepcopy(q['guards'])
local['nonclaims']=['No all-positive execution or Lean proof; the universal claim has a written argument and bounded independent controls.',
    'No homology/Smith rank inferred from signed3q cellular rank.', 'No cone/total-complex/simple-system or full splitting-fibre result yet.',
    'No unital sign-DGCA, simply-connected original space, source Sullivan/Hodge theorem cast, native Work2/fold/benchmark discharge or parent closure.']
block=copy.deepcopy(signed['new_guarded_discovery'])
q['nested_current_discovery_same_question']={**block,'adjudicated_by':None,'root_adjudication':None,
    'counts_as_new_fifth_question':False,'review_packet':signed_pin,
    'actual_parent_bindings_retained':'Exactly the existing four parent bindings of this same power/derived-diagram question.'}
q['remaining_operand']=block['persistent_receiver_question']+' '+ '; '.join(signed['residuals'])
local['debt']=q['remaining_operand']
for b in q['parent_bindings']:
    b['next_probe']+=' Use the signed3q block factorization in that same character-correct first cone/total-complex probe; retain q-parity, inactive deck phases, nonunit S_q factors and original degree3 no-four-boundary data. Cellular ranks are not homology/Smith ranks.'
q['bounded_evidence'].append({'pin':signed['reviewed_input'],'authority_class':'independently-reconstructed',
    'bounded_conclusion':local['statement'],'receiver_scope':signed['receiver']['carrier'],
    'guards':signed['residuals']+block['guards'],'native_input_inferred':False,'source_theorem_imported':False})

halo_path=CHILD/'supplement-halo-final-advisory-v1.json';halo=read(halo_path)
halo_proof=pin(CHILD/'supplement-halo-relative-spin-and-history-v1.md')
assert halo['all_four_clients_received_fresh_sentinel'] and halo['new_native_discharges']==0 and halo['hard_targets_unchanged']==15
foundation_path=CHILD/'root-contact-foundation-source-review-v1.json';foundation=read(foundation_path)
assert foundation['source_version']['publication_year']==2021 and foundation['full_PDF_sha256'] is None and not foundation['essential_GAGA_dependency']
g=d['questions'][3];gl=g['scoped_local_result'];prior_proof=gl['proof']
combined=(ROOT/prior_proof['path']).read_text()+'\n\n---\n\n# Later bounded relative-spin and historical receiver proof\n\n'
combined+='This later advisory argument adds a relative-spin obstruction-condition candidate only; all categorical counts/coherences and the prospective changed degree-two carrier remain missing.\n\n'
combined+=(ROOT/halo_proof['path']).read_text()
new_geometry_proof=freeze('publication-supplement-contact-variety-proof-draft-v4.md',combined.encode())
gl['proof']=new_geometry_proof;g['bounded_evidence'][0]['pin']=new_geometry_proof
gl['additional_evidence']=unique(gl['additional_evidence']+[prior_proof,pin(halo_path),halo_proof,
    pin(CHILD/'supplement-halo-expected-goals-v1.json'),pin(CHILD/'supplement-halo-validation-v1.json'),pin(foundation_path)])
gl['statement']+=' A later bounded topology reconstruction gives background b=p_middle^*w2(TS), with j^*b=w2(Tgraph); it satisfies the relative-spin obstruction condition only. Equal w2 backgrounds on BOTH surface factors cancel after graph pullback and fail that repair. An actual degree-two base pullback changes the marked carrier and remains prospective.'
g['guards']['functoriality']+=' Relative-spin candidate uses the asymmetric middle-factor background. Equal-factor backgrounds cancel, so they cannot repair the nonspin graph or silently identify source/target categories. A degree-two base pullback has not been constructed or admitted.'
gl['guards']=copy.deepcopy(g['guards'])
g['current_relative_spin_topology_candidate']={
    'background':'b=p_middle^*w2(TS), represented by E=p_middle^*TS',
    'guarded_identity':'j^*b=w2(Tgraph), so Tgraph plus j^*E has w2=0',
    'hostile':'Equal w2(TS) backgrounds on BOTH surface factors pull back to zero and do not match nonzero w2(Tgraph).',
    'remaining_choices':'No spin structure, branes, grading, Novikov/support data, Floer counts, coherence or response comparison chosen.',
    'degree_two_prospective':'Eprime=C/(2Z+iqZ)->E_q and pulled-back line have changed base/central marking; construct and verify compact carrier, metric, spin and graph before claiming a repair.',
    'proof':halo_proof,'halo_packet':pin(halo_path),'root_adjudication':None}
g['named_unregistered_foundational_dependencies']['version_and_primary_statement_review']=pin(foundation_path)
g['named_unregistered_foundational_dependencies']['source_version']=foundation['source_version']
g['named_unregistered_foundational_dependencies']['full_PDF_sha256']=None
for b in g['parent_bindings']:
    if b['commitment_id']=='categorical-moment-floer-adapter':
        b['next_probe']='Choose and verify the asymmetric relative-spin background b=p_middle^*w2(TS), actual spin/brane/coherence data and differently twisted source/target categories. Test equal-factor background cancellation as the hostile. Alternatively construct the changed degree-two base-pullback carrier/metric/graph before claiming spin repair; neither path supplies counts or the response receiver yet.'

d['late_root_result_review_gates'][1]={'reviewed_proof':signed['reviewed_input'],
    'completed_fresh_review':signed_pin,'status':'fresh scoped review PASS, draft inclusion only; root publication adjudication remains null',
    'chronology':'Written all-positive proof and signed3q discovery have later origin; earlier finite7290/2430 evidence and source scopes remain exact.'}
d['supplement_conditioned_halo']=pin(halo_path);d['root_version_pinned_foundation_review']=pin(foundation_path)
for i in (0,1):
    c=d['source_cards'][i]
    c['historical_source_card_ref']={'manifest':old['complete_sourcecard_union_draft'],'json_pointer':'/cards/'+str(35+i),'canonical_sha256':digest(old['source_cards'][i])}
    c['later_receiver_local_extension']=copy.deepcopy(d['questions'][i]['current_receiver_extension_after_fresh_review'])
    c['later_receiver_local_authority']='Separate written local result, root publication review pending; this source card remains source-scoped candidate and imports no theorem.'
    c['text']+=' Separate later receiver-local result: '+d['questions'][i]['scoped_local_result']['statement']
old_union=read(old['complete_sourcecard_union_draft']['path'])
union={**copy.deepcopy(old_union),'schema':'Theory368SupplementSourceCardUnionDraft-v4',
    'previous_draft':old['complete_sourcecard_union_draft'],'cards':copy.deepcopy(old_union['cards'][:35])+d['source_cards']}
assert union['cards'][:35]==old_union['cards'][:35]
union_pin=freeze_json('publication-supplement-sourcecards-draft-v4.json',union)
d['complete_sourcecard_union_draft']=union_pin
assert len(d['questions'])==4 and len(d['source_cards'])==3
assert sum(len(q['parent_bindings']) for q in d['questions'])==32
assert all(q['root_adjudication'] is None and q['status']=='pending' for q in d['questions'])
descriptor_pin=freeze_json('publication-supplement-descriptor-draft-v4.json',d)
validated={}
def validate(v):
    if isinstance(v,dict):
        if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str) and len(v['sha256'])==64:
            k=(v['path'],v['sha256'])
            if k not in validated:
                actual=pin(v['path']);assert actual['sha256']==v['sha256'],v['path']
                if 'bytes' in v:assert actual['bytes']==v['bytes'],v['path']
                validated[k]=actual
        for x in v.values():validate(x)
    elif isinstance(v,list):
        for x in v:validate(x)
validate(d)
validation={'schema':'Theory368PopulatedSupplementDraftValidation-v4','status':'PASS-nonauthoritative-data-and-provenance-only',
    'descriptor':descriptor_pin,'previous_v3':pin(old_path),'counts':d['counts'],
    'evidence_pins_checked':len(validated),'old35_card_prefix_verbatim':True,
    'all_three_original_source_lead_parent_lists_preserved':all(
        [b['commitment_id'] for b in q['parent_bindings']]==q['complete_source_lead']['parent_ids'] for q in d['questions'][:3]),
    'questions_pending':4,'root_adjudications':0,'actual_mathematical_admissions':0,
    'all_positive_written_claim_and_bounded_finite_controls_distinct':True,
    'signed3q_discovery_inside_existing_question_no_fifth_question':True,
    'relative_spin_candidate_and_equal_background_hostile_preserved':True,
    'degree_two_changed_carrier_remains_prospective':True,
    'Milne2021_version_review_and_null_full_PDF_digest_preserved':True,
    'global_writes':0,'Source_owner_instances':0,'native_constructor_calls':0,
    'actual_atlas_materializations':0,'automatic_promotions':0,
    'publication_gate_intentionally_rejects_inactive_draft':True}
vp=freeze_json('publication-supplement-populated-validation-v4.json',validation)
print(canonical({'descriptor':descriptor_pin,'sourcecard_union':union_pin,'geometry_proof':new_geometry_proof,
    'validation':vp,'counts':d['counts'],'evidence_pins_checked':len(validated)}))
