"""Serialize current root mathematics; consumer associations earn no extra credit."""
from pathlib import Path
from hashlib import sha256
import json,gzip
D=Path(__file__).parent;R=D.parents[2]
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if str(p).endswith('.gz')else b)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def dump(name,x):
 p=D/name;assert not p.exists(),p;p.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n');return pin(p)
a=read('campaign-code/theory402/root/assignment-root-cantor-v1.json');tests={t['ordinal']:t for t in a['tests']}
old={t['ordinal']:t for t in read('campaign-code/theory401/root/selected-records-input-v4.json')['records']}
defs={
56:('Positive retained history on the original Work2 chain',
'Exact mask-transition-normalization gives a positive81-coordinate posterior process for the unchanged Work2 L. Histories(0,0) and(1,0) have the same last block but different next laws. Four changed symmetric generators admit positive coarse dynamics; an explicit positive nonlocal324-face metric preserves all85 mark columns and realizes the first.',
'Original81 probability process and324 signed face chain carrier, with positive law and integral coefficients separately typed.',
'Lower the exact posterior and retained integral basis into an actual native instruction/state/clock map carrying both wraps,84constraints and full graded cup. The changed metric does not preserve the original phase law.',
['positive-retained-work2-output-v1.json','positive-memory-and-state-proofs-v1.md']),
60:('Actual punctured-open cubical to singular cup comparison',
'An explicit period-chart map and globally glued radial homotopy retract E² minus(T+A[3]) onto the actual native cubical3skeleton. Signed staircase triangulation preserves all85 marked integral cycles and strictly intertwines the ordered Serre and AW diagonals, with source character alpha*beta. The separate completed CW now has an actual universal Laurent cellular comparison, not merely16character specializations.',
'Actual punctured complex abelian surface with chosen period basis/orientation/translation; native cubical complex and distinct completed Heisenberg/torus CW remain explicitly identified only where maps are supplied.',
'Bind the completed CW comparison to the actual open with all80 linking tethers and84marks, then compute original singular diagonal defects and global175 K/L with mixed-triple coherence. Preserve geometric state/domain/clock guards.',
['original-open-triangulation-output-v1.json','original-open-comparison-proof-v1.md','../integral-history/laurent-completed-comparison-v1.json.gz']),
61:('Dynamic cable boundary admits all84 original flux marks',
'The ordinary Kirchhoff adjoint domain excludes nonzero marked puncture flux. A closed derivative with81 positive vertex masses admits the exact324-edge currents and all84constraints with flux-shifted periods. Its response is Q(z)+zI with retained interior initial datum; zero-mean interior modes keep all marks yet change initialized dynamics.',
'Actual marked cable edge lengths, edgeL2 one-forms and vertex-mass dynamic boundary domain; degree-three chain and physical geometric domains are distinct.',
'Construct controlled original geometric thickening or nonlocal geometric domain with explicit graded chain/cup, state and clock maps. Retain interior history and distinguish mild initial data from dom(dd*).',
['cable-dynamic-boundary-output-v1.json','cable-dynamic-boundary-proof-v1.md']),
63:('Actual source finite-machine order predicate and forward event',
'A fully specified finite tape machine in the OAI FiniteMachine semantics compares arbitrary finite unary integers while retaining recoverable input.625changed comparisons and3actual original-density polynomial predicates pass. The forward CDF observer avoids inverse-quintic evaluation for observation; full arithmetic input lowering remains separate.',
'Original N3 density forward coordinates, explicit source finite-machine tape semantics, and separate binary-register extension.',
'Compile binary arithmetic, arbitrary-precision storage, loops and source-address observers into the original native recorder, retaining both carries and event pullback. Bind actual prescribed force, initialization and9/81clocks. Comparator fluid theorem is not a formal proof.',
['source-machine-comparator-output-v1.json','../analytic/forward-history-output-v1.json']),
66:('Signed Picard state channel and quantified recovery loss',
'The actual signed six-dimensional representation maps equivariantly into M81 by Phi(X)=diag(13copies X,tau6(X)I3). Phi is normalized-state-preserving UCP and has a UCP left inverse that loses state. Any normalized-state-preserving UCP left inverse would force multiplicativity, impossible6∤81. Actual Work2 clock commutation fails.',
'Characteristic-zero signed representation on M6 and original81matrix state space; the separate mod5Picard divisor image retains its zero rational cycle class.',
'Construct an actual original core/state/clock/cup adapter or a genuine higher-Chow/characteristic-zero cycle producer with prescribed class. Quantify the admitted depolarizing recovery and retain action-kernel, torsion and variance guards.',
['signed-picard-state-channel-output-v1.json','positive-memory-and-state-proofs-v1.md','../analytic/retained-choice-state-adjoint-output-v1.json']),
71:('Sharp RN cutoff and scalar heat non-equivariance',
'On the actual reduced-word boundary, ||[E_m,U_a^n]||=1 for everym,n>=1 using an explicit levelm Haar difference. For scalar L=sum b^jD_j,b>=9, the small-time heat commutator exceeds1/4. Increasing cutoff depth cannot repair operator-norm equivariance. The original boundary centralizer is trivial, obstructing the source commuting freeH action on this carrier.',
'Canonical RN Hilbert representation of the actual uniform F2boundary, with scalar hierarchical heat and explicitly guarded unitary fibre extension for the cutoff result.',
'Construct a changed generator/state/action or source-carrier comparison compatible with original native/core data. Test noncentral embeddings and actual AF intertwining maps; do not identify central l1 amenability witnesses with Hilbert operator-norm cutoffs.',
['rn-cutoff-witness-output-v1.json','rn-cutoff-proof-v1.md','af-original-boundary-guard-v1.md','simple-af-order-bridge-output-v1.json']),
72:('Changed positive metric for the four full conditional-DPP joins',
'Within-block conjugation averages give exact positive lumpable generators for the four actual DPP joins, dimensions79/80/78/79. Their new graph edges rule out a diagonal metric on the original incidence. A positive nonlocal face metric supplies an exact realization. Unchanged dynamics require81states in every linear all-initial-input realization by the pinned full Krylov rank.',
'Actual four conditional-DPP partitions with retained source full-row-rank guard, original L and changed Lbar distinguished.',
'Find geometric/nonlocal state and full graded-cup realization of the changed positive metric, or native augmented dynamics for the unchanged L. Compare any new partition by its own exact positivity and invariant-span calculation.',
['positive-retained-work2-output-v1.json','nonlocal-face-metric-v1.json.gz','positive-memory-and-state-proofs-v1.md']),
73:('Actual quotient nerve coherence with retained Q8/C3 restrictions',
'All120chosen arithmetic sections yield14400nonabelian cocycles and1728000exact triple identities. The Q8restriction retains64original-N pair words and is nonsplit; the explicitC3lift splits. Neither statement substitutes for the normalized coefficient-one Q8periodic-resolution transgression into the original cellular/Smith receiver.',
'Actual principal5 arithmetic extension and unaugmented based nerve; distinct completed torus/Heisenberg CW, coefficient resolutions and signed Picard state channel.',
'Construct the coefficient-one Q8comparison to the original cellular/Smith LHS lift, remaining3primary maps and actual cup/state squares. Use the literal nonabelian section packet for higher coherent actions without dropping inner defects.',
['../integral-history/arithmetic-full-coherence-v1.json.gz','../integral-history/arithmetic-cyclic-transgression-v1.json','signed-picard-state-channel-output-v1.json']),
74:('A positive strict-order AF bridge with explicit action defect',
'The original boundary has no nontrivial commutingH homeomorphisms, so its given action cannot satisfy source freeH-minimality. The separate simple-AF strict ordered group admits rho_delta(f)=(1-delta)f+delta nu(f)1, compatible at every cylinder depth and normalized-state preserving. Six changed positive integer multiplicity matrices execute this map; its generator-action defect on1_[a] is-delta/6.',
'Original reduced-word boundary cylinder groups and Gardella strict-order simple-AF target, distinct from the source H-crossed product and original nine-component PF algebra.',
'Construct a chosen AF*homomorphism/intertwining limit for the positive ordered-group map, with explicit viable action/state/heat tradeoff and original physical coin/observation maps. Preserve source tracial versus full amenability distinction.',
['simple-af-order-bridge-output-v1.json','af-original-boundary-guard-v1.md','rn-cutoff-proof-v1.md','../analytic/forward-history-output-v1.json']),
75:('Positive retained filtering and full initialized cable response',
'The unchanged finiteWork2 process has exact positive nonlinear posterior memory. Its all-initial linear observation realization needs81states on the four joined receivers. The dynamic cable domain retains every84mark but also admits invisible positive-norm interior initial modes, so finite marked observations cannot erase initialization.',
'Original81probability law and separate324edge dynamic cable domain, with all retained integral marks and physical clocks separately typed.',
'Compose the positive posterior with native integer arithmetic and full graded chain/cup maps; compare physical clocks and original geometric thickening. Retain interior initialization after every Schur elimination.',
['positive-retained-work2-output-v1.json','cable-dynamic-boundary-output-v1.json','positive-memory-and-state-proofs-v1.md','cable-dynamic-boundary-proof-v1.md'])}
records=[]
for n,(title,s,receiver,nxt,ev)in defs.items():
 o=old[n];records.append(dict(schema='Theory402RootCantorCandidate-v1',id=o['id'].replace('t401-','t402-'),ordinal=n,title=title,campaign='Theory402',lane='root-cantor',statement=s,actual_receiver=receiver,remaining_operand=nxt,next_exact_test=nxt,guards=[nxt,'Written proofs, exact finite computations and separately callable services are distinct. No original native port or broad-parent closure.'],full_current_test=tests[n],source_action_ordinals=o['source_action_ordinals'],parents=o['parents'],consumes_record_ids=[o['id']],evidence=[pin((D/p).resolve())for p in ev],automatic_promotions=0,native_ports=0,native_composable=False,whole_parent_closed=False,original_completion_tests_pending=True,root_adjudication_required=True))
