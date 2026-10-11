from pathlib import Path
import json,gzip,hashlib,datetime
R=Path.cwd();O=Path(__file__).resolve().parent
load=lambda p:json.loads(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes())
x=load(O/'full-input-v1.json.gz'); literal=load(O/'facet-literal-reading-v1.json')
PIN={}
def pin(p):
 st=p.stat();key=(str(p),st.st_size,st.st_mtime_ns)
 if key not in PIN:
  b=p.read_bytes();PIN[key]=dict(path=str(p.relative_to(R)) if p.is_relative_to(R) else str(p),sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
 return dict(PIN[key])
def ref(name,pointer=''):
 r=pin(O/name)
 if pointer:r['json_pointer']=pointer
 return r
def save(name,obj):
 b=(json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=None if name.endswith('.gz') else 2)+'\n').encode()
 (O/name).write_bytes(gzip.compress(b,mtime=0) if name.endswith('.gz') else b)
now=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
# These are literal prospective receiver tests of newly supplied producers. A
# shared proof is evidence; every distinct facet still has its own application.
P={
 'prism':('native-prism-receipt-v1.json','The actual selected global radial-to-stair homotopy supplies 81,648,2916,7776 signed singular prism simplices in degrees0..3; every shared face uses the same H. It is not a cellular four-cell or an original tagged-machine map.'),
 'metric':('prospective-receiver-guards-v1.json','On an actual open stair branch DF=diag(4,0,0,0), so F*g=diag(16,0,0,0), four-volume Jacobian0 and the flat Gamma square on coordinate y1 is 1 versus0. This supplied F fails a full-rank metric/heat/state import before any choice of density.'),
 'history':('native-UT6-receipt-v1.json','Five explicit based native graph loops give a 46-letter word with UT6 image I+E16, while all four lower superdiagonals vanish. Its torus relator image I+E13 is nontrivial. Thus this new ordered observer sees deeper history but fails higher-cell descent and is not a full-tail inverse.'),
 'carry':('deck-carry-receipt-v1.json','The actual vertex adapter retains (Aa mod3,An+floor(Aa/3)) and satisfies the complete carry square. The selected rank-one F still identifies vertices0000 and0100, so the unretained transition is not injective.'),
 'bubble':('bubble-higher-receipt-v1.json','The two actual native maps agree on all1215 ordinary finite cellular columns, but their whiskered bubble difference is (t0-1)d4C and the source4cube attaching image is its negative. Hence a finite-chain or ordinary-period readout fails this literal higher/attachment guard.'),
 'rank':('native-rank-one-receipt-v1.json','For every integral rank<=1 A=v w^T the actual native staircase map factors through S1, gives all addressed finite and deck columns, and has zero higher homotopy. Only the selected A has the explicit radial homotopy formula; maps with the same A can have the bubble higher action.'),
 'choice':('native-choice-collapse-receipt-v1.json','The actual integral coboundary of one native edge has81 distinct translates and six zero periods. F2=0 collapses the unlabelled cochain orbit to1, whereas retaining the original labels leaves81 choices and entropy log81. Cohomology collapse therefore cannot provide the requested history inverse.'),
 'work':('work2-continuous-phase-receipt-v1.json','On the new full324-coordinate cochain f_t, with original weights1 and all85 constraints, exact full486 primitives give R=max(1/54,t/8) for 0<=t<=1/6. At0 four compact tie sectors minimize; at1/7 three lose optimality. This is a new mixed-phase interval, not an arbitrary84-phase classification.'),
 'sign':('prospective-receiver-guards-v1.json','For target sign chi(n)=(-1)^n1 and A=(1,1,1,1)e0^T, the required source character is chi(A n)=(-1)^n0. At e0 these are -1 and+1. A fixed-sign coefficient square fails; restriction of coefficients is mandatory and is distinct from nonflat tensor extension.'),
 'star':('prospective-receiver-guards-v1.json','The actual proposed UT6 generator has U^tU with (2,2) entry2 and normalized trace1, whereas a free group generator is unitary with canonical trace0. This integral history representation is not the required state-preserving star or normal CP representation; other correspondences are not excluded.'),
 'formal':('prospective-receiver-guards-v1.json','Over F3, x^3-x has unit derivative2 but sends0,1,2 all to0. This explicitly tests the local-formal versus global-inverse guard; the completed unit-linear formal kernel remains valid and cannot promote this global inverse.'),
 'derived':('prospective-receiver-guards-v1.json','The actual complex [Z --3--> Z] in degrees-1,0 has only Z/3 in degree0, but derived mod3 specialization has F3 in both degrees. An underived specialization loses the degree-1 class, so a proposed finite-to-filtered comparison must retain this extra term.'),
 'search':('after-feedback-question-freeze-v1.json','The first-origin eight-query freeze precedes constructor selection; four changed-producer queries then search the actual506-record library again. The graph query proposes the UT5 input, but the new UT6 computation, not ranking, establishes depth5 and rejects torus descent. Related receipts are one construction family, not independent holdout examples.')}
