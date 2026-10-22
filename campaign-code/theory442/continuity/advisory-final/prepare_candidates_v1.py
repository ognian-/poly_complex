#!/usr/bin/env python3
"""Freeze advisory feedback dispositions and compact complete successor data.

No canonical writes or root adjudication. Final independent review is pending.
"""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
from collections import Counter
import json

R=Path(__file__).resolve().parents[4]
HERE=Path(__file__).resolve().parent
B='campaign-code/theory442/'
C=B+'continuity/'
OUT=C+'advisory-final/'
K='paper-detour-k3-explicit-nikulin-abelian-bridge'
O='paper-detour-octic-orbit-lattice-marking'
M='paper-detour-curved-octic-integral-descent-extension'

def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def write(name,value):
 p=R/OUT/name;b=(json.dumps(value,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode()
 p.parent.mkdir(parents=True,exist_ok=True)
 assert not p.exists() or p.read_bytes()==b,'Use an additive version: '+str(p)
 if not p.exists():p.write_bytes(b)
 return pin(OUT+name)

catalog=read(C+'feedback-question-supplement-v1.json')
scope=read(C+'execution-scope-v2.json')
prior=read('campaign-code/theory441/root/facet-handoff-v1.json')
backlog=read('theory441-discovery-backlog-v1.json')
contract=read(C+'prospective-contract-v2.json')
kp=B+'k3/manuscript-v3.md';op=B+'octic/manuscript-v1.md';mp=B+'moving/manuscript-v1.md'
ka=B+'k3/FEEDBACK-RESPONSE.md';oa=B+'octic/feedback-response-v1.md';ma=B+'moving/appendices-v1.md'
kv=B+'k3/validation-output-v1.json';ov=B+'octic/verification-v1.json';mv=B+'moving/verification-v1.json'

# Each proposed disposition addresses only its registered question. In particular,
# a focused manuscript repair cannot close the larger inherited research facet.
results={
'k01':('addressed','Section4 attributes HM Example5.3 and prints the exact dense-open substitution; the guarded checker compares independently constructed coefficients.',[kp,B+'k3/LITERATURE-MATRIX.md',kv]),
'k02':('addressed','Section2 prints the CQ parameter scaling and selected elliptic j branch; the checker keeps singular/scaling-chart exclusions and actual torsion marking distinct.',[kp,B+'k3/SOURCES.md',kv]),
'k03':('addressed','The title, abstract and opening comparison table lead with the index-three integral extension selected by the actual correspondence and torsion kernel.',[kp,B+'k3/LITERATURE-MATRIX.md']),
'k04':('addressed','Lemma3.1 isolates the monodromy-selection mechanism, states its hypotheses and applies the unramified valuation argument.',[kp,ka]),
'k05':('addressed','Lemma3.2 compares persistent integral local systems and then takes orthogonal complements of extra divisor classes across smooth rank jumps.',[kp,ka]),
'k06':('addressed','Lemma5.1 explicitly passes from the generic Galois representation to the smooth-family fundamental group and its specialization.',[kp,ka]),
'k07':('addressed','Lemma4.1 supplies the geometrically integral degree36 product cover, linear disjointness and full diagonal fixed-field argument.',[kp,ka]),
'k08':('addressed','The copied K3 package contains all essential proofs, primary-source pins, schemas, requests and local executable dependencies; author detached checks pass.',[B+'k3/manifest-v1.json',B+'k3/portability-output-v1.json',B+'k3/REPRODUCIBILITY.md']),
'k09':('addressed','The new scoped Frobenius consequence gives the rank-four characteristic-zero transcendental trace0 and divisor character values14 and6 at a=2,p=5; Hensel identifies the local twist. This does not compute the full divisor Galois action.',[B+'root/k3-frobenius-trace-derivation-v1.md',kp,B+'k3/LITERATURE-MATRIX.md']),
'k10':('pending','The general two-Tate-form geometric quotient is retained explicitly. The current checker implements only the actual one-parameter K3 receiver, not this generalization.',[ka]),
'k11':('pending','The single Frobenius character value sharpens the arithmetic question but does not determine the full divisor Galois module, sufficient field or descent cocycle.',[kp,B+'root/k3-frobenius-trace-derivation-v1.md']),
'k12':('pending','The complex isomorphism uses the valid integral Torelli argument; a marked coordinate map over an explicit sufficient extension remains unconstructed.',[kp,ka]),
'k13':('addressed','The revised comparison attributes exact antecedents, isolates the combined marked theorem and arithmetic example, and explicitly leaves priority uncertified.',[B+'k3/LITERATURE-MATRIX.md',B+'k3/SOURCES.md',kp]),
'o01':('addressed','TheoremsA andB and section1.1 lead with ambient rank36 saturation and rank37 integral algebraic realization; the central theorem is independent of the moving companion.',[op,oa]),
'o02':('addressed','Section1.2 and the rank8 calculation explain explicit unit topological duals; the b000/2 witness demonstrates the failure of internal Gram tests.',[op,ov,B+'octic/adapter-validation-v1.json']),
'o03':('addressed','Section8.3 compares Braun et al equation2.17 and integral-period/projective-complement methods; source bytes and a receiver-local adapter are supplied.',[op,B+'octic/source-to-execution-v1.json',B+'octic/sources/pins-v1.json']),
'o04':('addressed','The introduction and source section retain Aoki–Shioda rational algebraicity, DS fixed-partition primitivity and AMV/Villaflor period methods as antecedents.',[op,oa]),
'o05':('addressed','The portable verifier reconstructs global ideal operations and two-way multiplier lifts from exact polynomial inputs, including reducedness, saturation and boundary units.',[B+'octic/verify_v1.py',B+'octic/supplement/linkage-scroll-certificate-v1.json',ov]),
'o06':('addressed','The packages include exact cycle lists, field conventions and period/arithmetic matrices; the octic verifier reconstructs them and the moving verifier checks the 288-coordinate 26/28-term witnesses.',[ov,mv,B+'moving/supplement/central-integral-witness-output-v1.json']),
'o07':('addressed','The companion defines the preferred marking by actual projected cycle classes before stating the relative integral lattice and coefficient-denominator consequence.',[mp,ma,mv]),
'o08':('addressed','The main paper distinguishes restricted norm-image quotients from all rational Chow descent and preserves the separate residual index256 and plane-partition index16/index2 results.',[op,oa]),
'o09':('partial','The unit-dual mechanism and rank8 integral module explanation are now explicit. A conceptual full36 account of the Gram multiplicities and norm decomposition remains open.',[op,oa]),
'o10':('pending','The full arithmetic integral representation has not been identified through an augmentation-module comparison. Existing exact matrices and restricted norm factors remain the verified input.',[op,oa]),
'o11':('pending','No simultaneous ambient integral-gluing calculation for residual and plane sectors is newly supplied; the central constituent saturation theorem remains separately valid.',[op,oa]),
'o12':('addressed','The degree128 surface and boundary-corrected Chow identity are presented as geometric inputs to the integral theorem, not as novelty by degree alone.',[op,oa]),
'm01':('addressed','Moving material is separated into a companion note and mathematical appendices; the central octic theorem is self-contained and all inherited moving facets are retained.',[op,mp,B+'moving/README.md']),
'm02':('addressed','Companion section1.1 prints u,u_t,v,w, the finite parameter cover, chosen local component, branch and explicit nonvanishing/discriminant exclusions.',[mp,mv]),
'm03':('addressed','Companion sections1.2–1.4 give the actual degree-six map and graph ideal; appendicesA–H supply character, connection, marked-branch, cylinder and contraction arguments.',[mp,ma,mv]),
'm04':('addressed','The note keeps the central relative denominator8, selected 16-term coefficient bound128 and pointwise full-sector bound4096 under distinct hypotheses; no moving optimality claim is made.',[mp,B+'moving/README.md']),
'm05':('addressed','The companion and appendixG retain the actual cycle-level quadratic descent after support collection, separating it from individual-seed and integral Chow descent.',[mp,ma,mv]),
'm06':('pending','Actual integral source-divisor realization and optimal or improved moving bounds remain open; the reproduced selected rational recipe does not answer this extension.',[mp,B+'moving/README.md']),
'm07':('pending','Singular specialization, semistable models and broader marked branches remain separate geometric prerequisites; the current note is confined to its specified smooth marked branch.',[mp,B+'moving/README.md']),
'x01':('pending','Fresh independent review is running against detached author-frozen packages. Author portability receipts do not substitute for the pending reviewer judgment.',[B+'k3/manifest-v1.json',B+'octic/manifest-v1.json',B+'moving/manifest-v1.json']),
'x02':('addressed','The main octic paper has a theorem hierarchy and directly defined objects; repository history is retained in provenance while moving definitions reside in a separate supplied note.',[op,mp,oa]),
'x03':('addressed','The companion explicitly preserves unfinished source-divisor, field, branch and singular extensions, while the continuity supplement distinguishes them from the bounded paper-repair exit.',[C+'feedback-question-supplement-v1.json',B+'moving/README.md',ka]),
}
nexts={
'k10':'Prove the general two-smooth-Tate-curve invariant-field statement with exact kernel, degeneracy and field guards; compare novelty and execute changed inputs.',
'k11':'Compute the actual full divisor Galois representation and splitting field, then compare the marked models; preserve the one-prime trace result as a separate input.',
'k12':'Construct and verify a birational coordinate graph over an explicit sufficient extension while retaining integral markings.',
'o09':'Find a structural full36 integral module/Fourier explanation of unit Smith factors and Gram multiplicities, rather than extrapolating the rank8 model.',
'o10':'Compare actual tensor augmentation modules and their Tate norm cokernel with the computed arithmetic action; seek additional rational cycles for the residual index2.',
'o11':'Compute simultaneous normalized ambient periods for the residual and plane sum and determine mixed integral gluing.',
'm06':'Produce actual integral source tensor coordinates and algebraic divisor representatives, then test whether the moving denominator can improve.',
'm07':'Construct a regular or semistable ambient model and marked specialization map; separately bind additional Hodge branches to their original markings.',
'x01':'Consume the fresh reviewer final packet, resolve actionable issues, then pin the exact accepted package and update this required disposition.'}
rows=[]
for q in catalog['questions']:
 key=q['question_id'].removeprefix('t442-feedback-')
 status,result,paths=results[key]
 rows.append({k:q[k] for k in ('question_id','commitment_id','facet','question','completion_test','disposition')}|
             dict(status=status,result=result,next_action=nexts.get(key,'Retain the evidenced focused repair and its guards; broader parent obligations remain pending.'),
                  evidence=[pin(p) for p in paths],independent_review_required=True,
                  authority='Advisory author-evidence assessment; root and fresh reviewer acceptance pending.'))
assert len(rows)==35
disposition=dict(schema='Theory442FeedbackDisposition-v1',status='ADVISORY-NOT-ROOT-ADJUDICATED',
 adjudicated_by='pending root',template_only=False,questions=rows,
 independent_review_status='pending',source=pin(C+'feedback-question-supplement-v1.json'),
 question_counts=dict(Counter(q['status'] for q in rows)),required_review_blockers=['t442-feedback-x01'],
 proposed_answered_optional_questions=['t442-feedback-k09'],automatic_promotions=0)
disp_pin=write('feedback-disposition-candidate-v1.json',disposition)
unfinished=[q for q in rows if q['status']!='addressed']
handoff_pin=write('feedback-successor-candidate-v1.json',dict(schema='Theory442FeedbackSuccessorHandoff-v1',
 status='ADVISORY-REVIEW-PENDING',source_disposition=disp_pin,questions=unfinished,question_count=len(unfinished),
 adjudicated_by='pending root',no_parent_completion_inferred=True,automatic_promotions=0))

current_results={
 K:'The paper now isolates the marked integral extension and attributes exact Hoshi–Miyake/Cardona–Quer matches. A parameterized guarded source checker is supplied; the new one-prime Frobenius trace split is a scoped arithmetic consequence pending fresh review.',
 O:'The main octic paper centers ambient integral saturation and arithmetic action; a portable exact global-linkage/period proof package and parameterized integrality checker distinguish residual affine periods from the actual projective complement.',
 M:'A separate companion prints all parameter functions, the finite marked cover, degree-six map and graph operations, with mathematical prerequisite appendices and a standalone exact verifier. Broader integral/source-divisor and singular questions remain open.'}
facets={}
for cid,oldrows in prior['facets'].items():
 facets[cid]=[]
 for old in oldrows:
  ids=[q['question_id'] for q in rows if q['commitment_id']==cid and q['facet']==old['facet']]
  openids=[q['question_id'] for q in unfinished if q['commitment_id']==cid and q['facet']==old['facet']]
  facets[cid].append(dict(facet=old['facet'],status='partial-preserved',
    inherited_result=old.get('result',''),remaining_question=old.get('residual',''),
    next_test=old.get('next_test',old.get('next_producer','')),
    guard=old.get('guard','Preserve the actual receiver, coefficient, field and marking hypotheses.'),
    feedback_question_ids=ids,unfinished_feedback_question_ids=openids,
    paper_revision_result=current_results[cid] if ids else 'Inherited question retained; no new mathematical execution credited by this paper repair.',
    parent_closed=False,facet_closed=False,root_admission_pending=True))
assert sum(map(len,facets.values()))==19
facet_pin=write('facet-handoff-candidate-v1.json',dict(schema='Theory442FacetHandoffCandidate-v1',
 status='ADVISORY-NOT-MATHEMATICAL-ADMISSION',inherited_facet_handoff=pin('campaign-code/theory441/root/facet-handoff-v1.json'),
 feedback_disposition=disp_pin,facets=facets,facet_count=19,mathematical_active_parents=3,
 new_parent_closures=0,new_parent_registrations=0,automatic_promotions=0))

active=[]
for cid in scope['active_commitment_ids']:
 original=contract['active_commitments'][cid]
 active.append(dict(commitment_id=cid,question=original['question'],completion_test=original['completion_test'],
                    dependencies=original['dependencies'],watch_lines=original['watch_lines'],watch_inputs=original['watch_inputs'],
                    result=current_results[cid],status='partial',facets=facets[cid],parent_closed=False))
successor=dict(schema='Theory442SuccessorMathematicalScopeCandidate-v1',status='ADVISORY-CLOSURE-REVIEW-PENDING',
 primary_deliverable='searchable typed atlas',paper_detour=True,opening_scope=pin(C+'execution-scope-v2.json'),
 active=active,active_commitment_ids=scope['active_commitment_ids'],deferred_commitment_ids=scope['deferred_commitment_ids'],
 inherited_deferred_watch_changes=scope['inherited_deferred_watch_changes'],
 activated_from_deferred_watch_changes=scope['activated_from_deferred_watch_changes'],
 new_deferred_watch_changes=None,new_watch_calculation='Root-approved closure change and actual three attempts determine additions through the existing v2 gate.',
 feedback_disposition=disp_pin,unfinished_feedback_handoff=handoff_pin,facet_handoff=facet_pin,
 complete_return_frontier=scope['conservation_scope'],inherited_complete_scope=scope['inherited_complete_scope'],
 return_condition=scope['return_condition'],user_acceptance=False,full_frontier_execution_claimed=False,
 proposed_optional_questions_remaining=[q['question_id'] for q in unfinished if q['disposition']=='persistent-extension'],
 required_revision_still_under_review=['t442-feedback-x01'],
 total_commitments=492,closed_commitments=214,complete_pending_count=278,total_deferred=275,
 active_parent_count=3,facet_count=19,new_parent_closures=0,new_parent_registrations=0,
 deferred_execution_credit=0,automatic_promotions=0)
succ_pin=write('successor-mathematical-scope-candidate-v1.json',successor)
backlog_candidate=dict(schema='Theory442PersistentFrontierCandidate-v1',status='ADVISORY-NOT-INSTALLED',
 primary_deliverable='searchable typed atlas',active=active,original_deferred_ids=scope['deferred_commitment_ids'],
 total_commitments=492,closed_commitments=214,complete_pending_count=278,total_deferred=275,
 active_parent_count=3,facet_count=19,current_deferred_watch_handoff=scope['inherited_deferred_watch_changes'],
 new_deferred_watch_changes=None,mathematical_successor=succ_pin,facet_handoff=facet_pin,
 feedback_disposition=disp_pin,unfinished_feedback_handoff=handoff_pin,
 inherited_full_return_scope=scope['inherited_complete_scope'],return_condition=scope['return_condition'],
 mathematical_admission=None,scoped_publication=None,closure_staging=None,
 no_historical_evidence_copied=True,new_parent_closures=0,new_registrations=0,
 deferred_execution_credit=0,automatic_promotions=0)
back_pin=write('discovery-backlog-candidate-v1.json',backlog_candidate)

plan=read(C+'closure-plan-template-v2.json')
plan.update(template_only=False,adjudicated_by='pending root',approved=False,
 preparation_status='AUTHOR-FROZEN-EVIDENCE; FINAL-REVIEW-ROOT-ADMISSION-PUBLICATION-EFFORT-PENDING',
 feedback_disposition=disp_pin,successor_feedback_handoff=handoff_pin,
 facet_handoff=facet_pin,mathematical_successor=succ_pin,backlog_candidate=back_pin)
plan['change']=dict(reason='Exact prior-art matches, portable integral-period/projective checks, explicit moving prerequisites and the scoped K3 Frobenius trace consequence change source/receiver guards. No full novelty or parent closure follows.',
 changes=dict(lines=['hodge','compiler','geometric-compiler','literature','search'],inputs=[],commitment_ids=scope['active_commitment_ids']),
 evidence=[disp_pin,facet_pin])
for cid in scope['active_commitment_ids']:
 paths=([kp,B+'k3/LITERATURE-MATRIX.md',B+'k3/question-proposal-probe-feedback-v1.json'] if cid==K else
        [op,B+'octic/source-to-execution-v1.json',ov] if cid==O else [mp,ma,mv])
 investigation=(B+'k3/question-proposal-probe-feedback-v1.json' if cid==K else
                B+'octic/source-to-execution-v1.json' if cid==O else B+'root/search-before-construction/discovery-record-v1.json')
 sources=(B+'k3/source-pins-v1.json' if cid==K else B+'octic/sources/pins-v1.json')
 plan['attempts'][cid].update(outcome='partial',result=current_results[cid],
    next_action='Complete the fresh package review, retain the focused paper repairs, and pursue the explicit unfinished facet and feedback handoff.',
    evidence=[pin(p) for p in paths]+[facet_pin],prospective_search=[pin(investigation)],
    source_mechanisms=[pin(sources)],atlas_publication=[],root_adjudication=[],
    atlas_disposition=dict(status='candidate',record_ids=[],reason='Actual root publication and admission pending; no automatic promotion.',full_parent_closed=False),
    revisit_triggers=[f['next_test'] for f in facets[cid]])
plan['four_client_halo']=[pin(B+'blind/manifest-v1.json')]
plan['fresh_source_readers']=[pin(B+'k3/manifest-v1.json'),pin(B+'octic/source-to-execution-v1.json')]
plan['skeptical_review']=[]
plan['trajectory_evaluation']=[pin(C+'trajectory-evaluation-v1.json'),pin(C+'trajectory-manifest-v1.json')]
plan['required_root_inputs']=['Fresh independent review and resolved repairs with exact accepted package pins.',
 'Actual receiver-local mathematical admission and published typed record IDs.',
 'Root final feedback dispositions: required x01 must be answered; reassess k09 trace and moving prerequisites after review.',
 'Once-counted actual protected implementation effort including review/integration, at least25%.',
 'Updated complete successor and watch additions from the actual closure gate.']
plan_pin=write('closure-plan-candidate-v1.json',plan)
summary=dict(schema='Theory442AdvisoryFinalSummary-v1',status='AUTHOR-FROZEN-REVIEW-PENDING',
 feedback_disposition=disp_pin,successor=succ_pin,backlog=back_pin,closure_plan=plan_pin,
 feedback_questions=35,proposed_addressed=26,proposed_partial=1,proposed_pending=8,
 unfinished_optional_questions=8,required_review_blocker='t442-feedback-x01',
 active_parents=3,facets=19,deferred_commitments=275,
 installed_events=0,root_mathematical_admission=False,automatic_promotions=0)
write('manifest-v1.json',summary)
print(json.dumps(summary,indent=2))
