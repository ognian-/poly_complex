"""Bounded source-consumer audit. Writes only beside this file; no promotion."""
from pathlib import Path
import ast, collections, hashlib, json, os, subprocess

ROOT = Path(__file__).resolve().parents[4]
BASE = ROOT / 'campaign-code/theory399'
OUT = Path(__file__).resolve().parent
PINS = {}

def read(path):
    p = Path(path)
    p = p if p.is_absolute() else ROOT / p
    raw = p.read_bytes()
    key = os.path.relpath(p,ROOT)
    PINS[key] = dict(path=key, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
    return json.loads(raw)

def pin(path):
    p = Path(path)
    p = p if p.is_absolute() else ROOT / p
    raw = p.read_bytes()
    key = os.path.relpath(p,ROOT)
    PINS[key] = dict(path=key, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
    return PINS[key]

def ref(path, pointer=''):
    return dict(manifest=pin(path), json_pointer=pointer, full_record_preserved=True)

inventory_path = BASE / 'continuity-opening/source-obligations-v1.json'
inventory = read(inventory_path)
inherited_path = ROOT / 'campaign-code/theory398/continuity-review/source-followups-v1.json'
inherited = read(inherited_path)
source_by_key = {('literal', str(r['source_action_ordinal'])): (r, '/source_actions/'+str(i))
                 for i,r in enumerate(inherited['source_actions'])}
source_by_key.update({('supplemental',r['id']): (r,'/additional_source_followups/'+str(i))
                     for i,r in enumerate(inherited['additional_source_followups'])})

# Literal row membership is evidence of an explicit association, not an implementation.
observed = {}
for filename,lane,collections_spec in [
    ('analytic/source-actions-v1.json','analytic',[('rows','literal'),('supplemental_rows','supplemental'),('cross_owned_source_rows','literal')]),
    ('geometry/source-actions-v1.json','geometry',[('source_actions','literal'),('supplemental_sources','supplemental'),('cross_lane_consumers','literal')]),
    ('integral-history/cross-lane-source-consumers-v1.json','integral-history',[('rows','literal')]),
]:
    path=BASE/filename
    data=read(path)
    for collection,kind in collections_spec:
        for i,r in enumerate(data[collection]):
            sid=str(r.get('source_action_ordinal',r.get('id')))
            ts=r.get('test_ordinals',r.get('consumer_tests',[r['test_ordinal']] if 'test_ordinal' in r else []))
            for t in ts:
                observed[(kind,sid,t,lane)] = ref(path,f'/{collection}/{i}')

# Integral rows omit test_ordinals, but their exact concatenation map is recoverable
# from the pinned builder. We record that limitation rather than invent a JSON field.
builder=BASE/'integral-history/assemble_packet_v1.py'
pin(builder)
tree=ast.parse(builder.read_text())
integral_map=next(ast.literal_eval(n.value) for n in tree.body
                 if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='SM' for t in n.targets))
integral=read(BASE/'integral-history/literal-source-coverage-v1.json')
for i,r in enumerate(integral['source_actions']):
    for t in integral_map[r['source_action_ordinal']]:
        observed[('literal',str(r['source_action_ordinal']),t,'integral-history')]=dict(
            **ref(BASE/'integral-history/literal-source-coverage-v1.json',f'/source_actions/{i}'),
            test_membership_reconstructed_from=ref(builder), mapping_variable='SM')
supp_map={'farsi-1701.05321v1':[67,28],'resolution-2609.24573v1':[4,53],'nilmanifold-2609.40042v1':[28,58]}
integral_supp=read(BASE/'integral-history/supplemental-source-coverage-v1.json')
for i,r in enumerate(integral_supp['sources']):
    for t in supp_map[r['id']]:
        observed[('supplemental',r['id'],t,'integral-history')]=dict(
            **ref(BASE/'integral-history/supplemental-source-coverage-v1.json',f'/sources/{i}'),
            test_membership_reconstructed_from=ref(builder))

expected=[]
for collection in ['literal_source_actions','additional_sources']:
    for i,r in enumerate(inventory[collection]):
        for consumer in r['current_qualified_consumer_refs']:
            key=(r['kind'],str(r['id']),consumer['test_ordinal'],consumer['owner'])
            expected.append((key,r,ref(inventory_path,f'/{collection}/{i}')))
missing=[x for x in expected if x[0] not in observed]
assert len(expected)==204 and len(missing)==79

tests={}
for filename,collection in [('analytic/per-test-results-v1.json','records'),('geometry/per-test-results-v1.json','records'),('integral-history/per-test-results-v1.json','tests')]:
    path=BASE/filename
    for i,r in enumerate(read(path)[collection]):
        tests[r['ordinal']]=dict(record=r,ref=ref(path,f'/{collection}/{i}'),root_selection_pending=False)

old_tests_path=ROOT/'campaign-code/theory398/root/successor-test-portfolio-v1.json'
old_tests={r['ordinal']:r for r in read(old_tests_path)['tests']}

# Current root operands are present; a current selected root per-test packet was
# absent at this audit. These descriptions are explicitly advisory integrations.
root_current={
56:('Finite observed puncture dynamics have minimal linear memory dimensions 2,2,3, with averaging/sum-zero indices 4,3,8. Cable currents retain 85 static functionals; arithmetic coherence is separately available.', ['root/minimal-memory-output-v1.json','root/cable-metric-output-v1.json','integral-history/unaugmented-fox-and-associator-v1.json'], 'An integral Work2/native chain and cup map with the original state/clock is not constructed by a rational orthogonal observation or a static cable.'),
60:('The actual 175 local linking spheres carry integral AW defect homotopy K and associator L; finite observation memory records a metric/integral splitting obstruction.', ['integral-history/geometric-sphere-aw-v1.json','root/minimal-memory-output-v1.json'], 'Local sphere coherence does not supply the original fine diagonal comparison, global characteristic maps, or a strict fine-cup retract.'),
61:('The changed cable realizes all 85 static current functionals with ambient flux shifts and 240 hidden circulations. Its Dirichlet-to-Neumann map has nontrivial frequency-dependent mass.', ['root/cable-metric-output-v1.json','root/memory-and-cable-derivations-v1.md'], 'Static current-energy equality does not supply original box-feasible dynamics, smooth metric tensor, initialized state or closed generator intertwining.'),
63:('Finite projection memory retains observable hidden initialization. Two actual ternary carry stages and a larger fine history cylinder provide separate native/law inputs.', ['root/minimal-memory-output-v1.json','analytic/native-gamma-output-v1.json','integral-history/history-original-event-route-extension-v1.json'], 'No common original history/DGA observer with the required native reset and physical clock is produced.'),
66:('The full 25/40 numerical detector pairings and Frobenius curve duals are available; the F9 order-five Chow class with Frobenius sign -1 remains invisible numerically.', ['geometry/full25-lang-curves-v1.json','geometry/ns40-quotient-v1.json','geometry/retained-chow-detail-v1.json'], 'A numerical functional is not the original integral coefficient/state chain and cup map. Single J11, J11 cubed, arithmetic and Galois actions retain their separate types.'),
71:('The changed actual-PF block AF receiver has a unital boundary tensor extension, stationary CP generator average, explicit block spectral estimates and product modular localization.', ['af-source/advisory-v1.json','af-source/constructions-and-bounds-v1.md'], 'The boundary extension is nonsimple and has no invariant boundary state; original graph/C-star, recorder, common-core and physical-clock adapters remain.'),
72:('The cable retains every static marked functional and finite observations have exact memory/integral-index controls. These furnish inputs to the unchanged normalized-positive rigidity problem.', ['root/cable-metric-output-v1.json','root/minimal-memory-output-v1.json'], 'No new normalized positive all-mark update is asserted. A signed or changed-domain update still needs its exact fine cup defect and original chain map.'),
73:('The original arithmetic group has a new unaugmented fourth-word identity, all 14400 section defects and coherent nerve action; a 15-dimensional projective presentation onto Omega7 has an eight-dimensional kernel.', ['integral-history/unaugmented-fox-and-associator-v1.json','integral-history/next-syzygy-projective-presentation-v1.json'], 'Original 22-generator outer words, 31 relation disk fillers, unaugmented-to-augmented transfer, Q8 transgression and recorder/state comparison remain; minimal projective cover is not established.'),
74:('The actual PF algebra has a changed unital boundary tensor receiver with a central positive-type witness and stationary CP average. Building coefficients supply a separate partial action, not an invariant finite apartment.', ['af-source/advisory-v1.json','integral-history/building-partial-coefficient-action-v1.json','analytic/smooth-observer-noise-output-v1.json'], 'The extension changes the state and is nonsimple. Native blocker coins, original closed-core/noise comparison, whole graph and simple-source hypotheses remain unsupplied.'),
75:('Actual finite coarsenings have minimal linear memory dimensions 2,2,3 and exact Gram/integral indices 4,3,8. Independent symmetry-orbit quotients can have zero linear memory while losing microscopic history.', ['root/minimal-memory-output-v1.json','surprise-integral-review/orbit-lumping-output-v1.json'], 'Minimality is finite-dimensional linear time invariant; original integral chain/cup, initialized physical generator and closed-domain transport remain separate.'),
}
for n,(statement,files,guard) in root_current.items():
    tests[n]=dict(record=dict(ordinal=n,statement=statement,actual_receiver=old_tests[n]['actual_receiver'],
                             guards=[guard],remaining_operand=guard,next_exact_test=old_tests[n]['next_exact_test'],
                             evidence=[pin(BASE/f) for f in files]),
                  ref=dict(current_operand_pins=[pin(BASE/f) for f in files]),root_selection_pending=True)

# Each comparison below is an actual receiver-local guard argument, not a copied
# association or a claimed additional numerical experiment. A semicolon separates
# the mathematical obstruction from the concrete falsifier/probe to retain.
C={}
def comparisons(kind,sid,items):
    for n,s in items.items():
        assert ';' in s
        argument,falsifier=s.split(';',1)
        C[(kind,str(sid),n)]=(argument.strip(),falsifier.strip())

comparisons('literal',3,{61:'The full nonlinear third-jet chain rule concerns a smooth chart and inverse-Jacobian dual metric; the cable has one-dimensional edges, vertex matching and a frequency-dependent trace mass. Static 85-functional equality supplies no smooth third-jet overlap; test the original cross metric and Jb+3H(v,a)+C(v,v,v) under an actual chart-to-cable map, and reject a scalar trace substituted for the full cotensor.'})
comparisons('literal',5,{9:'The fixed-real curvature calculation concerns the actual amplitude critical point. A nonprimitive ancilla theorem also needs its accessible algebra, endpoint kernel and modular reference; negative phase curvature neither changes nor identifies the 27-dimensional fixed algebra; reject replacing the fixed algebra by scalars, or calling a noncritical point a saddle.'})
comparisons('literal',6,{62:'The new block-end generator has positive-time graph cores and cb bounds, while test62 also retains fine AF/PB and original angular targets. A core for the changed block generator is not an invariant core or weak-star sector estimate for those distinct generators; test the same operator, state and contour constant, and reject a bound transported solely through shared spectral labels.'})
comparisons('literal',9,{
56:'A full two-term Cartier fibre retains kernel as well as cokernel. Finite linear memory retains hidden coordinates but provides no coefficient-preserving Cartier differential on the native graph; a proposed adapter must compare kernel classes and integral Gram, not just state-space dimensions.',
60:'The local AW K/L supplies chain homotopies on linking spheres, whereas the source two-term fibre carries its own kernel, cokernel and coefficient map. A rational retract cannot identify these fibres by quotient dimension; use an equal-cokernel unequal-kernel pair and require the literal map on both degrees.',
61:'The frequency-dependent cable Schur complement keeps an eliminated dynamic sector. It is not the 2540-dimensional H3 complement torsor or its lower-block chain map; test an actual lift to the 1215-cell complex and retain the dynamic hidden term instead of identifying two complements by rank.',
66:'Complete numerical detectors do not see the F9 order-five Chow class. A two-term Cartier comparison must retain its integral connecting class rather than use equality in the numerical quotient; test the Frobenius sign -1 class before any division by5 or complement selection.'})
comparisons('literal',10,{23:'The reduced integral graph supplies a multiplier12 cohomological transcendental correspondence. It does not supply the full prescribed p-object, ordered contractions, Ext2 or corrected HKR factorization, and the old full18 target remains separate; reject promotion from C C^t=12 Id to the full Ext/cap-trace target, retaining the inherited bound 523796>523779 on that old target.'})
comparisons('literal',12,{74:'The 67-vertex lattice-star producer has partial shears, not a globally invariant apartment or a complex reductive toric producer. Tensoring with the AF boundary does not fill missing coefficient-action domains; test one adjacent star and every boundary/cocycle inclusion before using a scaled-ray criterion.'})
comparisons('literal',13,{
56:'A rational observed-state splitting has indices4,3,8 and lacks an integral metric-compatible chain lift. This does not instantiate the perfect Ainf/Nygaard complex or its residue specialization; reject identifying an averaging projection with integral derived base change or dropping its Smith torsion.',
60:'Integral local AW homotopies preserve a sphere complex, but a source Nygaard specialization also requires a perfect Ainf lift of the full differential and retained kernel/cokernel tails. No such lift follows from a local diagonal filler; test the residue square on a negative-degree kernel class and reject a characteristic9 unital inclusion into characteristic0.',
61:'The cable supplies real/rational energy and a dynamic mass term. These do not create an Ainf-valued differential, thickness or DVR minor valuation for the source finite Nygaard diagram; require an actual coefficient lift and verify rho(xi_j)=3 before comparing specialized ranks or lengths.',
66:'The ternary W2 residue lands in Z/9 while the actual invisible Chow class has order5. Neither mod9 residue nor full numerical detection removes that order5 connecting class or produces a prismatic chain map; test its Frobenius sign and order before any localization, and reject a Chow equality inferred from numerical zero.'})
comparisons('literal',16,{63:'The source keeps old position, candidate/accepted status and discarded bits under a specified instruction table. Finite linear memory and a changed stochastic reset law do not implement the native reset instruction or retain every microscopic word; compare both tie-side full histories through an actual table transition and reject equal coarse score used as a full history inverse.'})
comparisons('literal',17,{
53:'The new depth11 fine cylinder gives a true local next transition. The arithmetic coherent nerve has group-ring faces, not the recorder G4/G5 attachment or a graph-to-history conditional law; compare two fine histories in one coarse fibre and require their addressed recorder map before asserting a common next-law action.',
63:'Projection memory depends on hidden initialization, so a coarse current state alone need not determine the next law. The added disjoint fine cylinder enlarges coverage but does not prove lumpability for arbitrary initialized profiles; compare conditional next distributions for two full histories with the same coarse observation.'})
comparisons('literal',25,{
63:'A genuine compact Heisenberg cover has central charge, but a native carrier with unchanged abelian pi1 cannot retain that nonabelian relator. Finite memory does not alter the original fundamental group; test the central word and both signed shadow orientations on an actual new attaching map.',
67:'The D3 transfer has nonzero charged variance and horizontal/central scales9/81. This establishes a geometric source control but supplies no nonabelian original central-relator cell complex or single unchanged clock; reject treating conditional expectation positivity as preservation of the charged product or both generator coefficients.'})
comparisons('literal',26,{
28:'The charged D3 compact nilmanifold has a geometric group law. A clique-spanner resolution needs an actual supporting graph, spanning tree and legal move sequence, none of which follows from that nilmanifold cover; test both triangle orientations in the named clique tree and reject an arbitrary group action called a Bestvina-Brady resolution.',
67:'PF conditional expectations and Farsi cylinder cores are analytic/path-space data. They do not verify the clique-supported spanning-tree hypothesis or provide a degree-zero augmentation section; test the source graph tree-path condition and an explicit equivariant augmentation lift before transferring its resolution.'})
comparisons('literal',28,{64:'The Dirichlet interval model multiplies the AF zeta by zeta_Riemann(2s) and retains leading logperiodic poles. A spectral pole match is not a probability-law or independent two-leg Stein realization; test the original X quantile and two disjoint retained streams with both damped tail integrals, rejecting an undamped first moment or a shared stream.'})
comparisons('literal',30,{
67:'Local sphere AW simplices have addressed faces, while a higher-rank graph/path cylinder or compact cover is not automatically the original historical attaching word. A chain incidence match leaves pi1 and coefficient transport undetermined; compare two identical-incidence distinct-word attachments and demand the exact historical characteristic map.',
74:'The unital boundary AF algebra and a partial building action do not supply a native free-face collapse on an original relative cell. Their positive maps contain no addressed attachment word; compute the signed boundary of a supplied characteristic map and reject an incidence-only or AF-state-only identification.'})
comparisons('literal',32,{
56:'The unconstrained orthogonal observation retains a rational Gram and hidden memory. A native endpoint-labelled integral section additionally needs constants, faces and positivity, and the indices4,3,8 prohibit calling this orthogonal splitting unimodular; test its integral columns and all endpoint/face equations before a stochastic interpretation.',
60:'The local AW K/L provides homotopy coherence; the original fine diagonal remains a separate obstruction. An endpoint-relative Dold-Kan or section comparison is not a strict fine-cup inverse just because an augmentation SDR exists; test the actual degree-zero section, both constants and every degree1/2 face against the old fine cup.',
61:'The cable minimum solves an energy problem with ambient flux shifts. It is not the original positivity/state-constrained section, and eliminating dynamic interior coordinates produces nonconstant mass; test nonnegative entries and all85 shifted marks on a supplied section rather than importing the equality-constrained optimum.',
63:'The coherent arithmetic nerve has endpoint labels and inner natural transformations, but a stochastic native reset also needs a genuine degree-zero state-compatible section on the same original history carrier; reject forgetting hidden initialization or treating an oblique augmentation section as a positive Markov reset.'})
comparisons('literal',34,{
4:'The original arithmetic fourth-word identities and section cocycle prove based group-ring coherence. They do not supply a signed cubical-to-globular functor or unique Conduche lifts on the sevenary boundary; retain the free01/target10 zero-lift witness and test a literal new higher-cell map before composing.',
74:'An AF group action or building partial action has no supplied unique higher composition lifts in the native polygraph. Analytic positivity cannot repair the existing zero-lift witness; test identities, direction-sensitive reversal and unique factorization for an actual signed cubical-to-globular map.'})
comparisons('literal',37,{
15:'The seven compact Picard-cube support classes all restrict to zero on W5. A cycle-derived Gram on a compact CM/Hermitian receiver therefore does not supply a nonzero common-open higher-operation class; restrict the actual proposed support cycle before forming its Smith/period comparison.',
31:'The exact unit2 Cech transport and residue sign identify the existing CM11 marking. That supplies a completed operand, but finite-precision F/V and rational divisor span do not prove integral saturation or an original physical state map; reject reopening the Cech gauge while also rejecting an all-precision claim inferred only from precision8/12.',
43:'Forty rational norm-divisor recipes and the marked Cech crystal provide numerical/coefficient operands. The required integral NS action and rank10 physical state comparison are not consequences of rational rank40; test integral Smith saturation and the actual state-chain diagram on the original target.',
66:'The full numerical detector sees no order-five translated Abel difference. Primitive Hermitian/CM cycle transport must preserve this numerical-kernel class and its sign as well as the polarization; test the actual order-five class under the proposed original coefficient map instead of identifying numerical rank with integral Chow span.'})
comparisons('literal',39,{
62:'The infinite reducing-corner entropy identity is proved on a declared countable product with summable entropy. PB/fine AF state and domain maps are not supplied by changed block cores or finite entropy alone; check the conditional expectation, faithful reference and uniform cusp truncation bound on the same state algebra.',
64:'A killed interval direct sum with Hilbert trace is not the noncommutative PF entropy receiver. Its finite positive-time trace cannot substitute for LlogL entropy convergence with the original invariant state; test the actual entropy derivative and initial atom under a state map, and reject Neumann restoration with infinite zero modes.'})
comparisons('literal',42,{
15:'The finite-field/CM primitive factor mechanism needs actual divisor and H1/cup maps on its specified target. The present common-open Picard-cube class vanishes after deleted support, so dimension/type data cannot make it nonzero there; test restriction and the literal coefficient characteristic before using a primitive polarized factor.',
57:'Five F3-defined Lang powers give rank5 rational numerical functionals against all25 geometric detectors. This completes the numerical input but not arbitrary CH1 classification, integral saturation or a cyclotomic primitive polarized factor; reject upgrading rank5 in the F3-fixed numerical dual to an integral Chow norm equality.',
66:'The F9 order-five class has Galois sign -1 and occurs on single J11 or a changed product. A characteristic-zero CM15/19 type or scalar norm formula cannot identify that arithmetic cycle/state target; compare the exact field, Galois action, product and additive-versus-intersection variance before transferring.'})
comparisons('literal',44,{63:'An unchanged native instruction table executing a different tail remains that same machine. It does not become a new tag simulator, native reset or physical-time controller, and finite memory cannot alter that instruction semantics; compile an actual changed production with old position/status and both sides of every floor-log seam.'})
comparisons('literal',45,{61:'Heat-smoothed hat maps are UCP on a changed Neumann interval. The Work2 cable retains static current energy with a different trace clock and dynamic mass, so these maps are not an original smooth/angular heat or algebra intertwiner; test two-sided multiplication, state and common closed-domain squares after supplying the actual inclusion.'})

comparisons('supplemental','lang-1998',{
60:'Walsh characters use the dyadic XOR group and an integral transform with its own index. Local175 sphere AW data neither defines that group structure on the original fine complex nor makes the Walsh inverse integral; test multiplication and Smith denominators in an actual common marked subgroup before a cup map.',
63:'Native ternary carries preserve ordinary integer addition, whereas Lang dyadic characters multiply by XOR. Finite hidden-state memory does not turn one operation into the other; exhibit the carry on a supplied encoded pair and reject its deletion when transporting the full history law.',
66:'Dyadic Walsh denominators involve2, while the invisible Chow class has order5. Inverting2 or applying a Walsh projection cannot annihilate that class or identify its Galois sign; test the order-five class and actual arithmetic action after the proposed integral transform.',
67:'Farsi cylinders and a charged D3 cover have their declared ternary/path structure, not an identified compact dyadic group. A conditional expectation alone does not provide Walsh multiplication or an integral lattice map; compute the actual subgroup operation and transform index, rejecting XOR replaced by addition with carries.'})
comparisons('supplemental','pearson-bellissard-0802.1336v2',{
61:'The cable is a connected one-dimensional metric graph with current energy and frequency-dependent vertex mass. A PB Cantor form instead depends on ultrametric cell masses and choice functions; static energy equality supplies no infinite closed-form intertwiner; evaluate the actual choice-form eigenvalue and domain instead of assigning16^k or another desired hierarchy.',
62:'The changed massmetric choice form and compactness argument provide a PB input, but fine AF and block AF expectations are separate generators. The old quarter-metric identity cannot be transferred to a changed measure without recalculating coefficients; compare the exact conditional expectations, cell masses and closed forms under the candidate state map.',
67:'The normalized geometric D3 transfer scales horizontal and central energies differently. A PB hierarchical form is not a smooth geometric H1 core or graph C-star identification; test both9/81 coefficients and the actual PB conditional expectation instead of transporting the spectrum by scalar clock.'})
comparisons('supplemental','farsi-1701.05321v1',{
2:'The 175 local geometric spheres with integral AW maps form chain/topological data. A higher-rank graph theorem requires a category with degree and factorization and its actual path metric; check a literal factorization square, rejecting a chain complex renamed a k-graph.',
16:'The signed local AW comparison retains16 characters and tether orientation. Neither a diagonal homotopy nor its associator constructs an irreducible path-space wavelet receiver; verify the degree functor, unique factorization and component hypotheses before identifying its wavelet core with these chains.'})
comparisons('supplemental','carry-2609.19299v1',{
63:'The two retained ternary carries are exact for their independently chosen blocks, but the initialized geometric history law can correlate those blocks. Projected linear memory alone does not establish the independence needed for source entropy inequalities; compute the joint cylinder law and retain carries, rejecting product entropy under the shared-numerator law.',
67:'Cover conditional expectation loses charged variance even when E3f=0. It does not produce independent native carry blocks or a source-noise stream; test the actual joint law and conditional entropy, preserving E3|f|^2=1 rather than calling the erased charge entropy-free.'})
comparisons('supplemental','riesz-2609.24458v1',{
34:'Positive-time smoothing puts outputs in every power of the changed block operator, but the ordered unbounded adjoint still needs a specified closure and maximal domain. A finite Hilbert isometry supplies no original state-preserving algebra inclusion; verify the pairing on its core and retain -E T Pi order, rejecting -E Pi T.',
61:'The cable trace has its own coarse Gram and speed measure, so its inclusion/adjoint is not the original geometric-state conditional expectation. Static energy cannot commute the Riesz factors or prove an unbounded domain equality; test the actual weighted adjoint and domain square with the dynamic mass term present.'})
comparisons('supplemental','resolution-2609.24573v1',{
3:'A disjoint family of local linking spheres has nontrivial degree2 homology and retained components. It is not an augmented acyclic resolution of the marked group; compute H0 and H2 before proposing any source torsion transfer.',
16:'The AW homotopies K/L make the local diagonal coherent but do not kill sphere homology or absolute interval-cylinder H0. Coherence is distinct from acyclicity; exhibit the surviving component and sphere class in the purported augmentation kernel.',
38:'Coherent group actions and based fourth-word identities do not prove an acyclic augmented resolution or provide an augmentation inverse. Actual original coefficient modules and every absolute H0 generator must remain; compute the augmented H0 obstruction and the specific character action before using source torsion.',
60:'An integral SDR onto175 linking cycles deliberately retains homology. Calling its source a resolution by dropping those cycles changes the receiver; test the induced H2 and all retained H0 generators before any acyclic-resolution theorem.',
67:'Path-space cylinders and a compact-cover core are not automatically acyclic group resolutions; the known isolated/reducible components are precisely retained degree-zero data; compute their augmentation kernel and reject deleting2^N absolute cylinder classes as a resolution simplification.'})
comparisons('supplemental','schur-2609.34751',{
51:'Numerical40 detector completion gives linear coordinates, while the prescribed integral/state section is constrained by positivity and a retained order-five Chow class. Equality-constrained Schur elimination does not enforce either; test active-set KKT entries, integral lattice and the actual Chow kernel before calling the section feasible.',
53:'Arithmetic section defects are nonabelian coherent data, not positive stochastic matrix coefficients. An unconstrained Schur optimizer cannot furnish a state-compatible recorder section; test constants and nonnegative entries on an actual endpoint-labelled map with its group-ring defects retained.',
56:'Finite observation memory has an exact weighted Schur complement and integral splitting indices4,3,8. These data expose rather than remove the integral/positivity section constraints; reject a negative optimizer entry or a nonunimodular orthogonal splitting called an integral stochastic section.',
61:'The cable static Schur energy and dynamic DtN Schur complement have different frequency dependence, and the actual Work2 solution retains85 boxes and sectors. An unconstrained equality projection is not a box-feasible chamber or positive update; evaluate every box and the frequency-dependent mass at the supplied optimizer.'})
comparisons('supplemental','nilmanifold-2609.40042v1',{59:'The normalized compact D3 cover is geometric with81 preimages and horizontal/central scales9/81. The cover is not a free deck-group quotient in the needed sense, and PF state and original force remain separate; compute normalized preimage transfer and both generator coefficients, rejecting averaging over a fictitious deck group or one clock for both.'})
comparisons('supplemental','qprocess-2609.22499v1',{
62:'The exact two-state P-tail bulk Doob law supports the PB form construction. The endpoint QSD is a different distribution, and neither supplies the original fine/PF state map; compare exact Perron left/right eigenvectors and the bulk product density before choosing the generator state.',
65:'Stopped native Gamma words have an explicit finite approximation and retained events. A killed-kernel endpoint conditional law is not the stationary bulk Q-process law on those words or a native clock; compute the finite-horizon event flags and bulk/QSD discrepancy without replacing the original initialized law.'})
comparisons('supplemental','chambers-2010-relative-gauge',{71:'The current boundary tensor extends relative gauge expectations fiberwise and commutes with block expectations. This preserves a scoped conditional-expectation identity but does not identify the entire source graph C-star algebra, finite quasi-basis or original recorder; test actual graph relations and the106-versus118-dimensional hostile before an index or graph identification.'})
comparisons('supplemental','conditional-dpp-2609.20556',{72:'Finite observed linear memory and an all-mark static cable do not produce a conditional DPP kernel commuting with the original differential. The normalized-positive rigidity and no-chain-partner controls remain applicable to the original marked basis; compute the full differential/adjoint commutator of a proposed conditional projection, then its cup defect, instead of checking rank/positivity alone.'})
comparisons('supplemental','cantor-af-2610.01460',{71:'The unital boundary tensor makes a genuine changed AF action available, but its center makes it nonsimple and no invariant boundary state exists. Hence it does not satisfy the free minimal simple-source receiver or reproduce the original nine-summand state/index; test central ideals and the actual state action before transferring a simple crossed-product conclusion.'})
comparisons('supplemental','finite-transfer-2609.27799',{73:'The new group-ring Fox/section coherence and modular projective presentation supply additional algebraic inputs. A finite HPL transfer nevertheless needs a specified SDR and nilpotent perturbation on the same unaugmented original complex; compute (1-delta h)^-1 and the second-order term with cup and retained marks, rejecting an oblique retract relabelled orthogonal or a mod5 model relabelled integral.'})
comparisons('supplemental','oai290-modular-spectral-localization',{71:'Product standard form and domain/intertwining extend source modular Fourier localization fiberwise. The product centralizer is explicitly nonscalar, so the later scalar ergodic-mean hypothesis fails; test a nonconstant centralizer element and reject a scalar mean or whole modular cellular comparison inferred from localization alone.'})
comparisons('supplemental','oai-conditional-coordinate-memory-2026-09-26',{
62:'Actual modular offdiagonal noise is domain-filtered and retains PF weights. A changed block smoothing bound does not implement independent centered native coordinate noise or erase the known1/3 mode; test H^n(E03)=3^-n E03 with the literal order and noise domain before claiming finite-step forgetting.',
71:'The changed stationary CP average has exact all-depth prefix counterexamples to erasure. It supports a retained-memory construction, not the prescribed coordinate sweep with native independent blocker coins; exhibit the persistent prefix mode and require an actual noise/centering/independence producer.',
74:'The boundary stationary average changes the receiver state and has no supplied native fair-blocker sampler or physical clock. Topological amenability of that action does not remove the original coordinate-memory mode; test the unchanged ordered expectation on E03 and the actual blocker joint law before translating the construction.'})
comparisons('supplemental','kerz-saito-2015-finitefield-chow-modulus',{66:'The finite-field numerical25/40 comparison leaves a nonzero F9 order-five Chow kernel. Source reciprocity/Albanese does not identify a characteristic-zero CM target or force the auxiliary F243 detector to descend to F3; test the exact field, theta multiplier g-1 and the invisible signed order-five class under the proposed original state map.'})
comparisons('supplemental','gardella-tracial-amenability-2024',{
62:'The original F2 action preserves the PF state; source amenability plus an invariant state would force the group to be amenable under the cited criterion. Changing the block-end Dirichlet form changes neither that group nor this contradiction; reject amenability inferred from PF preservation or from a form estimate.',
67:'A positive geometric cover expectation and a Farsi cylinder core do not prove amenability of the original F2 action or make its nontracial PF state a trace. The source action/state assumptions need an actual new receiver; test invariance and traciality separately, rejecting conditional-expectation positivity as amenability.',
74:'The boundary tensor has a central positive-type witness but no invariant boundary state, resolving the source invariant-state obstruction by changing that hypothesis. The PF product state is stationary and nontracial, and the algebra is nonsimple; reject invariant/trace/simple conclusions imported from the changed topologically amenable witness.'})
comparisons('supplemental','2609.21271v1-block-inversion',{75:'Exact finite observed dynamics have frequency-dependent Schur complement and companion hidden-initial RHS; first memory moment gives minimal dimensions2,2,3. The elementary block inverse is executed on this finite linear receiver but does not define an original unbounded physical generator; set two hidden initial states with the same coarse observation and reject a static Schur complement or dropped coarse Gram.'})
comparisons('supplemental','1212.4375-first-order-lumpability',{75:'The independently constructed symmetry-orbit quotient can have zero linear memory while forgetting path history. The source distinguishes strong arbitrary-initial lumpability from stationary weak criteria, so a stationary entropy check alone is insufficient; compare block transition sums for every microstate and initialized conditional mutual information, retaining the actual path/history map separately.'})

assert set(C)=={(k[0],k[1],k[2]) for k,_,_ in missing}, (set(C)-{(k[0],k[1],k[2]) for k,_,_ in missing})

rows=[]
for key,inv,invref in missing:
    kind,sid,n,lane=key
    source,source_pointer=source_by_key[kind,sid]
    t=tests[n]
    r=t['record']
    argument,falsifier=C[kind,sid,n]
    rows.append(dict(
        kind=kind,source_id=int(sid) if kind=='literal' else sid,consumer_test_ordinal=n,consumer_lane=lane,
        audit_status='fresh-bounded-manual-source-hypothesis-and-receiver-comparison',
        exact_pair_missing_from_declared_current_source_maps_at_freeze=True,
        source_inventory_ref=invref,original_full_source_predicate_ref=ref(inherited_path,source_pointer),
        original_source_next_application=source['next_source_application'],
        source_mechanism=source.get('source_mechanism',source.get('original_literal_next_action')),
        actual_receiver=r.get('actual_receiver',r.get('actual_changed_receiver')),
        current_changed_result=r['statement'],current_result_ref=t['ref'],
        root_current_selected_packet_pending=t['root_selection_pending'],
        source_receiver_comparison=argument,cheapest_falsifier=falsifier,
        remaining_receiver_guard=r['remaining_operand'],
        original_source_falsifiers=source.get('cheapest_falsifiers',source.get('cheapest_falsifier',source.get('original_literal_falsifier'))),
        source_specific_successor=source['next_source_application'],
        new_numerical_experiments=0,new_source_implementation_credit=0,native_composition=False,
        source_theorem_transfer=False,source_obligation_closed=False,automatic_promotions=0,
    ))

profile_path=BASE/'continuity-review/manual-semantic-profiles-v1.json'
profiles=read(profile_path)
assert len(profiles['profiles'])==102
manual_review=dict(
    unique_profiles_reviewed=40,discovery_profiles_reviewed=102,
    exact_profiles_ref=ref(profile_path),
    critical_false_mathematical_statement_found=False,
    qualification_required=[
        dict(profile_id='manual-receiver-probe-33',field='current_changed_producer_argument',
             issue='The phrase has the changed AF heat can be misread as exact AF isospectrality; the construction adds all j-squared multiples.',
             replacement='The Dirichlet interval direct sum has zeta_interval(s)=zeta_Riemann(2s) zeta_AF(s), a changed spectrum with the same leading logperiodic pole lattice; it is killed sub-Markov with infinite total length.',
             evidence=ref(BASE/'analytic/singular-heat-period-output-v1.json','/spectrum')),
        dict(profile_id='manual-receiver-probe-11',field='current_changed_producer_argument',
             issue='F3 numerical dual is the rational Frobenius-fixed numerical dual, not a vector space over the coefficient field F3 and not the full25-dimensional geometric numerical dual.',
             replacement='Five F3-defined Lang-power curves have rank5 over Q against all25 geometric detectors and span the Frobenius-fixed rational numerical dual; the analogous dimension8 quotient has rank8 against40.',
             evidence=ref(BASE/'geometry/full25-lang-curves-v1.json')),
        dict(profile_id='manual-receiver-probe-07',field='current_changed_producer_argument',
             issue='Retain multiplier12 similitude. A polarized Z_ell isomorphism is not an exact isometry without a compatible normalization; integral2/3 gluing remains.',
             replacement='The correspondence is a multiplier12 polarized similitude and an integral-module isomorphism away from2,3; the literal polarization/period normalization remains part of the successor.',
             evidence=ref(BASE/'geometry/k3-reduced-correspondence-v1.json')),
    ],
    scope='Mathematical consistency audit of all40 distinct profile texts against the pinned primary outputs and independent review qualifications; not a fresh proof of every inherited theorem.',
)

windows=read(BASE/'integral-history/fresh-source-read-windows-v1.json')
special_windows=[]
for i,w in enumerate(windows):
    if w['source_action'] in ['13','21','23']:
        source_path=ROOT/w['path']
        actual=pin(source_path)
        assert actual['sha256']==w['sha256']
        special_windows.append(dict(source_action_ordinal=int(w['source_action']),source_pin=actual,
                                    lines=w['lines'],frozen_window=ref(BASE/'integral-history/fresh-source-read-windows-v1.json',f'/{i}')))

special=[
    dict(source_id=13,consumer_test_ordinals=[26,27,43,51,56,60,61,66],
         observed_guard='new_paper_execution_credit=false is correct. Singular W2(F3[e]/e10) is a finite coefficient/differential control, not the source smooth proper perfect prismatic complex.',
         producer_correction='Use the already supplied canonical Ainf-to-W(k) residue as input. A reverse residue from the finite singular W2 ring is only modulo9; no unital characteristic9-to-characteristic0 map.',
         receiver_correction='Construct an actual original K_n differential, finite Nygaard diagram and derived specialization retaining negative cohomology and higher forms; keep the order-five Chow receiver separate.',
         falsifier='Check rho(xi_j)=3 and the source semilinear divided Frobenius phi(x)/phi(xi)^r, not phi(x)/xi^r. Reject missing perfection/support/thickness or a finite-level substitute for the whole tower.',
         source_implementation_credit=0,source_closed=False),
    dict(source_id=21,consumer_test_ordinals=[42,48],
         observed_guard='new_paper_execution_credit=false is correct. The compact prime5 cup and ternary singular Witt producer are changed comparison controls.',
         producer_correction='The required primitive prime-to3 Tate/symplectic marking and deck action of the original characteristic3 genus3 Artin-Schreier curve remain missing.',
         receiver_correction='Retain the independent characteristic2 F4 recurrence separately; neither Hodge forms in characteristic3 nor a characteristic5 Frobenius/Tate matrix is the requested original Tate basis.',
         falsifier='Verify reduced Artin-Schreier equations, independence and degree in the actual field before a norm/Milnor observer; reject substituting the complex2025-puncture isogeny for the original open characteristic3 map.',
         source_implementation_credit=0,source_closed=False),
    dict(source_id=23,consumer_test_ordinals=[14],
         observed_guard='Marker-service requests are exact guard examples, and analytic Thorin tests provide a new law family; neither executes the prospective policy comparison.',
         producer_correction='A source-specific future action must preserve the literal prospectively frozen question, symbolic versus supervised proposals at equal checker budget, temporal/whole-lineage holdouts, effective sample size, leakage audit and hostile abstention.',
         receiver_correction='Do not replace that action by the owner marker composition successor. The original law consumer also keeps independent streams, original X quantile and damped-tail guards.',
         falsifier='A training companion on the held-out side or shared stream passed as independent invalidates the claimed comparison; model scores and marker checker calls alone earn no policy gain.',
         mandatory_successor=source_by_key['literal','23'][0]['next_source_application'],
         current_runtime_pending_root=True,source_implementation_credit=0,source_closed=False),
]

# Independent review packets are inputs to scope/qualification, never automatic authority.
for f in ['continuity-review/preliminary-coverage-audit-v1.json','continuity-review/primary-discovery-inventory-v1.json',
          'analytic-review/review-packet-v1.json','geometry-review/advisory-review-v1.json',
          'surprise-integral-review/review-findings-v1.json','af-source/advisory-v1.json',
          'integral-history/source-application-guards-v1.json']:
    read(BASE/f)

packet=dict(
    schema='Theory399BoundedExactSourceConsumerAudit-v1',
    baseline_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
    authority='Fresh bounded advisory source/receiver semantic audit; main agent alone adjudicates. No independent execution credit for generated companion comparisons.',
    automatic_promotions=0,source_implementation_credit=0,native_composition=False,
    counts=dict(literal_sources=46,supplemental_sources=27,expected_exact_source_consumer_pairs=204,
                pairs_explicit_or_recoverable_from_primary_source_maps=125,uncovered_exact_pairs=79,
                uncovered_by_lane=dict(collections.Counter(k[3] for k,_,_ in missing)),
                independent_experiments_added=0),
    current_root_selected_packet_present=False,
    coverage_interpretation='An explicit source-consumer association is neither a separate experiment nor an implementation. Missing here means no exact current mapping in the frozen reviewed source action files; current mathematics can still provide a bounded guard comparison.',
    existing_pair_map=[dict(kind=k[0],source_id=int(k[1]) if k[0]=='literal' else k[1],consumer_test_ordinal=k[2],consumer_lane=k[3],evidence=observed[k],implementation_credit=0) for k,_,_ in expected if k in observed],
    uncovered_pair_comparisons=rows,
    source13_21_23=special,exact_special_source_windows=special_windows,
    manual_semantic_profile_review=manual_review,
    required_integration='Preserve the79 comparisons as guard passes; rebind43 provisional root consumers to the current selected root packet. Preserve every original source obligation and successor, especially23. No claim that46+27 sources were implemented or all original predicates completed.',
    source_effort_rule='Count unique implemented mathematical families from the independent effort ledger. Source13/21/23 and all79 new guard associations here contribute zero fresh implementation units.',
    input_pins=list(PINS.values()),
)
target=OUT/'advisory-v1.json'
raw=(json.dumps(packet,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
assert not target.exists() or target.read_bytes()==raw, 'append-only advisory changed'
target.write_bytes(raw)
print(json.dumps(dict(path=str(target.relative_to(ROOT)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),counts=packet['counts']),sort_keys=True))