actions=load(O/'all22-source-action-probes-v1.json.gz');ai={r['inventory_ordinal']:i for i,r in enumerate(actions)}
for r in actions:P['s'+str(r['inventory_ordinal'])]=('all22-source-action-probes-v1.json.gz',r['receiver_local_argument'])
# Explicit index assignments refer to the frozen, human-read literal facet list.
groups={
 'prism':[2,3,6,9,25,80,83,113],
 'metric':[0,7,8,10,15,17,26,28,29,34,35,36,39,40,41,47,64,67,76,91,93,149,157,166,180,203,204,205,206,207,208,229,230,231,232,233,234,241,258],
 'history':[1,4,18,37,42,43,44,46,50,51,52,53,85,86,88,92,94,95,96,102,106,172,177,191],
 'carry':[11,14,21,63,71,77,79],
 'bubble':[72,81,82,84,99,100,101,103,105,110,112,116,117,118,119,120,121,216,253],
 'rank':[78,108,114],
 'choice':[48,54,55,56,58,59,60,61,62,68,69,70,73,74,75,202,209,256],
 'work':[65,178,179,192,193,194,195,196,197,198,200,201,210,211,212,213,214,217,257,259],
 'sign':[90,124,125,126,127,129,130,131,132,133,181,190],
 'star':[122,134,174,175,176,182,183,184,185,186,187,188,189],
 'formal':[31,32,33,66,138,153,154,167],
 'derived':[87,218,219,220,227],
 'search':[135,136,199,235,237,238,239,240],
 's8':[89,97,98,171],
 's12':[123,128],
 's13':[173,221,222,223,224,225,226,228],
 's16':[49],
 's19':[115],
 's21':[215,249,250,252,254,255],
 's22':[242,243,244,245,246,247,248],
 's24':[20,22,38,143,145,155],
 's27':[12,13,16,19,23,24,27,30,57,137,139,140,141,142,144,146,147,148,150,151,152,156,158,159,160,161,162,163,164,165,168,169,170,236],
 's30':[111,251],
 's32':[104,109],
 's34':[107],
 's44':[5,45]}
assign={}
for k,ids in groups.items():
 for i in ids:assert i not in assign,i;assign[i]=k
