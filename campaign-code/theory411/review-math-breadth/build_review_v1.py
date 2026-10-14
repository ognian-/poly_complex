from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
 return {'path':str(p.relative_to(ROOT)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def rd(p):return json.loads((ROOT/p).read_text())
F={}
def fam(k,accepted,qual,depth,evidence):F[k]={'accepted_statement':accepted,'qualifications':qual,'independent_review_depth':depth,'evidence':evidence}
E='campaign-code/theory411/review-math-breadth/'
fam('elliptic','Four actual elliptic Betti maps give primitive individual images, cup 6J, combined Smith 1^6,3^2, image ker(H mod3), and the exact original-P comparison. Their connected index-nine cover has polarization (1,1,3,3); the actual conic torsion coordinates define a marked finite-group isomorphism.',
 ['Fixed embedding, target orientation, primitive period basis and integral source cycles are essential.','Marked finite-group identification is established; canonical norm/Prym/dual-kernel realization, equations/descent, mixed Eplus matrix and global monodromy remain open.','Late odd-character index81 is a different lattice inclusion; Prym dimensions are8 and6 and primitive-six dimension4.','Local etale family transport consumes the separate geometric construction; fixed-fiber integration alone does not supply it.'],
 'Independent exact matrices, all80 saved outward-label isolations, topology/branch proof review, root odd-lattice reconstruction; consumes root exact divisor classes.',[E+'independent-exact-output-v1.json',E+'independent-secondary-output-v1.json'])
fam('gamma','The original clock has an absolutely convergent selected-normalizer contour and explicit tail for all real a,u>0. A guarded bounded rational evaluator supplies certified instances and selected density/score operands.',
 ['The CLI domain/work/positivity limits are narrower than the theorem.','The previously established GEM total-variation result and consumed density are not new results.','No analytic EML instruction implementation or physical clock follows.'],
 'Independent contour/Fubini/Fejer/tail proof review; changed u8,a1 call and exact 1-L8(1) control; malformed bool rejection.',[E+'independent-analytic-output-v1.json'])
fam('thorin','Exact adaptive observer scaling extends the inherited local inverse chart to every positive alpha,b center, with scaled log-feature constant and the same translated-coordinate radius.',
 ['Adaptive nodes depend on the center.','Four fixed observers are not proved globally injective; no uniform L-feature bound at infinity.'],
 'Independent scaling-identity and translated-cube proof review; inherited inverse theorem consumed.', ['campaign-code/theory411/analytic/thorin-orbit-output-v1.json',E+'skeptical-proof-notes-v1.md'])
fam('state','The corrected resolvent-sandwich map is UCP, preserves the specified faithful head state and actual geometric form domain, and converges strongly to the sharp representation.',
 ['Normal extension and positive selfadjoint Friedrichs operator are part of the receiver.','Modular covariance fails on an exact matrix unit; effective rates for arbitrary normal states and physical clock remain open.','The kappa-zero correction must be retained for unitality.'],
 'Independent general operator proof and exact finite81 reconstruction at epsilon1/200, including positive preparation bound and modular/tracial hostiles.',[E+'independent-analytic-output-v1.json'])
fam('entropy','The changed noncommuting 162-state coupling has a faithful reversible state, positive three-jump CP minorization, and finite positive-time coherent ancillary entropy-production bound with the independent remaining tail.',
 ['One explicit finite coupling does not prove arbitrary all-scale coupling or unrestricted infinite-factor differentiability.','Floating eigenvalue margins are consistency checks; graph/Kraus argument supplies theorem authority.'],
 'Independent exact head-square/coupled-cube support computation and graph/Kraus/log-bound proof review; previous independent-tail estimates consumed.',[E+'independent-secondary-output-v1.json'])
fam('AF','C(boundary F2) tensor UHF is a changed nonsimple AF receiver carrying the boundary action; it has no invariant state, and the original boundary has trivial action centralizer.',
 ['The cited simple-AF mechanism needs an enlarged space and explicit factor; failure on the original boundary is not failure on every enlarged space.','Original state, hierarchy and native action remain separate.'],
 'Independent AF approximation, north-south invariant-measure and dense-endpoint centralizer proof review.',[E+'skeptical-proof-notes-v1.md','campaign-code/theory411/analytic/af-boundary-output-v1.json'])
fam('Witt','Intrinsic Nygaard multiplication and divided-Frobenius compatibility hold in the stated basis; ordinary differentials at every finite Witt level vanish by semiperfect root lifting.',
 ['Derived torsion survives.','The actual nonreduced base fails the regular-base Cech theorem hypothesis; actual regular-base maps and original Galois/solid/AS3 comparisons remain.','Negative cotangent classes are distinct from previously killed positive Witt forms.'],
 'Independent general exponent-integrality argument,180 exact coefficient checks and ordinary-Witt/root/cotangent proof review.',[E+'independent-analytic-output-v1.json'])
fam('rotation','At the specified54-state near-PPT-boundary point, a fixed-reference population direction has certified nonzero gradient and a positive NPT rational step strictly lowers the full entropy-production quotient.',
 ['One direction at one point does not determine the unrestricted NPT optimum.'],
 'Variation/positivity/NPT/derivative formula proof review and saved interval validation; no fresh spectral calculation.',[E+'independent-analytic-output-v1.json'])
fam('physical','Every real quadratic weighted-divergence-free polynomial velocity with the original force has curl coefficient2c² and therefore y-independent horizontal velocity, excluded by the inherited common-start/different-endpoint data; the pure-power stream family also fails.',
 ['This is a complete bounded ansatz obstruction, not general physical PDE impossibility.','Higher-degree/nonseparable fields, all12 initialized jets, original domain and common clock remain.'],
 'Independent symbolic solution of all divergence coefficients, curl reconstruction and source pure-power proof review; prior endpoint data consumed.',[E+'independent-elementary-output-v1.json'])
fam('cable','A domain bump on actual edge17 has zero means/marks but positive corrected-H mean, so these observations have no closed finite generator PH=Lbar P on the stated domain.',
 ['The obstruction is specific to the corrected scalar cable operator and retained observations.','Memory, enlarged state, changed observations and full physical PDE comparison remain.'],
 'Independent exact symbolic zero-mean/endpoint checks and strict half-interval sign proof; actual nonzero marked column inspected.',[E+'independent-elementary-output-v1.json'])
fam('work2','The next original85x324 Work2 branch extends from the former wall through the stated new endpoint; all81 sector supports and corrected80 secondary gaps certify global optimality along that segment.',
 ['Global means all sectors on the fixed one-parameter segment, not the full84-parameter fan.','Endpoint zero multipliers require dual release; no primal infeasibility is inferred.','Fresh review checks saved exact certificates; PPL maximality remains producer computation.'],
 'Independent original equations, KKT signs, continuity, complete box enumeration, all norm-one supports and corrected concave-gap bounds.',[E+'independent-secondary-output-v1.json'])
fam('metric','The actual six-point resistance configuration has positive rank-five Gram and nonzero Cayley–Menger determinant; the full Green configuration has affine dimension80.',
 ['This excludes R4 squared-distance realization only for this metric.','Geometric period/Hodge metric and full Work2 lifting remain.'],
 'Independent exact saved six-point Gram/determinant and Green-space rank proof review; original Laplacian formula inspected.',[E+'independent-analytic-output-v1.json'])
fam('cap','Exactly two formerly forbidden degree-four tensor coordinates suffice and are necessary in the specified basis/support convention; the changed H4 and weak H3 satisfy the boundary identity. All256 sign-character products satisfy9472 basis Leibniz checks, with a homotopy unit on full CW.',
 ['The changed support is not the originally prescribed relative support or Heisenberg diagonal.','All175 singular/Moore addresses already exist; the remaining producer is global inverse wedge comparison compatible with them and the original attaching cells/diagonal.','Full CW strict unitality is rejected; contracted image is strict.'],
 'Independent simplex-boundary reconstruction, all zero/one-column rational obstructions, explicit integral two-release witness and9472 character checks; SDR transfer proof reviewed.',[E+'independent-exact-output-v1.json',E+'independent-elementary-output-v1.json'])
fam('q8','The actual normalized Q8 degree-four cocycle has exact order8, integral eight-fold filler, order4 restrictions to all three C4, Bockstein cups x²=y²=0 and xy=yx=4u; both degree-six double-fillers are actual cochains.',
 ['Generator orientation is determined only up to an odd unit until compared with the oriented periodic resolution.','These are filtration-kernel constructions, not quotient-row C2 lifts or kernel-valued doubles for such lifts.'],
 'Independent actual multiplication/bar differential, all7^5 equations, primitive/separator, fresh SNF cup comparison, all three C4 orders, two7^6 identities and mutation hostile.',[E+'independent-exact-output-v1.json'])
fam('signed','The signed LEFT e/f repair kills the specified internal-degree8 homology; degrees9 and10 retain H4=C2 and(C2)^3 with saved cycles and doubled fillers.',
 ['All-degree formula does not prove global acyclicity, minimality, or original geometric cells/cups.','Integral coefficients and the negative two block are essential.'],
 'Independent stored integer matrices, d², exact kernel/SNF homology and every saved doubled filler; module action/sign construction reviewed.',[E+'independent-exact-output-v1.json'])
fam('uniform','One fixed finite recorder accepts every canonical partition of81 as tape data, with count≤10^6 and history≤8; the changed full seven-rule/radix producer runs have request-independent state bounds.',
 ['The alphabet/state space is finite but very large.','No unbounded arithmetic, analytic EML, fine-history DPP identification, native grammar composition or physical clock follows.'],
 'Finite-control/bound/encoding proof and seven-rule implementation review; independent changed81-singleton dispatcher run and bool-vertex rejection; producer full radix receipts consumed.',[E+'independent-elementary-output-v1.json','campaign-code/theory411/integral-history/service-validation-v1.json'])
fam('cup','The public retained-pair operation validates imE/kerE and transports the actual AW cup or differential for arbitrary canonical partitions of81.',
 ['Transported-Z means integrality of coarse+detail, not separate integral coordinates.','Degree≤3 and exact original cubical receiver are guards; native composition and original geometric higher marking remain.'],
 'Direct source/algebraic transport and hostile receipt review; no independent repeat of the full public cup invocation.', ['campaign-code/theory411/integral-history/retained-cup-output-v1.json','campaign-code/theory411/integral-history/service-validation-v1.json',E+'skeptical-proof-notes-v1.md'])
fam('building','The actual integral unimodular coefficient action is unitary by permutation on ell²(Z³), with unbounded coordinate observables on c00, normal CP conjugation and invariant semifinite trace.',
 ['Infinite unipotent orbits forbid a faithful normal invariant state.','Original boundary/building arrows, PF/H dissipator, state requirement and physical clock remain.'],
 'Independent permutation/operator-domain and diagonal-mass proof review; actual matrix/cube source inspection.', ['campaign-code/theory411/integral-history/building-regular-action-v1.json',E+'skeptical-proof-notes-v1.md'])
fam('as3','The actual AS3 Hodge action has one length-three Jordan block and rank-one norm; all twelve scalar Frobenius-algebra candidates on the six retained lattices have denominator three.',
 ['Only scalar candidates are rejected; nonscalar integral centralizer actions and the six lattices remain available.'],
 'Independent exact Hodge and all12 rational matrix/order/norm/denominator reconstructions.',[E+'independent-analytic-output-v1.json'])
fam('cotangent','The root-extension cotangent map sends the relation generator to itself and de to zero; all nine negative cotangent classes survive at the stated levels, with image and cokernel dimensions9·3^h and3^h.',
 ['These are negative cotangent classes, not the killed ordinary positive Witt forms.','Filtered PD/Witt and solid/Frobenius maps remain absent.'],
 'Independent hypersurface derivative, free-base-extension and monomial-basis proof review; changed exact output inspected.', ['campaign-code/theory411/integral-history/cotangent-root-map-v1.json',E+'skeptical-proof-notes-v1.md'])
fam('octic','The original ambient octic zero charts have the stated localized ideal decompositions and shared transverse square-ideal branch of length four.',
 ['Length four is transverse to the fat component away from q=0; the union also has its q component.','Strict-transform saturation, global exceptional names, normal-cone gluing and all24 original columns remain.'],
 'Direct symbolic ideal-factorization/localization proof and producer code/output review; no fresh Groebner rerun.', ['campaign-code/theory411/integral-history/octic-zero-charts-v1.json',E+'skeptical-proof-notes-v1.md'])

amap={'period':['elliptic'],'CIR':['physical','uniform'],'spin':['physical','state'],'Thorin':['thorin'],'Mellin':['gamma'],'Gamma':['gamma','uniform'],'state':['state'],'PF':['state'],'entropy':['entropy'],'AF':['AF'],'Witt':['Witt'],'rotation':['rotation']}
records={};counts={};sourcepins=[]
for lane in ['analytic','integral-history']:
 p=f'campaign-code/theory411/{lane}/proposed-records-v1.json';sourcepins.append(pin(p));rs=rd(p)['records'];counts[lane]=len(rs)
 for r in rs:
  keys=[]
  for k in r.get('semantic_family_ids',r.get('mathematical_families',[])):
   for z in amap.get(k,[k]) if lane=='analytic' else [k]:
    if z not in keys:keys.append(z)
  fs=[F[k] for k in keys];res=r.get('new_remaining_operand',r.get('remaining_operand'))
  accepted=' '.join(f['accepted_statement'] for f in fs)
  quals=list(dict.fromkeys(q for f in fs for q in f['qualifications']))
  ev=list(dict.fromkeys(e for f in fs for e in f['evidence']))
  records[str(r['ordinal'])]={'ordinal':r['ordinal'],'lane':lane,'record_id':r['id'],
   'review_disposition':'RECOMMEND_ACCEPT_SCOPED_WITH_QUALIFICATIONS','accepted_statement':accepted,
   'qualified_statement':accepted+' Qualifications: '+' '.join(quals),
   'current_residual':res,'qualifications':quals,'families':keys,
   'independent_review_depth':{k:F[k]['independent_review_depth'] for k in keys},
   'evidence':[pin(e) for e in ev], 'producer_evidence':r.get('evidence',r.get('evidence_paths')),
   'original_guards_retained':r.get('guards'),'all_current_receiver_qualifications_retained':True,
   'full_parent_closed':False,'automatic_promotions':0,'root_adjudicated':False}
assert len(records)==58 and counts=={'analytic':25,'integral-history':33}
out={'schema':'Theory411BreadthPerRecordReview-v1','baseline':'a5ae3ea7523f20d86274eebd76cefad3e62d6563','automatic_promotions':0,'counts':counts,'records':records,'producer_record_pins':sourcepins}
(D/'per-record-review-v1.json').write_text(json.dumps(out,indent=2)+'\n')
(D/'family-review-v1.json').write_text(json.dumps({'schema':'Theory411BreadthFamilyReview-v1','automatic_promotions':0,'families':F},indent=2)+'\n')
advisory={'schema':'Theory411IndependentBreadthAdvisory-v1','baseline':out['baseline'],'status':'PASS_SCOPED_WITH_QUALIFICATIONS','automatic_promotions':0,
 'counts':counts,'unique_review_families':len(F),'mathematical_rejections':0,'broad_parent_closures':0,'new_Lean_proofs':0,'native_ports':0,
 'per_record_review':pin(D/'per-record-review-v1.json'),'family_review':pin(D/'family-review-v1.json'),'proof_notes':pin(D/'skeptical-proof-notes-v1.md'),
 'independent_outputs':[pin(D/f) for f in ['independent-exact-output-v1.json','independent-secondary-output-v1.json','independent-analytic-output-v1.json','independent-elementary-output-v1.json']],
 'required_current_projection_qualifications':['All175 singular/Moore addresses already exist; retain global inverse wedge/attaching-diagonal compatibility as the residual. Preserve stale frozen artifact text rather than rewriting it.','The marked finite cokernel-to-torsion isomorphism is established; canonical geometric realization remains open.','Odd-character index81 must be distinguished from elliptic target image index9.','Computational certificates, written proofs, separately callable services and native composition remain distinct.'],
 'nonblocking_review_harness_failures':'Retained unsuccessful logs record runner/cwd, matrix iteration, interval parser and JSON/environment mistakes corrected in reviewer scripts; none was a mathematical producer failure.',
 'limits':['Fresh mathematical review covers58 ordinal records through bounded families, not every literal/source-consumer record independently.','No global runtime/atlas publication or campaign closure audit is claimed.','Local etale transport consumes the separate geometry proof/review.','Source quotations and current service registration are not independently audited here.'],
 'root_adjudication_required':True}
(D/'advisory-review-v1.json').write_text(json.dumps(advisory,indent=2)+'\n')
files=[pin(p) for p in sorted(D.iterdir()) if p.is_file() and p.name!='seal-v1.json']
(D/'seal-v1.json').write_text(json.dumps({'schema':'Theory411BreadthReviewSeal-v1','automatic_promotions':0,'files':files},indent=2)+'\n')
print('PASS58ordinal reviews,',len(F),'bounded mathematical families; zero promotions')