rs={r['ordinal']:r for r in records};rp=dump('cantor-candidate-results-v1.json',dict(schema='Theory402RootCantorAdvisory-v1',records=records,all_ten_current_tests=True,automatic_promotions=0,mathematical_review_pending=True))
notes={
'lang-1998':'The actual cubical/singular comparison preserves integral deck signs and ordered Serre/AW cup; its completedCW operand is supplied separately. Binary Walsh labels do not identify the four/three branching RN boundary, native arithmetic, or signed arithmetic representation.',
'schur-2609.34751':'The explicit nonlocal face metric is positive by orthogonal splitting, and changed cable currents retain full84constraints. Source constrained-quadratic inversion supplies no inequality-active phase law; positivity of the actual process is checked separately.',
'chambers-2010-relative-gauge':'RN cutoff commutator norm1 persists at everydepth despite available compact-gauge averaging. Relative circle pinching and noncompactF2action are distinct; no whole graph fixed-algebra/index identification is supplied.',
'conditional-dpp-2609.20556':'Actual selected-site fullconditional partitions now admit changed positive averaged metrics, while originalL all-input linear memory needs81states. Residualkernel and fullconditional selected identity remain distinct; no source row-rank guard is dropped.',
'cantor-af-2610.01460':'The originalboundary centralizer is trivial, so the source commuting freeHaction cannot be added on this carrier. Central l1 witnesses with2/N error do not contradict exact norm1Hilbertcutoff defects. A new H-minimal carrier and explicit comparison remain.',
'finite-transfer-2609.27799':'Actual universalLaurent completedCW and quotientnerve coherence are new operands. They do not identify sourceG4/G5geometry or supply nilpotence for an arbitrary perturbation. Original characteristic maps and proper coefficient variance must be used.',
'oai290-modular-spectral-localization':'The new sharp RNcutoff bound concerns Hilbert norm, whereas modular localization requires faithful-normal-state standard form and spectral support. The new normalized-state channel has a quantified recovery defect and cannot be treated as a multiplicative modular/core identification.',
'oai-conditional-coordinate-memory-2026-09-26':'Actual source-density CDF coordinates now supply independent mathematical digit tails after retainedevent, while Work2posterior gives history-dependentconditional laws. Source fair pair noises, deterministic full-coordinate sweep and conditional centering are still separate physical operands; RNcutoff is not exact memory erasure.',
'gardella-tracial-amenability-2024':'Example2.11strict positive ordered group is now implemented on changed finitecylinder receivers by rho_delta. It preservesnormalizednu and exactrefinement but hasactiondefect-delta/6. Lemma2.9trace hypotheses do not apply to a nontracialPFstate, and a chosen AF*map remains.',
'2609.21271v1-block-inversion':'The changed closed cable domain retains all84fluxes and the entire interior initializer. The positive posterior independently retains nonlinear conditional memory. CompanionRHS cannot be discarded or replaced by static coarseaverages.',
'1212.4375-first-order-lumpability':'Actualsame-last-block histories give differentnextlaws onoriginalL, whilewithin-blockaveraging givesstrong lumpability forallinitiallaws underchangedLbar. FullKrylov rank implies a linear all-input dimensionbound, not an unrestrictednonlinear memorylowerbound.',
'puchta-2002-fabry-gap':'The inheritedprime-block naturalboundary remains an input. New changedstate/order maps and RNcutoff estimates do not identify spectra or continue the originalzeta; fullconnected-star sourceanalysis stays separatelyanalytic. Reopen only after an actual spectral/domain comparison.'}
cross={
3:'New dynamic cable domain is explicit and differs from the original ruled metric; no Riesz reordering or original Hodge-commutation follows.',
9:'New positive posteriors preserve probability while signedchaincoefficients remainseparate. ActualUCPleftinverse losesnormalizedstate and nointegralaverageinverse is inferred.',
12:'Newstrict-orderAFmap is onboundarycylinders, not the27componentdecoratedFarsi spectrum; irreducibility andoriginalpathmap remain.',
13:'Allnewmetric/statecomparisons retain complements but supply no completedderived kernel/cokernel or CM11order5annihilation by2.',
16:'OriginalforwardCDF nowprovidesmathematicalindependenttails and genuinefinite-machine orderpredicate; fullphysicalcoin initialization stillmissing.',
17:'Finite-machineorder works onexactinputs, whilefulloriginalforce/clock andcorrelateddensityadapter remainexplicit.',
25:'Finite-machinecomparison is a computationalobserver, not a commuting-square map toHeisenberg. Actualnonabeliansectiondefects remain.',
30:'Actualnativecubicalsingularmap usesfullorientedaddresses; newAFordergroupmap doesnotidentify relativeattachingwords or pathgroupdegrees.',
32:'Newpositiveprocess andintegralchaincup comparisonareseparate; sourcefieldassumptionsandhigherrelationfillers remainintheirownreceivers.',
34:'Newboundarystrict-order and RNcutoffmap do not identify directedpathfactorizations or27componentpathspace; highercoherentmaps remainrequired.',
37:'Signedcharacteristic-zero statechannel doesnottransport5torsionintoarationalcycle; newCM11integralnorm result isaseparatespecificcycle.',
42:'TheM6→M81statechannel suppliesnoexceptionalCM15/19orderedH1cup. Originalpolarization,varianceandprescribedcycleclass remain.',
44:'NewFiniteMachine comparatortablehasmultiple genuinebranchstates and recoverabletape; it isnot theliteralM1zero-sweep machine, nor fullnativecompilation.',
45:'Dynamicboundary cableclosedoperator admitsactualfluxes butchangesdomainandclock. Fulloriginalgeometricvolume/core transportremains.'}
other={'pearson-bellissard-0802.1336v2':'Cablevertexmassdomain and PBcylinderDirichletformhave differentstates/domains; actual84marksdonotidentifytheirgenerators.',
'carry-2609.19299v1':'FiniteTM comparisonretainsitsunaryinput; originaltwocarry arithmetic andphysicalevent loweringremain.',
'riesz-2609.24458v1':'Full84markmap isboundedonedgeL2, but reorderedRiesz/metric commutationisnotinferredfromit.',
'resolution-2609.24573v1':'Actualcubicalsingularcomparison andLaurentCWmap retaincoefficientcharacters; original175globalmixedcupcoherence remain.',
'kerz-saito-2015-finitefield-chow-modulus':'Newstatechannel usescomplexsignedrepresentation; finitefieldmodulus/degree-map hypothesesdonotproducechar0cycles.',
'yao-2609.17303v1-free-group-lsi':'NewRNnormcutoffandstrict-order map changerepresentation/state data; sourcefreegrouplengthtracialLSIcannotbetransferredwithout generator/domainmap.'}
src=read('campaign-code/theory402/continuity-opening/source-obligations-v1.json');source_rows=[]
for row in src['consumer_pairs']:
 if row['consumer_owner']!='root-cantor':continue
 n=row['consumer_test_ordinal'];r=rs[n];sid=row['source_id'];note=notes.get(sid,cross.get(sid,other.get(sid)))
 assert note,sid
 source_rows.append(dict(**row,changed_source_application=note,actual_receiver=r['actual_receiver'],current_result=r['statement'],remaining_exact_source_operand=r['remaining_operand'],evidence=r['evidence'],source_action_closed=False,independent_consumer_execution_credit=0,automatic_promotions=0))
