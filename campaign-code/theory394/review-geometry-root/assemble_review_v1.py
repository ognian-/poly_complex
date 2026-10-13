from pathlib import Path
import json,hashlib,subprocess,datetime
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[2];PACK=ROOT/'campaign-code/theory394'
def pin(p):
    p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes()
    try: name=str(p.relative_to(ROOT))
    except ValueError:name=str(p)
    return dict(path=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(name,obj): (OUT/name).write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n')
def read(p): return json.loads(Path(p).read_text())
required=[15,17,18,19,20,21,22,23,24,29,31,32,33,43,47,50,51,57,68,69,56,60,61,63,66,71,72,73]
prim={}
for lane in ['geometry','root']:
    for r in read(PACK/lane/'per-test-results-v1.json')['records']:prim[r['ordinal']]=(lane,r)
for r in read(PACK/'root/discovery-addendum-v1.json')['records']:prim[r['ordinal']]=('root',r)
assert set(required)<=set(prim)

# Ordinal: qualification, concrete falsifier, exact depth, additional evidence.
details={
15:('Full geometric NS100/225 over F243; neither disjoint NS50 nor F3 invariants. NS225 is the written block construction.','An actual integral symmetric block absent from the supplied divisor recipe, or failure of its declared field of definition.','Written integral Picard sandwich and theorem of square; independent all End/Rosati identities at64/128 and full100 mod2 rank.',[]),
17:('Honest splittings on the same K0 and actual Lie lattice; c=0 at3 and c=1 at5; surviving5-character not asserted.','Failure of p-integrality of one displayed K0 matrix or of the finite-product Newton gain m>c.','Independent reconstruction of all34 matrices and all1088 Ad-minus-I images at each prime, full Smith data, plus finite-product contraction proof.',['ramified-reconstruction-v1.json']),
18:('All89 signature-compatible families, with finite-index restriction; no isolated-fibre or non-equivariant conclusion. Hodge application uses the permitted resolved/semistable model and possible further base change.','A common eigenline for a checked companion pair, finite projective monodromy, or failure of extension of the pure-H10 subsystem on the chosen compact model.','Independent1842-tuple/89-family enumeration, exact all89 k1 eigenline/local-type checks, Hodge character calculation, primary-source theorem reading and written compact-base application.',[]),
19:('Actual generic-parameter Fano-incidence cycle; full class36h² lies in V.','An omitted term in the relative flag pushforward or a cycle requiring unsupported genericity.','Independent complete polynomial pushforward and independent Grassmannian degree, with written incidence realization.',[]),
20:('Trace-normalized comparison belongs to the displayed conic normal model; original Blaschke frame scalar and all six same-energy contributions remain missing.','A change of trace/residue orientation or an unprovided original-normal-to-model scalar.','Written normalization exact sequence and relative-duality review; primary residue conventions inspected. No new analytic gluing calculation.',[]),
21:('Exact order2 on each actual normalization component only; global gluing/push survival and degree-dependent stabilization remain pending.','p_*xi²=0 despite nonzero l, or an actual rigidification removing the specified degree-zero bridge Gm.','Written projective-bundle and stabilizer calculation; primary finite checks inspected.',[]),
22:('The Rees cover is the inherited double cover of the elliptic base E. The shorthand w²=tf must not be recast as a hyperelliptic cover of P1. Original84/95 maps remain absent.','A mismatch of the inherited bielliptic deck marking or a same-open map escaping the rational rank2 H1 triple-product obstruction.','Written parity, local boundary weights and rank2 triple-cup arguments; inherited391/392 receiver reconstructed to resolve the hypothetical hyperelliptic objection.',[]),
23:('Primitive embedding is abstract even-lattice geometry, not an actual3-adic geometric marking or membership certificate.','Failure of even unimodularity or of an isomorphic projection of the complete discriminant glue graph.','Independent full22 Gram/index/signature check and written graph-of-anti-isometry primitivity argument.',[]),
24:('Literal K3 graph object: Ext2 upper bound only, rank1 K3 coefficient and tau0; originalPicard19 identity absent.','A missing higher Chern term, wrong graph normal bundle, or misuse of the spectral-sequence bound as equality.','Written full graph/normal/GRR/Kunneth derivation and independent132865 numerical bound.',[]),
29:('Whole class of induced affine order3 Kummer actions, including lifts cubing to inversion; non-induced automorphisms and unmarked maps remain open.','An allowed induced action with H2 fixed rank other than10 or a failure of the C3 mod2 classification.','Independent enumeration of all translations for both mod2 types, plus written H1/wedge/exceptional decomposition.',[]),
31:('Chosen actual2-adic marking at64/128, all End50 and NS25 identities; no crystalline3 or characteristic-zero identification.','A failed arithmetic/Rosati square or a claimed F3-defined basis vector not invariant under its arithmetic action.','Independent all100 arithmetic and100 Rosati checks and NS100 mod2 rank; product saturation independently reviewed in writing.',[]),
32:('Same literal nonexternal graph object as24; lowExt does not supply18 independent K3 coefficients or nonzero tau.','A claimed full-p consequence from the rank1/tau0 object.','Full written object/GRR/Ext review shared with24, independent arithmetic bound.',[]),
33:('Seven rational connecting lifts only; three normal-class lifts and full mixed obstruction matrix remain.','A nonzero rational transition remainder on the literal surface or a lift pole on its declared overlap.','Independent verification of allseven exact rational identities, chart regularity and full three-chart cocycle/independence proof.',[]),
43:('Actual geometric End0 is degree5 division over Q(sqrt(-11)), not merely an algebra of dimension50. Half-swap is rational with essential2.','A geometric matrix-algebra receiver would invalidate the division step, but actuallocalindices5 exclude it here.','Written noncommutative idempotent/Albanese argument and independent3-adic cyclic-division verification.',['CM11-division-check-v1.json']),
47:('F2 norm correspondence changes the exact old kernel and has imageindex8; H1zero and characteristic3 bridge absent.','Failure of SN=NA or a claimed same-kernel descent despite incompatible eigenspace multiplicities.','Independent full7x6 corestriction/rank/Smith/kernel checks and written actual divisor-cycle realization.',[]),
50:('New exact2-primary Chow difference and complete134-translate subgroup only; no universal Chow-kernel theorem.','Vanishing Albanese detector or absence of actual principal rational equivalence killing2Delta_s.','Independent actual2-torsion points and cyclotomic detector; full written principal-divisor/Pontryagin orbit proof.',[]),
51:('The geometric division scope is retained; prime3 Cartier coefficients kill the order5 morphism; root66 is a distinct H1zero NS projector.','Failure of target invertibility of5, failure of Z-linearity, or substitution of an NS projector for the H1 action.','Written Cartier coefficient proof and swap-H1 proof, independently verified actualdivision guard.',['CM11-division-check-v1.json']),
57:('Relations are exactly those of the specified expanded134-translate subgroup, not all same-functional targets.','A relation violating one of degree/mod67/mod2 detectors or an unsupported universal extrapolation.','Same independent actual branch/detector calculation and full written subgroup proof as50.',[]),
68:('ActualC13 and actual product targets; full18/43 functionals agree by translation; originalCM15 H1 remains missing.','Zero theta Albanese value5s13 or loss of the exact product projection detecting the difference.','Independent actualJ13 branch order plus written theta detector, full-functional invariance and product projection.',[]),
69:('Integral Tate and CRT at2,5 on actualF9 Tate modules; explicit isogeny equations and fullNS40 are not computed; F3 failure is only naive integral splitting.','Failure of q irreducibility/maximal order at2 or5, failure of integral Hom surjectivity, or psi not killing actualdelta7.','Independent actualF9 point count/local factors/resultants; primaryTate reading and full written module/CRT/quotient/Bezout argument.',[]),
56:('Specific rational four-arrow diagram and transported metrics; original fixed objective and prescribed external holonomy remain separate.','A nonzero metric-adjoint defect or prescribed external holonomy failing to preserve the selected form.','Independent12 projections and3 inverse-Gram metrics; written common-metric/holonomy/Cayley-Menger proof.',[]),
60:('All85 marks preserved on the full four-coordinate periodic carrier. Completed-product homotopy requiresC4; fine3-skeleton is not equivalent to old3-skeleton.','One fine mark not closed/not recovering its literal old column, or a claim of whole-skeleton equivalence despite H3 ranks84 and1299.','Independent all85 fine-chain boundaries/collapses and old sole relation; written tensor contraction/cup/primitivity. Full1296 primary loop inspected, not independently repeated.',['topology-signs-v1.json']),
61:('Graded metrics and allfour flat coordinate prisms/adjoints are fixed; nearest form depends on that Frobenius objective. MissingC4 top defect persists.','A graded commuting form outside convolution tensor identity, or nonpositive Fourier/Gershgorin data.','Written complete commutant/projection classification; independent all81x81 entries, allorigin translations, positivity and both exactcosts.',['topology-signs-v1.json']),
63:('Third coherence only; Koszul differential gives F3degree-2. Finite controls are not an all-basis test on394000 squares.','A wrong odd composite sign in delta(-R3K3), or violation of R3P^3=0.','Independent allbasis triples on2-edge path and81 third-coherence checks on each actual788/500 path, plus general written product-DGA proof.',['topology-signs-v1.json']),
66:('Same actual symmetric CH1_Q image is essential for Galois averaging. NecessaryNSden10; displayedcycleden330 not minimal. H1zero; torsion forgotten.','Same numerical image without the symmetric Chow representative lift, or failure of e_a e_b=e_b.','Independent full50x50 contractions and10 conjugate factorizations, plus written exactChow same-image/descent proof.',[]),
71:('Correctedv2 nontracialPF state only. Finite Toeplitz corners are not a compatible unital AF limit map. Lance nuclearity theorem is imported, publisherabstract verification only.','Equal PF diagonal weights contradicting the witness, failure of bounded invertible density, or an amenableF2 action with nuclear crossed product despite invarianttrace retraction.','Independent9 incidence blocks and19 density ratios; writtenGNS/modular/Toeplitz/CP/nuclearity proofs. Primary allunit loops inspected, not independently re-enumerated.',[]),
72:('Mode-basis inclusion events differ from old-coordinate conditioning. Rational unital retract differs fromDPPkernel and fails strictcup.','A negative or nonnormalizing required-rank minor, a boundary commutator, or an old-coordinate identification of the changed event.','Independent allrequired-rank minors for allthree pair removals, homotopy and cupdefect; written changedbasis interpretation.',[]),
73:('Mandatory extra guard: a positive symmetric H commuting with originalB andB^t and makingP self-adjoint exists iff alpha=beta=0. Splitmetric valid after changing those original guards only.','A nonzero-parameter positiveH satisfying allthree originalmetric conditions, or a failed symbolicSDR identity.','Independent allSDR identities overQ(alpha,beta), exact transferredcycle and-second-order term; universal written metric obstruction; source finiteHPL window checked.',[]),
}
qualified={18,22,60,71,73}
out=[]
for o in required:
    lane,primary=prim[o];q,f,d,extras=details[o]
    evid=[pin(OUT/'review-derivations-v1.md'),pin(OUT/'independent-checks-v1.json')]
    evid += [pin(OUT/e) for e in extras]
    evid += [pin(e['path']) for e in primary.get('evidence',[]) if Path(e['path']).is_absolute() or (ROOT/e['path']).exists()]
    dedup={e['path']:e for e in evid}
    out.append(dict(ordinal=o,id=primary.get('id'),verdict='accept-qualified' if o in qualified else 'accept-scoped',qualification=q,review_depth=d,blocking_fault=False,evidence=list(dedup.values()),falsifier=f,residuals=[primary.get('remaining_operand',primary.get('next_exact_test','Actual named attachment and original cup/marking data remain.'))],
        reviewed_statement=primary.get('statement',primary.get('new_statement')),original_full_parent_closed=False,automatic_promotions=0,
        authority=dict(computational='Independent exact scope stated in review_depth and receipts; other primary outputs code/written reviewed.',written='Receiver-local derivation reviewed; imported inputs and missing comparisons are explicit.',imported_theorem='Primary-source/local-invariant authority retained where used; Lance full proof not independently read.',formally_verified=False,native_composable=False),
        correction_request_ids=(['GR-73-METRIC'] if o==73 else ['GR-22-BASE'] if o==22 else ['GR-60-AXES'] if o==60 else [])))
save('per-test-reviews-v1.json',dict(schema='Theory394GeometryRootPerTestReviews-v1',count=28,records=out,automatic_promotions=0,root_adjudication_required=True))

corrections=[
dict(id='GR-73-METRIC',ordinal=73,severity='mandatory-composition-qualification',blocking_core_result=False,status='advisory-request-to-root',requested_append='Retain the universal guard that positiveH with [H,B]=[H,Bt]=0 and HP=P^tH exists iffalpha=beta=0; every nonzeroHPL perturbation requires changing an original commutation/adjoint guard.',proof=pin(OUT/'review-derivations-v1.md'),calculation=pin(OUT/'independent-checks-v1.json'),preserve_primary=True),
dict(id='GR-22-BASE',ordinal=22,severity='nonblocking-receiver-description',blocking_core_result=False,status='advisory-request-to-root',requested_append='Specify that w²=tf is the inherited double cover of ellipticE; it is not a hyperelliptic cover ofP1. The actual bielliptic sheet marking is retained.',resolved_hostile='The provisional -I hyperelliptic objection was withdrawn after reading the inherited receiver.',preserve_primary=True),
dict(id='GR-60-AXES',ordinal=60,severity='nonblocking-receiver-description',blocking_core_result=False,status='advisory-request-to-root',requested_append='Describe the full periodic receiver as fourcoordinates eachofperiod3, refined toperiod6; retain the explicitC4/completion guard alongside the85-mark split injection.',preserve_primary=True)]
save('correction-requests-v1.json',dict(schema='Theory394GeometryRootCorrectionRequests-v1',automatic_promotions=0,records=corrections,primary_evidence_mutations=0))

# Freeze the exact primary packet and every evidence operand referenced by it.
inputs=set()
for lane in ['geometry','root']:
    inputs.update((PACK/lane/n) for n in ['advisory-packet-v1.json','per-test-results-v1.json'])
for n in ['geometry/seal-v1.json','geometry/receiver-descriptions-v1.json','geometry/geometry-derivations-v1.md','geometry/source-pins-v1.json','root/root-derivations-v1.md','root/source-readings-v1.json','root/discovery-addendum-v1.json','root/gns-state-correction-v1.json','root/lance-supporting-reference-v1.json','continuity-review/crossline-metric-probe-v1.json']:
    inputs.add(PACK/n)
for _,p in prim.values():
    for e in p.get('evidence',[]):
        x=Path(e['path']);x=x if x.is_absolute() else ROOT/x
        if x.exists():inputs.add(x)
for n in ['AGENTS.md','campaign-code/theory389/geometry/CM11-ambient-proof-v1.md','campaign-code/theory389/geometry/cm11_actual_marking_v1.py','campaign-code/theory391/geometry/geometry-derivations-v1.md','campaign-code/theory392/geometry/geometry-derivations-v1.md']:
    inputs.add(ROOT/n)
seal=read(PACK/'geometry/seal-v1.json');mismatches=[]
for e in seal['artifacts']:
    now=pin(e['path'])
    if now['sha256']!=e['sha256']:mismatches.append(dict(expected=e,observed=now))
assert not mismatches
save('input-pins-v1.json',dict(schema='Theory394GeometryRootReviewInputs-v1',captured_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),repository_HEAD=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),primary_campaign_baseline='1de56b21e6de4e137d03a96f2298ccbffeb529f3',inputs=[pin(p) for p in sorted(inputs)],geometry_seal_artifacts_verified=len(seal['artifacts']),mismatches=mismatches,source_mirror_mutations=0,automatic_promotions=0))

