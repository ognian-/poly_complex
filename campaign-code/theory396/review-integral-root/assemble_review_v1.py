from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes()
 try:name=str(p.relative_to(R))
 except ValueError:name=str(p)
 return dict(path=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(name,x):(D/name).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
details={
1:('independent exact certificates and new upper witness','Both endpoint and changed-point KKT systems checked; 80 concave and 162 affine gaps inspected exactly; new separating direction proves the true all-multiplier endpoint. Exhaustive historic sector cover and supporting-competitor construction inspected, not reoptimized.'),
2:('independent written topology and exact corrected hostile','Accept the actual marked geometric inclusion and one-type isomorphism. Replace the false m=3 winding-e0 no-lift witness with the missing target-intermediate-object witness; all 81 objects checked.'),
3:('independent written topology; primary exact pairing inspection','Radial retraction, excision, integral rank and oriented relative boundaries verified mathematically; original mark computation inspected. Imported MHS/log statements await geometry review.'),
4:('independent normalized cyclic boundary; source/module code inspection','C5 bar-three boundary independently zero; cyclic-extension transgression and naturality checked. Saturated ZZ/Smith orientation inspected; 4/6 mod10 retained as primary computation.'),
5:('written reconstruction and matrix-receipt inspection','Unimodular split chain supports the chosen simply connected CW realization; original signed-ring equivariance remains absent.'),
6:('law reconstruction and primary machine-receipt inspection','Nine selectors per graph pair give 4/9, independent of prior digits. Full machine runs not replayed. Conditional_mass row label needs unconditional-mass qualification.'),
7:('independent written topology and analytic threshold','Actual graded95 and local flux/L2 threshold checked; full analytic domain and geometry-lane algebraic statements separate.'),
16:('written Hom-sign reconstruction and changed bar execution','Tensor differential gives the stated mixed coherence; primary 2430 identities inspected. Root quotient/cup obstruction and changed retained-Y bar checks independently reviewed.'),
25:('written functoriality and primary finite matrices inspected','Invertible Q2 change preserves intersections with transported bases; fixed ambient index2 and source-field change retained.'),
28:('written nonabelian cocycle/domain reconstruction; primary counts inspected','Transition composition and cocycle identity hold on supplied nerve. D4 pullback is anisotropic; no unlisted overlaps or global physical comparison.'),
36:('written differential-equation reconstruction','Velocity/traction matching removes interface delta term; integrating strictly positive forcing forbids periodic stress.'),
37:('independent written degree/variance reconstruction','Degree-one collapse, linking sphere map and 80+4 components give H3 identity84; lower ranks prevent graded equivalence.'),
38:('written group presentation and source-resolution review','Cone RAAG splitting gives Bestvina-Brady path RAAG; equivariant augmentation obstruction correct. Actual forest/cup additions reviewed separately.'),
39:('independent written Massey/relative-cycle reconstruction','Exterior-square injection forces proportional adjacent degree-one factors; constant forms provide a defining system containing zero. No higher formality inferred.'),
40:('law reconstruction; primary native traces inspected','4/9 conditional bit and fair stopping family finite only; physical time law and infinite iid source remain absent.'),
42:('written characteristic-p guard review; primary matrix inspection','At p3 the supersingular elliptic 3-torsion is connected; complement of collapsed support loses 80 extra residue directions. This is naive special-fiber comparison, not a theorem of invariant residue specialization.'),
44:('written algebra/branch derivation and primary trace inspection','Hua square and polarization valid with declared denominator/equality guards; rational closure blocks exact exp1. Principal-argument endpoint convention essential.'),
46:('written Hom/sign and marked-adapter review','Original marks are preserved by the new adapter; larger fine quotient is not a DGA. Changed retained-Y bar equations checked separately.'),
48:('source-identity and cotangent-complex review; primary Smith inspection','Necessary Witt projection relations are legitimate; no initiality from quotient. Characteristic2 makes cotangent differential10e9 zero, retaining derived H^-1.'),
53:('written history/word distinction; primary scheduler inspection','Retained schedules cannot erase histories. New fullword attachment and signed bar claims accepted only on explicitly named concurrent receiver.'),
54:('algorithm/receipt/hostile-validation inspection','Exact block count retained as primary computation with independent small-system controls; neither 61-variable total nor free-orbit count inferred.'),
55:('independent actual Gram and Work2 certificate reconstruction','Actual 85-column Gram, rank84 and det2^56*3^116 checked; geometric metric remains distinct from objective. Work2 upper certificate added.'),
58:('written cocycle and orientation review; finite counts inspected','Integral central cocycle identity correct; half-product correction and degree255 retained. Listed-support scope essential.'),
67:('written nested-expectation/core obstruction; receipt inspection','Finite cylinder spectrum and state map inspected; jump functions outside ordinary H1 and no injective M2 into commutative algebra. Root actual AF and bar remain distinct receivers.'),
56:('written projection/metric contradiction and exact word check','PQ=Q, QP=P with P!=Q forbids common positive selfadjointness. Different individual metrics remain possible.'),
60:('independent written Fourier/Koszul and exact actual mark reconstruction','Rank259 quotient H3, rank84 marked injection and Serre diagonal hostile checked; no full quotient DGA.'),
61:('independent exact Gram plus written metric proof','detGram=2^56*3^116 and CM=-2^140*3^116 on chain-vector simplex. Alternative positive degree-weighted metric changes prism guard.'),
63:('written all-finite-arity induction plus changed primary execution','New weights1/5,1/5,3/5: contraction15, Leibniz225, bar225+3375+1296 checks. Same primary recursion, not independent implementation. No analytic or physical-state promotion.'),
66:('written Chow-idempotent algebra and actual receiver inspection','Graph retraction is unital cup map after changed NS25 guard. E_C identities use f_C e=0, not an unproved eC commutation; scalar family only.'),
71:('independent written meromorphic proof and new rigorous samples','Pole/cancellation/tail proof checked; two new arguments reconstructed from100 spectral levels. Gauge modular tensor separation and S3 nonfaithful action inspected.'),
72:('independent Fourier proof and exact marks/DPP reconstruction','Sharp maxima81/4/3 valid under inherited all-prism classification. Rank80 DPP selects80 vertices out of81; positivity and cup guards distinct.'),
73:('independent fullword computation and written HPL review','64 fullword pairs reconstruct F2 cups; linear HPL simplification does not eliminate bar/cup corrections.'),
74:('independent full finite order reconstruction and strict contract inspection','All720 orders pertype reproduce counts720/288/432/720, fraction36/625 and hostile3^-n mode. All-stage and original-core claims remain separate.')}
packets=[]
for lane,f in [('integral-history','proposed-records-v1.json'),('root','per-test-results-v1.json')]:
 source=f'campaign-code/theory396/{lane}/{f}';records=read(source)['records']
 for i,r in enumerate(records):
  ordinal=r['ordinal'];depth,math=details[ordinal]
  packets.append(dict(ordinal=ordinal,id=r['id'],lane=lane,claim_pin={'manifest':pin(source),'json_pointer':f'/records/{i}'},review_depth=depth,review_conclusion=math,status='ACCEPT-SCOPED-WITH-EXPLICIT-CORRECTION'if ordinal==2 else'ACCEPT-SCOPED-PENDING-ROOT',no_parent_closed=True,automatic_promotions=0,limitations=['Imported geometry-lane algebraic/MHS/log claims require that separate review and root adoption.']if ordinal in [2,3,7,37,39,42,55]else[]))
assert len(packets)==33 and len({x['ordinal']for x in packets})==33
write('per-record-review-v1.json',dict(schema='Theory396IndependentIntegralRootPerRecord-v1',count=33,records=packets,automatic_promotions=0))
sources=read('campaign-code/theory396/source-surprise/advisory-packet-v1.json')
source_reviews=[]
for mechanism in sources['mechanisms']:
 id=mechanism['id'];source_reviews.append(dict(id=id,status='ACCEPT-SCOPED-PENDING-ROOT',review_depth='Exact primary source window read; independent written reconstruction; independent AF iterations or DPP finite algebra as applicable.',guards=mechanism['missing_operand'],source_input=pin('campaign-code/theory396/source-surprise/advisory-packet-v1.json')))
write('source-input-review-v1.json',dict(schema='Theory396IndependentSourceInputReview-v1',sources=sources['sources'],reviews=source_reviews,mirror_read_only=True,automatic_promotions=0))
allpins=[];bad=[];seen=set()
def walk(x):
 if isinstance(x,dict):
  if all(k in x for k in ['path','bytes','sha256']):
   key=x['path'],x['sha256']
   if key not in seen:
    seen.add(key);actual=pin(x['path']);allpins.append(actual)
    if (actual['bytes'],actual['sha256'])!=(x['bytes'],x['sha256']):bad.append(dict(expected=x,actual=actual))
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for path in ['integral-history/seal-v1.json','integral-history/advisory-packet-v1.json','integral-history/proposed-records-v1.json','root/advisory-packet-v1.json','root/per-test-results-v1.json','root/candidate-service-contracts-v1.json','source-surprise/seal-v1.json','source-surprise/advisory-packet-v1.json']:walk(read('campaign-code/theory396/'+path))
assert not bad,bad
write('input-pin-validation-v1.json',dict(schema='Theory396IndependentReviewPinAudit-v1',status='PASS',checked_pins=len(allpins),pins=allpins,failures=bad,scope='Direct manifest/seal/evidence pins of reviewed packets and candidate service contracts; not a recursive mathematical proof audit of every historical artifact.'))
qualifications=[dict(id='power3-intermediate-object',severity='material-local-witness-correction',affected_tests=[2],original='m3 identity factorization through target0 with first windinge0 has no lift',correction='It has the source intermediate objecte0 with winding0; use target intermediate objecte0, which has no source object preimage, for the no-lift witness.',evidence=pin(D/'wall-upper-and-groupoid-v1.json')),dict(id='radial-not-PL',severity='editorial',affected_tests=[3,7],correction='The displayed radial formula is continuous piecewise rational, not piecewise affine; remove PL as a description of this formula.'),dict(id='rank80-DPP-cardinality',severity='editorial',affected_tests=[72],correction='The complement DPP selects80-element subsets of81 vertices, equivalently deletes one vertex.'),dict(id='selector-atom-mass-label',severity='editorial',affected_tests=[6,40],correction='Per-row1/324 is unconditional mass; conditioned on the old graph pair each selector has mass1/9. The conditional4/9 law is unchanged.')]
write('qualification-register-v1.json',dict(schema='Theory396IndependentReviewQualifications-v1',qualifications=qualifications,required_root_action='Adopt corrected and qualified wording additively; preserve primary sealed evidence.'))
write('effort-v1.json',dict(schema='Theory396IndependentReviewEffort-v1',substantive_review_units=18,independent_new_math_certificate_units=2,paper_to_execution_credit_units=0,duplicate_primary_execution_credit=0,administrative_units_excluded=2,allocation={'written_receiver_and_source_review':10,'independent_exact_reconstruction_and_hostiles':8,'new_rational_upper_certificate':2},note='Review and fresh validation effort is reported; it is not duplicate paper-to-execution credit for the primary families. The independently constructed wall separator is a new certificate, not another paper family.'))
write('advisory-packet-v1.json',dict(schema='Theory396IndependentIntegralRootReview-v1',role='fresh independent skeptical receiver-local reviewer',automatic_promotions=0,root_adoption_required=True,status='PASS-SCOPED-SUBJECT-TO-EXPLICIT-GROUPOID-CORRECTION',reviewed_integral_records=24,reviewed_root_records=9,reviewed_source_inputs=3,per_record=pin(D/'per-record-review-v1.json'),source_inputs=pin(D/'source-input-review-v1.json'),derivations=pin(D/'derivations-v1.md'),independent_probes=[pin(D/x)for x in ['independent-probe-v1.json','wall-upper-and-groupoid-v1.json','bar-and-contract-probe-v1.json']],qualifications=pin(D/'qualification-register-v1.json'),input_validation=pin(D/'input-pin-validation-v1.json'),effort=pin(D/'effort-v1.json'),new_discovery='Exact rational separating direction proves the Work2 endpoint is the genuine all-multiplier wall.',counterexample='The m3 loop-only no-lift test missed a source intermediate vertex; a different object obstruction repairs the broader conclusion.',native_admissions=0,parent_closures=0,residuals=['Root must explicitly integrate the corrected m3 witness and editorial qualifications.','Separate geometry review controls imported algebraic/MHS/log producer claims.','Candidate services still require public runtime audit and root admission.','Complete continuity and campaign closure remain root responsibilities.']))
write('seal-v1.json',dict(schema='Theory396IndependentIntegralRootReviewSeal-v1',automatic_promotions=0,files=[pin(p)for p in sorted(D.iterdir())if p.is_file()and p.name!='seal-v1.json']))
print('PASS sealed33record/3source review;',len(allpins),'input pins')
