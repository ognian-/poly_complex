"""Current receiver passes; identity propagation receives no research credit."""
from pathlib import Path
import ast,json,gzip,hashlib
D=Path(__file__).parent
def read(p):
    p=Path(p);b=p.read_bytes();return json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
def pin(p):
    p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,q):return dict(manifest=pin(p),json_pointer=q,full_record_preserved=True)
def put(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
rolepath='campaign-code/theory415/root/opening/root-marking-portfolio-v1.json';role=read(rolepath)
records={r['ordinal']:r for r in read(D/'proposed-records-v1.json')['records']}
def route(n):return ref(D/'proposed-records-v1.json',f'/records/{[83,88,89].index(n)}')
# Reuse historical identity groupings, never their conclusions.
tree=ast.parse(Path('campaign-code/theory413/root/marking/prepare_consumers_v1.py').read_text())
groups=[ast.literal_eval(n.value.args[0]) for n in tree.body if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name) and n.value.func.id=='group']
passes=[
 (83,'Actual quotient transfer now saturates atindex36 in the original C6 intersection lattice, with induced type(1,1,2,6,24). The new quartic maps supply an actual degree8 Jacobian isogeny and integral kernel, but exact valuations prove their factors are nonisogenous to the fixed Eplus/Eomega. This removes a tempting direct H1 substitution while retaining the actual conductor map to Eplus.', 'Residual graph-K2 quotient equations and the original geometric cochain/cup/deRham comparison; find another actual factor or tensor route rather than relabeling the excluded quartic H1.'),
 (88,records[88]['statement'],records[88]['remaining_operand']),
 (83,'The actual Heisenberg theta-square now has an explicit integral degree5 primitive and first reduced diagonal homotopy. The160 forward cap maps were already constant under the402 collapse and are consumed without new existence credit. The current positive metric family and new Ciani H1 maps do not identify inverse subdivisions or signed F3/F3d; the original forgetting and graph-cup obstructions remain intact.', 'Actual inverse characteristic subdivisions, prescribed signed F3/F3d and original K/H2 comparison, then coherent higher geometric diagonals.'),
 (83,'Actual rational Eplus branch-pole forms now reduce to two deRham coordinates plus a meromorphic primitive, while the conductor adds three paired residues that cannot be dropped. The Ciani quotients have exact integral transfers but fail the fixed-compiler H1 isogeny guard. The full60 principal domain and catalog90 sublattice give exact inverse outputs without pretending an approximate period kernel is already geometric.', 'Original Pham/Betti-to-geometric comparison, certified analytic error-to-exact reconstruction and genuine K3 period/Fisher metric; preserve puncture residues and distinct curves.'),
 (88,'The actual catalog section expansion supplies90 principal relation directions and a complete60-divisor subdomain. The new three quotient maps are morphisms from genus3 curves to elliptic curves, not a basepoint-free square-zero pencil on S. Their integral polarized Jacobian decomposition makes the distinction explicit.', 'Actual primitive square-zero class, basepoint-free pencil morphism, index and section on the K3; consume principal identities only on their declared supports.'),
 (89,'New actual section products retain signs, weights, graph sheets and multiplicity1. NS10 plus its E8(-2) complement has gluing(C2)^4; the rank10 loop with fixed complement fails integrality. Thus chart/sign descent must include the missing complementary transport rather than tensoring a trivial lattice.', 'Actual relative sign-normalized transition functions and fullNS gluing-compatible transport; individual fixed-fiber rational functions do not supply all descent cocycles.'),
 (89,'The new NS18 embedding computes the exact16 gluing index and nonintegral trivial-complement extensions of the existing Kummer rank10 loops. Every principal and quotient factor retains its own algebraic place; the larger catalog does not manufacture a common small number field or ordered finite-place comparison.', 'Ordered eight-label complex/finite-field comparison and actual fullNS coefficient cover, with retained embeddings and discriminant gluing.'),
 (89,records[89]['statement'],records[89]['remaining_operand']),
 (88,'The exact reconstruction success domain grows to all42 integral relations on60 prime divisors and a certified saturated rank90 sublattice on192. The public candidate checker returns UNCONSTRUCTED-RELATION for genuine class relations outside that sublattice, rather than declaring them nongeometric. The84 free residual directions prevent a false full-catalog criterion.', 'Larger exact reconstruction criterion and effective degree/precision bounds; retain nongeometric period-annihilator hostile cases and original marking.'),
 (83,'Inverse conductance now gives the actual324-edge period metric diag(r_a/9), with exact Hermitian conditions and Cayley-Menger determinant. It preserves the85 equations and integral cup map but changes the previous weighted optimum. Mixed quotient polarization has type(1,1,2,6,24). For the separately chosen square-E realization, exact isogeny obstructions exclude direct maps to fixed compiler factors; the unspecified original E marking remains an input.', 'Actual original complex period marking, compatible positive metric/optimal branch and higher compiler comparison; neither a metric change nor diagonal H1 dimension resolves isogeny guards.'),
 (83,'The integral mixed transfer now has an actual saturated index36 image and a nonproduct polarization type. The Ciani sum-pullback separately has Smith kernel(C2)^3, with actual chains and norms. These are two distinct geometric maps and lattices, and neither is substituted for the original Work2 comparison.', 'Transport the original marked integral/cup data through the actual appropriate map, and construct the remaining two-primary quotient equations.'),
 (89,'The original completed Hodge40 and NS18 generation remain inputs. The new exact gluing shows why the rank10 monodromy cannot extend by identity on the already known E8(-2) complement. This is a concrete obstruction to a false full-marking closure, with all ambient rational gluing coordinates supplied.', 'Actual remaining eight-dimensional monodromy and external relative18/special84/integral134 comparison; no uncomputed original marking inferred.'),
 (83,'Actual mixed quotient polarization is now computed from the full original20-by10 transfer saturation, with index36 and type(1,1,2,6,24). The previous degree9 equations and current rank90 principal identities remain different inputs; neither eliminates the residual threefold graph-K2 ideal.', 'Construct the residual graph-K2 quotient geometrically with dual identification and polarization, then marked family descent.'),
 (83,'The actual three quotient maps of each Ciani quartic supply a degree8 kernel with an explicit mod2 maximal-isotropy test. This is useful kernel/polarization machinery on a new genus3 receiver, but it supplies no additional nonisotropic genus2 level3 divisor. The CM15 quadratic-only half-twist also fails effectivity, so it cannot fill that missing torsion operand.', 'Actual complementary genus2 level3 torsion with nonzero Weil pairing and retained complex-place labels; keep two- and three-primary questions distinct.')]
