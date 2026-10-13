from pathlib import Path
from hashlib import sha256
import json,gzip
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent;I=R/'campaign-code/theory397/integral-history';P=R/'campaign-code/theory397/root'
def load(p):return json.loads(p.read_bytes())
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def write(n,j):(D/n).write_text(json.dumps(j,indent=2,sort_keys=True)+'\n')
qual=[
 dict(id='even-power-puncture-coset-count',severity='material-local-count-correction',affected_tests=[2,3,7,16,39,42,46,55],correction='For the literal half-integer puncture coset, even m has all81|m|^4 preimages inside U, so m=±2 gives1296, not1215. Odd m has81(|m|^4-1). The algebraic restriction obstruction remains valid.',evidence=pin(D/'original-power-parity-correction-v1.json')),
 dict(id='connected-correspondence-retained-basepoints',severity='constructive-choice-qualification',affected_tests=[2,3,37,38,39],correction='Retain component maps and use the80 explicit lexicographic integer-grid paths and3 constant connectors for the83 tree edges. A tree constantly mapped to one target point instead requires separately chosen basepoint-changing homotopies. The graded maps, cup comparison and lower kernel ranks168,166 are unchanged.',evidence=pin(D/'connected-y-basepoint-repair-v1.json')),
 dict(id='prime-five-cohomological-residue-variance',severity='material-integral-variance-correction',affected_tests=[42],correction='The etale cohomological residue module is ker(sum: Z_ell(-2)^81 -> Z_ell(-2)). The quotient by the diagonal is the linking-cycle homology module. Do not identify them by dividing81, especially at ell=3.',evidence=pin(D/'prime5-residue-variance-correction-v1.json')),
 dict(id='completed-quotient-cup-action-current-residual',severity='new-reviewed-local-producer',affected_tests=[4,38,53,56,73],correction='The quotient action on literal mod5 H1 and its3-dimensional cup/Bockstein image is now constructed for all120 elements, with explicit pullback variance and Lie-bracket preservation. Keep the full22/31 cellular action,9 remaining H2 directions, integral3-primary action and original building/recorder comparisons pending.',evidence=pin(D/'quotient-cup-action-v1.json'))]
write('qualification-register-v1.json',dict(schema='Theory397IndependentReviewQualifications-v1',qualifications=qual,required_root_action='Adopt these current qualifications additively; never mutate the primary sealed evidence.',automatic_promotions=0))
# Exact source windows and sealed artifacts, not an assertion of full proofs.
packet=load(I/'sealed-advisory-packet-v1.json')
for q in packet['files']:
 b=Path(q['path']).read_bytes();assert len(b)==q['bytes'] and sha256(b).hexdigest()==q['sha256']
windows=[]
for name in ['fresh-source-read-windows-v1.json','mechanism-exact-source-windows-v1.json']:
 rows=load(I/name)
 for row in rows:
  p=R/row['path'];b=p.read_bytes();assert sha256(b).hexdigest()==row['sha256'];a,z=row['lines']
  assert '\n'.join(b.decode().splitlines()[a-1:z]).strip('\n')==row['text'].strip('\n')
 windows.append(dict(manifest=pin(I/name),exact_windows=len(rows)))
# Additional direct matrix/cup/variance review for the connected correspondence.
# Tiny integer multiplication avoids importing the primary implementation.
g=load(I/'connected-graded-correspondence-v1.json')
for k in (1,2):
 M=g[f'H{k}_map'];S=g['integral_sections'][str(k)];n=len(M)
 assert [[sum(M[i][a]*S[a][j] for a in range(len(S))) for j in range(n)] for i in range(n)]==[[int(i==j) for j in range(n)] for i in range(n)]
