#!/usr/bin/env python3
"""Prepare advisory Theory442 continuity artifacts; never install canonical data."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
BASE = 'campaign-code/theory442/continuity/'
BASELINE = 'abfb7bb139f7a5cc0d6dd82949624748112bde51'
K = 'paper-detour-k3-explicit-nikulin-abelian-bridge'
O = 'paper-detour-octic-orbit-lattice-marking'
M = 'paper-detour-curved-octic-integral-descent-extension'


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    data = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(data), sha256=sha256(data).hexdigest())


def write(path, value, raw=False):
    target = ROOT / path
    data = value if raw else (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + '\n').encode()
    target.parent.mkdir(parents=True, exist_ok=True)
    assert not target.exists() or target.read_bytes() == data, 'Choose additive version: ' + path
    if not target.exists():
        target.write_bytes(data)
    return pin(path)


prior_path = 'campaign-code/theory441/continuity/staged-v1/successor-execution-scope.json'
receipt_path = 'campaign-code/theory441/continuity/staged-v1/closure-gate-receipt.json'
backlog_path = 'theory441-discovery-backlog-v1.json'
prior, backlog = read(prior_path), read(backlog_path)
feedback_pins = {}
for paper in ('k3', 'octic'):
    feedback_pins[paper] = write(BASE + 'inputs/' + paper + '-feedback.md',
                               (Path('/home/ogi-agent/tmp') / (paper + '-feedback.md')).read_bytes(), raw=True)

# These are subquestions of existing completion predicates, not new parent
# registrations and not assertions that external feedback is already verified.
specs = [
 ('K01',K,'object-level-prior-art','required-revision','Attribute the Hoshi–Miyake pairing resolvent and verify its exact dense-open substitution.','Exact polynomial identity, domain exclusions and geometric application distinguished from the source formula.'),
 ('K02',K,'object-level-prior-art','required-revision','Attribute Cardona–Quer genus-two and elliptic quotient families with exact parameter and j-invariant comparison.','Checked substitutions retain arithmetic twists and marked torsion as separate obligations.'),
 ('K03',K,'geometric-integral-marking','required-revision','Lead with the actual correspondence, index-three extension and monodromy-selected torsion line.','Introduction and theorem state the precise marked integral result; known ingredients have a comparison table.'),
 ('K04',K,'geometric-integral-marking','required-revision','Isolate the monodromy-selection argument as a reusable, hypothesis-explicit lemma.','Proof identifies the selected extension rather than relying on determinant equality.'),
 ('K05',K,'nonisogeny-versus-CM-and-rank-jump','required-revision','State the persistent-local-system and orthogonal-complement argument across smooth rank jumps separately.','No generic rank-four transcendental lattice is assigned to every CM fibre.'),
 ('K06',K,'field-descent','required-revision','Make the lisse H2 argument from generic isomorphism to specialization explicit.','Good reduction and smooth proper family hypotheses justify the specified arithmetic nonisomorphism.'),
 ('K07',K,'actual-Nikulin-and-Kummer-equations','required-revision','Spell out linear disjointness and invariant field generation in the product-cover proof.','Actual full invariant field is identified, not only an equation satisfied by an invariant.'),
 ('K08',K,'object-level-prior-art','required-revision','Supply a portable K3 manuscript, literature comparison and independently runnable exact supplement.','No inaccessible repository-relative dependency is essential to the supplied proof package.'),
 ('K09',K,'field-descent','persistent-extension','Explain the a=2,p=5 arithmetic discrepancy through divisor and transcendental Frobenius contributions.','Verify the common transcendental trace claim and actual divisor traces before using 70-30=5(14-6).'),
 ('K10',K,'actual-Nikulin-and-Kummer-equations','persistent-extension','Generalize the attributed sextic construction to two smooth marked Tate-form elliptic curves.','Prove generic field generation, retain degeneracy/field/kernel guards, provide changed valid input and hostile cases, and compare prior art.'),
 ('K11',K,'field-descent','persistent-extension','Compute fuller divisor Galois action, a sufficient isomorphism field and residual descent data.','Actual divisor representation and marked comparison over the claimed field; unequal point counts alone do not settle all Kummer presentations.'),
 ('K12',K,'actual-Nikulin-and-Kummer-equations','persistent-extension','Construct an explicit coordinate isomorphism over a sufficient extension.','Verify actual maps and markings; absence of this optional extension is not a gap in the complex Torelli proof.'),
 ('K13',K,'object-level-prior-art','required-revision','Assess novelty of the combined marked integral identification and arithmetic example.','Bounded exact primary comparison; no priority certification from absent hits or reviewer agreement.'),
 ('O01',O,'actual-full36-integral-Gram-and-saturation','required-revision','Lead the central paper with rank-36 ambient saturation and rank-37 integral algebraic realization.','Theorem dependency hierarchy separates main results from corollaries and classical rational algebraicity.'),
 ('O02',O,'actual-full36-integral-Gram-and-saturation','required-revision','Use the rank-eight Fourier/unit-dual calculation and b000/2 obstruction as the accessible conceptual entry.','Explain why internal Gram integrality cannot replace pairing against integral topological duals.'),
 ('O03',O,'object-level-prior-art-and-source-priority','required-revision','Add the Braun–Fortin–Lopez Garcia–Villaflor Fermat-sextic comparison.','Compare actual nonlinear equations, integral-period methods, exact integral versus localized conclusions, and remaining octic contribution.'),
 ('O04',O,'object-level-prior-art-and-source-priority','required-revision','Preserve Aoki–Shioda, Degtyarev–Shimada and Aljovin–Movasati–Villaflor attribution.','Known rational algebraicity, fixed-partition primitivity and general period/Smith methods are not presented as new.'),
 ('O05',O,'actual-full36-integral-Gram-and-saturation','required-revision','Package global linkage, saturation and ideal-equality witnesses as independently checkable identities.','Explicit polynomial inputs and ideal membership/equality witnesses; degrees and Hilbert polynomials alone do not suffice.'),
 ('O06',O,'full-arithmetic-action-and-original-marking','required-revision','Supply the exact cycle lists, matrices, field conventions and short verifier.','Reconstruct period and arithmetic factors; verify the 26/28-term sparse witnesses when retained.'),
 ('O07',O,'full-arithmetic-action-and-original-marking','required-revision','Explain denominator eight relative to the preferred original marking.','State the integral lattice position and why the marking is natural; do not call the denominator basis invariant.'),
 ('O08',O,'integral-Chow-field-descent-and-equivalence','required-revision','Keep norm-image and full rational Chow-descent claims distinct.','Explain the restricted quotient, old index256 and plane-partition index16/index2 without asserting full descent obstructions.'),
 ('O09',O,'actual-full36-integral-Gram-and-saturation','persistent-extension','Explain structurally the unit period Smith factors and Gram-factor multiplicities.','Give a verified integral module/Fourier argument or retain the precise missing input; a conceptual generalization is optional for this paper.'),
 ('O10',O,'full-arithmetic-action-and-original-marking','persistent-extension','Identify the actual integral representation behind arithmetic fixed lattices and norm Smith factors.','Compare tensor augmentation modules and Tate norm cokernels on the actual receiver rather than by analogy.'),
 ('O11',O,'other-Hodge-character-spans','persistent-extension','Determine mixed integral gluing between residual and plane sectors.','Compute simultaneous ambient periods; primitivity of constituents does not imply primitivity of their sum.'),
 ('O12',O,'object-level-prior-art-and-source-priority','required-revision','Present the degree128 surface and Chow identity as geometry supporting the integral theorem.','Make the boundary-corrected Chow relation explicit without using large degree alone as novelty evidence.'),
 ('M01',M,'field-and-cover-descent-with-sheet-choices','required-revision','Move the moving-family material into a clearly scoped companion treatment.','The central octic theorem is self-contained; all existing moving results remain accessible and no pending facet disappears.'),
 ('M02',M,'field-and-cover-descent-with-sheet-choices','required-revision','Define u,u_t,v,w, finite cover, branch and parameter exclusions directly.','A reader can reconstruct the precise object without repository history.'),
 ('M03',M,'ambient-integral-plane','required-revision','Supply the actual degree-six isogeny, source graph, marked Hodge exhaustion and flat moving-plane prerequisites.','Companion theorem dependencies are explicit and sufficient; missing geometry is not described as merely an absent matrix.'),
 ('M04',M,'realizable-denominator-bound-and-optimality','required-revision','Separate selected 16-term bound128 construction, pointwise bound4096, central denominator8 and their distinct hypotheses.','No optimality or global integral moving cycle claim is inferred from these different bounds.'),
 ('M05',M,'field-and-cover-descent-with-sheet-choices','required-revision','Verify cycle-level quadratic descent on the actual support-stabilized recipe.','Retain distinction between descent of the total cycle, individual seed, invariant Betti class and integral Chow descent.'),
 ('M06',M,'realizable-denominator-bound-and-optimality','persistent-extension','Seek integral source divisor realization and improved moving bounds.','Use actual marked source classes and divisor equations; preserve the current obstruction domain.'),
 ('M07',M,'singular-specialization','persistent-extension','Retain singular specialization and other branch extensions with their own geometric prerequisites.','Regular or semistable models and marked specialization maps are required; local monodromy is insufficient.'),
 ('X01',K,'object-level-prior-art','required-revision','Obtain fresh whole-package review with precisely the files supplied to a reader.','Reviewer checks a portable package; internal repository access cannot silently repair the attachment.'),
 ('X02',O,'object-level-prior-art-and-source-priority','required-revision','Remove internal dossier terminology and make the standalone paper hierarchy legible.','Objects are directly defined or have a precise accessible companion citation; retained history remains in the repository.'),
 ('X03',M,'ambient-integral-plane','required-revision','Treat optional strengthening as persistent frontier, separate from bounded manuscript-finalization exit criteria.','All recommendations are carried with completion tests; no coordinate-map, broad descent or generalization quota blocks the focused papers.'),
]
questions = []
for qid, cid, facet, disposition, question, completion in specs:
    paper = 'k3' if cid == K else 'octic'
    questions.append(dict(question_id='t442-feedback-' + qid.lower(), commitment_id=cid,
                         facet=facet, disposition=disposition, question=question,
                         completion_test=completion, status='pending-root-investigation',
                         origin=[feedback_pins[paper]], new_parent_registration=False,
                         mathematical_claim_accepted=False, optional_extension_is_exit_prerequisite=False))
catalog = dict(schema='Theory442FeedbackQuestionSupplement-v1', status='ADVISORY-PINNED-DISCUSSION-QUESTIONS',
               baseline_commit=BASELINE, inherited_backlog=pin(backlog_path), feedback=feedback_pins,
               accepted_assessment='The user authorized execution of the recommendations: sharpen the K3 marked-integral paper, focus the octic on ambient saturation and arithmetic action, make portable proof packages and retain the moving work in a self-contained companion treatment. Optional mathematical extensions remain persistent successors.',
               questions=questions, question_count=len(questions), new_parent_registrations=0,
               inherited_parent_count=3, inherited_facet_count=19, inherited_deferred_count=275,
               registration_rationale='Every item refines an existing registered parent completion predicate and inherited facet. This supplement conserves explicit subquestions without duplicating parent commitments; no external feedback claim is automatically promoted.',
               automatic_promotions=0)
catalog_pin = write(BASE + 'feedback-question-supplement-v1.json', catalog)

supp = read('campaign-code/theory441/continuity/paper-finalization-supplement-v1.json')
supp.update(schema='Theory442PaperFinalizationScopeSupplement-v1',
            complete_return_frontier=prior['conservation_scope'],
            user_authorization='The user explicitly requested the next campaign to execute the accepted assessment of both saved manuscript feedback reports. This authorizes revisions, source-to-execution work and review; it is not paper acceptance or external submission.',
            exit_criterion='Deliver two focused, portable main paper packages and a precise companion treatment of moving material, with exact closest-source comparisons and fresh review. Correct or narrow unsupported claims; do not require every optional mathematical extension.',
            feedback_question_supplement=catalog_pin,
            companion_treatment_count=1,
            authorized_deferral='The user-authorized paper detour preserves every inherited facet. Optional new research is retained as persistent extension and is not a manuscript-finalization prerequisite.')
by_id = {entry['commitment_id']: entry for entry in backlog['active']}
treatments = []
for cid, entry in by_id.items():
    for facet in entry['facets']:
        related = [q['question_id'] for q in questions if q['commitment_id']==cid and q['facet']==facet['facet']]
        treatments.append(dict(commitment_id=cid, facet=facet['facet'],
                               inherited_facet=deepcopy(facet), feedback_question_ids=related,
                               paper_treatment='actual proof/source/package investigation where affected; preserve remaining extension',
                               new_mathematical_execution_claimed=False, parent_closed=False))
supp['facet_treatment'] = treatments
supp_pin = write(BASE + 'paper-finalization-supplement-v1.json', supp)

gate = (ROOT/'campaign-code/theory441/continuity/detour_gate_v1.py').read_text()
gate = gate.replace('Theory442','Theory443').replace('Theory441','Theory442').replace('Theory440','Theory441')
gate = gate.replace('theory441','theory442').replace('theory440','theory441')
gate = gate.replace('2246097296b07748421a7ec2ed75a1cb97920a8e',BASELINE).replace('6073','6077')
for key, value in [('PRIOR',pin(prior_path)),('PRIOR_RECEIPT',pin(receipt_path)),('BACKLOG',pin(backlog_path))]:
    gate=re.sub(r'^'+key+r' = .*$',key+' = '+repr(value),gate,flags=re.M)
gate=gate.replace("all(6066 in sequences and 6070 in sequences for sequences in scope['inherited_deferred_watch_changes'].values())", "all(6066 in sequences and 6070 in sequences and 6074 in sequences for sequences in scope['inherited_deferred_watch_changes'].values())")
gate=gate.replace('Lost inherited producer changes6066/6070','Lost inherited producer changes6066/6070/6074')
needle="    need(scope['activated_from_deferred_watch_changes'] ==\n"
addition="""    feedback = decode(read_pin(root, supplement['feedback_question_supplement']))
    need(feedback['schema'] == 'Theory442FeedbackQuestionSupplement-v1' and
         feedback['question_count'] == len(feedback['questions']) and
         len({q['question_id'] for q in feedback['questions']}) == len(feedback['questions']),
         'Missing or duplicate feedback subquestions')
    need(all((q['commitment_id'], q['facet']) in expected_facets and
             q['new_parent_registration'] is False and
             q['mathematical_claim_accepted'] is False and
             q['optional_extension_is_exit_prerequisite'] is False
             for q in feedback['questions']), 'Feedback changed parent/facet or promotion boundary')
    need({q['question_id'] for q in feedback['questions']} ==
         {qid for f in supplement['facet_treatment'] for qid in f['feedback_question_ids']},
         'Accepted feedback disappeared from facet treatment')