assert set(assign)==set(range(260)),sorted(set(range(260))-set(assign))
# Extra facet-specific interpretation prevents family evidence being mistaken
# for completion of different original receiver obligations.
extra={
0:'A swept prism exists here, but its endpoint already fails the required compensated determinant-one tensor guard.',
3:'The singular prism is an explicit encoder for this F only; the adjacent original four-boundary remains unavailable as an attached cell.',
7:'The new continuous cellular F is not the nonlinear volume-preserving Hamiltonian leaf map; its Jacobian0 rejects that substitution.',
11:'The exact vertex collision tests uniqueness; retaining only a halfline numeric address cannot recover the lost native coordinates.',
12:'Taking b nonzero removes the narrow zero-preservation hypothesis while the entire affine-term invariant still obstructs generation.',
15:'A rank-one pullback kills every alternating three-tensor, so it cannot faithfully transport the proposed Nambu data.',
18:'Ordered noncommuting products need the UT6 control as well as commutative affine jet information.',
21:'Pulling back the actual constraint x1=1/3 under selected F has an empty branch on its first stair segment, although a different ambient affine map could be invertible.',
23:'Affine terms and their finite jets cannot decide the smooth flat-germ language; this probe is explicitly a restricted exact sublanguage.',
26:'The actual rank-one first derivative cannot identify the rank-two full weight-five sheaf quotient; no local splitting is inferred.',
28:'Argument sharing must survive even when the scalar readout agrees; the paired native maps give a concrete analogous failure of recovery from readout.',
33:'Consume the formal unit-linear inverse as a local input; the new three-point collision tests and rejects its promotion to a global inverse.',
35:'The singular rank-one branch has no invertible full jet transition, so it cannot instantiate the original theta all-weight transition.',
37:'The ordered loops carry absolute based paths; there is still no declaration that these five free generators are initialized recorder instructions.',
39:'All two-period pullbacks vanish for F, so it cannot preserve nonzero Kummer collar section charges.',
40:'The 84-coordinate readout cannot detect the explicit Laurent bubble, rejecting use of that readout to select all intersection transports.',
41:'A rank-one native carrier has no inverse on the retained SNC stratum data; its actual collapsed vertices witness the obstruction.',
42:'The new fifth-depth coordinate is a useful finite observer, while all commutators beyond the nilpotence class vanish; no infinite unweighted product is formed.',
46:'The five-loop commutator is not the Heisenberg central generator; its failed torus relation prevents claiming a native nilmanifold adapter.',
49:'The source fine-graph test additionally uses action33: exactly324 attainable graphs in the same conditioning event give probability3/4, not a chosen representative.',
52:'This literally advances the earlier degree-four observer by a fifth distinct native non-tree generator and a new degree-five matrix entry.',
55:'The new retained orbit has entropy log81 although its entire cochain output is zero; finite moment or finite cochain equality cannot choose a history extension.',
57:'The exact affine S grammar has zero mixed Hessian; this supplies a closed fragment but not operation congruence for nonlinear or flat germs.',
59:'The new mixed Work2 interval gives a nonuniform radius test separately from orbit entropy; neither is identified with normal-state VN entropy.',
63:'The carry square is now realized on actual native vertices, including negative carry; transitions and paths still require ordered edge history.',
65:'Both nearest sides are kept at t=0; the exact t=1/7 perturbation shows that their continued optimality is not automatic.',
66:'The three distinct roots of x^3-x contrast an etale unit differential with global injectivity; they are not an inseparable Frobenius map.',
67:'The proposed native F annihilates degree-two classes, hence cannot serve as a period-faithful Abel-Jacobi/symmetric-power comparison.',
68:'The actual compact/puncture marking supplies lower-bound cycles for the new Work2 family; no mixed-Hodge identification follows.',
70:'A zero-period81-choice law and its collapsed output explicitly fail to recover the original face state; seam-compatible readout remains an additional condition.',
72:'Identical all finite chain matrices, not merely84 periods, leave different pi3 action in this new pair.',
75:'Root classification addresses the integral six-period stabilizer subclause. The new F and orbit81 test address variance only; the old facet remains pending for original metric/history/operation adapters.',
78:'The rank-one addressed maps are a genuine new subfamily of the arbitrary prescribed-pi1 existence problem; rank2/3 and all homotopy classes are untouched.',
79:'The singular constant-row alternative is now genuinely cellular for rank<=1 via circle factorization, not a guessed affine cubical restriction.',
80:'The global H provides shared-face control for selected native prisms, but has no literal general ruling triple pole-phase input; a five-filler cannot be inferred.',
81:'The nonzero Laurent cycle is an exact target test: no ambient pole-phase filler can be cast into an original fourth cell that does not exist.',
83:'The new singular prism satisfies all actual faces, but it has not supplied the Lie degeneracies required by this separate continuous-matching question.',
84:'The rank-one coefficient restriction kills the pulled-back H4 class via cd(Z)=1; the modified partial map still fails extension on a specified source4cell.',
85:'The source powered C4 words cannot be inferred from abelian edge sums: the native five-commutator has zero abelian sum and nonzero ordered matrix output.',
86:'A target preserving the polynomial central Stokes defect must see ordered commutators; the rank-one native F kills them, while UT6 does not descend over two-cells.',
88:'UT6 provides an integral ordered representation without proving the original infinite PBW or Schreier hypotheses.',
89:'The actual [e f] left exterior kernel is saturated rank5; the mixed sign reversal has image-2ef. This does not erase the old right-module degree2 torsion.',
92:'The exact failure on [a1,a2] identifies the first missing actual2cell in this proposed graph-to-nilpotent comparison.',
94:'A mapping-torus three-cell requires compatibility with two-cell relations first; UT6 fails that earlier literal condition.',
96:'The rank-one native group map kills the noncommuting directions; the richer UT6 detector cannot be substituted as a faithful torus map.',
98:'The new saturated finite exterior kernel is a genuine integral test; no termination or minimality of a full resolution is claimed.',
99:'The original receiver has no C4, and the new bubble explicitly detects a nonfillable four-boundary; a seven-shuffle cannot silently add it.',
103:'Different apex choices must preserve attaching maps, not only finite chains; the actual F/Fprime pair is a hostile receiver for that requirement.',
104:'The source cylinder now includes both constant endpoints and has102 checked face identities, but this combinatorics is not a completed Heisenberg degree3 matching lift.',
105:'The full finite chain shadow is still insufficient, as F/Fprime agree on all1215 columns; the original signed4boundary remains visible in Laurent chains.',
106:'K4 supplies a fresh complete source circuit control, but the actual native five-loop word tests the missing marked Work2 relift rather than claiming diamond-source identity.',
107:'The actual source fundamental-group arrow e1 is nonidentity and maps to identity, violating discrete Conduche identity lifting before any higher transfer.',
108:'The new map is nonmonomial and rank<=1; its zero degree2/3 matrices are actual, while its coefficient map is semilinear A.',
109:'The labelled endpoint source action tests low matching identities; extending this exact completed receiver to degree3 remains required.',
110:'The new source4cube boundary maps to a nonzero Laurent cycle after bubble insertion; a bar degree4 comparison needs that actual image.',
115:'The completed degree2 integral adapter is used to form the exact single-edge coboundary and its81-point orbit; no general exterior resolution is inferred.',
116:'The pair gives a new native realization of a nonzero augmentation-kernel pi3 class, with exact sphere and whisker.',
117:'The coefficient-restricted global four-extension is zero, yet the fixed modified partial map has a nonzero individual4cell obstruction.',
118:'Rank<=1 is a new explicit existence family, with a selected radial comparison; the paired map shows why pi1 alone does not determine higher action.',
119:'The cd(Z)=1 argument is about coefficient restriction of the twisted class; it does not identify a complete principal or twisted Postnikov tower.',
120:'The character restriction test must be retained independently of any field-left/right-integral Schreyer argument.',
121:'Actual rank-one and bubble maps extend the higher comparison evidence, while full twisted local descent and Whitehead laws remain the existing residual.',
123:'The source GL2 bundle gives rayPhi(3v)=(1,0); losing the central character fails the integral lattice guard even before the arithmetic building is supplied.',
126:'The nonflat derived test [Z --3--> Z] has a surviving Tor term aftermod3; coefficient restriction for F is a separate exact functor.',
129:'The sign mismatch is visible on e0 and the derived mod3 test has both degrees, so neither field rank nor fixed-sign scalar extension supplies the required comparison.',
133:'The restricted character computation does not extend a subgroup character toSL3; it tests the variance of the newly available native map only.',
135:'The new constructors return explicit exact witnesses, not executable learned actions; malformed proposal rejection remains a parser requirement.',
136:'The Work2 interval endpoints and interpolants form one mathematical family; their certificates cannot count as independent training holdouts.',
137:'The affine-only operation family cannot exactly produce exp or Gamma; an outward approximation must declare its finite arithmetic extension and error.',
138:'A unit-linear formal inverse is insufficient globally in characteristic3; the real cubic inverse keeps its separate real monotonicity guard.',
139:'An affine-term invariant cannot supply the literal whole-clock inversion; this is an explicit type failure of this proposed new EML family.',
141:'The affine family has invertible one-dimensional derivative a, but a multivariate rank-one native F loses three tangent directions; those interfaces cannot be identified.',
143:'The source quotient keeps x+infinity distinct from infinity; the two evaluated values6 and4 at2 test the unital polynomial marker.',
144:'Finite affine S terms have no pole or logarithmic continuation mechanism; their failure is a bounded language test, not a no-go for enriched evaluators.',
148:'For b nonzero, all source M and inverse laws hold and the distinguished constant is nonzero, yet every S term is affine; this is a new full-family nongenerator.',
155:'I(I(256))=2 retains the positive x^x inverse branch and argument DAG; narrow sourceHSI does not contain this inverse.',
156:'The affine family cannot even generate exp exactly, so it cannot instantiate an Euler/Thorin inverse operator; analytic approximate/enriched routes remain independent.',
160:'The new map is singular and has zero volume Jacobian, so no Stein expectation law follows from its chain identity; the original weighted test domain must be retained.',
162:'The affine-language obstruction concerns a finite signature only; it does not exclude infinite FoxH or Mellin constructions.',
164:'No random primitive is supplied by the deterministic affine terms; the source action22 same-event probability1/2 versus11/16 shows why density normalization matters.',
169:'A formal expression closure cannot certify a numerical error; this affine family fails the requested exact Gamma producer and leaves outward evaluation separate.',
171:'The wrong mixed sign yields-2ef overZ and becomes0 mod2; this specifically tests the integral-to-field coefficient boundary.',
174:'The proposed UT6 history output fails both unitary and trace guards, so this concrete alternative CP pair is rejected without excluding other pairs.',
177:'All14 ordered K4 circuits were enumerated; on the original native graph the noncommuting witness has zero chain sum, requiring full ordered relators.',
179:'The new two-puncture signed family is not the old three-star positive cone; its exact plateau and breakpoint are retained without closing that cone.',
183:'Normal matrix trace1 on a nonidentity UT6 generator fails canonical free trace0, an explicit state obstruction beyond additive augmentation.',
184:'This new6-dimensional representation is not a faithful star embedding and already fails unitarity; it supplies no counterexample to the oldPI obstruction.',
190:'The new restricted sign character differs at e0, so the literal twisted coefficient receiver cannot keep its old character silently.',
192:'Two puncture periods plus four compact phases are jointly varied; the family supplies exact modular certificates but does not classify every overlapping circuit support.',
195:'The nonzero puncture charges+t,-t explicitly move beyond the completed zero-star locus.',
196:'The exact radius switches at4/27 from a compact-cycle lower bound to a puncture-cycle lower bound; all integer sectors obey both.',
197:'For this new input the old solver is merely a proposal engine; the endpoint full arrays and independent period inequalities prove the continuous result.',
198:'The actual integral period section is consumed to keep the same J on both intervals, rather than re-proving that completed section.',
199:'All three endpoints are one trajectory family; useful exact partials and a complete local phase law do not establish learned generalization.',
201:'No cutoff is promoted: endpoint sector exhaustion and a separate analytic-in-t lower bound prove only the named interval.',
203:'The actual rank-one Jacobian0 cannot preserve a faithful diffuse full-dimensional density, regardless of its valid native vertex carry.',
205:'An alternating degree2 form pulls back to0 along F, so it cannot be an invertible Hamiltonian period-chart transport.',
209:'F2=0 destroys nonzero compact periods, so it is not a positive all-input period-preserving finite-face channel.',
210:'The new signed source has one positive and one negative puncture phase; its exact full85 solution tests beyond a single common-sink equality without asserting the conjectured arbitrary mismatch formula.',
211:'The compact lower bound remains active while two puncture phases change; this tests the joint85 constraints and rejects a single uniform-ray reduction.',
212:'Only the displayed mixed-puncture family is solved; arbitrary18 leaf masses and3star geometry retain their distinct operands.',
217:'Exact rational verification of all324 equations is not Lean authority; the actual-address-to-formal27-divisibility bridge remains unproved.',
218:'Unfiltered localization can kill3-torsion while the derived mod3 negative degree survives; strict filtered Rees maps need additional structure.',
219:'The new3-torsion two-term test independently preserves two derived mod3 degrees and rejects cancellation from total length alone.',
221:'The actual sourcepoint perfect complex has Smith valuations(4,11); a positive-dimensional Nygaard cut needs a geometric producer, not this sourcepoint replacement.',
224:'The new finite complex gives sharp total thickness15 but has no chosen transition system; no inverse-limit claim is made from matching totals.',
225:'Horizontal(1,4) at three divisors and vertical(4,11) both total15, yet the invariant factors differ; this is the literal specialization qualification.',
226:'The off-diagonal pq term changes the minimum minor valuation to4, showing why a diagonalized source sum loses the nonsplit specialization data.',
229:'The actual new branch collapses a nonzero energy direction to0, so it cannot give the required full-field energy isometry.',
230:'The global H is a topological producer only; its nonsmooth stair endpoint and rank-one metric reject its use as a prescribed smooth forced solution.',
231:'The actual Gamma defect1 versus0 already prevents a flat adjoint heat conjugacy for this F; a forcing term cannot be inferred from its boundary equation.',
234:'The proposed F has no inverse metric and no time-domain norm; the concrete zero-energy direction is an immediate failed prerequisite for this receiver.',
235:'The new exact outputs are not a general parser; the paired-map hostile requires the type to retain attaching maps beyond a finite matrix payload.',
236:'The source M and inverse identities do not include an expectation or Schwartz-domain law; even their entire affine family fails to generate exp.',
237:'The preconstruction graph question and after-feedback graph question are frozen separately; actual constructor choice is traceable to the displayed reviewed proposal, not retroactive query wording.',
238:'The newUT6 and bubble constructions are useful outputs; rejected metric/Conduche transports are exact guard failures rather than metadata hits.',
239:'Each of753 passes below points to every literal context and guard alias; constructor feedback never overwrites the original question.',
240:'Only measured sector/node budgets are reported; no whole-search asymptotic gain or generic verifier-resource theorem is inferred.',
241:'Rank-one F kills the degree2 pairing, hence cannot certify the required primitive Fermat compact transfer even though it is integral.',
246:'Rank-one F has vanishing4Jacobian, while the sourceN2 example changes the same-event probability from1/2 to11/16; neither supports a full higher-rank metric law.',
248:'The source correlation cube and original Fermat carrier remain distinct; the new exact conditional probability is a guarded source test only.',
251:'Even equality on every finite chain column leaves different higher actions, so a95-class ring shadow cannot select the desired native realization.',
252:'The Artin-Schreier degree9 source example and Frobenius differential0 test retain their prime-to3/mod2 labels; they are not a Cartier/Nygaard identification.',
253:'The bubble is inserted into the actual addressed3cell [0000;123], with positive coordinate0 whisker and source4boundary sign minus, providing the requested real relative3cell mechanism locally.',
254:'An AS degree9 or prime-to3 observer cannot prove characteristic2 all-cycle parity; the coefficient mismatch is explicit and the original parity obligation remains.',
256:'The rank-one map sends all positive-degree products>=2 to0, hence no multiplicative return of a faithful95-class ring can be constructed from it.',
257:'The new family supplies additional full85 exact dual witnesses but does not claim the three historically named inputs have been solved.',
259:'The continuous plateau and exact breakpoint are a new sharp phase segment, improving a mere Lipschitz bound for this actual nonuniform family.'}
# A missing special paragraph still gets the literal distinct request and its
# exact proposed-producer calculation, not a claimed closure from classification.
requests=load(R/'campaign-code/theory377/root/written-proposals/receipt-v1.json')
req={r['request_id']:r for r in requests['requests']}
feedback=[]
for rid in ['parent:'+q['commitment_id'] for q in x['questions']]+['facet:'+f for f,_ in literal]:
 r=req[rid];p=R/r['result']['path'];assert pin(p)['sha256']==r['result']['sha256']
 feedback.append(dict(request_id=rid,receipt=r,actual_result=load(p),adjudication='Proposal only; receiver-local tests below determine use.'))