assert len(groups)==len(passes)
responses={}
for ids,response in zip(groups,passes):
    for sid in ids:assert sid not in responses;responses[sid]=response
responses.update({
 't413-mixed-full36-kernel-quotient-equations':passes[12],
 't413-tau48-two-missing-principal-directions':passes[1],
 't413-original-a-local-inertia-to-global-marking':passes[7],
 't413-original-a0-infinity-simple-elliptic-monodromy':(89,'On the new exact glued NS18 receiver, fixed-complement extension is integral at0 but nonintegral at infinity. The completed rank10 actions are inputs, and this gluing result rules out a careless trivial complementary extension. It does not substitute an A5 model for the actual simple-elliptic degeneration.', 'Actual complementaryNS and transcendental rank4 local models at0/infinity, compatible with the computed gluing and original marking.'),
 't413-tau-residual-quartic-geometric-support':(83,'The already smooth genus3 supports now have three actual quotient maps, degree8 integral Jacobian transfer and source-derived Prym type(1,2). Exact valuations separate the resulting factors from fixed compiler Eplus/Eomega; their geometric support remains valid while the directH1 shortcut fails.', 'New eligible geometric receivers or tensor/cycle routes, with original marking and higher-dimensional comparison.'),
 't414-branch-tau-Fermat-cover-to-full-NS':passes[7],
 't414-smooth-tau-quartic-elliptic-H1':passes[0],
 't414-complete48-principal-to-full192':passes[1],
 't414-Fermat-parameter-cover-period-guard':(89,'The rank10 parameter cover is still the j0 Fermat elliptic curve. Current actual quartic elliptic quotients have four nonintegral-j classes, pairwise separated from the compiler factors. These calculations reinforce the distinction between a marking-parameter cover and the period receiver of the surface; the new NS gluing supplies no missing period identification.', 'Actual fullNS parameter cover and normalized surface-period transport; do not replace the geometric Eplus or original H2 by the cover H1.'),
 't414-CM15-polarized-Clifford-half-twist-comparison':(83,'The geometry lane computes actual T(J5) discriminant squareclass5 and even-Clifford centerQ(sqrt5). The quadratic Q(sqrt(-3)) half-twist leaves ineffective types; the effective fullQ(zeta15) choice reproduces a conjugateX15 factor and risks circularity. Root actual Ciani H1 factors and the chosen square-E realization do not silently provide these missing polarized donors.', 'Actual noncircular polarized Clifford/CM15 H1 comparison and algebraic cycle maps, retaining the required CM type, marking and coefficient field.')})