sources=[]
for sid,url,scope in [
('Tate1966','https://pazuki.perso.math.cnrs.fr/index_fichiers/Tate66.pdf','Main theorem andLemma1, PDFpages0-1; integralfinite-fieldHom completion atell!=p.'),
('Beukers-Heckman1989','https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf','Proposition3.2, irreducibilityandLeveltTheorem3.5, PDFpages6-7; companion realization with disjoint spectra.'),
('Catanese-Dettweiler','https://www.mathe8.uni-bayreuth.de/de/team/prof-fabrizio-catanese-old/pdf/148.pdf','Theorems1.1,1.2, compact-baseHodge decomposition and unitaryflat semiampleness iff finite monodromy; semistable reduction guard.')]:
    sources.append(dict(id=sid,url=url,scope=scope,access='PrimaryPDF read usingweb after local pdftotext unavailable; no source mirror mutation',authority='Imported classical theorem, not a new formal proof'))
local_windows=[
('../poly-assist/sources/arxiv/2609.27799/source/anghel_aksz_gcorners_V29.tex',4150,4230),
('../poly-assist/sources/arxiv/2610.01460/source/Amenable_AF.tex',180,232),
('../poly-assist/sources/arxiv/2609.20556v1/source/conditional_dpp.tex',282,310),
('../openai/math/preprints/A-Conditional-Reduction-for-Algebraic-Kuga-Satake-Correspondences-September-10-2026/build/sections/generic.tex',271,345),
('../openai/math/preprints/Algebraicity-of-Kuga-Satake-Correspondences-for-K3-Surfaces-October-3-2026/build/manuscript.tex',4522,4578)]
for n,start,end in local_windows:
    p=ROOT/n;lines=p.read_text().splitlines(keepends=True);span=''.join(lines[start-1:end]).encode()
    sources.append(dict(source=pin(p),read_lines=[start,end],read_span_sha256=hashlib.sha256(span).hexdigest(),mirror_read_only=True,authority='Exactsourcewindow and its local application/guard reviewed'))
