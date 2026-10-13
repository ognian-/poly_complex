from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent;ROOT=D.parents[2]
def read(p):return json.loads((ROOT/p).read_bytes())
def pin(p):
    p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def dump(name,x):
    p=D/name;assert not p.exists(),p;p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(p)
a=read('campaign-code/theory401/root/assignment-root-cantor-v1.json')
old={r['ordinal']:r for r in read('campaign-code/theory400/root/selected-records-input-v2.json')['records']}
ts={r['ordinal']:r for r in a['tests']}
defs={
56:('Integral anchor retention on the original85 cycle marks',
'Three actual nested anchor bases are unimodular, preserve all85 original degree-three marks and their full weighted Gram, and reconstruct the unique relation. The original averages remain rational readouts with hidden detail; transformed generators have12/22/27 positive off-diagonal entries, so their negatives are not Markov generators.',
'Original324 degree-three cells,81 boundary-star plus4 ambient cycle marks, unchanged L and original unit native graph retained as distinct receivers.',
'Construct an augmented or noninvertible original native instruction/state/clock adapter carrying the unimodular retained basis, both wraps,84constraints and initial history; test positivity and full graded cup independently of basis invertibility.',
['integral-retained-memory-output-v2.json']),
60:('Integral Hom-defect lifting after the actual completed cellular SDR',
'The new completed cellular SDR supplies reduced dimensions1/4/6/84 retaining all84 old top marks. A written Hom-lifting formula transfers a supplied reduced homotopy to the full chain complex;16 changed nonzero defects verify it exactly, and omitting the reduced homotopy fails. The original fine diagonal defect is not yet supplied.',
'Actual completed torus/Heisenberg cellular receiver with16 extending sign systems; its source-character alpha*beta and target alpha tensor beta are retained.',
'Construct the original fine cellular-to-singular comparison and reduced ordered-diagonal defects, then feed actual175 linking K/L into the explicit SDR Hom lift; compute mixed-triple compatibility. A chain SDR does not establish original punctured-open topological equivalence.',
['relative-hom-lifting-output-v1.json','../integral-history/relative-cellular-sdr-v2.json.gz']),
61:('All-positive-frequency envelope for actual cable interior memory',
'Exact Green inverses on all324 actual intervals give H1_edge=ell^5[[32,31],[31,32]]/15120 and H2_edge=ell^7[[128,127],[127,128]]/604800. Positive spectral calculus proves Q3-z^4H2<=Q(z)<=Q3 for every z>0, with initialized interior RHS retained.',
'Actual compact cable Dirichlet generator and harmonic boundary extension; original degree-three marks and independent harmonic-current data remain separate operands.',
'Transport full84constraints, flux-shifted periods and retained initialization through a controlled original geometric thickening or nonlocal closed domain; supply original state/clock and chain/cup maps. Polynomial envelopes do not remove infinite memory.',
['cable-resolvent-envelope-output-v1.json','integral-retained-memory-output-v2.json']),
63:('Original N3 integer inverse brackets and finite raw-branch obstruction',
'Explicit integer comparison programs bracket both original N3 marginals and bound joint rectangle mass error by15/8 times the first width plus3/2 times the second. The initialized event remains20/81. Any fixed affine raw-output branch agrees with the quintic inverse on at most5 inputs, so countably many finite branches cannot cover an uncountable fixed-auxiliary input set.',
'Original N3 product density and original affine raw-coordinate instruction branches; external retained integer arithmetic has not been compiled to that machine.',
'Compile encoded integer comparisons, loops, arbitrary-precision storage and independent source addresses to the original native instructions, retaining both carries and event pullback; bind original physical initialization, prescribed force and9/81 anisotropic clocks. Limit outputs and nonlinear readouts remain eligible.',
['n3-integer-branch-consumer-output-v1.json','../analytic/native-arithmetic-output-v1.json','../integral-history/native-force-guards-v1.json']),
66:('Six-factor geometric signed adjoint Picard embedding',
'Six actual C11 factors replace twelve using hyperelliptic involutions for signs. Their inverse-pullback action gives a rank3/order125 adjoint Picard embedding; all14400 signed products and2640 original arithmetic word squares pass. The action kernel is exactly{I,-I}, while Frobenius=-1, F3 norm0 and rational cycle class0 remain.',
'Actual Pic0(C11^6/F9)[5], based factor restrictions and original principal5 arithmetic generators; ordinary pullback and inverse pullback are explicitly distinguished.',
'Bind the smaller geometric image to original state/cup/connecting-class operands and seek a genuine higher-Chow or characteristic-zero receiver with the prescribed cycle class; preserve torsion, descent and action-kernel guards.',
['signed-picard-output-v1.json']),
71:('RN boundary weak decay excludes compact equivariant Hilbert heat',
'On the actual normalized boundary/PF representation, the exact coefficient integral sqrt(r_s^n)=(1+n/2)3^(-n/2) gives weak decay of U_s^n, even with a supplied unitary fibre cocycle. Hence every positive compact operator commuting U_s is zero. The scalar cyclic spectral density is explicit; finite Hilbert heat cannot have this exact equivariance.',
'Actual uniform nonbacktracking F2 boundary times PF GNS fibre, canonical RN unitaries and Hilbert trace; normalized algebra state and modular/gauge actions are distinct.',
'Use the representation obstruction and inherited AF natural boundary to construct an eligible original geometric/native-core comparison with explicit changed generator, action, trace or carrier; consume full connected-star natural-boundary and domain producers without identifying distinct spectra.',
['boundary-compact-obstruction-output-v1.json']),
72:('Full81 Krylov closure of four conditional-DPP joins',
'For the four actual fullconditional joins, rational spans[J,LJ] have rank81 from initial ranks79/80/78/79. Therefore every projection commuting the unchanged L and containing the join range is identity, even without positivity or orthogonality. The new integral retained basis preserves all marks without claiming autonomous coarse dynamics.',
'Four declared Work2 partition-DPP joins on the unchanged81-dimensional L, with full-row-rank selected-site guards and original/fullconditional kernels distinct.',
'Construct a changed metric, augmented state or noncommuting retained readout carrying full graded chain/cup/state/clock and gasket/singular-pair data; compare other partitions only with their own exact Krylov proof.',
['integral-retained-memory-output-v2.json']),
73:('Aspherical original arithmetic extends composition homotopies through degree2',
'The literal22/31 graph-of-free-groups presentation is K(N,1), so its unaugmented Z[N] d2 is injective. The new based generator disks give F1-G1=d2H1, forcing F2-G2=H1d2. The terminating normal-form construction covers arbitrary section pairs; saved exact checks cover480 pairs. This removes the local degree2 extension debt, with nonabelian section defects retained.',
'Actual original principal5 arithmetic mapping-cylinder2complex with injective rank31 edge rose in two rank11 vertex roses; not the distinct completed cellular or quotient receiver.',
'Construct an explicitly chosen higher coherent quotient packet, coefficient-one Q8 transgression and remaining3primary comparisons; relate unaugmented nerve/AW to original cellular/Smith/geometric cups and state/core maps. Consume the six-factor Picard image without erasing section defects.',
['../integral-history/aspherical-composition-extension-v1.json','../integral-history/outer-composition-disks-v1.json.gz','signed-picard-output-v1.json']),
74:('Boundary action/state/heat tradeoff is a representation obstruction',
'The actual canonical RN representation has no nonzero positive compact commuting operator; finite Hilbert heat and exact F2 equivariance cannot coexist on it. The previous state-preserving nonequivariant heat remains valid, and modular/relative-gauge compatibility does not repair the missing action square.',
'Actual boundary×PF AF receiver and its RN fibre representation, distinct from source free H-minimal simple-AF crossed product and from normalized-state traces.',
'Construct source H-minimal/simple-AF or original geometric/native maps with an explicit viable action/state/heat tradeoff; separately realize centered noise, fair independent physical coins and original observations. A changed representation is a new receiver obligation.',
['boundary-compact-obstruction-output-v1.json']),
75:('Unimodular initialized nested memory with rational average readout',
'Nested anchor coordinates eliminate the extra full-lattice index while retaining the actual nonEuclidean Gram and both hidden initial blocks. Sequential and direct Schur eliminations agree exactly at z2,7 on three changed receivers; original average readouts still have denominators3,3,5 and nonzero hidden terms.',
'Actual81-dimensional Work2 L with full retained integral coordinates, and separate closed cable response; anchor values are not original averages.',
'Compose full retained memory with original graded chain/cup/arithmetic and physical-clock maps; characterize positive augmented processes and integral average retractions separately, and consume the cable all-frequency envelope with its initialized domain.',
['integral-retained-memory-output-v2.json','cable-resolvent-envelope-output-v1.json'])}
records=[]
for n,(title,s,receiver,nxt,ev) in defs.items():
    o=old[n]
    records.append(dict(schema='Theory401RootCantorCandidate-v1',id=o['id'].replace('t400-','t401-'),ordinal=n,title=title,campaign='Theory401',lane='root-cantor',statement=s,actual_receiver=receiver,remaining_operand=nxt,next_exact_test=nxt,
        guards=[nxt,'Written all-input arguments, finite exact checks and callable services are distinct; no original native port or whole-parent closure.'],
        full_current_test=ts[n],source_action_ordinals=o['source_action_ordinals'],parents=o['parents'],consumes_record_ids=[o['id']],
        evidence=[pin((D/p).resolve()) for p in ev]+[pin(D/'root-constructions-v1.md')],automatic_promotions=0,native_ports=0,native_composable=False,whole_parent_closed=False,original_completion_tests_pending=True,root_adjudication_required=True))
