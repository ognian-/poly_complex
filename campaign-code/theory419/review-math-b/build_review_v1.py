from pathlib import Path
import json,hashlib
D=Path(__file__).parent
def pin(p):
    p=Path(p);b=p.read_bytes()
    return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
families=[
 ('work2-polar','INDEPENDENT-EXACT-RECONSTRUCTION','Exact positive polar, Riemann and period identities on retained lattice; changed anisotropic metric; original geometric comparison remains.'),
 ('central-quotient-CM','INDEPENDENT-EXACT-RECONSTRUCTION-AND-WRITTEN-FAMILY','98 primitive vector controls, integral isogenies and pulled-back polarization; general family follows quaternion and primitive Smith argument; changed receiver.'),
 ('signed-strand21','INDEPENDENT-EXACT-RECONSTRUCTION','All four integral homotopy identities, independent d4 kernel and six changed fillers; no uniform-strand or geometric cup transfer.'),
 ('heisenberg-all-arity','WRITTEN-PROOF-REVIEW','Ordinary integral existence follows cd3 and closed obstruction; explicit Catalan all-arity formula remains a conjecture; no local-system or norm transfer.'),
 ('Q8-integral-cocycles','WRITTEN-PROOF-AND-CODE-REVIEW','Bockstein and central-edge argument valid under retained original presentation descent and four-class calculation; random words alone do not prove descent.'),
 ('full120-induced-module','INDEPENDENT-EXACT-RECONSTRUCTION-AND-WRITTEN-SHAPIRO','Different coset transversal with216000 action checks and1800 coordinate comparison checks; rank120 donor changes rank8 receiver; same-rank and geometric maps remain.'),
 ('Blanchet-central-adapter','INDEPENDENT-EXACT-ADAPTER-CHECK','Indices2 and4 checked; NS pairing orientation delegated to mathA; configuration local systems and tethers absent.'),
 ('AS3-deck','REVIEWED-EXACT-MOD9-WITH-INDEPENDENT-CUP','Independent rational cup and matrix identities; reviewed pole/precision argument; no independent second Hensel solver, no global Z3 norm theorem or proper lift.'),
 ('AS3-trivial-target-obstruction','WRITTEN-EXACT-MOD9-PROOF','XT=X and norm zero imply3X=0, hence zero mod3; nontrivial target deck reopens.'),
 ('W3-coefficients','SOURCE-HYPOTHESIS-AND-WRITTEN-CODE-REVIEW','Square-zero coefficient kernel and Frobenius twists valid; no positive-degree forms/d/PD/Nygaard/solid identification.'),
 ('conditional-NPT','INDEPENDENT-EXACT-AND-BALL-RECONSTRUCTION','Original exact marked state reused; independent evaluator confirms positive floor, full-direction derivative, strict conditional descent, exact trace/positivity/NPT. Source constant includes extra factor1/2.'),
 ('general-complex-Mellin','WRITTEN-CERTIFICATE-REVIEW-AND-INDEPENDENT-KERNEL-CONTROLS','Absolute-Fubini reduction and finite-tail bounds valid; two changed direct quadratures and crossing-ball guard independently checked; no second full clock Arb certification.'),
 ('augmented-cable','WRITTEN-PROOF-AND-INDEPENDENT-EXACT-RECONSTRUCTION','Independent Hermite solves and changed matrix units; 648-dimensional forgetful kernel and changed topology remain; no old L2 repair or common source clock.'),
 ('physical-no-go','INDEPENDENT-SYMBOLIC-RECONSTRUCTION','Conservative momentum curl independently reproduces both restricted obstruction coefficients; nonzero quadratic-y and general time-dependent fractional families remain.'),
 ('cyclic-forward-memory','WRITTEN-PROOF-REVIEW','Actual cyclic orbit Gram and forward rank3 dilation valid under original unitary input; full shear/source action and uniform dimension theorem absent.'),
 ('quota-recorder','INDEPENDENT-DIRECT-HISTORY-RECONSTRUCTION','1914 source instructions,3613270 exact recorder count and complete actual12+12 output verified;160 changed input prefixes; external iid law and global source allocation retained.'),
 ('observer-Fisher-noise','BLOCKED-PENDING-APPEND-ONLY-CORRECTION','Fisher positivity and Gaussian tails valid; v2 uses preconditioned radius as a raw radius, so inverse-noise interpretation fails.')
]
inputs=[
 'campaign-code/theory419/analytic/advisory-packet-v2.json',
 'campaign-code/theory419/analytic/advisory-packet-v1.json',
 'campaign-code/theory419/analytic/primary-proofs-v1.md',
 'campaign-code/theory419/analytic/proposed-records-v1.json',
 'campaign-code/theory419/analytic/observer-noise-qualification-v1.json',
 'campaign-code/theory419/analytic/observer-fisher-guard-output-v2.json',
 'campaign-code/theory419/integral-history/advisory-v2.json',
 'campaign-code/theory419/integral-history/derivations-v1.md',
 'campaign-code/theory419/integral-history/proposed-records-v1.json',
 'campaign-code/theory419/integral-history/late-observer-adoption-v1.json',
 'campaign-code/theory419/root/marking/full120-induced-module-output-v1.json',
 'campaign-code/theory419/root/marking/full120-induced-module-derivation-v1.md',
 'campaign-code/theory419/analytic/source-read-receipts-v1.json',
 'campaign-code/theory419/integral-history/source-to-execution-v1.json',
 '../poly-assist/sources/arxiv/2609.15902v1/source/main.tex',
 '../poly-assist/sources/arxiv/2609.22952v1/source/Stable_rv_Products_2026.tex',
 '../poly-assist/sources/arxiv/2609.19560v1/source/main_arxiv.tex',
 '../poly-assist/sources/arxiv/2609.21620v1/source/lidskii-generalization-ELA.tex',
 '../poly-assist/sources/arxiv/2609.30236v1/source/global-frobenius.tex',
 'campaign-code/theory402/integral-history/hesselholt-text-v1.txt',
 '../openai/math/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/build/main.tex',
]
outputs=[D/'review-v1.md',D/'independent-exact-output-v2.json',D/'analytic-independent-output-v2.json',D/'npt-independent-output-v2.json',D/'physical-independent-output-v1.json',D/'recorder-independent-output-v1.json']
out={'schema':'Theory419IndependentMathBReview-v1','status':'BLOCKED-ONLY-OBSERVER-INVERSE-NOISE-QUALIFICATION','advisory_only':True,'root_adjudication_required':True,'automatic_promotions':0,'native_additions':0,'formal_additions':0,'whole_parent_closures':0,'inputs':[pin(p) for p in inputs],'evidence':[pin(p) for p in outputs],'families':[dict(family=a,authority=b,boundary=c) for a,b,c in families],'blocking_corrections':[{'family':'observer-Fisher-noise','affected_test_ordinals':[8,13,14,35,41,49,64,65,70],'failed_inequality':'N eta <= r/2 with N16623, r=1/(32*N*640), eta=24/10^14','valid_reopening':'Actual anisotropic preconditioned Gaussian event or smaller declared raw noise, with the correct image margin at the stated center and an append-only correction propagated to every affected consumer.'}],'source_constant_qualification':'Paper15902 alpha is inf P/(2 D_E); numerical current ratios are P/D_E.','source_claim_review':'Exact primary windows were inspected; no whole-paper reading or independent source theorem proof is claimed.','effort':{'unit':'Retrospective estimated substantive agent-minutes, not elapsed telemetry','point_estimate':24,'uncertainty_range':[18,33],'protected_source_to_execution':0,'reading_only_credit':0,'duplicate_adapter_credit':0,'administration_and_waits_excluded':True},'reviewer_test_failures':'Preserved v1 logs: too few fixed-point iterations, nonexistent ComplexBall.is_finite method, and RealBall parser used for an interval question-mark string. Corrected v2 tests pass; these failures do not qualify producer mathematics.'}
(D/'advisory-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(out['status'])