expected={q['discovery_id'] for q in role['complete_current_discovery_consumers']}
assert set(responses)==expected,(expected-set(responses),set(responses)-expected)
rows=[]
for q in role['complete_current_discovery_consumers']:
    sid=q['discovery_id'];n=q['consumer_test_ordinal'];producer,probe,debt=responses[sid]
    rows.append(dict(discovery_id=sid,consumer_test_ordinal=n,exact_original_consumer=q['complete_current_question'],current_actual_receiver_pass=route(n),changed_producer=route(producer),new_receiver_local_probe=probe,remaining_original_receiver_input=debt,full_original_discovery_closed=False,independent_execution_credit=0,automatic_promotions=0))
put('discovery-consumer-probes-v1.json',dict(schema='Theory415MarkingDiscoveryConsumers-v1',rows=rows,automatic_promotions=0))
source_routes=next(ast.literal_eval(n.value)for n in tree.body if isinstance(n,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='source_routes'for t in n.targets))
source_routes.update({'chen-lee-2609.37268v1-A-root-monodromy':'t413-original-a-local-inertia-to-global-marking','maxim-vanishing-2020-Thom-Sebastiani':'t413-original-a0-infinity-simple-elliptic-monodromy','fonollosa-2609.33491-Kummer-valuation-marking':'t414-branch-tau-Fermat-cover-to-full-NS'})
sp=role['complete_inputs']['source_consumer_probes']['path'];sources=[]
for i,s in enumerate(read(sp)['rows']):
    n=s['consumer_test_ordinal']
    if n not in records:continue
    producer,probe,debt=responses[source_routes[s['source_id']]]
    sources.append(dict(predecessor_source_consumer_row_index=i,consumer_test_ordinal=n,source_id=s['source_id'],exact_original_source_consumer=ref(sp,f'/rows/{i}'),current_actual_receiver_pass=route(n),changed_producer=route(producer),new_receiver_local_probe=probe,remaining_marked_source_receiver_input=debt,original_source_predicate_closed=False,fresh_source_reading=False,independent_execution_credit=0,automatic_promotions=0))
put('source-consumer-probes-v1.json',dict(schema='Theory415MarkingSourceConsumers-v1',rows=sources,automatic_promotions=0))
bp=role['literal_binding_obligations']['exact_binding_manifest']['path'];bindings=read(bp)['rows'];watch=[]
facet={'t403-discussion-geometric-cochain-comparison':83,'t404-discussion-k3-eight-section-conic-realization':88,'t404-discussion-k3-original-marking-finite-matrix':89}
for index in role['literal_binding_obligations']['mandatory_literal_binding_indices']:
    b=bindings[index];n=facet[b['facet_id']]
    watch.append(dict(**{k:b[k]for k in ['commitment_id','facet_id','binding_index','current_array_index','all_context_indices']},exact_literal_binding=ref(bp,f'/rows/{index}'),consumer_test_ordinal=n,current_producer_records=[route(n)],new_receiver_local_probe=records[n]['statement'],remaining_original_receiver_input=records[n]['remaining_operand'],full_original_binding_closed=False,automatic_promotions=0,independent_execution_credit=0))
put('consumer-handoff-v1.json',dict(schema='Theory415MarkingConsumerHandoff-v1',owned_literal_bindings=[],watched_producer_passes=watch,counts=dict(tests=3,source_consumers=len(sources),discovery_consumers=len(rows),discovery_groups=len(expected),watched_producer_bindings=len(watch)),opening_role=pin(rolepath),automatic_promotions=0,original_questions_preserved=True,
    additional_actual_comparison=pin(D/'chosen-square-receiver-output-v1.json'),
    qualification='Current producer joins are substantive receiver checks but not independent repeated experiments. Broader original predicates remain pending.'))
print('PASS root consumer coverage',len(rows),len(sources),len(watch))