rp=dump('cantor-candidate-results-v1.json',dict(schema='Theory401RootCantorAdvisory-v1',records=records,all_ten_current_tests=True,automatic_promotions=0,mathematical_review_pending=True))
rs={r['ordinal']:r for r in records}
notes={
'lang-1998':'The actual16-character completed chain SDR now exposes reduced Hom defects. Integral anchor differences preserve the original mark lattice but are not the orthonormal Haar average/detail transform. Six-factor arithmetic signs are hyperelliptic involutions, not a Walsh identification of SL2(F5).',
'schur-2609.34751':'Actual cable inverse powers give a positive Loewner frequency envelope on the Dirichlet domain; nested original marks retain the exact weighted Gram. The source equality-constrained minimization mechanism does not solve inequality-active Work2 phases or supply a physical clock.',
'chambers-2010-relative-gauge':'New RN weak decay forbids compact equivariant Hilbert heat even though relative compact-gauge pinching remains available on the PF fibre. Circle averaging does not identify the original whole graph fixed algebra or index, and is not F2 averaging.',
'conditional-dpp-2609.20556':'The source residual/fullconditional distinction and row-rank condition feed four exact joins. Full rational Krylov closure now excludes every proper commuting projection extension, not only positive partitions. Changed metric/augmented state remains eligible.',
'cantor-af-2610.01460':'The actual boundary witness gives explicit RN decay and a compact-heat no-go. The source requires free H-minimal action and crossed product for simplicity; this product boundary has no such supplied H action. The no-go is representation-specific and does not exclude the source existence theorem.',
'finite-transfer-2609.27799':'The completed receiver now has an actual integral SDR and an executed Hom-homotopy lift with a nonzero reduced-obstruction hostile. The arithmetic2complex separately has injective unaugmented d2 by asphericity. Neither constructs a source G4/G5 geometric perturbation or licenses HPL without actual nilpotence.',
'oai290-modular-spectral-localization':'The compact-heat obstruction holds on the actual RN representation regardless of retained fibre modular localization. Modular Fourier support/right-multiplier guards remain; a normalized faithful PF state and nonscalar centralizer do not become a Hilbert trace or source scalar ergodicity.',
'oai-conditional-coordinate-memory-2026-09-26':'Actual RN weak mixing has asymptotic coefficient decay, not the source exact full-coordinate sweep erasure. The source conditionally centered independent pair noises and deterministic schedule remain distinct from stationary boundary UCP averages and retained deterministic Schur memory.',
'gardella-tracial-amenability-2024':'The new compact-equivariant-heat no-go strengthens the particular boundary receiver tradeoff. It does not convert nontracial PF state into a trace or transfer tracial amenability hypotheses. Source free/simpleAF and original physical coin/state maps remain required.',
'2609.21271v1-block-inversion':'Changed anchored bases make full integer retention unimodular. Applying source block inversion to zG+S^TLS retains both hidden RHS blocks and proves sequential/direct agreement; dropping Gram or initialization fails. The portfolio box/long-only optimizer is not imported.',
'1212.4375-first-order-lumpability':'The actual four joins have full invariant Krylov span81, and anchored transformed -A fails Markov offdiagonal positivity. This obstructs these autonomous invariant coarse spaces but does not infer weak/strong higher-order stochastic lumpability without its process and law hypotheses.',
'puchta-2002-fabry-gap':'The actual prime-block natural boundary is retained as input to the new boundary representation and connected-star comparisons. Analytic lane supplies the new full connected-star multiplicative/holomorphic transfer; the RN compactness argument is independent of a zeta continuation theorem.'}
sources=[]
for r in read('campaign-code/theory401/continuity-opening/source-obligations-v1.json')['additional_sources']:
    if r['id'] not in notes:continue
    owned=[n for n in r['current_test_ordinals'] if n in rs]
    sources.append(dict(full_inherited_source=r,source_id=r['id'],changed_application=notes[r['id']],owned_consumer_passes=[dict(ordinal=n,current_result=rs[n]['statement'],actual_receiver=rs[n]['actual_receiver'],remaining_source_operand=rs[n]['remaining_operand'],evidence=rs[n]['evidence']) for n in owned],other_current_consumers_retained=[n for n in r['current_test_ordinals'] if n not in rs],source_actions_closed=False,automatic_promotions=0,source_reading_admin_credit=0,independent_consumer_execution_credit=0))
