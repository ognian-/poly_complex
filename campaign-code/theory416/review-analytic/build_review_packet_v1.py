"""Freeze the completed independent mathematical advisory review."""
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent
def pin(p):
    p=Path(p);b=p.read_bytes();return {'path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
bounded=json.loads((D/'shape-repair-bounded-output-v1.json').read_text())
claims=[
 ('actual-quantum-CP-floor-all-positive-times','ACCEPT','Exact independent head rates plus written Kraus/Dyson comparison; arbitrary finite ancillas; original physical clock separate.'),
 ('actual-quantum-complete-upper-iff-t-greater1','ACCEPT','Independent Choi dimension controls and all-level Bell divergence; scalar threshold1/2 is distinct.'),
 ('original-L2-cable-extension-obstruction','ACCEPT','Independent beta-integral correction norm and boundary layers; same rho is actually nonclosable. Graph metric remains available.'),
 ('original-bidomain-short-sample','ACCEPT','Alternative unshifted Taylor40 and row-norm remainder confirms negative1/20 and positive1/10 on exact same B; integer sample clock only.'),
 ('real-shape-selected-Mellin','ACCEPT_WITH_QUALIFICATION','Positive compact transform and outward enclosures accepted. v1 error parameter is normalizer accuracy, not final moment accuracy. General q remains written.'),
 ('observation-side-local-inverse','ACCEPT','Correct actual Gamma observer, k2 score and Euler shear; q16623/31250; local image condition only, not all81-chart selection.'),
 ('actual-NPT-line-descent','ACCEPT_WITH_QUALIFICATION','Step1e-7 is positive NPT descent. All four larger displayed steps stay positive and are PPT; none is a positivity failure.'),
 ('actual-AF-five-grade-complete-entropy','ACCEPT','Five-unitary conditional expectation gives sharp log5, including arbitrary finite ancillas, doublezero grade and actual invariant PF reference.'),
 ('recorder-reachable-continuation','ACCEPT_WITH_QUALIFICATION','Changed13x7 run and tampered-history rejection pass. Report final post-validation as well as initial pre-validation work.'),
 ('predictable-fresh-bits-and-atomic-output','ACCEPT','Independent adjacent11 stop/cap4 three-bit conditional law; iid premise remains supplied. Finite halting output cannot be atomless.'),
 ('actual-genus2-Eplus-period-trace-residue','ACCEPT','Independent rational quotient, branch multiplicity, residue squares and local-infinity cup3; pullback6. No original Work2 marking or Ext producer.'),
 ('strict-final-error-service-v2','ACCEPT_WITH_BOUNDED_DOMAIN','Code enforces exact returned interval radius<=target. Difficult original case refuses; bounded independent better-conditioned probe outcome is '+bounded['row']['status']+'.')
]
out={'schema':'Theory416IndependentAnalyticReview-v1','status':'COMPLETE_ADVISORY_REVIEW_PENDING_ROOT_ADJUDICATION','baseline_commit':'7c807857bdd7599e5dfa78b44e7c5b85667e61e2','role':'fresh skeptical exact mathematical reviewer','automatic_promotions':0,'atlas_mutations':0,'grammar_mutations':0,'commits_created':0,'native_composable':False,'formal_verification':False,'claims':[{'id':i,'recommendation':s,'scope':t}for i,s,t in claims],
 'rejected_promotions':['v1 request absolute_error as an unqualified final moment error guarantee','claim that the four larger published NPT line steps failed positivity','initial validation_source_steps as total validation work','graph metric as original L2 bounded representation or physical-state intertwiner','source proximity or consumer multiplicity as independent proof or native execution'],
 'new_independently_reconstructed_corollary':{'claim':'rho(E00) on the original L2 domain is nonclosable','proof':'f_n tends to0 while rho(E00)f_n tends to a fixed nonzero correction of squarednorm1453903301/1600967592','root_adjudication_required':True,'automatic_promotion':False},
 'evidence':{p:pin(D/p)for p in ['review-v1.md','independent_checks_v1.py','independent-checks-output-v1.json','npt_minor_review_v1.py','npt-minor-review-output-v1.json','source-verification-v1.json','review_shape_repair_v1.py','shape-repair-review-output-v1.json','shape-review-budget-v1.json','review_shape_repair_bounded_v1.py','shape-repair-bounded-output-v1.json']},
 'reviewed_primary':{p:pin(D.parent/'analytic'/p)for p in ['advisory-packet-v1.json','primary-proofs-v1.md','seal-v1.json','packet-validation-v1.json','service-candidates-v1.json']},
 'source_credit':{'five_actual_windows_read_and_hash_verified':True,'source_theorems_automatically_transferred':False,'new_stable_paper_mechanism':'positive Gamma integral/Tonelli on actual Thorin selected moment, not the stable law theorem','prior_mechanisms':'Choi, deRham, conditional entropy/BKM and recorder retain original and historical source credit','reading_only_execution_credit':0,'generated_consumers_independent_families':False},
 'remaining':['root all-consumer and all-commitment substantive coverage adjudication','native mathematical service composition','actual original L2/PF/physical state and common-clock intertwiners','general and complex Mellin certificates and bounded normalizer improvements','larger inverse domains and actual Fisher metric','native iid/adaptive stream control and infinite-real completion','original Work2 marking, crossExt transitions, d2 and semiregularity'],
 'scope_limit':'Independent mathematical family review, not one independent experiment per propagated consumer; no parent commitments closed.'}
(D/'advisory-packet-v1.json').write_text(json.dumps(out,indent=2)+'\n')
seal={'schema':'Theory416IndependentAnalyticReviewSeal-v1','automatic_promotions':0,'files':[pin(p)for p in sorted(D.iterdir())if p.is_file()and p.name!='seal-v1.json']}
(D/'seal-v1.json').write_text(json.dumps(seal,indent=2)+'\n')
print('PASS sealed complete independent mathematical review')
