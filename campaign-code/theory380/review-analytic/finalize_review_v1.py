from pathlib import Path
import json, hashlib, subprocess, gzip
HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[2]; P=ROOT/'campaign-code/theory380/analytic'
def meta(p):
 b=p.read_bytes();return {'path':str(p.relative_to(ROOT)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def write(n,x):(HERE/n).write_text(json.dumps(x,indent=2)+'\n')

family_guards=[
 'Weighted averaging creates H1 seams; no smooth ALE force, weighted divergence or pressure/boundary trace supplied.',
 'Integer bridge preserves total and sorted prefixes; it neither recovers forgotten permutations nor implements an initialized physical recorder.',
 'Changed ell is a marked actual metric family; not a Ricci trajectory or a literal Nielsen period/generator intertwiner.',
 'Smooth branch M3 only; angular selector M81 seams and the full original geometric core remain separate.',
 'Branch E3 and its 27-dimensional ancillary fixed space are restrictions of E81, not scalar primitivity or the whole fixed algebra.',
 'lambda is branch lower bound; R lambda is whole-original upper bound; BKM Rayleigh lambda differs from entropy tangent ratio 2lambda.',
 'Faithful finite branch jump equality only; no diffusion identity or unrestricted endpoint/energy uniform integrability.',
 'Finite Gamma c,d>0 and independent integrated jump legs; Gram is feature covariance, not an unrestricted original-law RKHS or characteristic theorem.',
 'Ideal fair bits only; seeded PRNG reproducibility; unconditional observer bound needs zero fallback; success conditioning and continuous TV claims rejected.',
 'Inherited changed-cusp fractional cost plus bounded-observer error; no original-clock identity, undamped Mellin or Fox-H strip transfer.',
 'Admit reviewed v2 parsers only; bounded input/operation guards and external process failure exclusions retained; no native Source port.',
 'Changed 512-atom law and its inherited continuum certificate are named inputs; original exp(-t) Thorin comparison remains absent.',
 'Positive integer shapes, common rate and supplied total; finite midpoint kernel approximates conditional law and cannot identify original masses.',
 'Metric, law, full tensor and dynamic generator are separate data; radial second-order result requires A>2 and weak pairings.',
 'A-1 prefix count is declared integer-shape data; sorted prefixes forget original uniform-label permutation; no Poisson/geometric-degree identification.',
 'Local EML shear is deterministic when registers retained; sorted conditional resampling does not recover an ordered history.',
 'Changed shapes/total are analytic data; no original Work2 objective, cell, primal/dual or boundary map supplied.',
 'Shared stationary moment law does not share the Gamma generator; local jets supply no Floer orientations, branes or continuation counts.',
 'Use actual weighted measure and E81; L must bound the operator-norm regular matrix field at amplifications, not maximum scalar coefficient seminorm.',
 'Rounded spacings may tie at zero; conditional draws do not provide an inverse on collapsed fibres; shear is only a local separate map.',
 'h->infinity, fixed beta>1/2 and (u-3)h^beta->kappa>0; A_u tends to A_3 only with u->3; full multiplicities retained.',
 'Local holomorphic dz1 wedge dz2 and its real/imaginary parts are preserved; no global Kahler or standard Hermitian-metric preservation.',
 'Ordinary characteristic-zero derivatives, local chart and paired real/imaginary registers; mixed 72v1a1 retained; no global invariant-section result.',
 'Existing real 12xy primitive supplies a local coordinate recipe; native derivative-register assignment and global original operation remain absent.',
 'Finite third jet does not determine a whole nonlocal shifted observer or jump kernel; branch diffusion equality remains false.',
 'Finite Laplace product and equal-rate fusion preserve law/Gram but lose chart labels; sum conservation does not encode product history.',
 'Uniform B_u/h^(1/2+beta)-A_u limit; nearcritical A_3 requires u(h)->3; beta=1/2 and varying beta require fresh analysis.',
 'Inherited exact local coefficients do not fix global lattice normalization; changed marking retains central multiplicities and clock.',
 'Weighted CP cell maps preserve state but create seam distributions; no original smooth force/prism gluing constructed.',
 'Metric x-loop length and integral period marking are distinct; contractible conditional simplex and local jet chart have no global loop data.',
 'Contact receiver is real dimension three, outside source Kahler approximation hypotheses; no-mass-loss, form domains and global metric bounds not supplied.',
 'Sorted A-1 points, n-1 simplex dimension and geometric symmetric-product degree are distinct; declared grouping/multiplicity retained.',
 'Local alternating form can be preserved while symmetric metric changes; real/complex tensor and dimension conventions must be explicit.',
 'Strict Jensen makes E_N nonmultiplicative on the unitary Fourier test; a CP retraction is not a ring/derived return.',
 'Real characteristic zero only; 12,24,72 vanish modulo 2 or 3 and destroy this nonlinear shear.',
 'Volume/local invariants are independent of ell at fixed h; horizontal marking and trace growth are not; nearcritical limit guards retained.',
 'Smoothness after positive heat does not manufacture filtered cochain/Frobenius maps or homotopies; no such interface admitted.',
 'Canonical trace(V)=0 while augmentation(V)=1; augmentation cannot preserve the original faithful reference, E3 or entropy.',
 'Fixed ell=3/2 crossing h*=sqrt(16/9-2/pi)>1; branchwise smoothness only and derivative jump 2pi^2 remains after strictly increasing Psi.',
 'New actual branch eigenoperators are angularly constant; no nonconstant variable-metric angular eigenpair supplied by cell compression.',
 'Convex h^-p eigenvalue path remains convex after this Thorin transform; source concave-affine Robin premise not supplied.',
 'Uniform cb sector bounds on finite invariant branch only; weighted-cell spaces are not invariant and cannot promote a full angular bound.',
 'Stationary total/simplex independence does not imply independent dynamics; A>2 weak memory defect and its variance remain.',
 'Forward matrix-field Lipschitz approximation only; inclusion has H1 jumps and conditional bridge resamples fibres, so no reverse original bound.'
]
families=json.loads((P/'actual-guard-probe-groups-v1.json').read_text()); assert len(families)==len(family_guards)==44
receipt=[]
for row,guard in zip(families,family_guards):
 receipt.append({'family_id':row['probe_id'],'retained_residual':row['exact_remaining_operand'],'theorem_application_guards':[guard,'All inherited historical and Theory379 receiver qualifications remain binding; no broad parent or source-watched action is closed.'],'facet_indices':row['facet_indices'],'verdict':'bounded-application-accepted-with-retained-residual','independent_result':False,'automatic_promotions':0})
assert len({i for x in receipt for i in x['facet_indices']})==258
write('coverage-family-qualifications-v1.json',{'schema':'Theory380AnalyticCoverageReview-v1','families':receipt,'family_count':44,'facet_count':258,'binding_count':953,'binding_count_not_independent_results':True,'original_broad_parents_pending':17,'automatic_promotions':0})

contracts=json.loads((P/'callable-contracts-v1.json').read_text())
contracts['status']='reviewed-v2-services-awaiting-root-admission'
for service,filename in zip(contracts['services'],['gamma_fixed_bits_v2.py','integer_gamma_bridge_v2.py']):
 service['rejected_v1_implementation']=service['implementation']
 service['v1_rejection_reason']='Scientific exponent strings are interpreted by Fraction before size guards; bounded-runtime admission rejected.'
 service['implementation']=meta(HERE/filename)
 service['public_invocation']=service['public_invocation'].replace('campaign-code/theory380/analytic/'+filename.replace('_v2','_v1'),'campaign-code/theory380/review-analytic/'+filename)
 service['literal_resource_guard']='Only signed integer or integer/fraction strings of at most200 characters; no exponent/decimal syntax. Numerator and denominator at most512 bits before Fraction construction; booleans rejected.'
 service['review_checks']=meta(HERE/'service-checks-v2.json')
 service['review_proof']=meta(HERE/'review.md')
write('callable-contracts-v2.json',contracts)

verdicts=[]
candidate_guards=[
 ['Independent ideal fair bits; seeded PRNG is not certified randomness.','Successful conditioning is not the exact Gamma law; zero fallback needed for unconditional bounded-observer error.','External process/timeouts/arithmetic/hardware failures excluded; strict v2 rational parser required.','Changed cusp fractional coupling is not original-clock equality or an unbounded observer guarantee.'],
 ['Positive integer shapes, common rate, supplied positive rational total.','Finite midpoint coupling approximates a continuous Dirichlet kernel; ties and zero rounded masses permitted.','No deterministic original history inverse; sorted prefixes do not retain uniform-label permutation.','Strict v2 rational parser required.'],
 ['Actual embedded disconnected branches with smooth principal-root projectors; q>0 and canonical normalized trace/E81.','27 fixed and54 nonfixed directions are on M3 tensor M3; all finite ancillas allowed for branch identity.','BKM Rayleigh quotient lambda; small-perturbation I/D quotient2lambda.','Branch lower bound only, whole-original upper bound R lambda only; no optimum or full angular sector estimate.'],
 ['h->infinity; fixed beta>1/2; u(h)>3 and (u(h)-3)h^beta->kappa in (0,infinity).','Uniform row limit is A_u; its replacement by A_3 requires u(h)->3.','Retain full central multiplicities and original clock asymptotic.','Actual family of marked metrics, not a Ricci trajectory; beta=1/2 and varying beta excluded.'],
 ['Actual metric probability, deck-invariant cells and coefficientwise crossed-product conditional expectation.','D_N L requires common operator-norm Lipschitz constant of regular matrix field at every declared amplification, or sum of coefficient constants.','No reverse Lipschitz/domain or heat intertwining; actual Fourier seam remains.'],
 ['A>2, common rate b>0, natural symmetric Gamma realization.','Second derivative is a weak pairing; no strong Dom(L^2) or boundary classification inferred.','A<=2 outside finite second inverse-moment argument.'],
 ['Finite positive Gamma sum and c,d>0; independent exponential jump legs integrated separately.','Gram is an L2-law feature Gram; no unrestricted original-law RKHS or parameter identifiability.','Equal-rate fusion loses ordered chart information; original infinite-mean damped integrability separate.'],
 ['Local characteristic-zero chart transition and ordinary derivatives.','Existing real12xy primitive with paired real/imaginary registers; no division12.','No native derivative-register interface, global ruled-surface automorphism or invariant section; holomorphic wedge preservation is not Kahler metric preservation.']
]
for c,guards in zip(json.loads((P/'candidate-records-v1.json').read_text()),candidate_guards):
 verdicts.append({'record_id':c['record_id'],'verdict':'accept-scoped-result-with-explicit-guards','review_authority':'independently-reconstructed-written-proof-and-exact-checks','guards':guards,'remaining_operands':c['remaining_operand'],'source_scope':'selected pinned passages only; no whole-paper certification','broader_parent_closed':False,'formal_Lean_verified':False,'automatic_promotions':0})
review={'schema':'Theory380AnalyticIndependentReview-v1','status':'complete-accept-eight-scoped-results-admit-v2-services-only','reviewer':'fresh-skeptical-analytic','baseline_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),'primary_seal':meta(P/'seal-v1.json'),'primary_files_changed':False,'candidates':verdicts,'service_admission':[{'service_id':s['service_id'],'verdict':'recommend-admit-reviewed-v2-separately-callable-only','implementation':s['implementation'],'reject_v1':True,'guard':s['literal_resource_guard'],'probability_guard':'Ideal independent fair bits only; seeded PRNG is reproducibility. No successful-condition exact law. Process failures excluded.','native_ports':0,'automatic_promotions':0} for s in contracts['services']],'mathematical_blockers':[],'resolved_implementation_blocker':{'discovered_by':'root','issue':'v1 pre-bound Fraction scientific-exponent parsing','resolution':'append-only reviewed v2 strict rational literal and512-bit guards','v1_admission':False},'qualifications':['Uniform contact limit must retain A_u until u(h)->3.','CP dimension-free L is a regular matrix-field operator-norm Lipschitz bound.','Natural Gamma domain and weak second-derivative convention retained.','Only v2 bounded parser services admitted.'],'evidence':[meta(HERE/n) for n in ['independent-checks-v1.json','service-checks-v1.json','service-checks-v2.json','coverage-family-qualifications-v1.json','callable-contracts-v2.json','review.md']],'recurrent_lanes':'Root campaign lanes are not duplicated; this is the bounded independent skeptical review.','automatic_promotions':0,'root_adjudicated':False}
write('review-v1.json',review)
files=sorted(p for p in HERE.iterdir() if p.is_file() and p.name!='seal-v1.json')
write('seal-v1.json',{'schema':'Theory380AnalyticIndependentReviewSeal-v1','artifacts':[meta(p) for p in files],'sealed_primary':meta(P/'seal-v1.json'),'primary_unchanged':True,'automatic_promotions':0})
print('SEALED independent analytic review:8 scoped results,2 reviewed v2 services,44 family qualifications')