assert len(sources)==12
sp=dump('cantor-source-actions-v1.json',dict(schema='Theory401RootSourceActions-v1',sources=sources,source_windows=pin(D/'source-read-windows-v1.json'),mirror_read_only=True,automatic_promotions=0,
    cross_lane_literal_consumer_passes=[dict(test=n,source_ordinal=z['ordinal'],primary_owner=z['primary_owner'],changed_consumer=rs[n]['statement'],receiver=rs[n]['actual_receiver'],guard=rs[n]['remaining_operand'],evidence=rs[n]['evidence'],independent_execution_credit=0) for sn,rows in a['cross_lane_source_consumers'].items() for n in [int(sn)] for z in rows]))
dis=[]
for pair in a['additional_accepted_scope']['mandatory_current_discovery_pairs']:
    r=rs[pair['consumer_test_ordinal']]
    dis.append(dict(**pair,current_consumer_receiver=r['actual_receiver'],changed_consumer_pass=r['statement'],remaining_exact_consumer=r['remaining_operand'],full_current_clause=r['full_current_test'],evidence=r['evidence'],discovery_consumer_pair_is_not_independent_experiment=True,whole_parent_closed=False,automatic_promotions=0))
dp=dump('cantor-discovery-consumer-passes-v1.json',dict(schema='Theory401RootDiscoveryConsumers-v1',count=len(dis),complete_assignment=pin(D/'assignment-root-cantor-v1.json'),records=dis,automatic_promotions=0))
news=[
('t401-unimodular-retained-anchor-memory',[1,2,15,25,46,48,53,55,56,60,61,72,75],56),
('t401-full81-Krylov-DPP-join-obstruction',[1,10,35,46,53,55,56,60,61,72,75],72),
('t401-cable-allfrequency-Loewner-memory',[1,48,55,56,61,64,70,75],61),
('t401-sixfactor-signed-arithmetic-Picard',[6,16,36,37,38,39,42,43,46,47,50,51,57,60,66,68,69,73],66),
('t401-RN-weakmixing-compact-heat-obstruction',[10,34,35,52,62,64,67,70,71,74],71),
('t401-original-aspherical-degree2-composition',[2,5,6,16,17,20,28,36,37,38,40,46,50,57,60,66,67,68,69,73],73),
('t401-relative-SDR-reduced-Hom-obstruction',[2,16,28,40,46,48,60,67,73,75],60),
('t401-N3-integer-joint-brackets-rawbranch-bound',[13,14,25,41,42,44,49,63,65],63)]
nd=dump('cantor-new-discoveries-v1.json',dict(schema='Theory401RootNewDiscoveries-v1',discoveries=[dict(id=i,consumer_test_ordinals=ns,statement=rs[n]['statement'],next_exact_test=rs[n]['next_exact_test'],evidence=rs[n]['evidence'],automatic_promotions=0,whole_parent_closed=False)for i,ns,n in news],new_source_obligations=[],automatic_promotions=0))
ep=dump('cantor-effort-v1.json',dict(schema='Theory401RootEffort-v1',unit='estimated normalized substantive effort',total_substantive_units=88,protected_implementation_units=32,
    rows=[dict(family='anchored initialized Schur and integral marks',total=20,protected=16),dict(family='actual DPP invariant Krylov closure',total=10,protected=8),dict(family='closed cable resolvent envelope',total=10,protected=8),dict(family='signed six-factor Picard and arithmetic variance',total=14,protected=0),dict(family='RN weak decay compactness and spectral measure',total=12,protected=0),dict(family='actual aspherical arithmetic and relative Hom lifting',total=14,protected=0),dict(family='native raw-branch and N3 joint consumer',total=8,protected=0)],reading_admin_replay_credit=0,duplicate_consumer_credit=0,automatic_promotions=0))
packet=dump('cantor-advisory-packet-v1.json',dict(schema='Theory401RootCantorPacket-v1',assignment=pin(D/'assignment-root-cantor-v1.json'),questions=pin(D/'cantor-question-probe-freeze-v1.json'),search=[pin(p)for p in sorted((D/'search').glob('*.json'))],records=rp,proofs=pin(D/'root-constructions-v1.md'),sources=sp,discovery_consumers=dp,new_discoveries=nd,effort=ep,checked_service_candidate=None,root_sole_atlas_authority=True,independent_review_pending=True,automatic_promotions=0,native_ports=0))
print(json.dumps(packet))