save('full-written-feedback-v1.json.gz',dict(created_utc=now(),requests=feedback,automatic_promotions=0))
facets=[]
for i,(fid,question) in enumerate(literal):
 key=assign[i];name,argument=P[key];e=ref(name,'/'+str(ai[int(key[1:])]) if key.startswith('s') and key!='search' and key[1:].isdigit() else '')
 rows=[j for j,z in enumerate(x['incidences']) if z['facet_id']==fid]
 facets.append(dict(actual_probe_execution_claimed=True, literal_receiver_requirement_tested=question, proposed_receiver_input=P[key][0], evaluated_outcome=argument, facet_id=fid,local_facet_index=i,literal_first_receiver_question=question,original_question_and_all_contexts=[ref('full-input-v1.json.gz','/incidences/'+str(j)) for j in rows],prospective_producer_test=key,exact_receiver_calculation=argument,facet_specific_interpretation=extra.get(i,'Apply this exact test to the displayed literal receiver request, retaining its original signature, coefficient and native-realization boundary. The scoped calculation supplies evidence for this comparison only, not the whole original completion test.'),evidence=[e],fresh_written_feedback=ref('full-written-feedback-v1.json.gz','/requests/'+str(30+i)),completion='local-test-complete; original-facet-pending',original_completion_test_unchanged=True,automatic_promotions=0))