assert len(source_rows)==46
sp=dump('cantor-source-actions-v1.json',dict(schema='Theory402RootSourceActions-v1',rows=source_rows,supplemental_sources=[dict(full_inherited_source=r,source_id=r['id'],changed_application=notes[r['id']],source_action_closed=False)for r in src['additional_sources']if r['id']in notes],mirror_read_only=True,automatic_promotions=0,source_reading_admin_credit=0))
dis=[]
for pair in read('campaign-code/theory402/continuity-opening/discovery-consumers-v1.json.gz')['consumer_pairs']:
 if pair['primary_owner']!='root-cantor':continue
 r=rs[pair['consumer_test_ordinal']];dis.append(dict(**pair,current_consumer_receiver=r['actual_receiver'],changed_consumer_pass=r['statement'],remaining_exact_consumer=r['remaining_operand'],full_current_clause=r['full_current_test'],evidence=r['evidence'],discovery_consumer_pair_is_not_independent_experiment=True,whole_parent_closed=False,automatic_promotions=0))
assert len(dis)==270
dp=dump('cantor-discovery-consumer-passes-v1.json',dict(schema='Theory402RootDiscoveryConsumers-v1',count=len(dis),records=dis,automatic_promotions=0))
news=[('t402-positive-changed-Work2-metric',[1,10,35,46,48,53,55,56,61,72,75],72),('t402-original-posterior-history',[8,11,14,25,30,49,53,55,56,61,63,65,72,75],56),('t402-original-open-integral-singular-cup',[2,5,6,16,28,40,46,48,53,55,56,60,61,67,73,75],60),('t402-cable-dynamic-boundary-domain',[1,7,10,48,52,55,56,61,64,70,75],61),('t402-source-finite-machine-order',[6,13,14,25,30,40,41,42,44,49,53,63,65],63),('t402-signed-state-channel-recovery-defect',[10,28,34,35,37,43,45,47,50,51,57,58,62,66,67,68,69,70],66),('t402-sharp-RN-cutoff-heat-obstruction',[10,34,35,52,62,64,67,70,71,74],71),('t402-positive-simple-AF-ordered-group',[10,34,35,62,64,67,70,71,74],74),('t402-original-arithmetic-quotient-coherence',[2,5,6,16,17,20,28,36,37,38,40,46,50,57,60,66,67,68,69,73],73)]
nd=dump('cantor-new-discoveries-v1.json',dict(schema='Theory402RootNewDiscoveries-v1',discoveries=[dict(id=i,consumer_test_ordinals=ns,statement=rs[n]['statement'],next_exact_test=rs[n]['next_exact_test'],evidence=rs[n]['evidence'],automatic_promotions=0,whole_parent_closed=False)for i,ns,n in news],new_source_obligations=[dict(id='2609.14957v1-conditional-fibre-law',source=pin(R/'../poly-assist/sources/arxiv/2609.14957v1/source/main.tex'),read_lines=[480,660],consumer_test_ordinals=[56,61,72,75],mechanism='Retain exact conditional fibre distributions instead of assuming a coarse projection is Markov.',current_application='ExactoriginalWork2positiveposteriorandnewpubliccheckercandidate.',next_exact_test='Native/fullgraded/stateclockadapterandconditionalinitializedcablecomparison.',source_action_closed=False)],automatic_promotions=0))
ep=dump('cantor-effort-v1.json',dict(schema='Theory402RootEffort-v1',unit='estimated normalized substantive effort',total_substantive_units=92,protected_implementation_units=37,rows=[dict(family='positive changed metric and source conditional-fibre law',total=24,protected=18),dict(family='actual open and cubical singular comparison',total=20,protected=0),dict(family='closed cable dynamic boundary and initialized source elimination',total=12,protected=8),dict(family='signed normalized-state channel',total=10,protected=0),dict(family='RN sharp cutoff and heat witness',total=12,protected=0),dict(family='source finite-machine comparator',total=6,protected=5),dict(family='source strict-order AF construction',total=8,protected=6)],reading_admin_replay_credit=0,duplicate_consumer_credit=0,automatic_promotions=0))
packet=dump('cantor-advisory-packet-v1.json',dict(schema='Theory402RootCantorPacket-v1',assignment=pin(D/'assignment-root-cantor-v1.json'),questions=pin(D/'search/question-freeze-v1.json'),search=[pin(p)for p in sorted((D/'search').glob('*stdout.json'))],records=rp,sources=sp,discovery_consumers=dp,new_discoveries=nd,effort=ep,checked_service_candidate=pin(D/'candidate-service-contracts-v1.json'),root_sole_atlas_authority=True,independent_review_pending=True,automatic_promotions=0,native_ports=0))
print(json.dumps(packet))