assert g['kernel_ranks']==[0,168,166,0]
review={
1:('independent exact reconstruction','All-multiplier next wall, common81-sector primary bound, all80+162 comparisons,243-sector cover and off-ray84-phase certificate','work2-reconstruction-v1.json'),
2:('written proof plus exact oriented controls and count correction','Original topological signed powers are valid; even-isogeny preimage count corrected; source character chi^m retained','integral-controls-v1.json'),
3:('written geometric/attaching review plus exact count correction','Original signed cellular maps and actual arithmetic words remain distinct from the recorder attachment','integral-controls-v1.json'),
4:('independent exact matrix/group-ring/cup reconstruction plus new quotient action','Actual22/31 K(N,1), torsion5,5,15, rationalH2rank9, fullFox and literal equivariant sl2 cup/Bockstein image','arithmetic-reconstruction-v1.json'),
5:('independent primitive-lattice reconstruction and written obstruction','Degree8 ranks95/95 and112 saturated relations; ordinary common-degree cup obstruction; historical degree7 not credited','other-exact-reconstruction-v1.json'),
6:('independent exhaustive source-law audit; primary native execution retained','All2916 source intervals and36 exact independent81-atom fibres; growing retained input; no physical clock','integral-controls-v1.json'),
7:('independent written weighted-domain proof with endpoint hostile','L2/maximal alpha>2, minimal form core alpha>=4; alpha3 separates them; smooth original metric not supplied','mathematical-review-v1.md'),
16:('independent exact local homotopy reconstruction plus tensor-sign proof review','Weak ordered diagonal terms required under reversal; primary all-mark triple-H receipt is computational, not original nonproduct bar3','integral-controls-v1.json'),
25:('independent exact all57 lattice intersections and written toric review','Toric O(1)+O(-1)+O has determinant1 but c2=-1; all57 Q2 lattices change; fields remain distinct','other-exact-reconstruction-v1.json'),
28:('independent all964 seam reconstruction plus closed-form proof review','Actual deck transport/cocycle and anisotropic D4 form identity; retained refinement required','deck-native-af-reconstruction-v1.json'),
36:('independent written exact integration','Changed rho=2+cos and sin force yield the stated unique periodic shear constant; original density and physical clock remain distinct','mathematical-review-v1.md'),
37:('direct exact graded sections and cup/variance review with explicit repaired paths','Connected correspondence split-surjective; lower kernels168,166; 83 tree paths now explicit','connected-y-basepoint-repair-v1.json'),
38:('written actual RAAG-cell/presentation review and independent arithmetic consumer','Two new2cells and two3cells change the pathRAAG receiver; no unchanged Tietze or Massey pullback claim','arithmetic-reconstruction-v1.json'),
39:('written domain/variance review with retained-path repair','Weighted Green residue model and reverse nilmanifold correspondence do not alter MHS or original Gaussian H1 obstruction','mathematical-review-v1.md'),
40:('independent selector law audit and written stuttering proof review','Retained input grows with finite independent selectors; external diffuse tail and physical clock remain distinct','integral-controls-v1.json'),
42:('independent finite-field reconstruction and required integral-variance correction','All9 torsion points/81 sections/Frobenius valid; cohomological residue is kernel of sum, not diagonal quotient','other-exact-reconstruction-v1.json'),
44:('independent512-bit ball validation plus exact rational proof review','All16 marker enclosures and20 branch decisions pass; this is a computable-real observer on a specified branch','other-exact-reconstruction-v1.json'),
46:('independent local reversal homotopy and written marked tensor review','Actual marked negative power coefficients preserve Koszul/middle-shuffle and separate metric/bar interfaces','integral-controls-v1.json'),
48:('independent finite necessary-quotient reconstruction and source-hypothesis review','All90 projection pairs plus4 mixed relations yield Smith2^27,4^6,8^2; no Witt initiality or smooth Nygaard promotion','witt-reconstruction-v1.json'),
53:('written whole-shuffle and actual attachment review; independent literal cup consumer','Full terminal histories remain distinct; stuttering and added action groupoid cannot erase an original attaching degree','arithmetic-reconstruction-v1.json'),
54:('independent exhaustive conditional block enumeration','Two exact1509376 slices and two zero controls; total3018752 is a lower bound only','integral-controls-v1.json'),
55:('independent Work2 certificates and weighted-core written proof','Actual metric wall and changed phase valid; original cochain metric is not a Green-form mass metric','work2-reconstruction-v1.json'),
58:('independent all-seam reconstruction and written Einstein/nonunimodularity review','D4 anisotropic energy map holds; Ric=-3/2 solvable extension changes compactness/lattice/state','deck-native-af-reconstruction-v1.json'),
67:('written exact polynomial/state norm review and primary six service probes retained','Matrix-unit cross terms vanish; error formula retains rho_bb/6; spatial and internal expectations have different commutation guards','mathematical-review-v1.md'),
56:('independent exact graph/Schur/Smith reconstruction','Gram[[4,-1],[-1,4]],CM-60,criticalZ15 and two rank2 energy excesses; no arithmetic graph identification','root-linear-reconstruction-v1.json'),
60:('independent exact tensorSDR/projector reconstruction and DGA/metric proof review','E175 retained; declared new cup and changed metric valid; old fine diagonal and integral/geometric comparison remain open','root-linear-reconstruction-v1.json'),
61:('independent exact literal weighted Gram/equality section reconstruction','HC versus R duality,27 translation stabilizers, weightedCM and strict equality minimum; box/sector and smooth metric separate','root-linear-reconstruction-v1.json'),
63:('read-only actual service positives/changed/hostiles plus cubical proof review','Actual1288-edge saturation gives DGA section; signed arities2..4 pass; native initial law is not occupation','deck-native-af-reconstruction-v1.json'),
66:('coefficient/variance boundary review; specialized Chow proof assigned to geometry reviewer','Disjoint/product maps preserve retained choice and invert2; actual finite-field Chow upgrade requires and receives separate geometry review','mathematical-review-v1.md'),
71:('AF gauge/state/filtration boundary review; zeta enclosure proof assigned to analytic reviewer','AF action preserves base gauge/state but changes interior filtration; zeta certification remains separately reviewed by analytic lane','deck-native-af-reconstruction-v1.json'),
72:('independent exact any-partner reconstruction and linear-algebra proof','Prescribed DPP fails image/kernel invariance, excluding any adjacent partner; alternative two-axis average has explicit losses','root-linear-reconstruction-v1.json'),
73:('independent exact literal Magnus/Fox/Bockstein reconstruction and new equivariance producer','All3 literal sl2 equations and120 quotient actions hold on the cup image;9 otherH2 directions and full cellular lift remain','arithmetic-reconstruction-v1.json'),
74:('independent finite-block reconstruction and infinite action/source theorem proof review; noise portion delegated to analytic reviewer','Faithful infiniteF2 action is state preserving and nonamenable; internal expectations fail; conditional memory is a separate stochastic receiver','deck-native-af-reconstruction-v1.json')}
inttests=load(I/'per-test-results-v1.json')['tests'];rootests=load(P/'per-test-results-v1.json')['records'];rows=[]
for lane,tests in [('integral-history',inttests),('root',rootests)]:
 for t in tests:
  n=t['ordinal'];depth,conclusion,evidence=review[n]
  rows.append(dict(ordinal=n,id=t['id'],lane=lane,verdict='accept scoped conclusion with mandatory current qualifications',review_depth=depth,reviewed_conclusion=conclusion,evidence=[pin(D/evidence)],required_qualification_ids=[q['id'] for q in qual if n in q['affected_tests']],whole_parent_closed=False,automatic_promotions=0))