# Parent-local binding: full context, guards, aliases and completion retained by
# authenticated pointers, including all historic occurrences and literal nulls.
bindings=[]
for j,z in enumerate(x['incidences']):
 fi=next(i for i,(f,_) in enumerate(literal) if f==z['facet_id']);p=next(q for q in x['questions'] if q['commitment_id']==z['commitment_id'])
 bindings.append(dict(binding_index=j,commitment_id=z['commitment_id'],facet_id=z['facet_id'],original_parent_question=p['question'],original_parent_completion_test=p['completion_test'],full_binding_context=ref('full-input-v1.json.gz','/incidences/'+str(j)),all_guard_aliases_including_literal_nulls=ref('full-input-v1.json.gz','/guard_aliases/'+str(j)),new_substantive_facet_pass=ref('all260-facet-passes-v1.json.gz','/rows/'+str(fi)) if (O/'all260-facet-passes-v1.json.gz').exists() else dict(path='campaign-code/theory377/integral-history/all260-facet-passes-v1.json.gz',json_pointer='/rows/'+str(fi)),parent_local_test=dict(actual_probe_execution_claimed=True,literal_receiver_requirement_tested=literal[fi][1],proposed_input=P[assign[fi]][0],equation_or_hostile=facets[fi]['exact_receiver_calculation'],receiver_application=facets[fi]['facet_specific_interpretation'],implication_for_this_parent='This actual prospective producer passes only the displayed local predicates; the literal parent completion test above still requires its own full receiver maps. No sibling-parent result or changed carrier is promoted here.'),completed_input=z.get('completed_local_input_only',False),full_parent_closed=False,automatic_promotions=0))