"""
assert needle in gate
gate=gate.replace(needle,addition+needle)
gate_pin=write(BASE+'detour_gate_v1.py',gate.encode(),raw=True)

contract=read('campaign-code/theory441/continuity/prospective-contract-v1.json')
contract.update(schema='Theory442ProspectiveContinuityContract-v1', scope_id='theory442-paper-detour',
                baseline_commit=BASELINE, paper_finalization_supplement=supp_pin,
                inherited_facet_handoff=pin('campaign-code/theory441/root/facet-handoff-v1.json'),
                user_authorization=supp['user_authorization'],
                mathematical_scope='Execute the accepted feedback on K3 and octic papers: exact source attribution; marked integral theorem clarity; independently runnable linkage and lattice certificates; central octic theorem hierarchy; self-contained moving companion; source-to-receiver typed constructions and skeptical package review. Preserve all optional extensions and the complete return frontier.')
contract['canonical_summary'].update(events=6077,source='Reviewed Theory441 closure: 6077 events, 492 commitments, 214 closed and 278 pending = 3 active + 275 deferred.')
for cid,entry in by_id.items():
    contract['active_commitments'][cid]['facets']=deepcopy(entry['facets'])
    contract['active_commitments'][cid]['feedback_question_ids']=[q['question_id'] for q in questions if q['commitment_id']==cid]
contract['baseline_pins']=[pin(p) for p in ['AGENTS.md','research-continuity-protocol.md','benchmark-halo-protocol.md','corpus-observatory.md','atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',prior_path,receipt_path,backlog_path,'planning/after-theory441/mathematical-scope-v1.json','theory441-search-current-v2.json','theory441-search-manual-v2.md']]
contract['success_criteria'][0]='Produce two focused independently readable main manuscript packages and a self-contained or explicitly bounded moving companion, with essential definitions in text and portable computational proof dependencies.'
contract['success_criteria'].append('Account for every feedback subquestion as addressed, narrowed with evidence, or persistent extension; distinguish attachment completeness from availability somewhere in the repository.')
contract['protected_effort'].update(planned_total_units=16,planned_source_to_execution_units=6,planned_fraction=0.375,
 allocation=[dict(task='K3 exact Hoshi–Miyake and Cardona–Quer adapters and guarded reusable quotient checker',units=3,source_to_execution_units=3),dict(task='Octic exact integral-period and global linkage certificate adapters with changed-input and hostile checks',units=3,source_to_execution_units=3),dict(task='Moving companion definitions and prerequisite mathematical audit',units=5,source_to_execution_units=0),dict(task='Independent review, corrected integration, trajectory evaluation and necessary engineering',units=5,source_to_execution_units=0)],
 source_portfolio=['Hoshi–Miyake pairing resolvent and Cardona–Quer parameter/quotient comparison on the actual marked K3 receiver.','Fermat-sextic/AMV/Villaflor period-integrality methods on the actual octic receiver, with exact linkage membership/equality verification.'])
contract['protected_effort']['root_effort_plan'] = pin('campaign-code/theory442/root/effort-plan-v1.json')
contract_pin=write(BASE+'prospective-contract-v1.json',contract)
scope=deepcopy(prior)
scope.update(scope_id='theory442-paper-detour',baseline_commit=BASELINE,
 previous_reviewed_successor=pin(prior_path),previous_closure_receipt=pin(receipt_path),
 continuation_gate=gate_pin,continuation_gate_required=False,
 inherited_facet_backlog=pin(backlog_path),prospective_contract=contract_pin,
 continuation_notice='Theory442 feedback-revision opening requires root admission; complete prior commitments and explicit feedback subquestions are conserved.')
scope_pin=write(BASE+'execution-scope-v1.json',scope)
template=read('campaign-code/theory441/continuity/closure-plan-template-v1.json')
template.update(schema='Theory442DetourClosureRootPlan-v1',opening_scope=scope_pin,
 expected_manifest=scope['opening_prefix']['manifest'],successor_scope_id='theory443-paper-detour',
 feedback_question_supplement=catalog_pin)
write(BASE+'closure-plan-template-v1.json',template)
stage=(ROOT/'campaign-code/theory441/continuity/stage_closure_v1.py').read_text().replace('Theory441','Theory442').replace('theory441','theory442')
write(BASE+'stage_closure_v1.py',stage.encode(),raw=True)
write(BASE+'opening-engineering-receipt-v1.json',dict(schema='Theory442ContinuityEngineering-v1',
 status='ADVISORY-ROOT-REVIEW-REQUIRED',baseline_commit=BASELINE,opening_scope=scope_pin,
 feedback_question_supplement=catalog_pin,new_parent_registrations=0,new_ledger_events=0,
 active_parents=3,inherited_facets=19,deferred_commitments=275,
 authority='Conservation and consistency only. No mathematical execution, proof or paper acceptance is inferred.',automatic_promotions=0))
print(json.dumps(dict(status='ADVISORY-OPENING-PREPARED',scope=scope_pin,questions=len(questions),ledger_events_installed=0),indent=2))