assert len(inttests)==24 and len(rootests)==9 and len(rows)==33
write('per-test-review-v1.json',dict(schema='Theory397IndependentIntegralRootPerTestReview-v1',records=sorted(rows,key=lambda r:r['ordinal']),automatic_promotions=0))
source_actions=load(I/'literal-source-coverage-v1.json')['source_actions'];supp=load(I/'supplemental-source-coverage-v1.json')['sources'];assert len(source_actions)==22 and len(supp)==3
write('source-review-v1.json',dict(schema='Theory397IndependentIntegralSourceReview-v1',exact_windows=windows,literal_source_actions=[dict(ordinal=x['source_action_ordinal'],verdict='receiver-specific guarded application accepted',original_predicates_pending=True,not_independent_families=True) for x in source_actions],supplements=[dict(id=x['id'],verdict='bounded changed receiver accepted with source guards') for x in supp],findings=['Source20 actual amalgam is additionally justified by its explicit tree stabilizers; intermediate base Z is not silently assigned infinite units.','Exterior Schreyer source field assumptions do not automatically prove integral transfer; the local integral lattices were independently reconstructed.','Source13 finite Nygaard uses smooth proper prismatic data and semilinear scalar conventions; the singular finite Witt quotient is only a necessary local test.','Toric complex and Q2 valued receivers share a cocharacter, not a field identification.','Native, HSI/EML and physical ODE receivers keep clocks, operation closure, branch, precision and retained diffuse state distinct.','Gardella invariant-state/invariant-trace boundary supports the rejection of amenability for the actual PF-preserving free action.'],automatic_promotions=0))
outputs=[p for p in D.iterdir() if p.is_file() and p.name not in ['advisory-packet-v1.json','seal-v1.json']]
advisory=dict(schema='Theory397IndependentIntegralRootReview-v1',status='PASS with mandatory additive qualifications',automatic_promotions=0,root_adoption_required=True,scope=dict(integral_tests=24,root_tests=9,literal_binding_associations=750,literal_sources=22,supplements=3,sealed_primary_files_checked=107),
 primary_inputs=[pin(I/'sealed-advisory-packet-v1.json'),pin(I/'per-test-results-v1.json'),pin(I/'derivations-v1.md'),pin(P/'advisory-packet-v1.json'),pin(P/'current-root-derivations-v1.md')],
 tests=sorted(rows,key=lambda r:r['ordinal']),qualifications=pin(D/'qualification-register-v1.json'),source_review=pin(D/'source-review-v1.json'),proof_review=pin(D/'mathematical-review-v1.md'),
 novel_reviewer_producer=pin(D/'quotient-cup-action-v1.json'),
 recurrent_lanes=dict(conditioned_discrete_Lie='Actual source20 H1/cup/Bockstein quotient action constructed; full cellular/building/9D remainder pending.',conditioned_condensed_perfectoid='Necessary finite Witt projection quotient and lci Frobenius boundary checked; initiality and smooth/derived/tower bridge pending.',Hodge='No new claim from this review; actual geometry/H1/Chow review is separate.',categorical_Kahler='No new native Floer/categorical adapter; unchanged client receipt.',orthogonal_surprise='Conjugation already supplies the mod5 H1/cup-image action without waiting for the full cellular module. This narrows a historical missing-producer guard.',trajectory_policy='No learned promotion or ranking claim; exact actual-service hostile rejection remains the authority boundary.'),
 effort_estimate=dict(total_substantive_units=22,independent_mathematical_review_and_reconstruction=20,novel_source20_quotient_action=2,protected_paper_execution_candidate_units=2,reading_packaging_and_unchanged_replay_credit=0,estimate=True),
 authority='Exact reconstructions and written receiver-local review at the depths recorded per test. No Lean kernel verification, automatic promotion, full-source theorem certification, native atlas registration or whole-parent closure.',
 remaining_debt=['Full22/31 equivariant cellular action and the nine otherH2 directions','New noncyclic bar3 cycle','Work2 next branch and smooth marked metric/domain adapter','Witt initiality and compatible F/V/restriction with derived comparison','Full61-variable count','Original recorder/physical clock and strict geometric quotient cup comparison'],
 files=[pin(p) for p in sorted(outputs)])
write('advisory-packet-v1.json',advisory)
write('seal-v1.json',dict(schema='Theory397IndependentIntegralRootReviewSeal-v1',packet=pin(D/'advisory-packet-v1.json'),files=advisory['files'],automatic_promotions=0))
print('PASS final review:24 integral+9 root;3 corrections+1 completed local producer;107 sealed inputs;35 source windows;22 literal sources+3 supplements')
print(json.dumps(pin(D/'advisory-packet-v1.json')))
print(json.dumps(pin(D/'qualification-register-v1.json')))