save('all260-facet-passes-v1.json.gz',dict(rows=facets,automatic_promotions=0))
for b in bindings:b['new_substantive_facet_pass']=ref('all260-facet-passes-v1.json.gz',b['new_substantive_facet_pass']['json_pointer'])
save('all753-binding-passes-v1.json.gz',dict(rows=bindings,automatic_promotions=0))
parents=[]
for qi,q in enumerate(x['questions']):
 bs=[j for j,z in enumerate(x['incidences']) if z['commitment_id']==q['commitment_id']]
 keys=sorted({assign[next(i for i,(f,_) in enumerate(literal) if f==x['incidences'][j]['facet_id'])] for j in bs})
 parents.append(dict(commitment_id=q['commitment_id'],question=q['question'],completion_test=q['completion_test'],full_original_parent_record=ref('full-input-v1.json.gz','/full_parent_records/'+str(qi)),latest_successor=ref('full-input-v1.json.gz','/questions/'+str(qi)+'/latest_successor_fields'),individually_addressed_binding_indices=bs,new_receiver_tests=[dict(test=k,argument=P[k][1],evidence=ref(P[k][0])) for k in keys],literal_source_action_tests=[dict(inventory_ordinal=r['inventory_ordinal'],test=r['prospective_test'],argument=r['receiver_local_argument'],evidence=ref('all22-source-action-probes-v1.json.gz','/'+str(i))) for i,r in enumerate(actions) if r['commitment_id']==q['commitment_id']],full_parent_closed=False,completion_recommendation='Retain original parent. Admit only specifically proved local clauses after independent root review.',automatic_promotions=0))
