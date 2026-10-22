#!/usr/bin/env python3
"""Record the bounded trajectory-lane evaluation without manufacturing samples."""
from pathlib import Path
from hashlib import sha256
import json

R=Path(__file__).resolve().parents[3]
BASE='campaign-code/theory442/continuity/'
def pin(path):
 b=(R/path).read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def write(path,obj):
 p=R/path;b=(json.dumps(obj,indent=2,sort_keys=True)+'\n').encode()
 assert not p.exists() or p.read_bytes()==b,'Use an additive version: '+path
 if not p.exists():p.write_bytes(b)
 return pin(path)

catalog=json.loads((R/(BASE+'feedback-question-supplement-v1.json')).read_text())
families=[dict(family_id='t435-k3-paper-family',lineage_cluster='k3',
              feedback_questions=[q['question_id'] for q in catalog['questions'] if 'k3-explicit' in q['commitment_id']],
              question='How do exact prior-art matches and standalone proof obligations change the claim positioning and executable receiver guards?',
              candidate_actions=['Verify explicit source substitutions','Keep marking and arithmetic twist obligations distinct','Repair standalone proof dependencies'],
              decisive_controls=['Reject formula novelty from a matching known resolvent','Do not infer rational isomorphism from complex Torelli']),
          dict(family_id='t435-octic-paper-family',lineage_cluster='octic-moving',
              feedback_questions=[q['question_id'] for q in catalog['questions'] if 'octic-orbit' in q['commitment_id']],
              question='Can an external reader reconstruct ambient integrality and global scheme-theoretic identities from the supplied package?',
              candidate_actions=['Compare closest sextic source','Check actual period lattice and topological duals','Supply polynomial membership witnesses and portable inputs'],
              decisive_controls=['Internal Gram pairing does not establish ambient integrality','Matching Hilbert data does not establish ideal equality']),
          dict(family_id='t435-moving-paper-family',lineage_cluster='octic-moving',
              feedback_questions=[q['question_id'] for q in catalog['questions'] if 'curved-octic' in q['commitment_id']],
              question='Which moving claims become independently meaningful once the actual graph, parameter functions and branch definitions are supplied?',
              candidate_actions=['Bind exact finite cover and marked graph','Separate central, selected moving and pointwise bounds','Retain incomplete source-divisor and singular prerequisites'],
              decisive_controls=['A repository link is not a definition in the supplied attachment','Invariant Betti class does not prove individual cycle descent'])]
for f in families:
 f.update(schema='Theory442FeedbackTrajectoryPlan-v1',baseline_commit='abfb7bb139f7a5cc0d6dd82949624748112bde51',
          inherited_family_exposed=True,native_action_ast=None,execution_observed=False,
          source_context='Full manuscript feedback and previous conclusions exposed before these records.',
          training_eligible=False,automatic_promotions=0)
plans_pin=write(BASE+'trajectory-feedback-plans-v1.json',dict(schema='Theory442FeedbackTrajectoryPlans-v1',
 status='PLANNED-CORRECTION-TRACES-NOT-EXECUTED-TRAJECTORIES',feedback_supplement=pin(BASE+'feedback-question-supplement-v1.json'),
 records=families,automatic_promotions=0))
evaluation=dict(schema='Theory442TrajectoryEvaluation-v1',status='NO-JUSTIFIED-LEARNED-ACTION-BOUNDED-LANE-EVALUATION',
 protocol=pin('atlas-trajectory-synthesis-protocol.md'),
 predecessor_evaluation=pin('campaign-code/theory441/policy/trajectory-evaluation-v1.json'),
 feedback_supplement=pin(BASE+'feedback-question-supplement-v1.json'),planned_correction_traces=plans_pin,
 recurring_minimum='Compact no-change receipt after evaluating applicability; existing-family manuscript corrections supply no clean learned-policy experiment.',
 mathematical_families=3,correlated_lineage_clusters=2,raw_feedback_subquestions=35,
 executed_new_trajectory_records=0,canonical_new_training_records=0,new_independent_families=0,
 effective_sample_size_for_learned_evaluation=0,captured_native_action_steps=0,
 canonicalization='All feedback subquestions, manuscript versions, supplements and hostiles belong to three already-exposed ancestral families; octic and moving remain correlated. File and question counts are not sample counts.',
 leakage_audit=dict(prior_family_exposure=True,expected_answers_exposed_in_feedback=True,
                   blind_predictive_collection=False,corpus_reading_status='No new source challenge performed by this continuity lane before benchmark freeze.',
                   training_features_exported=False,conclusion='Do not use corrected manuscript feedback as a clean prediction target or independent example.'),
 temporal_holdout=dict(status='NOT-AVAILABLE',score=None,reason='No predeclared temporal split; prior campaign and full feedback already visible.'),
 whole_lineage_holdout=dict(status='NOT-AVAILABLE',score=None,reason='All three ancestral families are exposed; the moving family is correlated with the octic.'),
 hostile_abstention=dict(status='NO-LEARNED-POLICY-EVALUATED',score=None,
                        planned_deterministic_controls=[control for f in families for control in f['decisive_controls']],
                        qualification='Any later exact rejection is receiver-checker behavior, not learned abstention.'),
 useful_partial_constructions=dict(status='NO-NEW-EXECUTION-CLAIMED-BY-THIS-RECEIPT',
                                  qualification='Actual source adapters and paper repairs must be credited to their separately pinned reviewed outputs.'),
 equal_checker_budget_comparison=dict(status='NOT-RUN',budget=None,learned_score=None,symbolic_score=None,
                                     reason='No trained ranker, clean holdout or prospective equal-budget comparison was justified.'),
 model_update=False,training_run=False,return_conditioning=False,reinforcement_training=False,
 readiness_gate_opened=False,weights_created=0,canonical_dataset_installation=False,
 authority='Read-only lane applicability evaluation, not mathematical promotion or execution of deferred research.',
 deferred_execution_credit=0,automatic_promotions=0,
 reopening_conditions=['A genuinely withheld receiver or lineage with predeclared equal checker budgets.',
                       'Canonical typed AST/state hashes and deterministic execution of proposed actions.',
                       'Enough independent families for the proposed model capacity and root-adjudicated outcomes.'])
ref=write(BASE+'trajectory-evaluation-v1.json',evaluation)
write(BASE+'trajectory-manifest-v1.json',dict(schema='Theory442TrajectoryManifest-v1',status='BOUNDED-NO-TRAINING-EVALUATION',
 artifacts=[pin(str(Path(__file__).relative_to(R))),plans_pin,ref],new_training_examples=0,
 effective_sample_size_for_learned_evaluation=0,automatic_promotions=0))
print(json.dumps(dict(status=evaluation['status'],receipt=ref),indent=2))