save('source-review-v1.json',dict(schema='Theory394GeometryRootSourceReview-v1',sources=sources,Lance='Only root publisher-abstract verification is inherited; fullproof not independently read. Classical theorem remains imported.',source_mirror_mutations=0,automatic_promotions=0))

save('resolved-hostiles-v1.json',dict(schema='Theory394GeometryRootResolvedHostiles-v1',automatic_promotions=0,records=[
dict(ordinals=[22],hypothesis='The deck action shouldbe hyperelliptic -I.',decision='Rejected for this actual receiver: inheritedcover is bielliptic overE.',requires_mathematical_correction=False,description_clarification='GR-22-BASE'),
dict(ordinals=[43,51],hypothesis='GeometricEnd50 couldbe M5 ofquadraticcenter, invalidatingdivision idempotent argument.',decision='Rejected for actualJ11 by exactlocalindices5 and inheritedgeometricdimension sandwich.',evidence=pin(OUT/'CM11-division-check-v1.json'),requires_F3_only_restriction=False),
dict(ordinals=[73],hypothesis='A splitmetric could preserveoriginalB/Bt while orthogonalizingnonzeroHPL.',decision='Excluded universally; positivity forces bothcouplingszero.',correction_request='GR-73-METRIC')]))

artifacts=[pin(p) for p in sorted(OUT.iterdir()) if p.is_file() and p.name not in ['advisory-packet-v1.json','seal-v1.json']]
packet=dict(schema='Theory394GeometryRootIndependentReviewPacket-v1',role='Freshskeptical mathematical/source reviewer',owned_directory=str(OUT.relative_to(ROOT)),reviewed_ordinals=sorted(required),count=28,verdict_counts=dict(accept_scoped=23,accept_qualified=5,reject=0),blocking_faults=[],mandatory_new_qualifications=['GR-73-METRIC'],nonblocking_description_clarifications=['GR-22-BASE','GR-60-AXES'],per_test_reviews=pin(OUT/'per-test-reviews-v1.json'),derivations=pin(OUT/'review-derivations-v1.md'),corrections=pin(OUT/'correction-requests-v1.json'),input_pins=pin(OUT/'input-pins-v1.json'),source_review=pin(OUT/'source-review-v1.json'),resolved_hostiles=pin(OUT/'resolved-hostiles-v1.json'),artifacts=artifacts,automatic_promotions=0,root_adjudication_required=True,atlas_mutations=0,grammar_mutations=0,primary_evidence_mutations=0,source_mirror_mutations=0,commit_or_push=False,all_broad_parents_open=True,all15_benchmark_gates_open=True,formal_proofs=0,native_admissions=0,
    exact_scope='All89CM19pairs; all7K3lifts; all34K0matrices and1088Adimages perprime; all85literalmarks; all100arithmetic/100Rosati equations; allrequiredDPPminors; symbolicHPL. Full1296cellloop and allAFmatrixunits are code-reviewed only.',
    strongest_successors=['OriginalF3quotientdescent/fullNS40/isogenyequations','ActualoriginalCM15H1/cup maps','Actualoriginalfull-p object and fullmixedK3obstructionmatrix','Namedoriginal85/95 attachment withC4/cup/metricdata','AFstate/metric/cup correspondence beyond finitevacuumcorners','NonzeroHPLmetriccomparison explicitly changing originalB/Btguard'])
save('advisory-packet-v1.json',packet)
save('seal-v1.json',dict(schema='Theory394GeometryRootIndependentReviewSeal-v1',automatic_promotions=0,packet=pin(OUT/'advisory-packet-v1.json'),artifacts=[pin(p) for p in sorted(OUT.iterdir()) if p.is_file() and p.name!='seal-v1.json'],reviewed_count=28,root_adjudication_required=True))
print('SEALED28 reviewrecords:23accept-scoped,5accept-qualified; mandatory73 metricguard; no blocking faults')