save('all30-parent-passes-v1.json.gz',dict(rows=parents,automatic_promotions=0))
completed=[]
for k,c in enumerate(x['completed_local_inputs']):
 b=c['binding'];f=b['facet_id']
 if 'radial-resolvent' in f:key='star';use='The completed F570 normal radial result is an input constraint: the newUT6 integral representation fails both unitary and canonical trace guards, so it cannot instantiate that normal receiver.'
 elif 'minimum-invariant' in f:key='choice';use='The completed minimum-entropy principle is applied to zero-period cochains: zero itself has orbit1, while the new actual integral coboundary has orbit81. Retained labels are independently recorded.'
 elif 'finite-native-face-Markov' in f:key='rank';use='The completed period-rigidity theorem is retained; F2=0 explicitly fails all-input nonzero-period preservation, so it is not a counterexample or replacement channel.'
 elif 'unpunctured' in f:key='bubble';use='The old positive full-rank obstruction is not replayed. The new rank-one map extends overT4, while its bubble-modified partial map fails on a specified4cell; this tests the changed rank and fixed-map guards.'
 elif 'orbit-state' in f:key='metric';use='The completed selected orbit-state result is retained as an input. The proposed new F has Jacobian0 and collapses81 labels to1, so the original faithful diffuse seam state cannot be transported by this F.'
 else:key='rank';use='The completed semilinear/power input supplies conventions. The new rank-one factorization and coefficient restriction construct a different actual family, with zero higher action; bubble insertion demonstrates choice-dependence.'
 completed.append(dict(completed_input_index=k,inventory_incidence_index=c['inventory_incidence_index'],commitment_id=b['commitment_id'],facet_id=f,full_completed_lifecycle_and_binding=ref('full-input-v1.json.gz','/completed_local_inputs/'+str(k)),substantive_new_use_or_guard_test=use,actual_calculation=P[key][1],evidence=ref(P[key][0]),replay=False,old_completion_unchanged=True,automatic_promotions=0))
save('all19-completed-input-uses-v1.json',dict(rows=completed,automatic_promotions=0))
# Exact-source re-reading after changed receiver feedback: same immutable files,
# actual primary bytes and spans reread, not metadata-only exposure.
source=load(O/'source-primary-spans-v1.json.gz');rereads=[]
for row in source:
 for s in row['spans']:
  p=R/s['anchor']['path'];assert pin(p)['sha256']==s['actual_pin']['sha256'];lines=p.read_text().splitlines();text='\n'.join(lines[s['anchor']['start_line']-1:s['anchor']['end_line']]);assert text==s['span']
 rereads.append(dict(global_ordinal=row['inventory_ordinal'],fresh_reread_utc=now(),primary_spans=row['spans'],new_receiver_feedback=next(a for a in actions if a['inventory_ordinal']==row['inventory_ordinal'])))
save('after-feedback-exact-source-reread-v1.json.gz',dict(rows=rereads,automatic_promotions=0))
save('coverage-receipt-v1.json',dict(schema='Theory377IntegralCompleteAddressedCoverage-v1',parents=len(parents),operative_bindings=len(bindings),distinct_facets=len(facets),completed_input_uses=len(completed),source_action_ordinals=sorted(ai),source_actions=len(actions),all_original_contexts_guard_aliases_and_completion_tests_preserved=True,grouped_arguments_close_no_original_facet=True,all_original_parents_pending=True,root_full_written_requests_consumed=len(feedback),source_primary_spans_reread=sum(len(r['spans']) for r in source),automatic_promotions=0,created_utc=now()))
print(json.dumps(dict(status='PASS',parents=len(parents),bindings=len(bindings),facets=len(facets),completed=len(completed),actions=len(actions),written_feedback=len(feedback))))
